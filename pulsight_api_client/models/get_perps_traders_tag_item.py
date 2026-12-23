from enum import StrEnum


class GetPerpsTradersTagItem(StrEnum):
    FUNDING_EARNER = "funding-earner"
    HEDGED = "hedged"
    HIGH_LEVERAGE = "high-leverage"
    LIQUIDATED = "liquidated"
    LONG_BIASED = "long-biased"
    LOW_LEVERAGE = "low-leverage"
    MARKET_MAKER = "market-maker"
    PERP_SCALPER = "perp-scalper"
    PERP_SWING = "perp-swing"
    PERP_WHALE = "perp-whale"
    SHORT_BIASED = "short-biased"

    def __str__(self) -> str:
        return str(self.value)
