from enum import StrEnum


class GetPerpsFeedScope(StrEnum):
    ALL = "all"
    KNOWN = "known"

    def __str__(self) -> str:
        return str(self.value)
