import asyncio
import os

from pulsight.stream import BufferOverflowError, CloseError, Disconnected, Event, Gap, Reconnected, Trade, dial

MINT = "9BB6NFEcjBCtnNLFko2FqVQBq8HHM13kCyYcdQbgpump"


async def main(token: str) -> None:
    async with dial(token) as stream:
        for r in await stream.join(f"trades.mint.{MINT}", f"price.mint.{MINT}"):
            if not r.joined:
                print(f"{r.room} refused: {r.refusal.code} {r.refusal.message}")
        try:
            async for m in stream:
                if isinstance(m, Event) and isinstance(m.data, Trade):
                    print(m.room, m.data.signature, m.data.kind, m.data.qty)
                elif isinstance(m, Gap):
                    print(f"{m.source} lost events between {m.last} and {m.next}: backfill {m.rooms} from REST")
                elif isinstance(m, Disconnected):
                    print(f"disconnected by {m.cause}: the rooms are stale until the stream reconnects")
                elif isinstance(m, Reconnected):
                    print(f"reconnected after {m.cause}:", [(r.room, r.joined) for r in m.rooms])
        except CloseError as err:
            print(err.status, err.code, err)
        except BufferOverflowError as err:
            print(f"fell more than {err.capacity} messages behind")


if __name__ == "__main__":
    asyncio.run(main(os.environ["PULSIGHT_API_TOKEN"]))
