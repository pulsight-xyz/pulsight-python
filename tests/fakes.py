import asyncio
import faulthandler
import json
import logging
import os
import sys
import threading
import unittest
from http import HTTPStatus
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple, Type, TypeVar
from urllib.parse import parse_qs, urlsplit

from websockets.asyncio.server import serve
from websockets.exceptions import ConnectionClosed

from pulsight.stream import Disconnected, Reconnected, Stream
from pulsight.stream._messages import encode_frame, parse_frame
from pulsight.stream._stream import _HEARTBEAT_INTERVAL, _HEARTBEAT_TIMEOUT, _dial_with, _Internals

TOKEN = "pk_live_test"
TIMEOUT = 5.0
TEST_TIMEOUT = 60.0
GOLDEN_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "testdata", "golden-frames.json")

M = TypeVar("M")

SERVER_LOGGER = logging.getLogger("fakes.server")
SERVER_LOGGER.propagate = False
SERVER_LOGGER.addHandler(logging.NullHandler())


def load_golden() -> List[Dict[str, Any]]:
    with open(GOLDEN_PATH, encoding="utf-8") as f:
        return json.load(f)["frames"]


def load_golden_closes() -> List[Dict[str, Any]]:
    with open(GOLDEN_PATH, encoding="utf-8") as f:
        closes = json.load(f).get("closes") or []
    if not closes:
        raise AssertionError("the golden file holds no close list")
    return closes


def golden(name: str) -> Dict[str, Any]:
    for g in load_golden():
        if g["name"] == name:
            return g
    raise LookupError(f"no golden frame is named {name}")


def golden_named(name: str) -> str:
    return golden(name)["frame"]


def welcome_frame(*, timing: Optional[bool] = None, connection_id: Optional[str] = None, **limits: int) -> str:
    welcome = parse_frame(golden_named("welcome"))
    if timing is not None:
        welcome.timing = timing
    if connection_id is not None:
        welcome.connection_id = connection_id
    for name, value in limits.items():
        if not hasattr(welcome.limits, name):
            raise AttributeError(f"the welcome's limits have no {name}")
        setattr(welcome.limits, name, value)
    return encode_frame(welcome)


def probe(n: int) -> str:
    return '{"type":"event","room":"r","kind":"probe","data":{"n":%d}}' % n


def joined_reply(id_: str, joined: Sequence[str], refused: Optional[Dict[str, str]] = None) -> str:
    rooms = [{"room": room, "class": "bulk", "kind": "trade"} for room in joined]
    refusals = [{"room": room, "code": code, "message": "refused"} for room, code in sorted((refused or {}).items())]
    return json.dumps({"type": "joined", "id": id_, "rooms": rooms, "refused": refusals})


class Recorder:
    def __init__(self) -> None:
        self.sleeps: List[float] = []
        self.slept: "asyncio.Queue[float]" = asyncio.Queue()

    async def sleep(self, seconds: float) -> None:
        self.sleeps.append(seconds)
        self.slept.put_nowait(seconds)


async def _never(seconds: float) -> None:
    await asyncio.get_running_loop().create_future()


class Pacer:
    def __init__(self) -> None:
        self.asked: "asyncio.Queue[float]" = asyncio.Queue()
        self._pending: List["asyncio.Future[None]"] = []

    async def pulse(self, seconds: float) -> None:
        self.asked.put_nowait(seconds)
        future = asyncio.get_running_loop().create_future()
        self._pending.append(future)
        try:
            await future
        finally:
            if future in self._pending:
                self._pending.remove(future)

    async def next(self, want: float) -> None:
        try:
            seconds = await asyncio.wait_for(self.asked.get(), TIMEOUT)
        except asyncio.TimeoutError:
            raise AssertionError(f"the heartbeat did not wait {want} s") from None
        if seconds != want:
            raise AssertionError(f"the heartbeat waited {seconds} s, want {want}")

    def fire(self) -> None:
        if not self._pending:
            raise AssertionError("the heartbeat was not waiting")
        self._pending.pop(0).set_result(None)


class FakeClock:
    def __init__(self) -> None:
        self.at_us = 1_800_000_000 * 1_000_000

    def now_us(self) -> int:
        return self.at_us

    def advance(self, seconds: float) -> None:
        self.at_us += round(seconds * 1_000_000)


class FakeConn:
    def __init__(self, ws: Any) -> None:
        self.ws = ws
        self.headers = ws.request.headers
        target = urlsplit(ws.request.path)
        self.path = target.path
        self.raw_query = target.query
        self.query = parse_qs(target.query, keep_blank_values=True)
        self.inbox: "asyncio.Queue[str]" = asyncio.Queue()
        self.gone = asyncio.Event()
        self.rcvd: Any = None

    async def read_loop(self) -> None:
        try:
            while True:
                self.inbox.put_nowait(await self.ws.recv())
        except ConnectionClosed as exc:
            self.rcvd = exc.rcvd
        finally:
            self.gone.set()

    async def send(self, frame: str) -> None:
        await asyncio.wait_for(self.ws.send(frame), TIMEOUT)

    async def expect(self, frame_type: str) -> Dict[str, Any]:
        try:
            text = await asyncio.wait_for(self.inbox.get(), TIMEOUT)
        except asyncio.TimeoutError:
            raise AssertionError(f"no {frame_type} arrived") from None
        message = json.loads(text)
        if message.get("type") != frame_type:
            raise AssertionError(f"got {text}, want a {frame_type}")
        return message

    async def close_with(self, code: int, reason: str) -> None:
        await self.ws.close(code, reason)

    async def close_as_golden(self, name: str) -> None:
        g = golden(name)
        if g.get("frame"):
            await self.send(g["frame"])
        await self.close_with(g["close"]["code"], g["close"]["reason"])

    def close_now(self) -> None:
        self.ws.transport.abort()

    async def close_status(self) -> Optional[int]:
        try:
            await asyncio.wait_for(self.gone.wait(), TIMEOUT)
        except asyncio.TimeoutError:
            raise AssertionError("the client did not close the connection") from None
        return None if self.rcvd is None else int(self.rcvd.code)

    async def ping(self, timeout: float = TIMEOUT) -> None:
        pong = await self.ws.ping()
        await asyncio.wait_for(pong, timeout)


class FakeServer:
    def __init__(
        self,
        refuse: Optional[Callable[[int], int]] = None,
        answer: Optional[Tuple[int, str]] = None,
        redirect: Optional[Callable[[str], Optional[str]]] = None,
    ) -> None:
        self.refuse = refuse
        self.answer = answer
        self.redirect = redirect
        self.attempts = 0
        self.conns: "asyncio.Queue[FakeConn]" = asyncio.Queue()
        self.all: List[FakeConn] = []
        self.url = ""
        self._server: Any = None

    async def start(self) -> "FakeServer":
        self._server = await serve(
            self._handle,
            "127.0.0.1",
            0,
            process_request=self._process_request,
            ping_interval=None,
            max_size=None,
            logger=SERVER_LOGGER,
        )
        port = self._server.sockets[0].getsockname()[1]
        self.url = f"ws://127.0.0.1:{port}/"
        return self

    def _process_request(self, connection: Any, request: Any) -> Any:
        self.attempts += 1
        location = self.redirect(urlsplit(request.path).path) if self.redirect is not None else None
        if location is not None:
            response = connection.respond(HTTPStatus.TEMPORARY_REDIRECT, "Temporary Redirect\n")
            response.headers["Location"] = location
            return response
        if self.answer is not None:
            return connection.respond(self.answer[0], self.answer[1])
        if self.refuse is not None:
            status = self.refuse(self.attempts)
            if status:
                return connection.respond(status, HTTPStatus(status).phrase + "\n")
        return None

    async def _handle(self, ws: Any) -> None:
        conn = FakeConn(ws)
        self.all.append(conn)
        self.conns.put_nowait(conn)
        await conn.read_loop()

    async def accept(self) -> FakeConn:
        try:
            return await asyncio.wait_for(self.conns.get(), TIMEOUT)
        except asyncio.TimeoutError:
            raise AssertionError("the client did not connect") from None

    async def stop(self) -> None:
        for conn in self.all:
            transport = getattr(conn.ws, "transport", None)
            if transport is not None:
                transport.abort()
        self._server.close()
        await self._server.wait_closed()


def _stop_the_hung_run(test_id: str) -> None:
    sys.stderr.write(f"ERROR: {test_id} ran past {TEST_TIMEOUT:.0f} s; the run stops here\n")
    faulthandler.dump_traceback(file=sys.stderr, all_threads=True)
    sys.stderr.flush()
    os._exit(1)


class Bounded(unittest.TestCase):
    def run(self, result: Optional[unittest.TestResult] = None) -> Optional[unittest.TestResult]:
        watchdog = threading.Timer(TEST_TIMEOUT, _stop_the_hung_run, (self.id(),))
        watchdog.daemon = True
        watchdog.start()
        try:
            return super().run(result)
        finally:
            watchdog.cancel()


class StreamCase(Bounded, unittest.IsolatedAsyncioTestCase):
    async def serve(
        self,
        refuse: Optional[Callable[[int], int]] = None,
        answer: Optional[Tuple[int, str]] = None,
        redirect: Optional[Callable[[str], Optional[str]]] = None,
    ) -> FakeServer:
        fs = await FakeServer(refuse, answer, redirect).start()
        self.addAsyncCleanup(fs.stop)
        return fs

    def internals(self, clock: Optional[FakeClock] = None) -> Tuple[_Internals, Recorder]:
        rec = Recorder()
        internals = _Internals(sleep=rec.sleep, pulse=_never, jitter=lambda n: 0)
        if clock is not None:

            async def sleep(seconds: float) -> None:
                clock.advance(seconds)
                await rec.sleep(seconds)

            internals.now_us = clock.now_us
            internals.sleep = sleep
        return internals, rec

    def start_dial(self, fs: FakeServer, internals: _Internals, **options: Any) -> "asyncio.Future[Stream]":
        async def opened() -> Stream:
            return await _dial_with(TOKEN, internals, url=fs.url, **options)

        return asyncio.ensure_future(opened())

    async def dial_welcomed(
        self,
        fs: FakeServer,
        welcome: str,
        clock: Optional[FakeClock] = None,
        pacer: Optional[Pacer] = None,
        **options: Any,
    ) -> Tuple[Stream, Recorder, FakeConn]:
        internals, rec = self.internals(clock)
        if pacer is not None:
            internals.pulse = pacer.pulse
        pending = self.start_dial(fs, internals, **options)
        conn = await fs.accept()
        await conn.send(welcome)
        stream = await asyncio.wait_for(pending, TIMEOUT)
        self.addAsyncCleanup(stream.close)
        return stream, rec, conn

    async def dial_test(self, fs: FakeServer, **options: Any) -> Tuple[Stream, Recorder, FakeConn]:
        return await self.dial_welcomed(fs, welcome_frame(), **options)

    async def heartbeat_ping(self, pacer: Pacer, conn: FakeConn) -> Dict[str, Any]:
        await pacer.next(_HEARTBEAT_INTERVAL)
        pacer.fire()
        ping = await conn.expect("ping")
        self.assertTrue(ping.get("id"))
        self.assertGreater(ping.get("t0_us") or 0, 0)
        await pacer.next(_HEARTBEAT_TIMEOUT)
        return ping

    async def still_up(self, pacer: Pacer, fs: FakeServer) -> None:
        await pacer.next(_HEARTBEAT_INTERVAL - _HEARTBEAT_TIMEOUT)
        self.assertEqual(fs.attempts, 1, "the connection was replaced")

    async def join_all(self, stream: Stream, conn: FakeConn, *rooms: str) -> None:
        pending = asyncio.ensure_future(stream.join(*rooms))
        m = await conn.expect("join")
        self.assertEqual(m["rooms"], list(rooms))
        await conn.send(joined_reply(m["id"], rooms))
        await asyncio.wait_for(pending, TIMEOUT)

    async def next(self, stream: Stream) -> Any:
        try:
            return await asyncio.wait_for(stream.__anext__(), TIMEOUT)
        except asyncio.TimeoutError:
            raise AssertionError("no message arrived") from None

    async def next_as(self, stream: Stream, cls: Type[M]) -> M:
        message = await self.next(stream)
        if type(message) is not cls:
            raise AssertionError(f"got {message!r}, want a {cls.__name__}")
        return message

    async def reconnected(self, stream: Stream) -> Reconnected:
        d = await self.next_as(stream, Disconnected)
        r = await self.next_as(stream, Reconnected)
        self.assertIs(r.cause, d.cause, "the reconnect reports another cause than the drop")
        return r

    async def until(self, condition: Callable[[], bool], within: float, failure: str) -> None:
        loop = asyncio.get_running_loop()
        deadline = loop.time() + within
        while not condition():
            if loop.time() >= deadline:
                raise AssertionError(failure)
            await asyncio.sleep(0.005)

    async def until_ended(self, stream: Stream) -> None:
        try:
            await asyncio.wait_for(asyncio.shield(stream._finished), TIMEOUT)
        except asyncio.TimeoutError:
            raise AssertionError("the stream did not end") from None

    async def ended(self, stream: Stream) -> BaseException:
        await self.until_ended(stream)
        try:
            message = await stream.__anext__()
        except StopAsyncIteration:
            raise AssertionError("the iteration stopped without the error that ended the stream") from None
        except Exception as err:
            return err
        raise AssertionError(f"got {message!r} before the error that ended the stream")
