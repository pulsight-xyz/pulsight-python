from enum import StrEnum


class PulsightInternalCoreDomainPerpsTradeFilledAs(StrEnum):
    MAKER = "maker"
    MATCHED = "matched"
    QUOTER = "quoter"
    TAKER = "taker"

    def __str__(self) -> str:
        return str(self.value)
