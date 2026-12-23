from enum import StrEnum


class GetPerpsMarketsBySymbolCandlesPrice(StrEnum):
    INDEX = "index"
    MARK = "mark"
    TRADE = "trade"

    def __str__(self) -> str:
        return str(self.value)
