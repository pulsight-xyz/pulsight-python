from enum import StrEnum


class GetPerpsMarketsBySymbolPositionsSort(StrEnum):
    LEVERAGE = "leverage"
    NEAREST_LIQUIDATION = "nearest_liquidation"
    OPEN_PNL = "open_pnl"
    SIZE = "size"

    def __str__(self) -> str:
        return str(self.value)
