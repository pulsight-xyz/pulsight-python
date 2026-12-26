from enum import StrEnum


class GetBacktestsOverviewSort(StrEnum):
    BEST = "best"
    LATEST = "latest"
    WORST = "worst"

    def __str__(self) -> str:
        return str(self.value)
