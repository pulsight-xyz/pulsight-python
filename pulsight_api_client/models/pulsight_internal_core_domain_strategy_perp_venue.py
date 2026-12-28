from enum import StrEnum


class PulsightInternalCoreDomainStrategyPerpVenue(StrEnum):
    PERP_VENUE_GM_TRADE = "gmtrade"
    PERP_VENUE_JUPITER = "jupiter"
    PERP_VENUE_PHOENIX = "phoenix"

    def __str__(self) -> str:
        return str(self.value)
