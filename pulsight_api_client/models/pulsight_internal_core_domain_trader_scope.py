from enum import StrEnum


class PulsightInternalCoreDomainTraderScope(StrEnum):
    SCOPE_PERPS = "perps"
    SCOPE_SPOT = "spot"

    def __str__(self) -> str:
        return str(self.value)
