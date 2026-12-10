from enum import StrEnum


class PulsightInternalCoreDomainAggregatorBondingCurveStateMeasure(StrEnum):
    BASE_SOLD = "base_sold"
    PRICE_TARGET = "price_target"
    QUOTE_RESERVE = "quote_reserve"

    def __str__(self) -> str:
        return str(self.value)
