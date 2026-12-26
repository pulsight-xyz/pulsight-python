from enum import StrEnum


class PulsightInternalCoreDomainStrategyPerpSide(StrEnum):
    PERP_LONG = "long"
    PERP_SHORT = "short"
    PERP_THEIRS = "theirs"

    def __str__(self) -> str:
        return str(self.value)
