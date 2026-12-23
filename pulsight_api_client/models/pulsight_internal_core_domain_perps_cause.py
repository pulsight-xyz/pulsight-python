from enum import StrEnum


class PulsightInternalCoreDomainPerpsCause(StrEnum):
    CAUSE_AUTO_DELEVERAGE = "auto_deleverage"
    CAUSE_LIQUIDATION = "liquidation"
    CAUSE_MARKET_SHUTDOWN = "market_shutdown"
    CAUSE_ORDER = "order"
    CAUSE_STOP_LOSS = "stop_loss"
    CAUSE_TAKE_PROFIT = "take_profit"
    CAUSE_TRIGGER = "trigger"

    def __str__(self) -> str:
        return str(self.value)
