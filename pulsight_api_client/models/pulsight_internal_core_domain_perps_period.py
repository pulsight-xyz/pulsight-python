from enum import StrEnum


class PulsightInternalCoreDomainPerpsPeriod(StrEnum):
    PERIOD_1_D = "1d"
    PERIOD_30_D = "30d"
    PERIOD_7_D = "7d"
    PERIOD_ALL = "all"

    def __str__(self) -> str:
        return str(self.value)
