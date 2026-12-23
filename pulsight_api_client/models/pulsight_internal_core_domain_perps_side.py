from enum import StrEnum


class PulsightInternalCoreDomainPerpsSide(StrEnum):
    BOTH_SIDE = ""
    LONG = "long"
    SHORT = "short"

    def __str__(self) -> str:
        return str(self.value)
