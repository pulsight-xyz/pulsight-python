from enum import StrEnum


class PulsightInternalCoreDomainPerpsClass(StrEnum):
    CLASS_COMMODITIES = "commodities"
    CLASS_CRYPTO = "crypto"
    CLASS_FOREX = "forex"
    CLASS_INDICES = "indices"
    CLASS_OTHER = "other"
    CLASS_STOCKS = "stocks"

    def __str__(self) -> str:
        return str(self.value)
