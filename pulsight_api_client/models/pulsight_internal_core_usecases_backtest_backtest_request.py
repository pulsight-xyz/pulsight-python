from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_aggregator_timeframe import (
    PulsightInternalCoreDomainAggregatorTimeframe,
)
from ..models.pulsight_internal_core_domain_strategy_venue_id import (
    PulsightInternalCoreDomainStrategyVenueID,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_usecases_backtest_execution_costs import (
        PulsightInternalCoreUsecasesBacktestExecutionCosts,
    )
    from ..models.pulsight_internal_core_usecases_backtest_time_range import (
        PulsightInternalCoreUsecasesBacktestTimeRange,
    )
    from ..models.pulsight_internal_core_usecases_backtest_token_scope import (
        PulsightInternalCoreUsecasesBacktestTokenScope,
    )


T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestBacktestRequest")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestBacktestRequest:
    """
    Attributes:
        execution_costs (PulsightInternalCoreUsecasesBacktestExecutionCosts | Unset):
        latency_slots (int | Unset): How many blocks late the copies land, 0 to 3. At 0, the default, a copy fills at
            the price
            the copied swap left, and slippage is always charged. From 1 to 3, it fills at the pool's
            real price that many blocks later, and `slippage_bps` becomes a limit: past it, the buy fails
            and pays its fees. A trade driven by a candle fills at its close at 0, with slippage. From 1
            to 3, it fills at the pool's real price one second later, without slippage or limit.
        native_reserve_pct (float | Unset): The share of the cash buys cannot use, in percent, 0 to 50, and at least
            0.01 SOL when above
            0. Default 5. Refused with `unlimited_capital`, which keeps nothing aside.
        per_pool (bool | Unset): Simulates each important market of a token on its own, with its own candles and
            positions, up
            to 8 per token. Off by default: a token is simulated on one pool. Cannot be combined with a
            chosen `pool`.
        scope (PulsightInternalCoreUsecasesBacktestTokenScope | Unset):
        starting_balance_sol (float | Unset):
        starting_balance_usd (float | Unset): The balance of a strategy on perpetual markets, in dollars. It takes the
            place of
            `starting_balance_sol`, and the options of tokens are left out.
        strategy_id (str | Unset):
        time_range (PulsightInternalCoreUsecasesBacktestTimeRange | Unset):
        timeframe (PulsightInternalCoreDomainAggregatorTimeframe | Unset):
        unlimited_capital (bool | Unset): Lets buys go past the cash, which can then be negative. Off by default: a buy
            the cash cannot
            pay is declined as `insufficient_balance`.
        venue (PulsightInternalCoreDomainStrategyVenueID | Unset):
    """

    execution_costs: PulsightInternalCoreUsecasesBacktestExecutionCosts | Unset = UNSET
    latency_slots: int | Unset = UNSET
    native_reserve_pct: float | Unset = UNSET
    per_pool: bool | Unset = UNSET
    scope: PulsightInternalCoreUsecasesBacktestTokenScope | Unset = UNSET
    starting_balance_sol: float | Unset = UNSET
    starting_balance_usd: float | Unset = UNSET
    strategy_id: str | Unset = UNSET
    time_range: PulsightInternalCoreUsecasesBacktestTimeRange | Unset = UNSET
    timeframe: PulsightInternalCoreDomainAggregatorTimeframe | Unset = UNSET
    unlimited_capital: bool | Unset = UNSET
    venue: PulsightInternalCoreDomainStrategyVenueID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        execution_costs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.execution_costs, Unset):
            execution_costs = self.execution_costs.to_dict()

        latency_slots = self.latency_slots

        native_reserve_pct = self.native_reserve_pct

        per_pool = self.per_pool

        scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.to_dict()

        starting_balance_sol = self.starting_balance_sol

        starting_balance_usd = self.starting_balance_usd

        strategy_id = self.strategy_id

        time_range: dict[str, Any] | Unset = UNSET
        if not isinstance(self.time_range, Unset):
            time_range = self.time_range.to_dict()

        timeframe: str | Unset = UNSET
        if not isinstance(self.timeframe, Unset):
            timeframe = self.timeframe.value

        unlimited_capital = self.unlimited_capital

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if execution_costs is not UNSET:
            field_dict["execution_costs"] = execution_costs
        if latency_slots is not UNSET:
            field_dict["latency_slots"] = latency_slots
        if native_reserve_pct is not UNSET:
            field_dict["native_reserve_pct"] = native_reserve_pct
        if per_pool is not UNSET:
            field_dict["per_pool"] = per_pool
        if scope is not UNSET:
            field_dict["scope"] = scope
        if starting_balance_sol is not UNSET:
            field_dict["starting_balance_sol"] = starting_balance_sol
        if starting_balance_usd is not UNSET:
            field_dict["starting_balance_usd"] = starting_balance_usd
        if strategy_id is not UNSET:
            field_dict["strategy_id"] = strategy_id
        if time_range is not UNSET:
            field_dict["time_range"] = time_range
        if timeframe is not UNSET:
            field_dict["timeframe"] = timeframe
        if unlimited_capital is not UNSET:
            field_dict["unlimited_capital"] = unlimited_capital
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_usecases_backtest_execution_costs import (
            PulsightInternalCoreUsecasesBacktestExecutionCosts,
        )
        from ..models.pulsight_internal_core_usecases_backtest_time_range import (
            PulsightInternalCoreUsecasesBacktestTimeRange,
        )
        from ..models.pulsight_internal_core_usecases_backtest_token_scope import (
            PulsightInternalCoreUsecasesBacktestTokenScope,
        )

        d = dict(src_dict)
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

        latency_slots = d.pop("latency_slots", UNSET)

        native_reserve_pct = d.pop("native_reserve_pct", UNSET)

        per_pool = d.pop("per_pool", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: PulsightInternalCoreUsecasesBacktestTokenScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = PulsightInternalCoreUsecasesBacktestTokenScope.from_dict(_scope)

        starting_balance_sol = d.pop("starting_balance_sol", UNSET)

        starting_balance_usd = d.pop("starting_balance_usd", UNSET)

        strategy_id = d.pop("strategy_id", UNSET)

        _time_range = d.pop("time_range", UNSET)
        time_range: PulsightInternalCoreUsecasesBacktestTimeRange | Unset
        if isinstance(_time_range, Unset):
            time_range = UNSET
        else:
            time_range = PulsightInternalCoreUsecasesBacktestTimeRange.from_dict(
                _time_range
            )

        _timeframe = d.pop("timeframe", UNSET)
        timeframe: PulsightInternalCoreDomainAggregatorTimeframe | Unset
        if isinstance(_timeframe, Unset):
            timeframe = UNSET
        else:
            timeframe = PulsightInternalCoreDomainAggregatorTimeframe(_timeframe)

        unlimited_capital = d.pop("unlimited_capital", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainStrategyVenueID | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainStrategyVenueID(_venue)

        pulsight_internal_core_usecases_backtest_backtest_request = cls(
            execution_costs=execution_costs,
            latency_slots=latency_slots,
            native_reserve_pct=native_reserve_pct,
            per_pool=per_pool,
            scope=scope,
            starting_balance_sol=starting_balance_sol,
            starting_balance_usd=starting_balance_usd,
            strategy_id=strategy_id,
            time_range=time_range,
            timeframe=timeframe,
            unlimited_capital=unlimited_capital,
            venue=venue,
        )

        pulsight_internal_core_usecases_backtest_backtest_request.additional_properties = d
        return pulsight_internal_core_usecases_backtest_backtest_request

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
