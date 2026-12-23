from enum import StrEnum


class PulsightInternalCoreDomainPerpsLiquidationGroup(StrEnum):
    GROUP_ALL = "all"
    GROUP_TOP = "top100"
    GROUP_TRACKED = "tracked"

    def __str__(self) -> str:
        return str(self.value)
