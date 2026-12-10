from __future__ import annotations

import json
from typing import TYPE_CHECKING, Dict, List, Optional

from ..errors import (
    CreditExhaustedError,
    MissingScopeError,
    PulsightError,
    RateLimitedError,
    _error_for_status,
)

if TYPE_CHECKING:
    from ._messages import RoomResult


class Code:
    """The error codes the contract defines. A code this SDK does not list arrives as its string."""

    AUTH_REQUIRED = "AUTH_REQUIRED"
    UNAUTHENTICATED = "UNAUTHENTICATED"
    MISSING_SCOPE = "MISSING_SCOPE"
    CREDENTIAL_NOT_ALLOWED = "CREDENTIAL_NOT_ALLOWED"
    ACCOUNT_INACTIVE = "ACCOUNT_INACTIVE"
    STREAMS_NOT_IN_PLAN = "STREAMS_NOT_IN_PLAN"
    STREAM_LIMIT = "STREAM_LIMIT"
    CREDIT_EXHAUSTED = "CREDIT_EXHAUSTED"
    MONTHLY_CAP = "MONTHLY_CAP"
    LIMITS_REDUCED = "LIMITS_REDUCED"
    SLOW_CONSUMER = "SLOW_CONSUMER"
    PROTOCOL_ERROR = "PROTOCOL_ERROR"
    RATE_LIMITED = "RATE_LIMITED"
    PING_TIMEOUT = "PING_TIMEOUT"
    EGRESS_LIMIT = "EGRESS_LIMIT"
    REPLACED = "REPLACED"
    BAD_REQUEST = "BAD_REQUEST"
    INVALID_ROOM = "INVALID_ROOM"
    ROOM_LIMIT = "ROOM_LIMIT"
    FIREHOSE_NOT_IN_PLAN = "FIREHOSE_NOT_IN_PLAN"
    FIREHOSE_SEATS_FULL = "FIREHOSE_SEATS_FULL"
    CAPACITY = "CAPACITY"
    ROOM_UNAVAILABLE = "ROOM_UNAVAILABLE"


STATUS_NORMAL = 1000
STATUS_ABNORMAL = 1006
STATUS_MESSAGE_TOO_BIG = 1009
STATUS_STREAM_LIMIT = 4004

_CLOSE_STATUS_OF: Dict[str, int] = {
    Code.AUTH_REQUIRED: 4001,
    Code.UNAUTHENTICATED: 4002,
    Code.MISSING_SCOPE: 4003,
    Code.CREDENTIAL_NOT_ALLOWED: 4003,
    Code.ACCOUNT_INACTIVE: 4003,
    Code.STREAMS_NOT_IN_PLAN: 4003,
    Code.STREAM_LIMIT: STATUS_STREAM_LIMIT,
    Code.CREDIT_EXHAUSTED: 4005,
    Code.MONTHLY_CAP: 4006,
    Code.LIMITS_REDUCED: 4007,
    Code.SLOW_CONSUMER: 4008,
    Code.PROTOCOL_ERROR: 4009,
    Code.RATE_LIMITED: 4010,
    Code.PING_TIMEOUT: 4011,
    Code.EGRESS_LIMIT: 4012,
    Code.REPLACED: 4013,
}

_RECONNECTING = frozenset({1001, 1005, STATUS_ABNORMAL, 1011, 1012, 1013, 1014, 4008, 4011})
_WAITING_LONGER = frozenset({1012, 1013, 1014})
_HANDSHAKE_BODY_LIMIT = 4 << 10


def close_status(code: str) -> Optional[int]:
    return _CLOSE_STATUS_OF.get(code)


def reconnects_on(status: int) -> bool:
    return status in _RECONNECTING


def waits_longer(status: int) -> bool:
    return status in _WAITING_LONGER


def transient_status(status_code: int) -> bool:
    return status_code == 429 or status_code >= 500


class StreamClosedError(PulsightError):
    """close() was called: the stream delivers nothing more and refuses join and leave."""

    def __init__(self) -> None:
        super().__init__("pulsight stream: closed")


class DisconnectedError(PulsightError):
    """The connection dropped before the server answered a join.

    ``rooms`` holds the outcomes the server answered before the drop; the rooms it did not answer
    are not held, and joining them again is the caller's decision.
    """

    def __init__(self, rooms: List[RoomResult]) -> None:
        super().__init__("pulsight stream: the connection dropped before the server answered")
        self.rooms = rooms


class CloseError(PulsightError):
    """How a connection ended: the stream's terminal error when the SDK does not reconnect, and the
    ``cause`` of a Disconnected and its Reconnected when it does.

    ``status`` is the close frame's status, 1006 when the connection ended without one and 1009 when
    the SDK closed it over a message past its 16 MiB read bound, and ``reason`` its reason (for that
    1009, the read bound). ``code`` and ``message`` are those of the fatal error the server sent
    before closing, None when it sent none. ``__cause__`` is the REST client's error for the codes
    the two share (MissingScopeError, CreditExhaustedError, RateLimitedError), and the transport
    error behind a 1006.
    """

    def __init__(
        self,
        status: int,
        reason: str = "",
        code: Optional[str] = None,
        message: Optional[str] = None,
        transport: Optional[BaseException] = None,
    ) -> None:
        super().__init__(_close_text(status, reason, code, message, transport))
        self.status = status
        self.reason = reason
        self.code = code
        self.message = message
        self.__cause__ = _rest_error(code, message) or transport
        self.__suppress_context__ = True


def _close_text(
    status: int,
    reason: str,
    code: Optional[str],
    message: Optional[str],
    transport: Optional[BaseException],
) -> str:
    if code is not None:
        return f"pulsight stream: closed with {status} {code}: {message or ''}"
    if transport is not None:
        return f"pulsight stream: connection lost: {transport}"
    if reason:
        return f"pulsight stream: closed with {status}: {reason}"
    return f"pulsight stream: closed with {status}"


def _rest_error(code: Optional[str], message: Optional[str]) -> Optional[PulsightError]:
    if code == Code.MISSING_SCOPE:
        return MissingScopeError(message or "")
    if code == Code.CREDIT_EXHAUSTED:
        return CreditExhaustedError("api")
    if code == Code.RATE_LIMITED:
        return RateLimitedError(0.0)
    return None


def close_cause(
    status: Optional[int],
    reason: str,
    fatal_code: Optional[str],
    fatal_message: Optional[str],
    transport: Optional[BaseException],
) -> CloseError:
    if status is not None:
        return CloseError(status, reason, fatal_code, fatal_message)
    if fatal_code is not None:
        mapped = close_status(fatal_code)
        if mapped is not None:
            return CloseError(mapped, "", fatal_code, fatal_message, transport)
    return CloseError(STATUS_ABNORMAL, transport=transport)


class HandshakeError(PulsightError):
    """The server answered the upgrade with an HTTP status instead of a connection.

    ``message`` is the API's error text when the body carried one. For a 401 or a 403 whose body
    is the API's error, ``__cause__`` is the REST client's error for it (MissingScopeError for a
    403, APIError for a 401).
    """

    def __init__(self, status_code: int, message: Optional[str] = None) -> None:
        if message:
            text = f"pulsight stream: the upgrade was answered with HTTP {status_code}: {message}"
        else:
            text = f"pulsight stream: the upgrade was answered with HTTP {status_code}"
        super().__init__(text)
        self.status_code = status_code
        self.message = message
        self.__suppress_context__ = True


def handshake_error(status_code: int, body: Optional[bytes]) -> HandshakeError:
    if status_code not in (401, 403) or not body:
        return HandshakeError(status_code)
    head = bytes(body[:_HANDSHAKE_BODY_LIMIT])
    try:
        payload = json.loads(head)
    except (ValueError, RecursionError):
        return HandshakeError(status_code)
    message = payload.get("error") if isinstance(payload, dict) else None
    if not isinstance(message, str) or not message:
        return HandshakeError(status_code)
    err = HandshakeError(status_code, message)
    err.__cause__ = _error_for_status(status_code, head)
    return err


class BufferOverflowError(PulsightError):
    """The caller fell ``capacity`` messages behind; the stream ended once the buffered messages were read."""

    def __init__(self, capacity: int) -> None:
        super().__init__(
            f"pulsight stream: the caller fell {capacity} messages behind, the inbound buffer's capacity"
        )
        self.capacity = capacity


class RequestError(PulsightError):
    """The server refused a join or a leave as a whole."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(f"pulsight stream: {code}: {message}")
        self.code = code
        self.message = message


class PayloadDecodeError(PulsightError):
    """An event's payload did not decode into its kind's type; the event keeps it in ``raw``.

    ``path`` names the field that did not decode.
    """

    def __init__(self, path: str, problem: str) -> None:
        super().__init__(f"pulsight stream: {path} {problem}")
        self.path = path
