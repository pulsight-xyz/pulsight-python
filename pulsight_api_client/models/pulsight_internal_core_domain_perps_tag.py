from enum import StrEnum


class PulsightInternalCoreDomainPerpsTag(StrEnum):
    TAG_FUNDING_EARNER = "funding-earner"
    TAG_HEDGED = "hedged"
    TAG_HIGH_LEVERAGE = "high-leverage"
    TAG_LIQUIDATED = "liquidated"
    TAG_LONG_BIASED = "long-biased"
    TAG_LOW_LEVERAGE = "low-leverage"
    TAG_MARKET_MAKER = "market-maker"
    TAG_SCALPER = "perp-scalper"
    TAG_SHORT_BIASED = "short-biased"
    TAG_SWING = "perp-swing"
    TAG_WHALE = "perp-whale"

    def __str__(self) -> str:
        return str(self.value)
