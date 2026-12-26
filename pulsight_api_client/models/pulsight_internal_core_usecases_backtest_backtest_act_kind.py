from enum import StrEnum


class PulsightInternalCoreUsecasesBacktestBacktestActKind(StrEnum):
    ACT_ALERT = "alert"
    ACT_PAUSE_TOKEN = "pause_token"
    ACT_STOP_STRATEGY = "stop_strategy"

    def __str__(self) -> str:
        return str(self.value)
