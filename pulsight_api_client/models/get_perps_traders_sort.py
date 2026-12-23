from enum import StrEnum


class GetPerpsTradersSort(StrEnum):
    ACTIVE_DAYS = "active_days"
    BEST = "best"
    CLOSED = "closed"
    DRAWDOWN = "drawdown"
    FEES = "fees"
    FILLS = "fills"
    FUNDING = "funding"
    LARGEST_POSITION = "largest_position"
    LAST_ACTIVE = "last_active"
    LIQUIDATIONS = "liquidations"
    LONG_NET = "long_net"
    LONG_SHARE = "long_share"
    MAKER_SHARE = "maker_share"
    MARKETS = "markets"
    MEDIAN_HOLD = "median_hold"
    MEDIAN_LEVERAGE = "median_leverage"
    NEAREST_LIQUIDATION = "nearest_liquidation"
    NET_PNL = "net_pnl"
    OPEN_PNL = "open_pnl"
    PEAK_LEVERAGE = "peak_leverage"
    PROFIT_FACTOR = "profit_factor"
    REALIZED = "realized"
    RETURN = "return"
    SHORT_NET = "short_net"
    SIZE_HELD = "size_held"
    VOLUME = "volume"
    WIN_RATE = "win_rate"
    WORST = "worst"

    def __str__(self) -> str:
        return str(self.value)
