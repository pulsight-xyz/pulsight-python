import asyncio
import json
import os
import sys
from typing import Any, AsyncIterator, Dict, List, Optional

from pulsight.stream import (
    CloseError,
    Disconnected,
    Event,
    Gap,
    Message,
    Reconnected,
    RoomDropped,
    RoomResult,
    Stream,
    Unknown,
    Usage,
    dial,
)


def report(r: Dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(r) + "\n")
    sys.stdout.flush()


def outcomes(rooms: List[RoomResult]) -> List[Dict[str, Any]]:
    return [
        {
            "room": r.room,
            "joined": r.joined,
            "class": r.class_,
            "kind": r.kind,
            "code": None if r.refusal is None else r.refusal.code,
        }
        for r in rooms
    ]


def described(m: Message) -> Dict[str, Any]:
    if isinstance(m, Event):
        return {
            "type": "event",
            "room": m.room,
            "kind": m.kind,
            "decoded": m.data is not None,
            "timed": m.timing is not None,
            "slot": getattr(m.data, "slot", None),
            "tx_index": getattr(m.data, "tx_index", None),
        }
    if isinstance(m, Gap):
        return {
            "type": "gap",
            "source": m.source,
            "last": {"slot": m.last.slot, "tx_index": m.last.tx_index},
            "next": {"slot": m.next.slot, "tx_index": m.next.tx_index},
        }
    if isinstance(m, Disconnected):
        return {"type": "disconnected", "status": m.cause.status, "code": m.cause.code}
    if isinstance(m, Reconnected):
        return {
            "type": "reconnected",
            "status": m.cause.status,
            "code": m.cause.code,
            "attempts": m.attempts,
            "connection_id": m.welcome.connection_id,
            "rooms": outcomes(m.rooms),
        }
    if isinstance(m, RoomDropped):
        return {"type": "room_dropped", "room": m.room, "code": m.code}
    if isinstance(m, Usage):
        return {"type": "usage"}
    if isinstance(m, Unknown):
        return {"type": "unknown", "kind": m.type}
    return {"type": type(m).__name__}


def failure(err: BaseException) -> Dict[str, Any]:
    if isinstance(err, CloseError):
        return {"status": err.status, "code": err.code, "error": str(err)}
    return {"error": str(err)}


async def pump(stream: Stream) -> None:
    try:
        async for m in stream:
            report({"op": "message", **described(m)})
    except Exception as err:
        report({"op": "ended", **failure(err)})


async def commands() -> AsyncIterator[Dict[str, Any]]:
    reader = asyncio.StreamReader()
    await asyncio.get_running_loop().connect_read_pipe(lambda: asyncio.StreamReaderProtocol(reader), sys.stdin)
    while True:
        line = await reader.readline()
        if not line:
            return
        yield json.loads(line)


def milliseconds(seconds: Optional[float]) -> Optional[float]:
    return None if seconds is None else seconds * 1000


async def run(url: str, token: str) -> int:
    try:
        stream = await dial(token, url=url, timing=True)
    except Exception as err:
        report({"op": "ended", **failure(err)})
        return 1
    w = stream.welcome()
    report(
        {
            "op": "welcome",
            "connection_id": w.connection_id,
            "max_rooms": w.limits.max_rooms,
            "timing": w.timing,
            "compression": w.compression,
        }
    )
    reading = asyncio.ensure_future(pump(stream))
    async for cmd in commands():
        op = cmd.get("op")
        try:
            if op == "join":
                report({"op": "joined", "rooms": outcomes(await stream.join(*cmd.get("rooms", [])))})
            elif op == "leave":
                await stream.leave(*cmd.get("rooms", []))
                report({"op": "left"})
            elif op == "clock":
                off = stream.clock_offset()
                report(
                    {
                        "op": "clock",
                        "offset_ms": milliseconds(None if off is None else off.offset.total_seconds()),
                        "uncertainty_ms": milliseconds(None if off is None else off.uncertainty.total_seconds()),
                    }
                )
            elif op == "close":
                await stream.close()
                await reading
                report({"op": "closed"})
                return 0
            else:
                report({"op": "error", "error": f"unknown command {json.dumps(op)}"})
        except Exception as err:
            report({"op": "error", **failure(err)})
    await stream.close()
    await reading
    return 0


def main() -> int:
    url = os.environ.get("PULSIGHT_STREAM_URL")
    token = os.environ.get("PULSIGHT_API_TOKEN")
    if url is None or token is None:
        sys.stderr.write("PULSIGHT_STREAM_URL and PULSIGHT_API_TOKEN must be set\n")
        return 2
    return asyncio.run(run(url, token))


if __name__ == "__main__":
    sys.exit(main())
