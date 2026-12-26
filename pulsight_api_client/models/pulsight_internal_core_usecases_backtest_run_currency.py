from enum import StrEnum


class PulsightInternalCoreUsecasesBacktestRunCurrency(StrEnum):
    RUN_IN_SOL = "SOL"
    RUN_IN_USD = "USD"

    def __str__(self) -> str:
        return str(self.value)
