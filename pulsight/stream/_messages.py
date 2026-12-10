from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Union

from ._errors import CloseError, PayloadDecodeError
from ._json import dumps, parse_members
from ._payloads import PAYLOADS, Payload
from ._spec import absent, absent_or_null, decode, decode_as, encode, json_field, spec_of


@dataclass
class Position:
    """A position in the ledger: a slot and a transaction's index in it."""

    slot: int
    tx_index: int


@dataclass
class Timing:
    """The latency stamps of a timed connection's event."""

    ingest_us: Optional[int]
    ingest_err_us: Optional[int]
    fanout_us: int


@dataclass
class Limits:
    """The connection's limits; ``firehose`` is None when the welcome does not say."""

    max_rooms: int
    max_rooms_per_message: int
    queue_messages: int
    queue_bytes: int
    max_client_message_bytes: int
    client_messages_per_second: int
    conflation_ms: int
    ping_interval_ms: int
    firehose: Optional[bool] = absent()


@dataclass
class Multipliers:
    """The credit multipliers of each room class."""

    bulk: float
    conflated: float
    discovery: float


@dataclass
class Metering:
    """How the connection is metered; ``monthly_mb_cap`` is None without a monthly cap."""

    mode: str
    credits_per_mb: int
    multipliers: Multipliers
    monthly_mb_cap: Optional[int] = absent_or_null()


@dataclass
class Welcome:
    """The server's welcome: the connection's id, limits and metering.

    ``connection_id`` identifies the connection; quote it when reporting a problem. ``compression``
    is ``"permessage-deflate"`` or ``"none"``, and ``timing`` says whether events carry their Timing.
    """

    connection_id: str
    limits: Limits
    metering: Metering
    compression: str
    timing: bool
    server_time_ms: int


@dataclass
class Event:
    """An event delivered for ``room``.

    ``data`` is the payload decoded by ``kind``, None when the SDK does not know the kind or the
    payload did not decode (``decode_error`` then says why). ``raw`` is the data object as the
    server sent it, fields the SDK does not know included, and ``timing`` the event's stamps on a
    stream opened with ``timing=True``.
    """

    room: str
    kind: str
    data: Optional[Payload]
    raw: str
    timing: Optional[Timing]
    decode_error: Optional[PayloadDecodeError]


@dataclass
class Gap:
    """Events the server could not deliver to the rooms named; the SDK never fills one."""

    source: str
    rooms: List[str]
    last: Position
    next: Position


@dataclass
class ClassBytes:
    """Bytes by room class."""

    bulk: int
    conflated: int
    discovery: int


@dataclass
class Usage:
    """The server's metering report for a period.

    ``credits_remaining`` is None when the account's pool could not be read, and ``month_bytes``
    None on a plan without a monthly cap.
    """

    mode: str
    from_ms: int
    to_ms: int
    bytes: ClassBytes
    credits: int
    credits_remaining: Optional[int] = absent_or_null()
    month_bytes: Optional[int] = absent_or_null()


@dataclass
class RoomDropped:
    """A room the server stopped serving; it is no longer held."""

    room: str
    code: str
    message: str


@dataclass
class Disconnected:
    """The connection dropped and the stream is reconnecting; ``cause`` is why.

    It follows every message the dropped connection delivered, and what follows it is the
    Reconnected with the same cause, or the error that ends the stream: nothing flows in between,
    and whatever the caller derived from its rooms is stale until then.
    """

    cause: CloseError


@dataclass
class Refusal:
    """Why the server refused a room."""

    code: str
    message: str


@dataclass
class RoomResult:
    """A room's outcome: joined with its class and kind, or refused with its refusal."""

    room: str
    class_: Optional[str]
    kind: Optional[str]
    from_: Optional[Position]
    refusal: Optional[Refusal]

    @property
    def joined(self) -> bool:
        return self.refusal is None


@dataclass
class Reconnected:
    """The stream reconnected after ``cause`` in ``attempts`` connections, the successful one included.

    ``rooms`` holds every room held when the connection dropped: rejoined, or refused and no longer
    held.
    """

    cause: CloseError
    attempts: int
    welcome: Welcome
    rooms: List[RoomResult]


@dataclass
class Unknown:
    """A message whose type the SDK does not know, or that did not decode; ``raw`` is its frame."""

    type: str
    raw: str


@dataclass
class Room:
    """A room the stream holds, and rejoins after a reconnect."""

    name: str
    class_: str
    kind: Optional[str]


Message = Union[Event, Gap, Usage, RoomDropped, Disconnected, Reconnected, Unknown]


@dataclass
class JoinedRoom:
    room: str
    class_: str = json_field("class")
    kind: Optional[str] = absent()
    from_: Optional[Position] = json_field("from", optional=True, nullable=True)


@dataclass
class JoinRefusal:
    room: str
    code: str
    message: str


@dataclass
class Joined:
    rooms: List[JoinedRoom]
    refused: List[JoinRefusal]
    id: Optional[str] = absent()


@dataclass
class Left:
    rooms: List[str]
    id: Optional[str] = absent()


@dataclass
class Pong:
    t0_us: Optional[int]
    recv_us: int
    send_us: int
    slot: int
    id: Optional[str] = absent()


@dataclass
class ErrorFrame:
    code: str
    message: str
    fatal: bool
    id: Optional[str] = absent_or_null()
    room: Optional[str] = absent_or_null()


Frame = Union[Event, Gap, Usage, Unknown, Welcome, Joined, Left, Pong, ErrorFrame]

_CONTROL: Dict[str, type] = {
    "welcome": Welcome,
    "gap": Gap,
    "usage": Usage,
    "joined": Joined,
    "left": Left,
    "pong": Pong,
    "error": ErrorFrame,
}

_TYPE_OF = {cls: name for name, cls in _CONTROL.items()}


def parse_frame(text: str) -> Frame:
    try:
        members = parse_members(text)
    except (ValueError, RecursionError):
        return Unknown("", text)
    if members is None:
        return Unknown("", text)
    type_member = members.get("type")
    if type_member is None or type(type_member[0]) is not str:
        return Unknown("", text)
    frame_type = type_member[0]
    body = {key: member[0] for key, member in members.items()}
    try:
        if frame_type == "event":
            return _parse_event(text, body, members.get("data"))
        cls = _CONTROL.get(frame_type)
        if cls is None:
            return Unknown(frame_type, text)
        return decode_as(cls, body, frame_type)
    except PayloadDecodeError:
        return Unknown(frame_type, text)


def _parse_event(text: str, body: Dict[str, Any], data: Optional[Any]) -> Frame:
    room = body.get("room")
    kind = body.get("kind")
    if type(room) is not str or type(kind) is not str or data is None:
        return Unknown("event", text)
    t = body.get("t")
    timing = None if t is None else decode_as(Timing, t, "t")
    raw = text[data[1] : data[2]]
    cls = PAYLOADS.get(kind)
    if cls is None:
        return Event(room, kind, None, raw, timing, None)
    try:
        payload = decode(spec_of(cls), data[0], kind)
    except PayloadDecodeError as err:
        return Event(room, kind, None, raw, timing, err)
    return Event(room, kind, payload, raw, timing, None)


def encode_frame(frame: Frame) -> str:
    if isinstance(frame, Unknown):
        return frame.raw
    if isinstance(frame, Event):
        data = frame.raw if frame.data is None else dumps(encode(spec_of(type(frame.data)), frame.data))
        t = "" if frame.timing is None else ',"t":' + dumps(encode(spec_of(Timing), frame.timing))
        return f'{{"type":"event","room":{dumps(frame.room)},"kind":{dumps(frame.kind)},"data":{data}{t}}}'
    body = {"type": _TYPE_OF[type(frame)]}
    body.update(encode(spec_of(type(frame)), frame))
    return dumps(body)
