import json
import unittest
from decimal import Decimal
from typing import Any, Dict, List

from fakes import Bounded, golden_named, load_golden, load_golden_closes
from websockets.exceptions import ConnectionClosedError
from websockets.frames import Close

from pulsight.errors import CreditExhaustedError, MissingScopeError, RateLimitedError
from pulsight.stream import Code, Curve, Event, Leg, MintStats, Money, Pnl, PoolCreated, Unknown
from pulsight.stream._errors import CloseError, HandshakeError, close_status, reconnects_on
from pulsight.stream._messages import ErrorFrame, encode_frame, parse_frame
from pulsight.stream._payloads import PAYLOADS
from pulsight.stream._stream import _cause_of, _retryable

MESSAGE_TYPES = ["welcome", "joined", "left", "pong", "error", "event", "gap", "usage"]
ALL_CODES = sorted(value for name, value in vars(Code).items() if not name.startswith("_"))


def verdict(retry: bool, busy: bool) -> str:
    if not retry:
        return "final"
    return "wait" if busy else "reconnect"


def answer_class(status: int) -> str:
    if status == 429:
        return "429"
    if status >= 500:
        return "5xx"
    return "other"


def exact(text: str) -> Any:
    return json.loads(text, parse_int=Decimal, parse_float=Decimal)


def json_diff(want: Any, got: Any, path: str) -> str:
    if isinstance(want, dict):
        if not isinstance(got, dict):
            return path
        for key in sorted(set(want) | set(got)):
            if key not in got:
                return f"{path}.{key} is missing"
            if key not in want:
                return f"{path}.{key} is extra"
            d = json_diff(want[key], got[key], f"{path}.{key}")
            if d:
                return d
        return ""
    if isinstance(want, list):
        if not isinstance(got, list) or len(got) != len(want):
            return path
        for i, (w, g) in enumerate(zip(want, got)):
            d = json_diff(w, g, f"{path}[{i}]")
            if d:
                return d
        return ""
    if type(want) is not type(got) or want != got:
        return path
    return ""


def event_data(name: str) -> Any:
    frame = parse_frame(golden_named(name))
    if not isinstance(frame, Event) or frame.data is None:
        raise AssertionError(f"{name} did not decode: {getattr(frame, 'decode_error', frame)!r}")
    return frame.data


def fatal_of(text: str) -> ErrorFrame:
    frame = parse_frame(text)
    if not isinstance(frame, ErrorFrame) or not frame.fatal:
        raise AssertionError(f"a close's frame is a fatal error, got {text}")
    return frame


def one_null(m: Money) -> bool:
    return (m.sol is None) != (m.usd is None)


class GoldenTest(Bounded):
    def test_every_golden_frame_decodes_to_its_type_and_reencodes_to_the_same_json(self):
        for g in load_golden():
            if not g.get("frame"):
                continue
            with self.subTest(name=g["name"]):
                parsed = parse_frame(g["frame"])
                self.assertNotIsInstance(parsed, Unknown, f"decoded as an unknown {getattr(parsed, 'type', '')!r} message")
                if isinstance(parsed, Event):
                    self.assertIsNone(parsed.decode_error)
                    self.assertIn(parsed.kind, PAYLOADS, f"kind {parsed.kind} has no payload type")
                    self.assertIs(type(parsed.data), PAYLOADS[parsed.kind])
                encoded = encode_frame(parsed)
                d = json_diff(exact(g["frame"]), exact(encoded), "$")
                self.assertEqual(d, "", f"the re-encoded frame differs at {d}\n got {encoded}\nwant {g['frame']}")

    def test_the_golden_frames_hold_every_kind_message_and_code(self):
        kinds, types, seen = set(), set(), set()
        for g in load_golden():
            if not g.get("frame"):
                continue
            f: Dict[str, Any] = json.loads(g["frame"])
            types.add(f["type"])
            if "kind" in f:
                kinds.add(f["kind"])
            if "code" in f:
                seen.add(f["code"])
            for refusal in f.get("refused") or []:
                seen.add(refusal["code"])
        self.assertEqual(sorted(k for k in PAYLOADS if k not in kinds), [])
        self.assertEqual([t for t in MESSAGE_TYPES if t not in types], [])
        missing: List[str] = [c for c in ALL_CODES if c not in seen]
        self.assertEqual(missing, [])

    def test_every_golden_close_is_classified_by_the_reconnect_rule(self):
        actions = {rule["close"]: rule["action"] for rule in load_golden_closes() if "close" in rule}
        for g in load_golden():
            close = g.get("close")
            if close is None:
                continue
            with self.subTest(name=g["name"]):
                fatal = fatal_of(g["frame"]) if g.get("frame") else None
                cause = _cause_of(ConnectionClosedError(Close(close["code"], close["reason"]), None), fatal)
                self.assertEqual((cause.status, cause.reason), (close["code"], close["reason"]))
                if fatal is not None:
                    self.assertEqual((cause.code, cause.message), (fatal.code, fatal.message))
                    self.assertEqual(close_status(fatal.code), close["code"])
                self.assertIn(close["code"], actions)
                self.assertEqual(reconnects_on(cause.status), actions[close["code"]] != "final")

    def test_every_line_of_the_close_list_is_the_sdks_verdict(self):
        answers: Dict[str, str] = {}
        for rule in load_golden_closes():
            if "close" not in rule:
                answers[rule["http"]] = rule["action"]
                continue
            with self.subTest(close=rule["close"]):
                err = CloseError(rule["close"])
                self.assertEqual(verdict(*_retryable(err, False)), rule["action"])
                held = rule.get("except", {}).get("action", rule["action"])
                self.assertEqual(verdict(*_retryable(err, True)), held)
        for status in range(100, 600):
            with self.subTest(http=status):
                want = answers[answer_class(status)]
                self.assertEqual(verdict(*_retryable(HandshakeError(status), False)), want)

    def test_a_fatal_close_unwraps_to_the_rest_clients_typed_error(self):
        cases = {
            "error.fatal.MISSING_SCOPE": lambda c: isinstance(c, MissingScopeError) and "stream:read" in c.message,
            "error.fatal.CREDIT_EXHAUSTED": lambda c: isinstance(c, CreditExhaustedError),
            "error.fatal.RATE_LIMITED": lambda c: isinstance(c, RateLimitedError),
        }
        for name, matches in cases.items():
            with self.subTest(name=name):
                fatal = fatal_of(golden_named(name))
                closed = ConnectionClosedError(Close(close_status(fatal.code), fatal.code), None)
                cause = _cause_of(closed, fatal)
                self.assertTrue(matches(cause.__cause__), f"{name}: {cause} does not unwrap to the REST client's error")

    def test_the_awkward_golden_values_keep_their_meaning(self):
        two64 = 1 << 64
        complete: Curve = event_data("event.curve.complete")
        self.assertEqual(complete.done, 23058430092136939520)
        self.assertGreater(complete.done, two64)
        self.assertEqual(complete.target, two64)
        self.assertIs(type(complete.done), int)

        unmeasured: Curve = event_data("event.curve.unmeasured")
        self.assertEqual(
            [unmeasured.done, unmeasured.target, unmeasured.quote_mint, unmeasured.target_value], [None] * 4
        )

        leg: Leg = event_data("event.leg")
        unpriced: Leg = event_data("event.leg.unpriced")
        self.assertTrue(one_null(leg.value) or one_null(unpriced.value))

        created: PoolCreated = event_data("event.pool_created")
        self.assertEqual(created.quote_mint_id, 14834973663119319336)

        stats: MintStats = event_data("event.mint_stats")
        self.assertEqual((stats.lifetime.volume_sol, stats.lifetime.volume_usd), (63333335333333333, 9500000400000001))
        pnl: Pnl = event_data("event.pnl")
        self.assertEqual(pnl.version, 9007199254740993)


if __name__ == "__main__":
    unittest.main()
