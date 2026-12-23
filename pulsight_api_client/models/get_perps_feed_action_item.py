from enum import StrEnum


class GetPerpsFeedActionItem(StrEnum):
    CLOSE = "close"
    DECREASE = "decrease"
    FLIP = "flip"
    INCREASE = "increase"
    OPEN = "open"

    def __str__(self) -> str:
        return str(self.value)
