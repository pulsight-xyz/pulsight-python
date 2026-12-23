from enum import StrEnum


class GetPerpsMarketsBySymbolLiquidationMapGroup(StrEnum):
    ALL = "all"
    TOP100 = "top100"

    def __str__(self) -> str:
        return str(self.value)
