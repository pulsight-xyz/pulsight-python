import asyncio
import json
import logging
import time
import traceback
import unittest
from datetime import timedelta

from fakes import (
    TIMEOUT,
    TOKEN,
    FakeClock,
    Pacer,
    StreamCase,
    golden_named,
    joined_reply,
    probe,
    welcome_frame,
)

from pulsight.errors import APIError, CreditExhaustedError, MissingScopeError, RateLimitedError
from pulsight.stream import (
    BufferOverflowError,
    CloseError,
    Code,
    Disconnected,
    DisconnectedError,
    Event,
    Gap,
    HandshakeError,
    PayloadDecodeError,
    Position,
    Reconnected,
    RequestError,
    RoomDropped,
    StreamClosedError,
    Trade,
    Unknown,
    Usage,
)
from pulsight.stream._stream import _READ_LIMIT, _backoff_us, _dial_with

BUSY_FLOOR = 5.0
PING_INTERVAL_MS = 25_000
SERVER_PING_TIMEOUT_US = 60_000_000

FATAL_CLOSES = {
    "error.fatal.MISSING_SCOPE": (4003, Code.MISSING_SCOPE, MissingScopeError),
    "error.fatal.CREDIT_EXHAUSTED": (4005, Code.CREDIT_EXHAUSTED, CreditExhaustedError),
    "error.fatal.RATE_LIMITED": (4010, Code.RATE_LIMITED, RateLimitedError),
    "error.fatal.STREAM_LIMIT": (4004, Code.STREAM_LIMIT, None),
    "error.fatal.PROTOCOL_ERROR": (4009, Code.PROTOCOL_ERROR, None),
    "error.fatal.EGRESS_LIMIT": (4012, Code.EGRESS_LIMIT, None),
    "error.fatal.REPLACED": (4013, Code.REPLACED, None),
    "error.fatal.MONTHLY_CAP": (4006, Code.MONTHLY_CAP, None),
    "close.message_too_big": (1009, None, None),
}


class DialTest(StreamCase):
    async def test_dial_authenticates_with_the_token_and_exposes_the_welcome(self):
        fs = await self.serve()
        s, _, c = await self.dial_welcomed(fs, welcome_frame(timing=True), timing=True)
        self.assertEqual(c.headers.get("Authorization"), "Bearer " + TOKEN)
        self.assertEqual(c.query.get("timing"), ["1"])
        self.assertIn("permessage-deflate", c.headers.get("Sec-WebSocket-Extensions", ""))
        w = s.welcome()
        self.assertTrue(w.connection_id)
        self.assertEqual((w.limits.max_rooms, w.metering.mode, w.timing), (20, "shadow", True))

        plain = await self.serve()
        _, _, pc = await self.dial_test(plain, compression=False)
        self.assertIsNone(pc.headers.get("Sec-WebSocket-Extensions"))
        self.assertNotIn("timing", pc.query)

    async def test_dial_makes_one_attempt_and_returns_the_servers_refusal(self):
        busy = await self.serve(refuse=lambda attempt: 503)
        internals, _ = self.internals()
        with self.assertRaises(HandshakeError) as refused:
            await asyncio.wait_for(self.start_dial(busy, internals), TIMEOUT)
        self.assertEqual(refused.exception.status_code, 503)
        self.assertEqual(busy.attempts, 1)

        refusing = await self.serve()
        internals, _ = self.internals()
        pending = self.start_dial(refusing, internals)
        await (await refusing.accept()).close_as_golden("error.fatal.UNAUTHENTICATED")
        with self.assertRaises(CloseError) as closed:
            await asyncio.wait_for(pending, TIMEOUT)
        self.assertEqual((closed.exception.status, closed.exception.code), (4002, Code.UNAUTHENTICATED))

    async def test_a_redirect_is_followed_on_its_origin_and_refused_before_another_origin_sees_the_token(self):
        elsewhere = await self.serve()
        away = await self.serve(redirect=lambda path: elsewhere.url)
        internals, _ = self.internals()
        with self.assertRaises(HandshakeError) as refused:
            await asyncio.wait_for(self.start_dial(away, internals), TIMEOUT)
        self.assertEqual(refused.exception.status_code, 307)
        self.assertEqual(elsewhere.attempts, 0, "the other origin was asked")

        here = await self.serve(redirect=lambda path: None if path == "/moved" else "/moved")
        _, _, c = await self.dial_test(here)
        self.assertEqual((here.attempts, c.path, c.headers.get("Authorization")), (2, "/moved", "Bearer " + TOKEN))

    async def test_the_token_reaches_neither_the_url_nor_an_error_a_log_or_a_repr(self):
        records = []

        class Keep(logging.Handler):
            def emit(self, record):
                records.append(self.format(record))

        handler = Keep(logging.DEBUG)
        root = logging.getLogger()
        level = root.level
        root.addHandler(handler)
        root.setLevel(logging.DEBUG)
        self.addCleanup(root.removeHandler, handler)
        self.addCleanup(root.setLevel, level)

        fs = await self.serve()
        internals, _ = self.internals()
        pending = self.start_dial(fs, internals, timing=True)
        c = await fs.accept()
        await c.close_as_golden("error.fatal.MISSING_SCOPE")
        with self.assertRaises(CloseError) as closed:
            await asyncio.wait_for(pending, TIMEOUT)
        err = closed.exception
        rendered = "".join(traceback.format_exception(type(err), err, err.__traceback__))
        self.assertNotIn(TOKEN, f"{c.path}?{c.raw_query}")
        self.assertNotIn(TOKEN, f"{err} {err!r} {err.__cause__!r} {rendered}")

        s, _, c2 = await self.dial_test(fs, timing=True)
        self.assertNotIn(TOKEN, f"{c2.path}?{c2.raw_query} {s!r} {s.welcome()!r}")
        self.assertTrue(records, "nothing was logged at DEBUG, so the check proves nothing")
        self.assertNotIn(TOKEN, "\n".join(records))


class JoinTest(StreamCase):
    async def test_join_returns_each_rooms_own_outcome(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        pending = asyncio.ensure_future(s.join("trades.mint.A", "price.mint.A", "legs.mint.A", "trades.mint.A"))
        m = await c.expect("join")
        self.assertEqual(m["rooms"], ["trades.mint.A", "price.mint.A", "legs.mint.A"])
        await c.send(
            '{"type":"joined","id":%s,"rooms":['
            '{"room":"trades.mint.A","class":"bulk","kind":"trade","from":{"slot":7,"tx_index":2}},'
            '{"room":"legs.mint.A","class":"bulk","from":null}],'
            '"refused":[{"room":"price.mint.A","code":"ROOM_LIMIT","message":"this stream already holds the 1 rooms its plan allows"}]}'
            % json.dumps(m["id"])
        )
        trades, price, legs = await asyncio.wait_for(pending, TIMEOUT)
        self.assertTrue(trades.joined)
        self.assertEqual((trades.class_, trades.kind, trades.from_), ("bulk", "trade", Position(7, 2)))
        self.assertFalse(price.joined)
        self.assertEqual((price.room, price.refusal.code), ("price.mint.A", Code.ROOM_LIMIT))
        self.assertTrue(legs.joined)
        self.assertIsNone(legs.kind, "a joined room without a kind is joined with an unknown kind")
        self.assertEqual([r.name for r in s.rooms()], ["trades.mint.A", "legs.mint.A"])

    async def test_join_splits_rooms_by_the_welcome_limits(self):
        fs = await self.serve()
        s, _, c = await self.dial_welcomed(fs, welcome_frame(max_rooms_per_message=2, max_client_message_bytes=120))
        long = "trades.mint." + "x" * 100
        pending = asyncio.ensure_future(s.join("r1", "r2", long, "r3", "r4", "r5"))
        for want in (["r1", "r2"], ["r3", "r4"], ["r5"]):
            m = await c.expect("join")
            self.assertEqual(m["rooms"], want)
            await c.send(joined_reply(m["id"], m["rooms"]))
        rooms = await asyncio.wait_for(pending, TIMEOUT)
        self.assertEqual([r.room for r in rooms], ["r1", "r2", long, "r3", "r4", "r5"])
        self.assertFalse(rooms[2].joined)
        self.assertEqual(rooms[2].refusal.code, Code.INVALID_ROOM)

    async def test_join_refused_as_a_whole_is_a_request_error(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        pending = asyncio.ensure_future(s.join("trades.mint.A"))
        m = await c.expect("join")
        await c.send(golden_named("error.BAD_REQUEST").replace('"j7"', json.dumps(m["id"]), 1))
        with self.assertRaises(RequestError) as refused:
            await asyncio.wait_for(pending, TIMEOUT)
        self.assertEqual(refused.exception.code, Code.BAD_REQUEST)

    async def test_a_join_while_reconnecting_waits_for_the_rejoin(self):
        fs = await self.serve()
        s, rec, c = await self.dial_test(fs)
        await self.join_all(s, c, "trades.mint.A")
        await c.close_as_golden("close.restarting")
        await asyncio.wait_for(rec.slept.get(), TIMEOUT)
        pending = asyncio.ensure_future(s.join("price.mint.A"))
        c2 = await fs.accept()
        await c2.send(welcome_frame())
        rejoin = await c2.expect("join")
        self.assertEqual(rejoin["rooms"], ["trades.mint.A"])
        await c2.send(joined_reply(rejoin["id"], rejoin["rooms"]))
        join = await c2.expect("join")
        await c2.send(joined_reply(join["id"], join["rooms"]))
        rooms = await asyncio.wait_for(pending, TIMEOUT)
        self.assertEqual(len(rooms), 1)
        self.assertTrue(rooms[0].joined)
        await self.reconnected(s)

    async def test_a_join_the_connection_drops_before_answering_is_not_held(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        pending = asyncio.ensure_future(s.join("trades.mint.A"))
        await c.expect("join")
        await c.close_as_golden("close.restarting")
        with self.assertRaises(DisconnectedError) as dropped:
            await asyncio.wait_for(pending, TIMEOUT)
        self.assertEqual(dropped.exception.rooms, [])
        c2 = await fs.accept()
        await c2.send(welcome_frame())
        r = await self.reconnected(s)
        self.assertEqual(r.rooms, [])
        self.assertEqual(s.rooms(), [])


class MessagesTest(StreamCase):
    async def test_events_arrive_typed_with_their_room(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        await c.send(golden_named("event.trade"))
        ev = await self.next_as(s, Event)
        self.assertEqual(ev.kind, "trade")
        self.assertTrue(ev.room.startswith("trades.mint."))
        self.assertIsInstance(ev.data, Trade)
        self.assertEqual(ev.data.qty, 35000000000)
        self.assertEqual(ev.data.value.sol, 1_000_000_000)

    async def test_a_kind_a_field_or_a_message_the_sdk_does_not_know_arrives_raw(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        await c.send('{"type":"event","room":"whales.orca","kind":"whale_alert","data":{"size":1}}')
        await c.send(golden_named("event.trade").replace('"data":{', '"data":{"novel":{"x":1},', 1))
        await c.send('{"type":"news","text":"maintenance at noon"}')
        await c.send('{"type":"event","room":"trades.mint.A","kind":"trade","data":{"slot":"soon"}}')
        await c.send(golden_named("gap"))

        unknown_kind = await self.next_as(s, Event)
        self.assertEqual((unknown_kind.data, unknown_kind.decode_error, unknown_kind.raw), (None, None, '{"size":1}'))
        novel = await self.next_as(s, Event)
        self.assertIsInstance(novel.data, Trade)
        self.assertIn('"novel":{"x":1}', novel.raw)
        news = await self.next_as(s, Unknown)
        self.assertEqual((news.type, news.raw), ("news", '{"type":"news","text":"maintenance at noon"}'))
        mistyped = await self.next_as(s, Event)
        self.assertIsNone(mistyped.data)
        self.assertIsInstance(mistyped.decode_error, PayloadDecodeError)
        self.assertEqual(mistyped.raw, '{"slot":"soon"}')
        await self.next_as(s, Gap)

    async def test_null_is_never_zero_and_a_missing_field_is_a_decode_error_with_the_raw_kept(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        trade = golden_named("event.trade")
        data = json.loads(trade)["data"]
        data["value"] = {"sol": None, "usd": None}
        await c.send(json.dumps({"type": "event", "room": "r", "kind": "trade", "data": data}))
        del data["qty"]
        missing = json.dumps({"type": "event", "room": "r", "kind": "trade", "data": data})
        await c.send(missing)
        data["qty"] = None
        await c.send(json.dumps({"type": "event", "room": "r", "kind": "trade", "data": data}))
        stats = json.loads(golden_named("event.mint_stats"))
        del stats["data"]["lifetime"]["swap_count"]
        await c.send(json.dumps(stats))
        stats["data"]["lifetime"]["swap_count"] = None
        await c.send(json.dumps(stats))

        unpriced = await self.next_as(s, Event)
        self.assertIsNone(unpriced.decode_error)
        self.assertEqual((unpriced.data.value.sol, unpriced.data.value.usd), (None, None))
        absent = await self.next_as(s, Event)
        self.assertIsNone(absent.data)
        self.assertEqual(absent.decode_error.path, "trade.qty")
        self.assertEqual(absent.raw, json.dumps(json.loads(missing)["data"]))
        null = await self.next_as(s, Event)
        self.assertIsNone(null.data)
        self.assertEqual(null.decode_error.path, "trade.qty")
        lifetime = await self.next_as(s, Event)
        self.assertIsNone(lifetime.decode_error)
        self.assertIsNone(lifetime.data.lifetime.swap_count)
        nulled = await self.next_as(s, Event)
        self.assertIsNone(nulled.data)
        self.assertEqual(nulled.decode_error.path, "mint_stats.lifetime.swap_count")

    async def test_integers_of_any_width_arrive_whole(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        trade = golden_named("event.trade")
        await c.send(trade.replace('"slot":380000000', '"slot":%d' % (2**70 + 1), 1))
        ev = await self.next_as(s, Event)
        self.assertIsNone(ev.decode_error)
        self.assertEqual(ev.data.slot, 2**70 + 1)

    async def test_a_boolean_is_no_integer_and_a_number_past_a_double_is_a_decode_error(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        trade = golden_named("event.trade")
        data = json.dumps(json.loads(trade)["data"])
        self.assertIn('"slot": 380000000', data)
        self.assertIn('"sol_usd": ', data)
        head = '{"type":"event","room":"r","kind":"trade","data":'
        await c.send(head + data.replace('"slot": 380000000', '"slot": true', 1) + "}")
        sol_usd = '"sol_usd": %s' % json.dumps(json.loads(trade)["data"]["sol_usd"])
        await c.send(head + data.replace(sol_usd, '"sol_usd": 1e400', 1) + "}")

        flagged = await self.next_as(s, Event)
        self.assertIsNone(flagged.data)
        self.assertEqual(flagged.decode_error.path, "trade.slot")
        self.assertIn('"slot": true', flagged.raw)
        overflowing = await self.next_as(s, Event)
        self.assertIsNone(overflowing.data)
        self.assertEqual(overflowing.decode_error.path, "trade.sol_usd")

    async def test_a_gap_is_delivered_and_never_filled(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        await c.send(golden_named("gap"))
        await c.send(golden_named("usage.enforce"))
        gap = await self.next_as(s, Gap)
        self.assertEqual(gap.source, "trades")
        self.assertEqual(len(gap.rooms), 1)
        self.assertEqual((gap.last, gap.next), (Position(380000502, 42), Position(380000504, 42)))
        usage = await self.next_as(s, Usage)
        self.assertEqual((usage.mode, usage.month_bytes), ("enforce", 1609))

    async def test_a_dropped_room_is_reported_and_no_longer_held(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        room = "stats.mint.9BB6NFEcjBCtnNLFko2FqVQBq8HHM13kCyYcdQbgpump"
        await self.join_all(s, c, room, "arbs")
        await c.send(golden_named("error.ROOM_UNAVAILABLE"))
        dropped = await self.next_as(s, RoomDropped)
        self.assertEqual((dropped.room, dropped.code), (room, Code.ROOM_UNAVAILABLE))
        self.assertEqual([r.name for r in s.rooms()], ["arbs"])


class ReconnectTest(StreamCase):
    async def test_a_reconnect_rejoins_the_rooms_and_reports_its_cause_and_outcome(self):
        fs = await self.serve()
        s, rec, c = await self.dial_test(fs)
        await self.join_all(s, c, "trades.mint.A", "price.mint.A")
        await c.close_as_golden("error.fatal.SLOW_CONSUMER")

        c2 = await fs.accept()
        self.assertEqual(c2.headers.get("Authorization"), "Bearer " + TOKEN)
        await c2.send(welcome_frame())
        m = await c2.expect("join")
        self.assertEqual(m["rooms"], ["trades.mint.A", "price.mint.A"])
        await c2.send(golden_named("usage"))
        await c2.send(joined_reply(m["id"], ["trades.mint.A"], {"price.mint.A": Code.CAPACITY}))

        r = await self.reconnected(s)
        self.assertEqual((r.cause.status, r.cause.code, r.cause.reason), (4008, Code.SLOW_CONSUMER, "SLOW_CONSUMER"))
        self.assertEqual(r.attempts, 1)
        self.assertTrue(r.welcome.connection_id)
        self.assertEqual(len(r.rooms), 2)
        self.assertTrue(r.rooms[0].joined)
        self.assertEqual(r.rooms[0].room, "trades.mint.A")
        self.assertFalse(r.rooms[1].joined)
        self.assertEqual(r.rooms[1].refusal.code, Code.CAPACITY)
        await self.next_as(s, Usage)
        self.assertEqual([r.name for r in s.rooms()], ["trades.mint.A"])
        self.assertEqual(rec.sleeps, [0.5], "one jittered 1 s backoff before reconnecting")

    async def test_a_rejoin_keeps_reading_while_it_paces_its_joins(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        rooms = ["r1", "r2", "r3", "r4", "r5"]
        await self.join_all(s, c, *rooms)
        await c.close_as_golden("close.restarting")

        c2 = await fs.accept()
        await c2.send(welcome_frame(max_rooms_per_message=1, client_messages_per_second=2))
        first = await c2.expect("join")
        await c2.ping(timeout=0.3)
        await c2.send(joined_reply(first["id"], [], {first["rooms"][0]: Code.CAPACITY}))
        await self.until(
            lambda: first["rooms"][0] not in [room.name for room in s.rooms()],
            0.3,
            "the client stopped reading while it paced its rejoin",
        )
        self.assertLess(c2.inbox.qsize(), len(rooms) - 1, "the rejoin had sent every join before the refusal was read")
        for _ in range(len(rooms) - 1):
            m = await c2.expect("join")
            await c2.send(joined_reply(m["id"], m["rooms"]))
        r = await self.reconnected(s)
        self.assertEqual([(room.room, room.joined) for room in r.rooms], [(room, i > 0) for i, room in enumerate(rooms)])

    async def test_an_abnormal_drop_reconnects(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        c.close_now()
        c2 = await fs.accept()
        await c2.send(welcome_frame())
        r = await self.reconnected(s)
        self.assertEqual((r.cause.status, r.rooms), (1006, []))

    async def test_a_drop_is_reported_as_it_happens_before_the_reconnect(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        await self.join_all(s, c, "trades.mint.A")
        await c.send(golden_named("event.trade"))
        await c.send(golden_named("gap"))
        await c.close_as_golden("close.restarting")
        c2 = await fs.accept()
        await self.next_as(s, Event)
        await self.next_as(s, Gap)
        d = await self.next_as(s, Disconnected)
        self.assertEqual((d.cause.status, d.cause.reason), (1001, "the server is restarting"))
        with self.assertRaises(asyncio.TimeoutError):
            await asyncio.wait_for(s.__anext__(), 0.05)
        await c2.send(welcome_frame())
        m = await c2.expect("join")
        await c2.send(golden_named("event.trade"))
        await c2.send(joined_reply(m["id"], m["rooms"]))
        r = await self.next_as(s, Reconnected)
        self.assertIs(r.cause, d.cause)
        self.assertEqual((r.attempts, len(r.rooms), r.rooms[0].joined), (1, 1, True))
        await self.next_as(s, Event)

    async def test_an_outage_is_one_disconnected_however_many_attempts_it_takes(self):
        fs = await self.serve(refuse=lambda attempt: 503 if attempt == 2 else 0)
        s, _, c = await self.dial_test(fs)
        await self.join_all(s, c, "trades.mint.A")
        await c.close_as_golden("close.restarting")
        opened = await fs.accept()
        await opened.send(welcome_frame())
        await opened.expect("join")
        opened.close_now()
        last = await fs.accept()
        await last.send(welcome_frame())
        m = await last.expect("join")
        await last.send(joined_reply(m["id"], m["rooms"]))
        await last.send(golden_named("event.trade"))

        d = await self.next_as(s, Disconnected)
        r = await self.next_as(s, Reconnected)
        self.assertEqual(d.cause.status, 1001)
        self.assertIs(r.cause, d.cause)
        self.assertEqual(r.attempts, 3)
        await self.next_as(s, Event)

    async def test_a_disconnected_is_delivered_with_the_buffer_full_and_never_counts(self):
        second_id = "0190c3a2-7d1e-7c4b-9f2a-000000000002"
        fs = await self.serve()
        s, _, c = await self.dial_test(fs, buffer=2)
        await c.send(probe(0))
        await c.send(probe(1))
        await c.close_as_golden("close.restarting")
        c2 = await fs.accept()
        self.assertEqual((await self.next_as(s, Event)).raw, '{"n":0}')
        await c2.send(welcome_frame(connection_id=second_id))
        await self.until(
            lambda: s.welcome().connection_id == second_id,
            TIMEOUT,
            "the stream did not take the new connection's welcome",
        )
        self.assertEqual((await self.next_as(s, Event)).raw, '{"n":1}')
        await self.reconnected(s)
        await c2.send(probe(2))
        self.assertEqual((await self.next_as(s, Event)).raw, '{"n":2}')

    async def test_every_reconnect_names_the_connection_it_follows(self):
        first_id, second_id = "0190c3a2-7d1e-7c4b-9f2a-000000000001", "0190c3a2-7d1e-7c4b-9f2a-000000000002"
        fs = await self.serve()
        s, _, c = await self.dial_welcomed(fs, welcome_frame(connection_id=first_id), timing=True)
        self.assertNotIn("replaces", c.query)
        self.assertEqual(c.query.get("timing"), ["1"])
        c.close_now()
        refused = await fs.accept()
        await refused.close_as_golden("error.fatal.STREAM_LIMIT")
        accepted = await fs.accept()
        await accepted.send(welcome_frame(connection_id=second_id))
        r = await self.reconnected(s)
        self.assertEqual((r.attempts, r.welcome.connection_id), (2, second_id))
        for attempt in (refused, accepted):
            self.assertEqual(attempt.query.get("replaces"), [first_id])
            self.assertEqual(attempt.query.get("timing"), ["1"])
        await accepted.close_as_golden("close.restarting")
        self.assertEqual((await fs.accept()).query.get("replaces"), [second_id])

    async def test_a_5xx_before_the_upgrade_is_retried_and_another_status_ends_the_stream(self):
        busy = await self.serve(refuse=lambda attempt: 503 if attempt == 2 else 0)
        s, _, c = await self.dial_test(busy)
        c.close_now()
        await (await busy.accept()).send(welcome_frame())
        r = await self.reconnected(s)
        self.assertEqual((r.cause.status, r.attempts), (1006, 2))

        refusing = await self.serve(refuse=lambda attempt: 400 if attempt == 2 else 0)
        s, _, c = await self.dial_test(refusing)
        c.close_now()
        await self.next_as(s, Disconnected)
        err = await self.ended(s)
        self.assertIsInstance(err, HandshakeError)
        self.assertEqual(err.status_code, 400)

    async def test_the_sdk_waits_at_least_five_seconds_after_a_1012_to_1014_close_or_a_429(self):
        async def service_restart(c):
            await c.close_with(1012, "service restart")

        async def try_again(c):
            await c.close_as_golden("close.capacity")

        async def bad_gateway(c):
            await c.close_with(1014, "bad gateway")

        for status, close_it in ((1012, service_restart), (1013, try_again), (1014, bad_gateway)):
            with self.subTest(status=status):
                fs = await self.serve(refuse=lambda attempt: 429 if attempt == 2 else 0)
                s, rec, c = await self.dial_test(fs)
                await close_it(c)
                await (await fs.accept()).send(welcome_frame())
                r = await self.reconnected(s)
                self.assertEqual((r.cause.status, r.attempts), (status, 2))
                self.assertEqual(len(rec.sleeps), 2)
                for slept in rec.sleeps:
                    self.assertGreaterEqual(slept, BUSY_FLOOR)
                await s.close()

    async def dial_dropped(self):
        clock = FakeClock()
        fs = await self.serve()
        s, rec, c = await self.dial_welcomed(fs, welcome_frame(ping_interval_ms=PING_INTERVAL_MS), clock=clock)
        c.close_now()
        return s, rec, fs, clock

    async def test_a_stream_limit_after_a_drop_is_retried_until_the_slot_is_free(self):
        s, rec, fs, _ = await self.dial_dropped()
        await (await fs.accept()).close_as_golden("error.fatal.STREAM_LIMIT")
        await (await fs.accept()).send(welcome_frame())
        r = await self.reconnected(s)
        self.assertEqual((r.cause.status, r.attempts), (1006, 2))
        self.assertEqual(len(rec.sleeps), 2)
        self.assertGreaterEqual(rec.sleeps[1], BUSY_FLOOR)

    async def test_a_stream_limit_after_a_drop_is_retried_until_the_dead_connection_must_be_gone(self):
        s, rec, fs, clock = await self.dial_dropped()
        deadline = clock.now_us() + PING_INTERVAL_MS * 1000 + SERVER_PING_TIMEOUT_US
        tried = []
        while True:
            accepting = asyncio.ensure_future(fs.conns.get())
            done, _ = await asyncio.wait({accepting, s._finished}, timeout=TIMEOUT, return_when=asyncio.FIRST_COMPLETED)
            if accepting in done:
                tried.append(clock.now_us())
                if len(tried) > 200:
                    self.fail("a 4004 was retried long past the deadline")
                await accepting.result().close_as_golden("error.fatal.STREAM_LIMIT")
                continue
            accepting.cancel()
            if not s._finished.done():
                self.fail("the stream neither reconnected nor ended")
            break
        d = await self.next_as(s, Disconnected)
        self.assertEqual(d.cause.status, 1006)
        err = await self.ended(s)
        self.assertIsInstance(err, CloseError)
        self.assertEqual((err.status, err.code), (4004, Code.STREAM_LIMIT))
        self.assertGreaterEqual(len(tried), 3)
        for at in tried[:-1]:
            self.assertLess(at, deadline, "a 4004 was retried past the deadline")
        self.assertGreaterEqual(tried[-1], deadline, "the stream ended before the deadline")
        for slept in rec.sleeps[1:]:
            self.assertGreaterEqual(slept, BUSY_FLOOR)

    async def test_a_stream_limit_on_dial_or_after_a_server_close_ends_the_stream(self):
        refusing = await self.serve()
        internals, _ = self.internals()
        pending = self.start_dial(refusing, internals)
        await (await refusing.accept()).close_as_golden("error.fatal.STREAM_LIMIT")
        with self.assertRaises(CloseError) as closed:
            await asyncio.wait_for(pending, TIMEOUT)
        self.assertEqual(closed.exception.status, 4004)

        fs = await self.serve()
        s, rec, c = await self.dial_test(fs)
        await c.close_as_golden("close.restarting")
        await (await fs.accept()).close_as_golden("error.fatal.STREAM_LIMIT")
        d = await self.next_as(s, Disconnected)
        self.assertEqual(d.cause.status, 1001)
        err = await self.ended(s)
        self.assertIsInstance(err, CloseError)
        self.assertEqual((err.status, err.code), (4004, Code.STREAM_LIMIT))
        self.assertEqual((fs.attempts, len(rec.sleeps)), (2, 1))

    async def test_an_upgrade_refused_with_the_apis_error_unwraps_to_the_rest_clients_error(self):
        async def refuse(status, body):
            fs = await self.serve(answer=(status, body))
            internals, _ = self.internals()
            with self.assertRaises(HandshakeError) as refused:
                await asyncio.wait_for(self.start_dial(fs, internals), TIMEOUT)
            self.assertEqual(refused.exception.status_code, status)
            return refused.exception

        err = await refuse(403, '{"error":"api token lacks the stream:read scope"}')
        self.assertIsInstance(err.__cause__, MissingScopeError)
        self.assertEqual(err.__cause__.message, "api token lacks the stream:read scope")
        self.assertIn("stream:read", str(err))

        err = await refuse(401, '{"error":"invalid api token"}')
        self.assertIsInstance(err.__cause__, APIError)
        self.assertEqual(err.__cause__.status_code, 401)

        for status, body in ((403, "<html>blocked at the edge</html>"), (401, ""), (404, '{"error":"not found"}')):
            with self.subTest(status=status, body=body):
                self.assertIsNone((await refuse(status, body)).__cause__)

    def test_backoff_doubles_to_its_cap_with_jitter(self):
        for attempt, base in enumerate((1, 2, 4, 8, 16, 30, 30, 30)):
            low = _backoff_us(attempt, False, lambda n: 0)
            high = _backoff_us(attempt, False, lambda n: n - 1)
            self.assertEqual((low, high), (base * 500_000, base * 1_000_000))
            self.assertGreaterEqual(_backoff_us(attempt, True, lambda n: 0), BUSY_FLOOR * 1_000_000)

    async def test_a_fatal_close_ends_the_stream_with_its_typed_error(self):
        for name, (status, code, rest) in FATAL_CLOSES.items():
            with self.subTest(name=name):
                fs = await self.serve()
                s, rec, c = await self.dial_test(fs)
                await c.send(golden_named("event.trade"))
                await c.close_as_golden(name)
                await self.next_as(s, Event)
                err = await self.ended(s)
                self.assertIsInstance(err, CloseError)
                self.assertEqual((err.status, err.code), (status, code))
                if rest is not None:
                    self.assertIsInstance(err.__cause__, rest)
                self.assertEqual((fs.attempts, rec.sleeps), (1, []))

    async def test_a_fatal_error_whose_close_is_lost_still_ends_the_stream_with_its_typed_error(self):
        for name, (status, code, rest) in FATAL_CLOSES.items():
            if code is None:
                continue
            with self.subTest(name=name):
                fs = await self.serve()
                s, rec, c = await self.dial_test(fs)
                await c.send(golden_named("event.trade"))
                await c.send(golden_named(name))
                await c.ping()
                c.close_now()
                await self.next_as(s, Event)
                err = await self.ended(s)
                self.assertIsInstance(err, CloseError)
                self.assertEqual((err.status, err.code), (status, code))
                if rest is not None:
                    self.assertIsInstance(err.__cause__, rest)
                self.assertEqual((fs.attempts, rec.sleeps), (1, []))

    async def test_close_while_the_stream_reconnects_ends_it(self):
        fs = await self.serve()
        s, rec, c = await self.dial_test(fs)
        pending = asyncio.ensure_future(s.__anext__())
        await c.close_as_golden("close.restarting")
        self.assertIs(type(await asyncio.wait_for(pending, TIMEOUT)), Disconnected)
        await asyncio.wait_for(rec.slept.get(), TIMEOUT)
        waiting = asyncio.ensure_future(s.__anext__())
        await asyncio.wait_for(s.close(), TIMEOUT)
        with self.assertRaises(StopAsyncIteration):
            await asyncio.wait_for(waiting, TIMEOUT)


class LeaveTest(StreamCase):
    async def test_a_leave_lets_go_of_its_rooms_at_once_so_a_drop_before_the_answer_does_not_rejoin_them(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        await self.join_all(s, c, "trades.mint.A", "trades.mint.B")
        left = asyncio.ensure_future(s.leave("trades.mint.A"))
        self.assertEqual((await c.expect("leave"))["rooms"], ["trades.mint.A"])
        self.assertEqual([r.name for r in s.rooms()], ["trades.mint.B"], "the room is held while the leave is unanswered")
        c.close_now()
        await asyncio.wait_for(left, TIMEOUT)
        c2 = await fs.accept()
        await c2.send(welcome_frame())
        m = await c2.expect("join")
        self.assertEqual(m["rooms"], ["trades.mint.B"])
        await c2.send(joined_reply(m["id"], m["rooms"]))
        r = await self.reconnected(s)
        self.assertEqual([room.room for room in r.rooms], ["trades.mint.B"])
        self.assertEqual([r.name for r in s.rooms()], ["trades.mint.B"])

    async def test_leave_stops_rejoining_the_room(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        await self.join_all(s, c, "trades.mint.A", "price.mint.A")
        pending = asyncio.ensure_future(s.leave("price.mint.A"))
        m = await c.expect("leave")
        await c.send('{"type":"left","id":%s,"rooms":["price.mint.A"]}' % json.dumps(m["id"]))
        await asyncio.wait_for(pending, TIMEOUT)
        await c.close_as_golden("close.restarting")
        c2 = await fs.accept()
        await c2.send(welcome_frame())
        self.assertEqual((await c2.expect("join"))["rooms"], ["trades.mint.A"])

    async def test_rooms_past_several_messages_are_each_named_once_in_order_by_the_join_the_rejoin_and_the_leave(self):
        fs = await self.serve()

        def seven(connection_id):
            return welcome_frame(connection_id=connection_id, max_rooms_per_message=7, client_messages_per_second=100_000)

        s, _, c = await self.dial_welcomed(fs, seven("c1"))
        rooms = [f"trades.mint.m{i:03}" for i in range(60)]

        joining = asyncio.ensure_future(s.join(*rooms))
        joined = []
        while len(joined) < len(rooms):
            m = await c.expect("join")
            self.assertLessEqual(len(m["rooms"]), 7)
            await c.send(joined_reply(m["id"], m["rooms"]))
            joined += m["rooms"]
        self.assertEqual(joined, rooms)
        self.assertEqual([r.room for r in await asyncio.wait_for(joining, TIMEOUT)], rooms)

        await c.close_as_golden("close.restarting")
        c2 = await fs.accept()
        await c2.send(seven("c2"))
        rejoined = []
        while len(rejoined) < len(rooms):
            m = await c2.expect("join")
            await c2.send(joined_reply(m["id"], m["rooms"]))
            rejoined += m["rooms"]
        self.assertEqual(rejoined, rooms)
        r = await self.reconnected(s)
        self.assertEqual([room.joined for room in r.rooms], [True] * len(rooms))

        leaving = asyncio.ensure_future(s.leave(*rooms))
        left = []
        while len(left) < len(rooms):
            m = await c2.expect("leave")
            await c2.send(json.dumps({"type": "left", "id": m["id"], "rooms": m["rooms"]}))
            left += m["rooms"]
        await asyncio.wait_for(leaving, TIMEOUT)
        self.assertEqual(left, rooms)
        self.assertEqual(s.rooms(), [])

    async def test_rooms_keep_their_join_order_across_join_refusal_leave_and_rejoin(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)

        def held():
            return [r.name for r in s.rooms()]

        await self.join_all(s, c, "a", "b", "c")
        self.assertEqual(held(), ["a", "b", "c"])

        joining = asyncio.ensure_future(s.join("d", "b", "d", "e"))
        m = await c.expect("join")
        self.assertEqual(m["rooms"], ["d", "b", "e"], "a room named twice is sent once, where first named")
        await c.send(joined_reply(m["id"], ["d", "b"], {"e": "ROOM_LIMIT"}))
        await asyncio.wait_for(joining, TIMEOUT)
        self.assertEqual(held(), ["a", "b", "c", "d"], "a re-joined room keeps its place, a refused one is not held")

        leaving = asyncio.ensure_future(s.leave("b"))
        m = await c.expect("leave")
        await c.send('{"type":"left","id":%s,"rooms":["b"]}' % json.dumps(m["id"]))
        await asyncio.wait_for(leaving, TIMEOUT)
        await self.join_all(s, c, "b")
        self.assertEqual(held(), ["a", "c", "d", "b"], "a room joined again after its leave comes last")

        await c.close_as_golden("close.restarting")
        c2 = await fs.accept()
        await c2.send(welcome_frame())
        m = await c2.expect("join")
        self.assertEqual(m["rooms"], ["a", "c", "d", "b"], "the rejoin follows the join order")
        await c2.send(joined_reply(m["id"], ["a", "d", "b"], {"c": "ROOM_LIMIT"}))
        r = await self.reconnected(s)
        outcome = [(room.room, room.joined) for room in r.rooms]
        self.assertEqual(outcome, [("a", True), ("c", False), ("d", True), ("b", True)])
        self.assertEqual(held(), ["a", "d", "b"])


def event_of_size(n):
    head, tail = '{"type":"event","room":"r","kind":"probe","data":"', '"}'
    return head + "a" * (n - len(head) - len(tail)) + tail


class BufferTest(StreamCase):
    async def test_a_message_past_the_read_bound_ends_the_stream(self):
        bound = f"exceeded the SDK's read bound of {_READ_LIMIT} bytes"
        sized = f"a message of {_READ_LIMIT + 1} bytes {bound}"
        for compression, reasons in ((False, (sized, f"a message {bound}")), (True, (f"a message {bound}",))):
            with self.subTest(compression=compression):
                fs = await self.serve()
                s, rec, c = await self.dial_test(fs, compression=compression)
                await c.send(event_of_size(_READ_LIMIT))
                self.assertEqual((await self.next_as(s, Event)).kind, "probe")
                await c.send(event_of_size(_READ_LIMIT + 1))
                err = await self.ended(s)
                self.assertIsInstance(err, CloseError)
                self.assertEqual(err.status, 1009)
                self.assertIn(err.reason, reasons)
                self.assertEqual((fs.attempts, rec.sleeps), (1, []))

    async def test_falling_behind_ends_the_stream_without_dropping_a_message(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs, buffer=4)
        for i in range(5):
            await c.send(probe(i))
        await self.until_ended(s)
        for i in range(4):
            self.assertEqual((await self.next_as(s, Event)).raw, '{"n":%d}' % i)
        with self.assertRaises(BufferOverflowError) as overflow:
            await s.__anext__()
        self.assertEqual(overflow.exception.capacity, 4)
        self.assertEqual(await c.close_status(), 1000)

    async def test_falling_behind_while_a_rejoin_holds_the_messages_keeps_room_for_them_and_the_reconnect(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs, buffer=4)
        await self.join_all(s, c, "r1")
        await c.send(probe(0))
        await c.close_as_golden("close.restarting")
        c2 = await fs.accept()
        await c2.send(welcome_frame())
        m = await c2.expect("join")
        for i in range(1, 4):
            await c2.send(probe(i))
        self.assertEqual(await c2.close_status(), 1000)
        self.assertEqual(m["rooms"], ["r1"])
        self.assertEqual((await self.next_as(s, Event)).raw, '{"n":0}')
        await self.next_as(s, Disconnected)
        self.assertIsInstance(await self.ended(s), BufferOverflowError)

    async def test_the_socket_is_read_on_while_the_caller_is_slow(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        paused = []
        assembler = s._live.conn.recv_messages
        pause = assembler.pause

        def record_pause():
            paused.append(time.monotonic())
            pause()

        assembler.pause = record_pause
        burst = 2000
        for i in range(burst):
            await c.ws.send(probe(i))
        await c.ping()
        self.assertEqual(paused, [], "the library paused the read while the caller was slow")
        for i in range(burst):
            self.assertEqual((await self.next_as(s, Event)).raw, '{"n":%d}' % i)


class ClockTest(StreamCase):
    async def test_clock_offset_comes_from_the_sdks_own_pings(self):
        skew_us = 2_000_000
        fs = await self.serve()
        s, _, c = await self.dial_welcomed(fs, welcome_frame(timing=True), timing=True)
        self.assertIsNone(s.clock_offset(), "an offset before any pong")

        def pong(m, t0):
            recv = time.time_ns() // 1000 + skew_us
            return json.dumps(
                {"type": "pong", "id": m["id"], "t0_us": t0, "recv_us": recv, "send_us": recv + 50, "slot": 1}
            )

        first = await c.expect("ping")
        self.assertTrue(first["id"])
        self.assertTrue(first["t0_us"])
        await c.send(pong(first, first["t0_us"] + 1))
        second = await c.expect("ping")
        self.assertIsNone(s.clock_offset(), "a pong that does not echo the ping's t0 was measured")
        await c.send(pong(second, second["t0_us"]))
        deadline = time.monotonic() + TIMEOUT
        while True:
            off = s.clock_offset()
            if off is not None:
                diff = abs(off.offset - timedelta(microseconds=skew_us))
                self.assertLessEqual(diff, off.uncertainty + timedelta(milliseconds=1))
                return
            if time.monotonic() > deadline:
                self.fail("no offset was measured")
            await asyncio.sleep(0.01)

    async def test_server_pings_are_answered(self):
        fs = await self.serve()
        _, _, c = await self.dial_test(fs)
        await c.ping()


def pong_to(ping, skew_us, t0=None):
    recv = time.time_ns() // 1000 + skew_us
    return json.dumps(
        {
            "type": "pong",
            "id": ping["id"],
            "t0_us": ping["t0_us"] if t0 is None else t0,
            "recv_us": recv,
            "send_us": recv + 50,
            "slot": 1,
        }
    )


class HeartbeatTest(StreamCase):
    async def test_a_silent_connection_is_a_drop_once_the_heartbeat_times_out(self):
        fs = await self.serve()
        pacer = Pacer()
        s, _, c = await self.dial_welcomed(fs, welcome_frame(), pacer=pacer)
        first = s.welcome().connection_id
        await self.heartbeat_ping(pacer, c)
        pacer.fire()
        d = await self.next_as(s, Disconnected)
        self.assertEqual(d.cause.status, 1006)
        self.assertEqual(str(d.cause), "pulsight stream: connection lost: no message arrived in the 10 s after a ping")
        self.assertIsInstance(d.cause.__cause__, TimeoutError)
        refused = await fs.accept()
        await refused.close_as_golden("error.fatal.STREAM_LIMIT")
        accepted = await fs.accept()
        for attempt in (refused, accepted):
            self.assertEqual(attempt.query.get("replaces"), [first])
        await accepted.send(welcome_frame())
        r = await self.next_as(s, Reconnected)
        self.assertIs(r.cause, d.cause)
        self.assertEqual(r.attempts, 2)

    async def test_events_keep_a_connection_up_while_its_pong_is_withheld(self):
        fs = await self.serve()
        pacer = Pacer()
        s, _, c = await self.dial_welcomed(fs, welcome_frame(), pacer=pacer)
        await self.heartbeat_ping(pacer, c)
        await c.send(probe(1))
        self.assertEqual((await self.next_as(s, Event)).raw, '{"n":1}')
        pacer.fire()
        await self.still_up(pacer, fs)
        pacer.fire()
        await c.expect("ping")

    async def test_a_pong_in_time_keeps_the_connection_up(self):
        fs = await self.serve()
        pacer = Pacer()
        _, _, c = await self.dial_welcomed(fs, welcome_frame(), pacer=pacer)
        ping = await self.heartbeat_ping(pacer, c)
        await c.send(pong_to(ping, 0))
        await c.ping()
        pacer.fire()
        await self.still_up(pacer, fs)

    async def test_a_late_verdict_gives_the_messages_still_arriving_their_turn(self):
        fs = await self.serve()
        pacer = Pacer()
        s, _, c = await self.dial_welcomed(fs, welcome_frame(), pacer=pacer)
        await self.heartbeat_ping(pacer, c)
        pacer.fire()
        await c.send(probe(1))
        await self.still_up(pacer, fs)
        self.assertEqual((await self.next_as(s, Event)).raw, '{"n":1}')

    async def test_the_heartbeats_pongs_feed_the_clock_offset_only_with_timing(self):
        skew_us = 2_000_000
        with self.subTest("without timing"):
            fs = await self.serve()
            pacer = Pacer()
            s, _, c = await self.dial_welcomed(fs, welcome_frame(), pacer=pacer)
            ping = await self.heartbeat_ping(pacer, c)
            await c.send(pong_to(ping, skew_us))
            await c.ping()
            pacer.fire()
            await self.still_up(pacer, fs)
            self.assertIsNone(s.clock_offset())

        with self.subTest("with timing"):
            fs = await self.serve()
            pacer = Pacer()
            s, _, c = await self.dial_welcomed(fs, welcome_frame(timing=True), pacer=pacer, timing=True)
            for _ in range(4):
                burst = await c.expect("ping")
                await c.send(pong_to(burst, skew_us, burst["t0_us"] + 1))
            ping = await self.heartbeat_ping(pacer, c)
            self.assertIsNone(s.clock_offset(), "a pong that does not echo the ping's t0 was measured")
            await c.send(pong_to(ping, skew_us))
            deadline = time.monotonic() + TIMEOUT
            while True:
                off = s.clock_offset()
                if off is not None:
                    diff = abs(off.offset - timedelta(microseconds=skew_us))
                    self.assertLessEqual(diff, off.uncertainty + timedelta(milliseconds=1))
                    break
                if time.monotonic() > deadline:
                    self.fail("the heartbeat's pong was not measured")
                await asyncio.sleep(0.01)


class CloseTest(StreamCase):
    async def test_close_ends_the_stream(self):
        fs = await self.serve()
        s, _, c = await self.dial_test(fs)
        await s.close()
        with self.assertRaises(StopAsyncIteration):
            await s.__anext__()
        with self.assertRaises(StreamClosedError):
            await s.join("arbs")
        self.assertEqual(await c.close_status(), 1000)
        self.assertEqual(fs.attempts, 1)

    async def test_leaving_the_async_with_block_closes_the_stream(self):
        fs = await self.serve()
        internals, _ = self.internals()

        async def use():
            async with _dial_with(TOKEN, internals, url=fs.url) as s:
                return s

        pending = asyncio.ensure_future(use())
        c = await fs.accept()
        await c.send(welcome_frame())
        s = await asyncio.wait_for(pending, TIMEOUT)
        self.assertEqual(await c.close_status(), 1000)
        with self.assertRaises(StopAsyncIteration):
            await s.__anext__()


if __name__ == "__main__":
    unittest.main()
