from enum import StrEnum


class PulsightInternalCoreDomainPerpsUnit(StrEnum):
    UNIT_SOL = "sol"
    UNIT_USD = "usd"

    def __str__(self) -> str:
        return str(self.value)
