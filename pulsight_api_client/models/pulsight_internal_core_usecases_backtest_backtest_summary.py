from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_usecases_backtest_capital_model import (
    PulsightInternalCoreUsecasesBacktestCapitalModel,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_usecases_backtest_backtest_act import (
        PulsightInternalCoreUsecasesBacktestBacktestAct,
    )
    from ..models.pulsight_internal_core_usecases_backtest_backtest_position import (
        PulsightInternalCoreUsecasesBacktestBacktestPosition,
    )
    from ..models.pulsight_internal_core_usecases_backtest_edge_stats import (
        PulsightInternalCoreUsecasesBacktestEdgeStats,
    )
    from ..models.pulsight_internal_core_usecases_backtest_execution_costs import (
        PulsightInternalCoreUsecasesBacktestExecutionCosts,
    )


T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestBacktestSummary")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestBacktestSummary:
    """
    Attributes:
        acts (list[PulsightInternalCoreUsecasesBacktestBacktestAct] | Unset): The pauses, alerts and stop of the run, in
            order. The first 200 only.
        alerts (int | Unset): How many alerts the rules sent.
        ata_rent_locked_sol (float | Unset): The deposits of token accounts still open at the end of the run, one per
            open position. They
            are not a cost: each comes back when its position closes.
        avg_landing_drift_bps (float | Unset): How far the price moved against you, on average, between the copied swap
            and your copy, in
            basis points. Failed copies are left out. Absent when no copy filled.
        base_fees_paid_sol (float | Unset): The network fees paid per signature, on every fill and every failed copy.
            Already taken from
            the realized PnL.
        buys_not_landed (int | Unset): The number of buys sent that did not land, from the failure rates in
            `execution_costs`.
        capital_model (PulsightInternalCoreUsecasesBacktestCapitalModel | Unset):
        capital_required_sol (float | Unset): The starting balance that would have kept the cash at or above zero for
            the same trades.
        cash_declined_buys (int | Unset): The buys declined because the cash left could not pay them.
            `cash_declined_sol` is the SOL
            they asked for. They also count in `copies_declined` or `emit_buys_declined`.
        cash_declined_sol (float | Unset):
        cash_failed_buys (int | Unset): The buys sent while the cash was at or below zero: they failed and paid nothing.
            `cash_failed_sol` is the SOL they asked for. They also count in `copies_declined` or
            `emit_buys_declined`.
        cash_failed_sol (float | Unset):
        copies_declined (int | Unset): The copied trades that one of your limits or the run's cash refused, and the
            sells left out
            because the wallet only sold tokens you had not copied. Failed copies and swaps without a
            price have their own counts. Each one is listed in the declines, with its reason.
        copies_reverted (int | Unset): The copies that failed because the price had moved past `slippage_bps` before
            they landed.
            Each still paid its priority and network fees, in `revert_fees_sol`. Always 0 when
            `latency_slots` is 0.
        copies_skipped_non_sol_quote (int | Unset): The part of `copies_skipped_unpriced` whose pool is not quoted in
            SOL and whose swap has no
            SOL price.
        copies_skipped_pool_not_simulated (int | Unset): The copied wallets' swaps on a pool the run did not simulate.
            Only on a run that simulates
            each pool. They are not in `copies_skipped_unpriced`.
        copies_skipped_unpriced (int | Unset): The buys that passed every rule but were not copied, because the copied
            swap had no reliable
            price. A large number means the run saw only part of the strategy: read its result with care.
            Sells are never skipped for this reason.
        edge (PulsightInternalCoreUsecasesBacktestEdgeStats | Unset):
        emit_buys_declined (int | Unset): The candle closes on which an `emit_buy` action was refused by one of your
            limits or the
            run's cash. The same refusal on consecutive closes counts once. Each one is listed in the
            declines, with its reason. One started by a wallet's trade counts in `copies_declined`
            instead.
        ending_balance_sol (float | Unset):
        execution_costs (PulsightInternalCoreUsecasesBacktestExecutionCosts | Unset):
        exits_at_fallback_mark (int | Unset): The sells whose copied swap had no reliable price, and that filled at the
            last known price of
            the token, or else at the position's average cost.
        exits_unmarked (int | Unset): The part of `exits_at_fallback_mark` with no known price at all, filled at the
            position's
            average cost.
        fees_paid_sol (float | Unset):
        held_positions (list[PulsightInternalCoreUsecasesBacktestBacktestPosition] | Unset): The positions still open at
            the end, valued at what a sale into the pool would bring. Their
            `unrealized_pnl_sol` adds up to the run's. Empty when everything was sold.
        landing_contested_pct (float | Unset): The share of copies, 0 to 100, where somebody else traded in the pool
            before the copy landed.
            Absent when no copy filled.
        latency_slots (int | Unset): How many blocks late the copies landed, as asked for the run.
        losses (int | Unset):
        max_drawdown_sol (float | Unset):
        min_cash_sol (float | Unset): The lowest the run's cash went. It can go below zero with `unlimited_capital`,
            which means
            the run spent more than its starting balance, or by a few fees otherwise.
        native_reserve_pct (float | Unset): The share of the cash the run kept away from buys, in percent.
        not_landed_fees_sol (float | Unset): The priority and network fees of the transactions that failed on chain.
            Already in
            `fees_paid_sol` and `base_fees_paid_sol`.
        our_avg_price_impact_pct (float | Unset): The average price impact of your trades, in percent. The figures that
            start with `target` are
            those of the swaps you copied. Zero when nothing could be measured.
        our_median_price_impact_pct (float | Unset):
        pauses (int | Unset): How many times a rule paused a token.
        per_pool (bool | Unset): Whether the run simulated each market of a token on its own.
        platform_fee_bps (int | Unset): The platform fee the run charged: your account's rate when you submitted it.
        platform_fees_paid_sol (float | Unset): The platform fees paid over every fill. Already taken from the realized
            PnL.
        positions_opened_unmarked (int | Unset): The positions opened while the token had no known price, so that stops
            and take profits could
            not work until it had one.
        realized_pnl_sol (float | Unset):
        revert_fees_sol (float | Unset): The priority and network fees paid by the copies that failed. Already in
            `fees_paid_sol` and
            `base_fees_paid_sol`.
        roi_pct (float | Unset):
        scope_exits_unpriced (int | Unset): The sales asked for when a token left the selection, and that could not fill
            because the
            token had no price yet. The position stays open and its exits keep working.
        sells_not_landed (int | Unset): The number of sales sent that did not land, each new attempt included.
        simulation_assumptions (list[str] | Unset): What the simulation leaves out, in plain sentences. A list of runs
            carries it only with
            `include=assumptions`.
        starting_balance_sol (float | Unset):
        stopped_at (int | Unset): When the strategy stopped itself, in epoch seconds. Absent when it ran to the end.
        target_avg_price_impact_pct (float | Unset):
        target_median_price_impact_pct (float | Unset):
        tips_paid_sol (float | Unset):
        tokens_traded (int | Unset): How many tokens it traded. Absent when it traded none.
        total_pnl_sol (float | Unset):
        trades (int | Unset):
        transfer_fees_paid_sol (float | Unset): What the tokens' transfer fees took over every fill, in SOL. Already in
            the fill prices.
        unrealized_pnl_sol (float | Unset):
        warnings (list[str] | Unset): What to know about this run's data, such as a search for tokens that stopped at
            its limit.
        wins (int | Unset):
        wsol_rent_sol (float | Unset): The deposit of the run's WSOL account, taken at its first buy. 0 when it bought
            nothing.
    """

    acts: list[PulsightInternalCoreUsecasesBacktestBacktestAct] | Unset = UNSET
    alerts: int | Unset = UNSET
    ata_rent_locked_sol: float | Unset = UNSET
    avg_landing_drift_bps: float | Unset = UNSET
    base_fees_paid_sol: float | Unset = UNSET
    buys_not_landed: int | Unset = UNSET
    capital_model: PulsightInternalCoreUsecasesBacktestCapitalModel | Unset = UNSET
    capital_required_sol: float | Unset = UNSET
    cash_declined_buys: int | Unset = UNSET
    cash_declined_sol: float | Unset = UNSET
    cash_failed_buys: int | Unset = UNSET
    cash_failed_sol: float | Unset = UNSET
    copies_declined: int | Unset = UNSET
    copies_reverted: int | Unset = UNSET
    copies_skipped_non_sol_quote: int | Unset = UNSET
    copies_skipped_pool_not_simulated: int | Unset = UNSET
    copies_skipped_unpriced: int | Unset = UNSET
    edge: PulsightInternalCoreUsecasesBacktestEdgeStats | Unset = UNSET
    emit_buys_declined: int | Unset = UNSET
    ending_balance_sol: float | Unset = UNSET
    execution_costs: PulsightInternalCoreUsecasesBacktestExecutionCosts | Unset = UNSET
    exits_at_fallback_mark: int | Unset = UNSET
    exits_unmarked: int | Unset = UNSET
    fees_paid_sol: float | Unset = UNSET
    held_positions: (
        list[PulsightInternalCoreUsecasesBacktestBacktestPosition] | Unset
    ) = UNSET
    landing_contested_pct: float | Unset = UNSET
    latency_slots: int | Unset = UNSET
    losses: int | Unset = UNSET
    max_drawdown_sol: float | Unset = UNSET
    min_cash_sol: float | Unset = UNSET
    native_reserve_pct: float | Unset = UNSET
    not_landed_fees_sol: float | Unset = UNSET
    our_avg_price_impact_pct: float | Unset = UNSET
    our_median_price_impact_pct: float | Unset = UNSET
    pauses: int | Unset = UNSET
    per_pool: bool | Unset = UNSET
    platform_fee_bps: int | Unset = UNSET
    platform_fees_paid_sol: float | Unset = UNSET
    positions_opened_unmarked: int | Unset = UNSET
    realized_pnl_sol: float | Unset = UNSET
    revert_fees_sol: float | Unset = UNSET
    roi_pct: float | Unset = UNSET
    scope_exits_unpriced: int | Unset = UNSET
    sells_not_landed: int | Unset = UNSET
    simulation_assumptions: list[str] | Unset = UNSET
    starting_balance_sol: float | Unset = UNSET
    stopped_at: int | Unset = UNSET
    target_avg_price_impact_pct: float | Unset = UNSET
    target_median_price_impact_pct: float | Unset = UNSET
    tips_paid_sol: float | Unset = UNSET
    tokens_traded: int | Unset = UNSET
    total_pnl_sol: float | Unset = UNSET
    trades: int | Unset = UNSET
    transfer_fees_paid_sol: float | Unset = UNSET
    unrealized_pnl_sol: float | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    wins: int | Unset = UNSET
    wsol_rent_sol: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        acts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.acts, Unset):
            acts = []
            for acts_item_data in self.acts:
                acts_item = acts_item_data.to_dict()
                acts.append(acts_item)

        alerts = self.alerts

        ata_rent_locked_sol = self.ata_rent_locked_sol

        avg_landing_drift_bps = self.avg_landing_drift_bps

        base_fees_paid_sol = self.base_fees_paid_sol

        buys_not_landed = self.buys_not_landed

        capital_model: str | Unset = UNSET
        if not isinstance(self.capital_model, Unset):
            capital_model = self.capital_model.value

        capital_required_sol = self.capital_required_sol

        cash_declined_buys = self.cash_declined_buys

        cash_declined_sol = self.cash_declined_sol

        cash_failed_buys = self.cash_failed_buys

        cash_failed_sol = self.cash_failed_sol

        copies_declined = self.copies_declined

        copies_reverted = self.copies_reverted

        copies_skipped_non_sol_quote = self.copies_skipped_non_sol_quote

        copies_skipped_pool_not_simulated = self.copies_skipped_pool_not_simulated

        copies_skipped_unpriced = self.copies_skipped_unpriced

        edge: dict[str, Any] | Unset = UNSET
        if not isinstance(self.edge, Unset):
            edge = self.edge.to_dict()

        emit_buys_declined = self.emit_buys_declined

        ending_balance_sol = self.ending_balance_sol

        execution_costs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.execution_costs, Unset):
            execution_costs = self.execution_costs.to_dict()

        exits_at_fallback_mark = self.exits_at_fallback_mark

        exits_unmarked = self.exits_unmarked

        fees_paid_sol = self.fees_paid_sol

        held_positions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.held_positions, Unset):
            held_positions = []
            for held_positions_item_data in self.held_positions:
                held_positions_item = held_positions_item_data.to_dict()
                held_positions.append(held_positions_item)

        landing_contested_pct = self.landing_contested_pct

        latency_slots = self.latency_slots

        losses = self.losses

        max_drawdown_sol = self.max_drawdown_sol

        min_cash_sol = self.min_cash_sol

        native_reserve_pct = self.native_reserve_pct

        not_landed_fees_sol = self.not_landed_fees_sol

        our_avg_price_impact_pct = self.our_avg_price_impact_pct

        our_median_price_impact_pct = self.our_median_price_impact_pct

        pauses = self.pauses

        per_pool = self.per_pool

        platform_fee_bps = self.platform_fee_bps

        platform_fees_paid_sol = self.platform_fees_paid_sol

        positions_opened_unmarked = self.positions_opened_unmarked

        realized_pnl_sol = self.realized_pnl_sol

        revert_fees_sol = self.revert_fees_sol

        roi_pct = self.roi_pct

        scope_exits_unpriced = self.scope_exits_unpriced

        sells_not_landed = self.sells_not_landed

        simulation_assumptions: list[str] | Unset = UNSET
        if not isinstance(self.simulation_assumptions, Unset):
            simulation_assumptions = self.simulation_assumptions

        starting_balance_sol = self.starting_balance_sol

        stopped_at = self.stopped_at

        target_avg_price_impact_pct = self.target_avg_price_impact_pct

        target_median_price_impact_pct = self.target_median_price_impact_pct

        tips_paid_sol = self.tips_paid_sol

        tokens_traded = self.tokens_traded

        total_pnl_sol = self.total_pnl_sol

        trades = self.trades

        transfer_fees_paid_sol = self.transfer_fees_paid_sol

        unrealized_pnl_sol = self.unrealized_pnl_sol

        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings

        wins = self.wins

        wsol_rent_sol = self.wsol_rent_sol

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if acts is not UNSET:
            field_dict["acts"] = acts
        if alerts is not UNSET:
            field_dict["alerts"] = alerts
        if ata_rent_locked_sol is not UNSET:
            field_dict["ata_rent_locked_sol"] = ata_rent_locked_sol
        if avg_landing_drift_bps is not UNSET:
            field_dict["avg_landing_drift_bps"] = avg_landing_drift_bps
        if base_fees_paid_sol is not UNSET:
            field_dict["base_fees_paid_sol"] = base_fees_paid_sol
        if buys_not_landed is not UNSET:
            field_dict["buys_not_landed"] = buys_not_landed
        if capital_model is not UNSET:
            field_dict["capital_model"] = capital_model
        if capital_required_sol is not UNSET:
            field_dict["capital_required_sol"] = capital_required_sol
        if cash_declined_buys is not UNSET:
            field_dict["cash_declined_buys"] = cash_declined_buys
        if cash_declined_sol is not UNSET:
            field_dict["cash_declined_sol"] = cash_declined_sol
        if cash_failed_buys is not UNSET:
            field_dict["cash_failed_buys"] = cash_failed_buys
        if cash_failed_sol is not UNSET:
            field_dict["cash_failed_sol"] = cash_failed_sol
        if copies_declined is not UNSET:
            field_dict["copies_declined"] = copies_declined
        if copies_reverted is not UNSET:
            field_dict["copies_reverted"] = copies_reverted
        if copies_skipped_non_sol_quote is not UNSET:
            field_dict["copies_skipped_non_sol_quote"] = copies_skipped_non_sol_quote
        if copies_skipped_pool_not_simulated is not UNSET:
            field_dict["copies_skipped_pool_not_simulated"] = (
                copies_skipped_pool_not_simulated
            )
        if copies_skipped_unpriced is not UNSET:
            field_dict["copies_skipped_unpriced"] = copies_skipped_unpriced
        if edge is not UNSET:
            field_dict["edge"] = edge
        if emit_buys_declined is not UNSET:
            field_dict["emit_buys_declined"] = emit_buys_declined
        if ending_balance_sol is not UNSET:
            field_dict["ending_balance_sol"] = ending_balance_sol
        if execution_costs is not UNSET:
            field_dict["execution_costs"] = execution_costs
        if exits_at_fallback_mark is not UNSET:
            field_dict["exits_at_fallback_mark"] = exits_at_fallback_mark
        if exits_unmarked is not UNSET:
            field_dict["exits_unmarked"] = exits_unmarked
        if fees_paid_sol is not UNSET:
            field_dict["fees_paid_sol"] = fees_paid_sol
        if held_positions is not UNSET:
            field_dict["held_positions"] = held_positions
        if landing_contested_pct is not UNSET:
            field_dict["landing_contested_pct"] = landing_contested_pct
        if latency_slots is not UNSET:
            field_dict["latency_slots"] = latency_slots
        if losses is not UNSET:
            field_dict["losses"] = losses
        if max_drawdown_sol is not UNSET:
            field_dict["max_drawdown_sol"] = max_drawdown_sol
        if min_cash_sol is not UNSET:
            field_dict["min_cash_sol"] = min_cash_sol
        if native_reserve_pct is not UNSET:
            field_dict["native_reserve_pct"] = native_reserve_pct
        if not_landed_fees_sol is not UNSET:
            field_dict["not_landed_fees_sol"] = not_landed_fees_sol
        if our_avg_price_impact_pct is not UNSET:
            field_dict["our_avg_price_impact_pct"] = our_avg_price_impact_pct
        if our_median_price_impact_pct is not UNSET:
            field_dict["our_median_price_impact_pct"] = our_median_price_impact_pct
        if pauses is not UNSET:
            field_dict["pauses"] = pauses
        if per_pool is not UNSET:
            field_dict["per_pool"] = per_pool
        if platform_fee_bps is not UNSET:
            field_dict["platform_fee_bps"] = platform_fee_bps
        if platform_fees_paid_sol is not UNSET:
            field_dict["platform_fees_paid_sol"] = platform_fees_paid_sol
        if positions_opened_unmarked is not UNSET:
            field_dict["positions_opened_unmarked"] = positions_opened_unmarked
        if realized_pnl_sol is not UNSET:
            field_dict["realized_pnl_sol"] = realized_pnl_sol
        if revert_fees_sol is not UNSET:
            field_dict["revert_fees_sol"] = revert_fees_sol
        if roi_pct is not UNSET:
            field_dict["roi_pct"] = roi_pct
        if scope_exits_unpriced is not UNSET:
            field_dict["scope_exits_unpriced"] = scope_exits_unpriced
        if sells_not_landed is not UNSET:
            field_dict["sells_not_landed"] = sells_not_landed
        if simulation_assumptions is not UNSET:
            field_dict["simulation_assumptions"] = simulation_assumptions
        if starting_balance_sol is not UNSET:
            field_dict["starting_balance_sol"] = starting_balance_sol
        if stopped_at is not UNSET:
            field_dict["stopped_at"] = stopped_at
        if target_avg_price_impact_pct is not UNSET:
            field_dict["target_avg_price_impact_pct"] = target_avg_price_impact_pct
        if target_median_price_impact_pct is not UNSET:
            field_dict["target_median_price_impact_pct"] = (
                target_median_price_impact_pct
            )
        if tips_paid_sol is not UNSET:
            field_dict["tips_paid_sol"] = tips_paid_sol
        if tokens_traded is not UNSET:
            field_dict["tokens_traded"] = tokens_traded
        if total_pnl_sol is not UNSET:
            field_dict["total_pnl_sol"] = total_pnl_sol
        if trades is not UNSET:
            field_dict["trades"] = trades
        if transfer_fees_paid_sol is not UNSET:
            field_dict["transfer_fees_paid_sol"] = transfer_fees_paid_sol
        if unrealized_pnl_sol is not UNSET:
            field_dict["unrealized_pnl_sol"] = unrealized_pnl_sol
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if wins is not UNSET:
            field_dict["wins"] = wins
        if wsol_rent_sol is not UNSET:
            field_dict["wsol_rent_sol"] = wsol_rent_sol

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_usecases_backtest_backtest_act import (
            PulsightInternalCoreUsecasesBacktestBacktestAct,
        )
        from ..models.pulsight_internal_core_usecases_backtest_backtest_position import (
            PulsightInternalCoreUsecasesBacktestBacktestPosition,
        )
        from ..models.pulsight_internal_core_usecases_backtest_edge_stats import (
            PulsightInternalCoreUsecasesBacktestEdgeStats,
        )
        from ..models.pulsight_internal_core_usecases_backtest_execution_costs import (
            PulsightInternalCoreUsecasesBacktestExecutionCosts,
        )

        d = dict(src_dict)
        _acts = d.pop("acts", UNSET)
        acts: list[PulsightInternalCoreUsecasesBacktestBacktestAct] | Unset = UNSET
        if _acts is not UNSET:
            acts = []
            for acts_item_data in _acts:
                acts_item = PulsightInternalCoreUsecasesBacktestBacktestAct.from_dict(
                    acts_item_data
                )

                acts.append(acts_item)

        alerts = d.pop("alerts", UNSET)

        ata_rent_locked_sol = d.pop("ata_rent_locked_sol", UNSET)

        avg_landing_drift_bps = d.pop("avg_landing_drift_bps", UNSET)

        base_fees_paid_sol = d.pop("base_fees_paid_sol", UNSET)

        buys_not_landed = d.pop("buys_not_landed", UNSET)

        _capital_model = d.pop("capital_model", UNSET)
        capital_model: PulsightInternalCoreUsecasesBacktestCapitalModel | Unset
        if isinstance(_capital_model, Unset):
            capital_model = UNSET
        else:
            capital_model = PulsightInternalCoreUsecasesBacktestCapitalModel(
                _capital_model
            )

        capital_required_sol = d.pop("capital_required_sol", UNSET)

        cash_declined_buys = d.pop("cash_declined_buys", UNSET)

        cash_declined_sol = d.pop("cash_declined_sol", UNSET)

        cash_failed_buys = d.pop("cash_failed_buys", UNSET)

        cash_failed_sol = d.pop("cash_failed_sol", UNSET)

        copies_declined = d.pop("copies_declined", UNSET)

        copies_reverted = d.pop("copies_reverted", UNSET)

        copies_skipped_non_sol_quote = d.pop("copies_skipped_non_sol_quote", UNSET)

        copies_skipped_pool_not_simulated = d.pop(
            "copies_skipped_pool_not_simulated", UNSET
        )

        copies_skipped_unpriced = d.pop("copies_skipped_unpriced", UNSET)

        _edge = d.pop("edge", UNSET)
        edge: PulsightInternalCoreUsecasesBacktestEdgeStats | Unset
        if isinstance(_edge, Unset):
            edge = UNSET
        else:
            edge = PulsightInternalCoreUsecasesBacktestEdgeStats.from_dict(_edge)

        emit_buys_declined = d.pop("emit_buys_declined", UNSET)

        ending_balance_sol = d.pop("ending_balance_sol", UNSET)

        _execution_costs = d.pop("execution_costs", UNSET)
        execution_costs: PulsightInternalCoreUsecasesBacktestExecutionCosts | Unset
        if isinstance(_execution_costs, Unset):
            execution_costs = UNSET
        else:
            execution_costs = (
                PulsightInternalCoreUsecasesBacktestExecutionCosts.from_dict(
                    _execution_costs
                )
            )

        exits_at_fallback_mark = d.pop("exits_at_fallback_mark", UNSET)

        exits_unmarked = d.pop("exits_unmarked", UNSET)

        fees_paid_sol = d.pop("fees_paid_sol", UNSET)

        _held_positions = d.pop("held_positions", UNSET)
        held_positions: (
            list[PulsightInternalCoreUsecasesBacktestBacktestPosition] | Unset
        ) = UNSET
        if _held_positions is not UNSET:
            held_positions = []
            for held_positions_item_data in _held_positions:
                held_positions_item = (
                    PulsightInternalCoreUsecasesBacktestBacktestPosition.from_dict(
                        held_positions_item_data
                    )
                )

                held_positions.append(held_positions_item)

        landing_contested_pct = d.pop("landing_contested_pct", UNSET)

        latency_slots = d.pop("latency_slots", UNSET)

        losses = d.pop("losses", UNSET)

        max_drawdown_sol = d.pop("max_drawdown_sol", UNSET)

        min_cash_sol = d.pop("min_cash_sol", UNSET)

        native_reserve_pct = d.pop("native_reserve_pct", UNSET)

        not_landed_fees_sol = d.pop("not_landed_fees_sol", UNSET)

        our_avg_price_impact_pct = d.pop("our_avg_price_impact_pct", UNSET)

        our_median_price_impact_pct = d.pop("our_median_price_impact_pct", UNSET)

        pauses = d.pop("pauses", UNSET)

        per_pool = d.pop("per_pool", UNSET)

        platform_fee_bps = d.pop("platform_fee_bps", UNSET)

        platform_fees_paid_sol = d.pop("platform_fees_paid_sol", UNSET)

        positions_opened_unmarked = d.pop("positions_opened_unmarked", UNSET)

        realized_pnl_sol = d.pop("realized_pnl_sol", UNSET)

        revert_fees_sol = d.pop("revert_fees_sol", UNSET)

        roi_pct = d.pop("roi_pct", UNSET)

        scope_exits_unpriced = d.pop("scope_exits_unpriced", UNSET)

        sells_not_landed = d.pop("sells_not_landed", UNSET)

        simulation_assumptions = cast(list[str], d.pop("simulation_assumptions", UNSET))

        starting_balance_sol = d.pop("starting_balance_sol", UNSET)

        stopped_at = d.pop("stopped_at", UNSET)

        target_avg_price_impact_pct = d.pop("target_avg_price_impact_pct", UNSET)

        target_median_price_impact_pct = d.pop("target_median_price_impact_pct", UNSET)

        tips_paid_sol = d.pop("tips_paid_sol", UNSET)

        tokens_traded = d.pop("tokens_traded", UNSET)

        total_pnl_sol = d.pop("total_pnl_sol", UNSET)

        trades = d.pop("trades", UNSET)

        transfer_fees_paid_sol = d.pop("transfer_fees_paid_sol", UNSET)

        unrealized_pnl_sol = d.pop("unrealized_pnl_sol", UNSET)

        warnings = cast(list[str], d.pop("warnings", UNSET))

        wins = d.pop("wins", UNSET)

        wsol_rent_sol = d.pop("wsol_rent_sol", UNSET)

        pulsight_internal_core_usecases_backtest_backtest_summary = cls(
            acts=acts,
            alerts=alerts,
            ata_rent_locked_sol=ata_rent_locked_sol,
            avg_landing_drift_bps=avg_landing_drift_bps,
            base_fees_paid_sol=base_fees_paid_sol,
            buys_not_landed=buys_not_landed,
            capital_model=capital_model,
            capital_required_sol=capital_required_sol,
            cash_declined_buys=cash_declined_buys,
            cash_declined_sol=cash_declined_sol,
            cash_failed_buys=cash_failed_buys,
            cash_failed_sol=cash_failed_sol,
            copies_declined=copies_declined,
            copies_reverted=copies_reverted,
            copies_skipped_non_sol_quote=copies_skipped_non_sol_quote,
            copies_skipped_pool_not_simulated=copies_skipped_pool_not_simulated,
            copies_skipped_unpriced=copies_skipped_unpriced,
            edge=edge,
            emit_buys_declined=emit_buys_declined,
            ending_balance_sol=ending_balance_sol,
            execution_costs=execution_costs,
            exits_at_fallback_mark=exits_at_fallback_mark,
            exits_unmarked=exits_unmarked,
            fees_paid_sol=fees_paid_sol,
            held_positions=held_positions,
            landing_contested_pct=landing_contested_pct,
            latency_slots=latency_slots,
            losses=losses,
            max_drawdown_sol=max_drawdown_sol,
            min_cash_sol=min_cash_sol,
            native_reserve_pct=native_reserve_pct,
            not_landed_fees_sol=not_landed_fees_sol,
            our_avg_price_impact_pct=our_avg_price_impact_pct,
            our_median_price_impact_pct=our_median_price_impact_pct,
            pauses=pauses,
            per_pool=per_pool,
            platform_fee_bps=platform_fee_bps,
            platform_fees_paid_sol=platform_fees_paid_sol,
            positions_opened_unmarked=positions_opened_unmarked,
            realized_pnl_sol=realized_pnl_sol,
            revert_fees_sol=revert_fees_sol,
            roi_pct=roi_pct,
            scope_exits_unpriced=scope_exits_unpriced,
            sells_not_landed=sells_not_landed,
            simulation_assumptions=simulation_assumptions,
            starting_balance_sol=starting_balance_sol,
            stopped_at=stopped_at,
            target_avg_price_impact_pct=target_avg_price_impact_pct,
            target_median_price_impact_pct=target_median_price_impact_pct,
            tips_paid_sol=tips_paid_sol,
            tokens_traded=tokens_traded,
            total_pnl_sol=total_pnl_sol,
            trades=trades,
            transfer_fees_paid_sol=transfer_fees_paid_sol,
            unrealized_pnl_sol=unrealized_pnl_sol,
            warnings=warnings,
            wins=wins,
            wsol_rent_sol=wsol_rent_sol,
        )

        pulsight_internal_core_usecases_backtest_backtest_summary.additional_properties = d
        return pulsight_internal_core_usecases_backtest_backtest_summary

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
