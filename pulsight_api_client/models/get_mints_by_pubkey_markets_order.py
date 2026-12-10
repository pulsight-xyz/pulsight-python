from enum import StrEnum


class GetMintsByPubkeyMarketsOrder(StrEnum):
    ASC = "asc"
    DESC = "desc"

    def __str__(self) -> str:
        return str(self.value)
