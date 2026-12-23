from enum import StrEnum


class GetPerpsMarketsBySymbolPositionsScope(StrEnum):
    ALL = "all"
    KNOWN = "known"

    def __str__(self) -> str:
        return str(self.value)
