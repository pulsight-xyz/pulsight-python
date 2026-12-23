from enum import StrEnum


class GetPerpsTradersUnit(StrEnum):
    SOL = "sol"
    USD = "usd"

    def __str__(self) -> str:
        return str(self.value)
