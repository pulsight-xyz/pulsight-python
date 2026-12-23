from enum import StrEnum


class PulsightInternalCoreDomainPerpsOrderState(StrEnum):
    ORDER_CANCELLED = "cancelled"
    ORDER_EXPIRED = "expired"
    ORDER_FILLED = "filled"
    ORDER_OPEN = "open"
    ORDER_PARTLY_FILLED = "partly_filled"
    ORDER_REJECTED = "rejected"
    ORDER_REMOVED = "removed"

    def __str__(self) -> str:
        return str(self.value)
