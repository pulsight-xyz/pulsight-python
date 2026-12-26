from enum import StrEnum


class PulsightInternalCoreUsecasesBacktestPerpAct(StrEnum):
    PERP_ACT_ADD = "add"
    PERP_ACT_CLOSE = "close"
    PERP_ACT_LIQUIDATE = "liquidate"
    PERP_ACT_OPEN = "open"
    PERP_ACT_REDUCE = "reduce"

    def __str__(self) -> str:
        return str(self.value)
