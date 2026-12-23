from enum import StrEnum


class GetPerpsTradersSort(StrEnum):
    ACTIVE_DAYS = "active_days"
    CLOSED = "closed"
    DRAWDOWN = "drawdown"
    FUNDING = "funding"
    LAST_ACTIVE = "last_active"
    LIQUIDATIONS = "liquidations"
    MEDIAN_HOLD = "median_hold"
    MEDIAN_LEVERAGE = "median_leverage"
    NEAREST_LIQUIDATION = "nearest_liquidation"
    NET_PNL = "net_pnl"
    OPEN_PNL = "open_pnl"
    PROFIT_FACTOR = "profit_factor"
    RETURN = "return"
    SIZE_HELD = "size_held"
    VOLUME = "volume"
    WIN_RATE = "win_rate"

    def __str__(self) -> str:
        return str(self.value)
