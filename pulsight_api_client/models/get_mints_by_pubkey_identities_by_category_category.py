from enum import StrEnum


class GetMintsByPubkeyIdentitiesByCategoryCategory(StrEnum):
    FOMO = "fomo"
    KOL = "kol"
    PUMPFUN = "pumpfun"

    def __str__(self) -> str:
        return str(self.value)
