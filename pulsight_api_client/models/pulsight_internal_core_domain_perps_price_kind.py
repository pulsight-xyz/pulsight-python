from enum import StrEnum


class PulsightInternalCoreDomainPerpsPriceKind(StrEnum):
    PRICE_INDEX = "index"
    PRICE_MARK = "mark"
    PRICE_TRADE = "trade"

    def __str__(self) -> str:
        return str(self.value)
