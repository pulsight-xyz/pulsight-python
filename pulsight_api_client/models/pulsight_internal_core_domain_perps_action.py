from enum import StrEnum


class PulsightInternalCoreDomainPerpsAction(StrEnum):
    ACTION_ADJUST = "adjust"
    ACTION_CLOSE = "close"
    ACTION_DECREASE = "decrease"
    ACTION_FLIP = "flip"
    ACTION_INCREASE = "increase"
    ACTION_OPEN = "open"

    def __str__(self) -> str:
        return str(self.value)
