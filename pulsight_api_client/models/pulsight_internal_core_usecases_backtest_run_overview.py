from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_aggregator_timeframe import (
    PulsightInternalCoreDomainAggregatorTimeframe,
)
from ..models.pulsight_internal_core_usecases_backtest_backtest_status import (
    PulsightInternalCoreUsecasesBacktestBacktestStatus,
)
from ..models.pulsight_internal_core_usecases_backtest_run_currency import (
    PulsightInternalCoreUsecasesBacktestRunCurrency,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_usecases_backtest_run_result import (
        PulsightInternalCoreUsecasesBacktestRunResult,
    )


T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestRunOverview")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestRunOverview:
    """
    Attributes:
        created_at (str | Unset):
        currency (PulsightInternalCoreUsecasesBacktestRunCurrency | Unset):
        error (str | Unset): Why the run failed. Absent when it did not.
        finished_at (str | Unset):
        id (str | Unset):
        markets (list[str] | Unset): The perpetual markets it played, each named once whatever its exchanges. Absent on
            tokens.
        mint (str | Unset): The token of a run on a single one.
        progress_pct (int | Unset):
        result (PulsightInternalCoreUsecasesBacktestRunResult | Unset):
        starting_balance (float | Unset):
        status (PulsightInternalCoreUsecasesBacktestBacktestStatus | Unset):
        strategy_id (str | Unset):
        strategy_name (str | Unset): The name the strategy has now.
        time_from (str | Unset): The start of the period it played.
        time_to (str | Unset):
        timeframe (PulsightInternalCoreDomainAggregatorTimeframe | Unset):
    """

    created_at: str | Unset = UNSET
    currency: PulsightInternalCoreUsecasesBacktestRunCurrency | Unset = UNSET
    error: str | Unset = UNSET
    finished_at: str | Unset = UNSET
    id: str | Unset = UNSET
    markets: list[str] | Unset = UNSET
    mint: str | Unset = UNSET
    progress_pct: int | Unset = UNSET
    result: PulsightInternalCoreUsecasesBacktestRunResult | Unset = UNSET
    starting_balance: float | Unset = UNSET
    status: PulsightInternalCoreUsecasesBacktestBacktestStatus | Unset = UNSET
    strategy_id: str | Unset = UNSET
    strategy_name: str | Unset = UNSET
    time_from: str | Unset = UNSET
    time_to: str | Unset = UNSET
    timeframe: PulsightInternalCoreDomainAggregatorTimeframe | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        currency: str | Unset = UNSET
        if not isinstance(self.currency, Unset):
            currency = self.currency.value

        error = self.error

        finished_at = self.finished_at

        id = self.id

        markets: list[str] | Unset = UNSET
        if not isinstance(self.markets, Unset):
            markets = self.markets

        mint = self.mint

        progress_pct = self.progress_pct

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        starting_balance = self.starting_balance

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        strategy_id = self.strategy_id

        strategy_name = self.strategy_name

        time_from = self.time_from

        time_to = self.time_to

        timeframe: str | Unset = UNSET
        if not isinstance(self.timeframe, Unset):
            timeframe = self.timeframe.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if currency is not UNSET:
            field_dict["currency"] = currency
        if error is not UNSET:
            field_dict["error"] = error
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if id is not UNSET:
            field_dict["id"] = id
        if markets is not UNSET:
            field_dict["markets"] = markets
        if mint is not UNSET:
            field_dict["mint"] = mint
        if progress_pct is not UNSET:
            field_dict["progress_pct"] = progress_pct
        if result is not UNSET:
            field_dict["result"] = result
        if starting_balance is not UNSET:
            field_dict["starting_balance"] = starting_balance
        if status is not UNSET:
            field_dict["status"] = status
        if strategy_id is not UNSET:
            field_dict["strategy_id"] = strategy_id
        if strategy_name is not UNSET:
            field_dict["strategy_name"] = strategy_name
        if time_from is not UNSET:
            field_dict["time_from"] = time_from
        if time_to is not UNSET:
            field_dict["time_to"] = time_to
        if timeframe is not UNSET:
            field_dict["timeframe"] = timeframe

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_usecases_backtest_run_result import (
            PulsightInternalCoreUsecasesBacktestRunResult,
        )

        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        _currency = d.pop("currency", UNSET)
        currency: PulsightInternalCoreUsecasesBacktestRunCurrency | Unset
        if isinstance(_currency, Unset):
            currency = UNSET
        else:
            currency = PulsightInternalCoreUsecasesBacktestRunCurrency(_currency)

        error = d.pop("error", UNSET)

        finished_at = d.pop("finished_at", UNSET)

        id = d.pop("id", UNSET)

        markets = cast(list[str], d.pop("markets", UNSET))

        mint = d.pop("mint", UNSET)

        progress_pct = d.pop("progress_pct", UNSET)

        _result = d.pop("result", UNSET)
        result: PulsightInternalCoreUsecasesBacktestRunResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = PulsightInternalCoreUsecasesBacktestRunResult.from_dict(_result)

        starting_balance = d.pop("starting_balance", UNSET)

        _status = d.pop("status", UNSET)
        status: PulsightInternalCoreUsecasesBacktestBacktestStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = PulsightInternalCoreUsecasesBacktestBacktestStatus(_status)

        strategy_id = d.pop("strategy_id", UNSET)

        strategy_name = d.pop("strategy_name", UNSET)

        time_from = d.pop("time_from", UNSET)

        time_to = d.pop("time_to", UNSET)

        _timeframe = d.pop("timeframe", UNSET)
        timeframe: PulsightInternalCoreDomainAggregatorTimeframe | Unset
        if isinstance(_timeframe, Unset):
            timeframe = UNSET
        else:
            timeframe = PulsightInternalCoreDomainAggregatorTimeframe(_timeframe)

        pulsight_internal_core_usecases_backtest_run_overview = cls(
            created_at=created_at,
            currency=currency,
            error=error,
            finished_at=finished_at,
            id=id,
            markets=markets,
            mint=mint,
            progress_pct=progress_pct,
            result=result,
            starting_balance=starting_balance,
            status=status,
            strategy_id=strategy_id,
            strategy_name=strategy_name,
            time_from=time_from,
            time_to=time_to,
            timeframe=timeframe,
        )

        pulsight_internal_core_usecases_backtest_run_overview.additional_properties = d
        return pulsight_internal_core_usecases_backtest_run_overview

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
