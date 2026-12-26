from enum import StrEnum


class PulsightInternalCoreUsecasesBacktestDeclineReason(StrEnum):
    DECLINE_BUDGET = "budget"
    DECLINE_COOLDOWN = "cooldown"
    DECLINE_CURVE_COMPLETE = "curve_complete"
    DECLINE_DAILY_LOSS = "daily_loss"
    DECLINE_EXPOSURE_CAP = "exposure_cap"
    DECLINE_INSUFFICIENT_BALANCE = "insufficient_balance"
    DECLINE_MAX_BUYS_PER_POSITION = "max_buys_per_position"
    DECLINE_MAX_POSITIONS = "max_positions"
    DECLINE_NON_SOL_QUOTE = "non_sol_quote"
    DECLINE_NOT_LANDED = "not_landed"
    DECLINE_NOT_SELECTED = "not_selected"
    DECLINE_NO_AMOUNT = "no_amount"
    DECLINE_NO_BRACKET = "no_bracket"
    DECLINE_NO_FREE_SLOT = "no_free_slot"
    DECLINE_PAUSED = "paused"
    DECLINE_POOL_NOT_SIMULATED = "pool_not_simulated"
    DECLINE_PRICE_MOVED = "price_moved"
    DECLINE_RATE_LIMITED = "rate_limited"
    DECLINE_REVERTED = "reverted"
    DECLINE_SIZE_OUT_OF_RANGE = "size_out_of_range"
    DECLINE_TOTAL_EXPOSURE_CAP = "total_exposure_cap"
    DECLINE_UNMIRRORED = "unmirrored"
    DECLINE_UNPRICED = "unpriced"
    DECLINE_UNTRADABLE = "untradable"
    DECLINE_ZERO_SIZE = "zero_size"

    def __str__(self) -> str:
        return str(self.value)
