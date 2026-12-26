from enum import StrEnum


class GetBacktestsOverviewOutcome(StrEnum):
    FAILED = "failed"
    GAIN = "gain"
    LOSS = "loss"
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
