from enum import StrEnum


class GetPerpsMarketsBySymbolFundingVenue(StrEnum):
    GMTRADE = "gmtrade"
    JUPITER = "jupiter"
    PHOENIX = "phoenix"

    def __str__(self) -> str:
        return str(self.value)
