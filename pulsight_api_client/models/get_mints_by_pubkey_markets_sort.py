from enum import StrEnum


class GetMintsByPubkeyMarketsSort(StrEnum):
    LAST = "last"
    MARKET = "market"
    SWAPS = "swaps"
    TAX = "tax"
    VOLUME = "volume"

    def __str__(self) -> str:
        return str(self.value)
