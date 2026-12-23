from enum import StrEnum


class PulsightInternalCoreDomainPerpsVenue(StrEnum):
    EVERY_VENUE = ""
    VENUE_GM_TRADE = "gmtrade"
    VENUE_JUPITER = "jupiter"
    VENUE_PHOENIX = "phoenix"

    def __str__(self) -> str:
        return str(self.value)
