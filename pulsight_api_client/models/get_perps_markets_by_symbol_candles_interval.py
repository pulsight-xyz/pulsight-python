from enum import StrEnum


class GetPerpsMarketsBySymbolCandlesInterval(StrEnum):
    VALUE_0 = "1s"
    VALUE_1 = "5s"
    VALUE_10 = "4h"
    VALUE_11 = "6h"
    VALUE_12 = "12h"
    VALUE_13 = "1d"
    VALUE_2 = "15s"
    VALUE_3 = "30s"
    VALUE_4 = "1m"
    VALUE_5 = "5m"
    VALUE_6 = "15m"
    VALUE_7 = "30m"
    VALUE_8 = "1h"
    VALUE_9 = "2h"

    def __str__(self) -> str:
        return str(self.value)
