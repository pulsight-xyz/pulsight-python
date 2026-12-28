from enum import StrEnum


class PulsightInternalCoreUsecasesBacktestPerpDeclineReason(StrEnum):
    PERP_DECLINE_COOLDOWN = "cooldown"
    PERP_DECLINE_DAILY_LOSS = "daily_loss"
    PERP_DECLINE_MARGIN_CAP = "margin_cap"
    PERP_DECLINE_MARGIN_TOO_SMALL = "margin_too_small"
    PERP_DECLINE_MAX_POSITIONS = "max_positions"
    PERP_DECLINE_NOTHING_TO_CLOSE = "nothing_to_close"
    PERP_DECLINE_NOT_ENOUGH_MARGIN = "not_enough_margin"
    PERP_DECLINE_OPENS_PER_HOUR = "opens_per_hour"
    PERP_DECLINE_OPENS_PER_POSITION = "opens_per_position"
    PERP_DECLINE_OTHER_SIDE = "other_side"
    PERP_DECLINE_OVER_LEVERAGE = "over_leverage"
    PERP_DECLINE_POOL_IS_FULL = "pool_is_full"
    PERP_DECLINE_PRICE_LIMIT = "price_limit"
    PERP_DECLINE_THIN_BOOK = "thin_book"
    PERP_DECLINE_UNPRICED = "unpriced"
    PERP_DECLINE_ZERO_SIZE = "zero_size"

    def __str__(self) -> str:
        return str(self.value)
