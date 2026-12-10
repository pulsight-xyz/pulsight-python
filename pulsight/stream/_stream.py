from __future__ import annotations

import asyncio
import copy
import logging
import random
import time
import urllib.parse
from collections import deque
from typing import Any, Awaitable, Callable, Deque, Dict, Generator, List, Optional, Sequence, Tuple

from websockets.asyncio.client import connect as _websocket_connect
from websockets.exceptions import ConnectionClosed, InvalidStatus, PayloadTooBig

from ..errors import PulsightError
from ._clock import ClockEstimator, ClockOffset, Limiter, offset_sample
from ._errors import (
    STATUS_ABNORMAL,
    STATUS_MESSAGE_TOO_BIG,
    STATUS_NORMAL,
    STATUS_STREAM_LIMIT,
    BufferOverflowError,
    CloseError,
    Code,
    DisconnectedError,
    HandshakeError,
    RequestError,
    StreamClosedError,
    close_cause,
    handshake_error,
    reconnects_on,
    transient_status,
    waits_longer,
)
from ._json import dumps
from ._messages import (
    Disconnected,
    ErrorFrame,
    Event,
    Gap,
    Joined,
    JoinedRoom,
    Left,
    Limits,
    Message,
    Pong,
    Reconnected,
    Refusal,
    Room,
    RoomDropped,
    RoomResult,
    Unknown,
    Usage,
    Welcome,
    parse_frame,
)

DEFAULT_URL = "wss://stream.pulsight.xyz/"
DEFAULT_BUFFER = 4096

_DIAL_TIMEOUT = 30.0
_READ_LIMIT = 16 << 20
_WRITE_TIMEOUT = 10.0
_CLOSE_TIMEOUT = 5.0
_CLOCK_PING_TIMEOUT = 10.0
_SERVER_PING_TIMEOUT_US = 60_000_000
_HEARTBEAT_INTERVAL = 15.0
_HEARTBEAT_TIMEOUT = 10.0
_READER_TURN = 0.1
_TIMING_BURST = 4
_TIMING_BURST_GAP = 0.25
_MIN_BACKOFF_US = 1_000_000
_MAX_BACKOFF_US = 30_000_000
_BUSY_FLOOR_US = 5_000_000
_CLOSE_FELL_BEHIND = "the client fell behind"
_SILENT = f"no message arrived in the {_HEARTBEAT_TIMEOUT:.0f} s after a ping"
_ENVELOPE_BYTES = len(dumps({"type": "leave", "id": "l18446744073709551615", "rooms": []}).encode())


class _QuietLogger(logging.LoggerAdapter):
    def isEnabledFor(self, level: int) -> bool:
        return level > logging.DEBUG and self.logger.isEnabledFor(level)


_LOGGER = _QuietLogger(logging.getLogger("pulsight.stream"), {})


def _origin(uri: str) -> Tuple[bool, str, int]:
    parts = urllib.parse.urlsplit(uri)
    secure = parts.scheme.lower() in ("wss", "https")
    return secure, (parts.hostname or "").lower(), parts.port or (443 if secure else 80)


class _Connect(_websocket_connect):
    def process_redirect(self, exc: Exception) -> Any:
        target = super().process_redirect(exc)
        if isinstance(target, str) and _origin(target) != _origin(self.uri):
            return exc
        return target


class _Stale(Exception):
    pass


class _SessionEnded(Exception):
    pass


class _Timeout(Exception):
    pass


_ENDED = object()


def _settled(task: "asyncio.Future[Any]") -> None:
    if not task.cancelled():
        task.exception()


def _discard_session(task: "asyncio.Future[Any]") -> None:
    if task.cancelled() or task.exception() is not None:
        return
    task.result().abort()


async def _bounded(awaitable: Awaitable[Any], timeout: float) -> Any:
    task = asyncio.ensure_future(awaitable)
    try:
        done, _ = await asyncio.wait({task}, timeout=timeout)
    except asyncio.CancelledError:
        task.cancel()
        task.add_done_callback(_settled)
        raise
    if not done:
        task.cancel()
        task.add_done_callback(_settled)
        raise _Timeout()
    return task.result()


def _wake(futures: List["asyncio.Future[None]"]) -> None:
    for future in futures:
        if not future.done():
            future.set_result(None)
    futures.clear()


def _text_of(data: Any) -> str:
    if isinstance(data, str):
        return data
    return bytes(data).decode("utf-8", "replace")


def _too_big(cause: Optional[BaseException]) -> CloseError:
    size = getattr(cause, "size", None) if isinstance(cause, PayloadTooBig) else None
    read = getattr(cause, "current_size", None)
    of = f" of {size} bytes" if size is not None and not read else ""
    return CloseError(STATUS_MESSAGE_TOO_BIG, f"a message{of} exceeded the SDK's read bound of {_READ_LIMIT} bytes")


def _cause_of(exc: ConnectionClosed, fatal: Optional[ErrorFrame]) -> CloseError:
    if exc.rcvd is None and exc.sent is not None and exc.sent.code == STATUS_MESSAGE_TOO_BIG:
        return _too_big(exc.__cause__)
    code = fatal.code if fatal is not None else None
    message = fatal.message if fatal is not None else None
    if exc.rcvd is not None:
        return close_cause(int(exc.rcvd.code), exc.rcvd.reason, code, message, None)
    return close_cause(None, "", code, message, exc)


def _retryable(err: BaseException, slot_may_be_held: bool) -> Tuple[bool, bool]:
    if isinstance(err, HandshakeError):
        return transient_status(err.status_code), err.status_code == 429
    if isinstance(err, CloseError):
        if err.status == STATUS_STREAM_LIMIT and slot_may_be_held:
            return True, True
        return reconnects_on(err.status), waits_longer(err.status)
    return True, False


def _backoff_us(attempt: int, busy: bool, jitter: Callable[[int], int]) -> int:
    base = min(_MIN_BACKOFF_US << attempt, _MAX_BACKOFF_US) if attempt < 5 else _MAX_BACKOFF_US
    if busy and base < 2 * _BUSY_FLOOR_US:
        base = 2 * _BUSY_FLOOR_US
    half = base // 2
    return half + jitter(half + 1)


def _next_chunk(limits: Limits, rooms: Sequence[str], start: int) -> Tuple[List[str], int, List[str]]:
    max_count = limits.max_rooms_per_message if limits.max_rooms_per_message > 0 else 100
    max_bytes = limits.max_client_message_bytes if limits.max_client_message_bytes > 0 else 16 << 10
    chunk: List[str] = []
    oversized: List[str] = []
    size = _ENVELOPE_BYTES
    for i in range(start, len(rooms)):
        room = rooms[i]
        n = len(dumps(room).encode()) + 1
        if _ENVELOPE_BYTES + n > max_bytes:
            oversized.append(room)
            continue
        if len(chunk) == max_count or size + n > max_bytes:
            return chunk, i, oversized
        chunk.append(room)
        size += n
    return chunk, len(rooms), oversized


def _unique(rooms: Sequence[Any]) -> List[str]:
    for room in rooms:
        if not isinstance(room, str):
            raise TypeError(f"a room is a str, not {type(room).__name__}")
    return list(dict.fromkeys(rooms))


def _joined_result(room: JoinedRoom) -> RoomResult:
    return RoomResult(room.room, room.class_, room.kind, room.from_, None)


def _refused_result(room: str, code: str, message: str) -> RoomResult:
    return RoomResult(room, None, None, None, Refusal(code, message))


def _with_query(parts: urllib.parse.SplitResult, key: str, value: str) -> urllib.parse.SplitResult:
    query = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query, keep_blank_values=True) if k != key]
    query.append((key, value))
    return parts._replace(query=urllib.parse.urlencode(query))


def _stream_url(raw: str, timing: bool) -> urllib.parse.SplitResult:
    try:
        parts = urllib.parse.urlsplit(raw)
    except ValueError as err:
        raise PulsightError(f"pulsight stream: the URL does not parse: {err}") from None
    scheme = {"http": "ws", "https": "wss"}.get(parts.scheme.lower(), parts.scheme.lower())
    if scheme not in ("ws", "wss"):
        raise PulsightError(f"pulsight stream: the URL's scheme is {parts.scheme!r}, not wss")
    parts = parts._replace(scheme=scheme)
    if timing:
        parts = _with_query(parts, "timing", "1")
    return parts


def _jitter(n: int) -> int:
    return random.randrange(n) if n > 0 else 0


def _now_us() -> int:
    return time.time_ns() // 1000


class _Internals:
    __slots__ = ("now_us", "sleep", "pulse", "jitter")

    def __init__(
        self,
        now_us: Callable[[], int] = _now_us,
        sleep: Callable[[float], Awaitable[Any]] = asyncio.sleep,
        pulse: Callable[[float], Awaitable[Any]] = asyncio.sleep,
        jitter: Callable[[int], int] = _jitter,
    ) -> None:
        self.now_us = now_us
        self.sleep = sleep
        self.pulse = pulse
        self.jitter = jitter


class _Config:
    __slots__ = ("url", "headers", "timing", "compression", "buffer", "internals")

    def __init__(
        self,
        url: urllib.parse.SplitResult,
        token: str,
        timing: bool,
        compression: bool,
        buffer: int,
        internals: _Internals,
    ) -> None:
        self.url = url
        self.headers = {"Authorization": "Bearer " + token}
        self.timing = timing
        self.compression = compression
        self.buffer = buffer
        self.internals = internals


class _Session:
    __slots__ = (
        "conn",
        "welcome",
        "opened_us",
        "limiter",
        "over",
        "fatal",
        "rejoin",
        "results",
        "order",
        "hold",
        "cause",
        "attempts",
        "tasks",
        "received",
        "beat",
        "silent",
    )

    def __init__(self, conn: Any, welcome: Welcome, opened_us: int) -> None:
        self.conn = conn
        self.welcome = welcome
        self.opened_us = opened_us
        self.limiter = Limiter(welcome.limits.client_messages_per_second)
        self.over = False
        self.fatal: Optional[ErrorFrame] = None
        self.rejoin: Optional[Dict[str, List[str]]] = None
        self.results: Dict[str, RoomResult] = {}
        self.order: List[str] = []
        self.hold: List[Message] = []
        self.cause: Optional[CloseError] = None
        self.attempts = 0
        self.tasks: List["asyncio.Task[Any]"] = []
        self.received = 0
        self.beat: Optional[Tuple[str, int]] = None
        self.silent = False

    def spawn(self, coroutine: Awaitable[Any]) -> None:
        task = asyncio.ensure_future(coroutine)
        task.add_done_callback(_settled)
        self.tasks.append(task)

    def abort(self) -> None:
        transport = getattr(self.conn, "transport", None)
        if transport is not None:
            transport.abort()

    async def send(self, text: str) -> None:
        await self.limiter.wait()
        if self.over:
            raise _SessionEnded()
        try:
            await _bounded(self.conn.send(text), _WRITE_TIMEOUT)
        except _Timeout:
            self.abort()
            raise _SessionEnded() from None
        except (ConnectionClosed, OSError):
            raise _SessionEnded() from None

    async def close(self, reason: str) -> None:
        try:
            await self.conn.close(STATUS_NORMAL, reason)
        except Exception:
            self.abort()


class _Call:
    __slots__ = ("sess", "future")

    def __init__(self, sess: _Session, future: "asyncio.Future[Any]") -> None:
        self.sess = sess
        self.future = future


class Stream:
    """An open Datastream connection.

    Iterate it with ``async for`` for the server's messages, in order, and change its rooms with
    :meth:`join` and :meth:`leave`. It reconnects by itself and rejoins the rooms it holds; leaving
    its ``async with`` block, like :meth:`close`, closes it. When the stream ends, the iteration
    raises the error that ended it once the buffered messages are read: a :class:`CloseError`, a
    :class:`HandshakeError` or a :class:`BufferOverflowError`. After :meth:`close` it stops.
    """

    def __init__(self, cfg: _Config) -> None:
        loop = asyncio.get_running_loop()
        self._cfg = cfg
        self._inbox: Deque[Message] = deque()
        self._drops = 0
        self._waiters: List["asyncio.Future[None]"] = []
        self._ready_waiters: List["asyncio.Future[None]"] = []
        self._done = False
        self._err: Optional[BaseException] = None
        self._closing = False
        self._finished: "asyncio.Future[None]" = loop.create_future()
        self._stop: "asyncio.Future[None]" = loop.create_future()
        self._live: Optional[_Session] = None
        self._ready: Optional[_Session] = None
        self._welcome: Optional[Welcome] = None
        self._held: Dict[str, Room] = {}
        self._calls: Dict[str, _Call] = {}
        self._seq = 0
        self._clock = ClockEstimator()
        self._attempt = 0
        self._runner: Optional["asyncio.Task[None]"] = None

    @classmethod
    async def _open(cls, cfg: _Config) -> "Stream":
        stream = cls(cfg)
        sess = await stream._connect("")
        stream._live = sess
        stream._mark_ready(sess)
        stream._runner = asyncio.ensure_future(stream._run(sess))
        return stream

    async def __aenter__(self) -> "Stream":
        return self

    async def __aexit__(self, *exc_info: Any) -> None:
        await self.close()

    def __aiter__(self) -> "Stream":
        return self

    async def __anext__(self) -> Message:
        while True:
            if self._closing:
                raise StopAsyncIteration
            if self._inbox:
                message = self._inbox.popleft()
                if type(message) is Disconnected:
                    self._drops -= 1
                return message
            if self._done:
                raise self._terminal()
            waiter = asyncio.get_running_loop().create_future()
            self._waiters.append(waiter)
            try:
                await waiter
            finally:
                if waiter in self._waiters:
                    self._waiters.remove(waiter)

    def welcome(self) -> Welcome:
        """The current connection's welcome."""
        return copy.deepcopy(self._welcome)

    def rooms(self) -> List[Room]:
        """The rooms the stream holds, in the order they were joined. The stream rejoins them after a reconnect."""
        return [Room(r.name, r.class_, r.kind) for r in self._held.values()]

    def clock_offset(self) -> Optional[ClockOffset]:
        """The offset of the sample with the shortest round trip on the current connection.

        None before the first sample, and on a stream opened without ``timing``.
        """
        return self._clock.best()

    async def join(self, *rooms: str) -> List[RoomResult]:
        """Joins rooms and returns each one's outcome, in the order named.

        A room the server refuses is never retried. The rooms are split into messages within the
        welcome's limits. When the connection drops before the server answered, it raises a
        :class:`DisconnectedError` holding the outcomes answered before the drop.
        """
        names = _unique(rooms)
        answered: Dict[str, RoomResult] = {}
        start = 0
        while start < len(names):
            sess = await self._ready_session()
            chunk, next_, oversized = _next_chunk(sess.welcome.limits, names, start)
            for name in oversized:
                answered[name] = _refused_result(name, Code.INVALID_ROOM, "the room name does not fit in a client message")
            if chunk:
                id_ = self._next_id("j")
                try:
                    reply = await self._round_trip(sess, id_, {"type": "join", "id": id_, "rooms": chunk})
                except _Stale:
                    continue
                except _SessionEnded:
                    if self._closing:
                        raise StreamClosedError() from None
                    raise DisconnectedError([answered[n] for n in names if n in answered]) from None
                if isinstance(reply, Joined):
                    for joined in reply.rooms:
                        answered[joined.room] = _joined_result(joined)
                    for refused in reply.refused:
                        answered[refused.room] = _refused_result(refused.room, refused.code, refused.message)
                elif isinstance(reply, ErrorFrame):
                    raise RequestError(reply.code, reply.message)
            start = next_
        return [answered[n] for n in names if n in answered]

    async def leave(self, *rooms: str) -> None:
        """Leaves rooms; the stream stops holding them at once."""
        names = _unique(rooms)
        start = 0
        while start < len(names):
            sess = await self._ready_session()
            chunk, next_, oversized = _next_chunk(sess.welcome.limits, names, start)
            self._release(oversized)
            if chunk:
                self._release(chunk)
                id_ = self._next_id("l")
                reply: Any = None
                try:
                    reply = await self._round_trip(sess, id_, {"type": "leave", "id": id_, "rooms": chunk})
                except _Stale:
                    continue
                except _SessionEnded:
                    pass
                if isinstance(reply, ErrorFrame):
                    raise RequestError(reply.code, reply.message)
            start = next_

    async def close(self) -> None:
        """Closes the stream with a normal close; the iteration stops and join and leave refuse."""
        if not self._closing:
            self._closing = True
            self._signal_stop()
            _wake(self._ready_waiters)
            _wake(self._waiters)
            live = self._live
            if live is not None:
                await live.close("")
        await asyncio.shield(self._finished)

    def _signal_stop(self) -> None:
        if not self._stop.done():
            self._stop.set_result(None)

    def _terminal(self) -> BaseException:
        if self._closing or self._err is None:
            return StreamClosedError()
        return self._err.with_traceback(None)

    async def _ready_session(self) -> _Session:
        while True:
            if self._closing:
                raise StreamClosedError()
            if self._ready is not None:
                return self._ready
            if self._done:
                raise self._terminal()
            waiter = asyncio.get_running_loop().create_future()
            self._ready_waiters.append(waiter)
            try:
                await waiter
            finally:
                if waiter in self._ready_waiters:
                    self._ready_waiters.remove(waiter)

    def _next_id(self, prefix: str) -> str:
        self._seq += 1
        return f"{prefix}{self._seq}"

    async def _round_trip(self, sess: _Session, id_: str, msg: Dict[str, Any], timeout: Optional[float] = None) -> Any:
        if self._ready is not sess:
            raise _Stale()
        future = asyncio.get_running_loop().create_future()
        self._calls[id_] = _Call(sess, future)
        try:
            await sess.send(dumps(msg))
            if timeout is None:
                reply = await future
            else:
                done, _ = await asyncio.wait({future}, timeout=timeout)
                if not done:
                    raise _Timeout()
                reply = future.result()
        finally:
            self._calls.pop(id_, None)
        if reply is _ENDED:
            raise _SessionEnded()
        return reply

    def _resolve(self, id_: Optional[str], frame: Any) -> None:
        if id_ is None:
            return
        call = self._calls.get(id_)
        if call is not None and not call.future.done():
            call.future.set_result(frame)

    def _keep(self, rooms: List[JoinedRoom]) -> None:
        for joined in rooms:
            self._held[joined.room] = Room(joined.room, joined.class_, joined.kind)

    def _release(self, names: Sequence[str]) -> None:
        for name in names:
            self._held.pop(name, None)

    def _buffered(self) -> int:
        return len(self._inbox) - self._drops

    def _enqueue(self, message: Message) -> None:
        self._inbox.append(message)
        _wake(self._waiters)

    def _disconnected(self, cause: CloseError) -> None:
        self._drops += 1
        self._enqueue(Disconnected(cause))

    def _deliver(self, sess: _Session, message: Message) -> Optional[BaseException]:
        if sess.rejoin is not None:
            if len(sess.hold) + 2 > self._cfg.buffer - self._buffered():
                return BufferOverflowError(self._cfg.buffer)
            sess.hold.append(message)
            return None
        if self._buffered() >= self._cfg.buffer:
            return BufferOverflowError(self._cfg.buffer)
        self._enqueue(message)
        return None

    def _dial_url(self, replaces: str) -> str:
        parts = self._cfg.url
        if replaces:
            parts = _with_query(parts, "replaces", replaces)
        return urllib.parse.urlunsplit(parts)

    async def _connect(self, replaces: str) -> _Session:
        opener = asyncio.ensure_future(self._open_session(self._dial_url(replaces)))
        try:
            done, _ = await asyncio.wait(
                {opener, self._stop}, timeout=_DIAL_TIMEOUT, return_when=asyncio.FIRST_COMPLETED
            )
        except asyncio.CancelledError:
            opener.cancel()
            opener.add_done_callback(_discard_session)
            raise
        if opener in done:
            return opener.result()
        opener.cancel()
        opener.add_done_callback(_discard_session)
        if self._stop.done():
            raise StreamClosedError()
        raise TimeoutError(f"pulsight stream: the server did not welcome the connection within {_DIAL_TIMEOUT:.0f} s")

    async def _open_session(self, url: str) -> _Session:
        refused = None
        try:
            conn = await _Connect(
                url,
                additional_headers=self._cfg.headers,
                compression="deflate" if self._cfg.compression else None,
                open_timeout=None,
                ping_interval=None,
                close_timeout=_CLOSE_TIMEOUT,
                max_size=_READ_LIMIT,
                max_queue=None,
                logger=_LOGGER,
            )
        except InvalidStatus as exc:
            refused = exc.response
        if refused is not None:
            raise handshake_error(refused.status_code, refused.body)
        try:
            fatal: Optional[ErrorFrame] = None
            while True:
                cause = None
                try:
                    data = await conn.recv()
                except ConnectionClosed as exc:
                    cause = _cause_of(exc, fatal)
                if cause is not None:
                    raise cause
                frame = parse_frame(_text_of(data))
                if type(frame) is Welcome:
                    return _Session(conn, frame, self._cfg.internals.now_us())
                if type(frame) is ErrorFrame and frame.fatal:
                    fatal = frame
        except BaseException:
            transport = getattr(conn, "transport", None)
            if transport is not None:
                transport.abort()
            raise

    async def _run(self, sess: _Session) -> None:
        end: BaseException = StreamClosedError()
        try:
            while True:
                cause, stop = await self._serve(sess)
                self._end_session(sess)
                if stop is not None:
                    end = stop
                    return
                if sess.rejoin is None and cause is not None:
                    self._disconnected(cause)
                sess = await self._reconnect(cause, sess)
        except Exception as err:
            end = err
        finally:
            for live in (self._live, self._ready):
                if live is not None:
                    self._end_session(live)
            self._finish(end)

    def _finish(self, end: BaseException) -> None:
        if self._done:
            return
        self._done = True
        self._err = StreamClosedError() if self._closing else end
        self._signal_stop()
        _wake(self._ready_waiters)
        _wake(self._waiters)
        if not self._finished.done():
            self._finished.set_result(None)

    async def _serve(self, sess: _Session) -> Tuple[Optional[CloseError], Optional[BaseException]]:
        sess.spawn(self._heartbeat(sess))
        while True:
            try:
                data = await sess.conn.recv()
            except ConnectionClosed as exc:
                cause = CloseError(STATUS_ABNORMAL, transport=TimeoutError(_SILENT)) if sess.silent else _cause_of(exc, sess.fatal)
                if self._closing:
                    return cause, StreamClosedError()
                if not reconnects_on(cause.status):
                    return cause, cause
                return cause, None
            sess.received += 1
            err = self._dispatch(sess, _text_of(data))
            if err is not None:
                await sess.close(_CLOSE_FELL_BEHIND)
                return None, err
            if self._waiters:
                await asyncio.sleep(0)

    def _end_session(self, sess: _Session) -> None:
        sess.over = True
        sess.abort()
        for task in sess.tasks:
            task.cancel()
        if self._ready is sess:
            self._ready = None
        if self._live is sess:
            self._live = None
        for id_, call in list(self._calls.items()):
            if call.sess is sess:
                del self._calls[id_]
                if not call.future.done():
                    call.future.set_result(_ENDED)

    def _dispatch(self, sess: _Session, text: str) -> Optional[BaseException]:
        frame = parse_frame(text)
        kind = type(frame)
        if kind is Event or kind is Gap or kind is Usage or kind is Unknown:
            return self._deliver(sess, frame)
        if kind is Joined:
            return self._on_joined(sess, frame)
        if kind is Left:
            self._release(frame.rooms)
            self._resolve(frame.id, frame)
        elif kind is Pong:
            if sess.beat is not None and frame.id == sess.beat[0]:
                self._measure(sess, sess.beat[1], frame)
            else:
                self._resolve(frame.id, frame)
        elif kind is ErrorFrame:
            return self._on_error(sess, frame, text)
        return None

    def _on_joined(self, sess: _Session, frame: Joined) -> Optional[BaseException]:
        self._keep(frame.rooms)
        self._release([r.room for r in frame.refused])
        if frame.id is None:
            return None
        if sess.rejoin is None or frame.id not in sess.rejoin:
            self._resolve(frame.id, frame)
            return None
        for joined in frame.rooms:
            sess.results[joined.room] = _joined_result(joined)
        for refused in frame.refused:
            sess.results[refused.room] = _refused_result(refused.room, refused.code, refused.message)
        del sess.rejoin[frame.id]
        return self._complete_rejoin(sess) if not sess.rejoin else None

    def _on_error(self, sess: _Session, frame: ErrorFrame, raw: str) -> Optional[BaseException]:
        if frame.fatal:
            sess.fatal = frame
            return None
        if frame.id is not None:
            rooms = sess.rejoin.get(frame.id) if sess.rejoin is not None else None
            if rooms is None or sess.rejoin is None:
                self._resolve(frame.id, frame)
                return None
            for room in rooms:
                sess.results[room] = _refused_result(room, frame.code, frame.message)
            self._release(rooms)
            del sess.rejoin[frame.id]
            return self._complete_rejoin(sess) if not sess.rejoin else None
        if frame.room is not None:
            self._release([frame.room])
            return self._deliver(sess, RoomDropped(frame.room, frame.code, frame.message))
        return self._deliver(sess, Unknown("error", raw))

    async def _pause(self, seconds: float) -> None:
        if self._closing:
            raise StreamClosedError()
        sleeper = asyncio.ensure_future(self._cfg.internals.sleep(seconds))
        try:
            done, _ = await asyncio.wait({sleeper, self._stop}, return_when=asyncio.FIRST_COMPLETED)
        except asyncio.CancelledError:
            sleeper.cancel()
            sleeper.add_done_callback(_settled)
            raise
        if sleeper not in done:
            sleeper.cancel()
            sleeper.add_done_callback(_settled)
            raise StreamClosedError()
        sleeper.result()

    async def _reconnect(self, cause: CloseError, prev: _Session) -> _Session:
        internals = self._cfg.internals
        busy = waits_longer(cause.status)
        slot_held_until = self._slot_held_until(cause, prev)
        attempts = 0
        if prev.rejoin is not None and prev.cause is not None:
            cause, attempts = prev.cause, prev.attempts
        elif internals.now_us() - prev.opened_us >= _MAX_BACKOFF_US:
            self._attempt = 0
        while True:
            await self._pause(_backoff_us(self._attempt, busy, internals.jitter) / 1_000_000)
            if self._closing:
                raise StreamClosedError()
            self._attempt += 1
            attempts += 1
            try:
                sess = await self._connect(prev.welcome.connection_id)
            except Exception as err:
                if self._closing:
                    raise StreamClosedError() from None
                held = slot_held_until is not None and internals.now_us() < slot_held_until
                retry, slow = _retryable(err, held)
                if not retry:
                    raise
                busy = slow
                continue
            sess.cause, sess.attempts = cause, attempts
            self._live = sess
            if self._closing:
                self._end_session(sess)
                raise StreamClosedError()
            err = self._rejoin(sess)
            if err is not None:
                await sess.close(_CLOSE_FELL_BEHIND)
                self._end_session(sess)
                raise err
            return sess

    def _slot_held_until(self, cause: CloseError, dropped: _Session) -> Optional[int]:
        if cause.status != STATUS_ABNORMAL:
            return None
        return self._cfg.internals.now_us() + dropped.welcome.limits.ping_interval_ms * 1000 + _SERVER_PING_TIMEOUT_US

    def _rejoin(self, sess: _Session) -> Optional[BaseException]:
        order = list(self._held)
        sess.rejoin, sess.results, sess.order = {}, {}, order
        joins: List[str] = []
        start = 0
        while start < len(order):
            chunk, start, _ = _next_chunk(sess.welcome.limits, order, start)
            if chunk:
                id_ = self._next_id("r")
                sess.rejoin[id_] = chunk
                joins.append(dumps({"type": "join", "id": id_, "rooms": chunk}))
        if not joins:
            return self._complete_rejoin(sess)
        sess.spawn(self._send_rejoins(sess, joins))
        return None

    async def _send_rejoins(self, sess: _Session, joins: List[str]) -> None:
        for join in joins:
            try:
                await sess.send(join)
            except _SessionEnded:
                return

    def _complete_rejoin(self, sess: _Session) -> Optional[BaseException]:
        rooms = [sess.results[name] for name in sess.order if name in sess.results]
        held = sess.hold
        sess.rejoin, sess.hold = None, []
        err = self._deliver(sess, Reconnected(sess.cause, sess.attempts, copy.deepcopy(sess.welcome), rooms))
        if err is not None:
            return err
        for message in held:
            err = self._deliver(sess, message)
            if err is not None:
                return err
        self._mark_ready(sess)
        return None

    def _mark_ready(self, sess: _Session) -> None:
        self._ready = sess
        self._welcome = sess.welcome
        self._clock = ClockEstimator()
        _wake(self._ready_waiters)
        if self._cfg.timing:
            sess.spawn(self._measure_clock(sess))

    async def _measure_clock(self, sess: _Session) -> None:
        for i in range(_TIMING_BURST):
            if i:
                await asyncio.sleep(_TIMING_BURST_GAP)
            await self._sample_clock(sess)

    async def _sample_clock(self, sess: _Session) -> None:
        id_ = self._next_id("p")
        t0 = self._cfg.internals.now_us()
        try:
            reply = await self._round_trip(sess, id_, {"type": "ping", "id": id_, "t0_us": t0}, _CLOCK_PING_TIMEOUT)
        except (_Stale, _SessionEnded, _Timeout):
            return
        if isinstance(reply, Pong):
            self._measure(sess, t0, reply)

    def _measure(self, sess: _Session, t0: int, pong: Pong) -> None:
        t3 = self._cfg.internals.now_us()
        if not self._cfg.timing or pong.t0_us != t0 or self._ready is not sess:
            return
        try:
            self._clock.add(offset_sample(t0, t3, pong.recv_us, pong.send_us))
        except OverflowError:
            return

    async def _heartbeat(self, sess: _Session) -> None:
        internals = self._cfg.internals
        wait = _HEARTBEAT_INTERVAL
        while True:
            await internals.pulse(wait)
            wait = _HEARTBEAT_INTERVAL - _HEARTBEAT_TIMEOUT
            id_ = self._next_id("h")
            t0 = internals.now_us()
            mark = sess.received
            sess.beat = (id_, t0)
            try:
                await sess.send(dumps({"type": "ping", "id": id_, "t0_us": t0}))
            except _SessionEnded:
                return
            await internals.pulse(_HEARTBEAT_TIMEOUT)
            if sess.received != mark:
                continue
            await asyncio.sleep(_READER_TURN)
            if sess.received == mark:
                sess.silent = True
                sess.abort()
                return


class Dialing:
    """An opening stream: await it for the :class:`Stream`, or enter it with ``async with``."""

    __slots__ = ("_open", "_stream")

    def __init__(self, open_stream: Callable[[], Awaitable[Stream]]) -> None:
        self._open = open_stream
        self._stream: Optional[Stream] = None

    def __await__(self) -> Generator[Any, None, Stream]:
        return self._open().__await__()

    async def __aenter__(self) -> Stream:
        self._stream = await self._open()
        return self._stream

    async def __aexit__(self, *exc_info: Any) -> None:
        if self._stream is not None:
            await self._stream.close()


def _dial_with(
    token: str,
    internals: _Internals,
    *,
    url: str = DEFAULT_URL,
    timing: bool = False,
    compression: bool = True,
    buffer: int = DEFAULT_BUFFER,
) -> Dialing:
    async def open_stream() -> Stream:
        cfg = _Config(
            _stream_url(url, timing),
            token,
            timing,
            compression,
            buffer if buffer > 0 else DEFAULT_BUFFER,
            internals,
        )
        return await Stream._open(cfg)

    return Dialing(open_stream)


def dial(
    token: str,
    *,
    url: str = DEFAULT_URL,
    timing: bool = False,
    compression: bool = True,
    buffer: int = DEFAULT_BUFFER,
) -> Dialing:
    """Opens a stream with an api token that carries the ``stream:read`` scope.

    The token travels in the upgrade's Authorization header, never in the URL. Opening is one
    attempt: a refused upgrade raises a :class:`HandshakeError`, a connection that ends before the
    server's welcome a :class:`CloseError`, and one the server does not welcome within 30 seconds a
    ``TimeoutError``; only an open stream reconnects. ``timing`` asks for the latency stamps and
    measures the clock offset with the SDK's own pings, ``compression`` offers permessage-deflate,
    and ``buffer`` is how many messages the stream holds for the caller besides the Disconnected
    messages, which never count.
    """
    return _dial_with(token, _Internals(), url=url, timing=timing, compression=compression, buffer=buffer)
