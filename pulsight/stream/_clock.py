from __future__ import annotations

import asyncio
import time
from collections import deque
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Deque, Optional

CLOCK_SAMPLES = 16

_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)


@dataclass(frozen=True)
class ClockOffset:
    """The server's clock less this machine's, measured by one ping.

    ``uncertainty`` is half the ping's round trip, which bounds the offset's error, and
    ``measured_at`` is this machine's time when the answer arrived.
    """

    offset: timedelta
    uncertainty: timedelta
    measured_at: datetime


def _halve(n: int) -> int:
    return n // 2 if n >= 0 else -((-n) // 2)


def offset_sample(t0_us: int, t3_us: int, recv_us: int, send_us: int) -> ClockOffset:
    rtt_us = max(0, (t3_us - t0_us) - (send_us - recv_us))
    offset_us = _halve((recv_us - t0_us) + (send_us - t3_us))
    return ClockOffset(
        offset=timedelta(microseconds=offset_us),
        uncertainty=timedelta(microseconds=rtt_us) / 2,
        measured_at=_EPOCH + timedelta(microseconds=t3_us),
    )


class ClockEstimator:
    def __init__(self) -> None:
        self._samples: Deque[ClockOffset] = deque(maxlen=CLOCK_SAMPLES)

    def add(self, sample: ClockOffset) -> None:
        self._samples.append(sample)

    def best(self) -> Optional[ClockOffset]:
        best: Optional[ClockOffset] = None
        for sample in self._samples:
            if best is None or sample.uncertainty <= best.uncertainty:
                best = sample
        return best


class Limiter:
    def __init__(self, per_second: int) -> None:
        if per_second <= 0:
            per_second = 20
        self._rate = float(per_second)
        self._tokens = float(per_second)
        self._last: Optional[float] = None

    async def wait(self) -> None:
        now = time.monotonic()
        if self._last is not None:
            self._tokens = min(self._rate, self._tokens + (now - self._last) * self._rate)
        self._last = now
        self._tokens -= 1
        if self._tokens >= 0:
            return
        try:
            await asyncio.sleep(-self._tokens / self._rate)
        except asyncio.CancelledError:
            self._tokens += 1
            raise
