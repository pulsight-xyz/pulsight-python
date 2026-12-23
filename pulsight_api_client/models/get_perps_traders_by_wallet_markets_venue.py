from enum import StrEnum


class GetPerpsTradersByWalletMarketsVenue(StrEnum):
    GMTRADE = "gmtrade"
    JUPITER = "jupiter"
    PHOENIX = "phoenix"

    def __str__(self) -> str:
        return str(self.value)
