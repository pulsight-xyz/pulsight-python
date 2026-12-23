from enum import StrEnum


class GetPerpsMarketsBySymbolTradesSide(StrEnum):
    LONG = "long"
    SHORT = "short"

    def __str__(self) -> str:
        return str(self.value)
