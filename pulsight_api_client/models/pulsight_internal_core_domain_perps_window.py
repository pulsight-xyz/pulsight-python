from enum import StrEnum


class PulsightInternalCoreDomainPerpsWindow(StrEnum):
    WINDOW_1_H = "1h"
    WINDOW_24_H = "24h"
    WINDOW_4_H = "4h"
    WINDOW_5_M = "5m"

    def __str__(self) -> str:
        return str(self.value)
