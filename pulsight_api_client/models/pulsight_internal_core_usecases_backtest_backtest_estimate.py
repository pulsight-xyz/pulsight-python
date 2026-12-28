from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestBacktestEstimate")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestBacktestEstimate:
    """
    Attributes:
        credits_ (int | Unset): What the run should cost, in api credits: 10 per token or perpetual market and day, 20
            below
            a one-minute timeframe, doubled when each pool is simulated, and doubled again when the
            strategy uses an `any_trade` block. At least 100, and never more than `credits_hold`.
        credits_hold (int | Unset): The credits taken before the run starts, for the most tokens it can have. What is
            above the
            run's price comes back once its tokens are known.
        estimated_ticks (int | Unset): The size of the run in ticks: the candles in the window, times its tokens or
            perpetual
            markets, times the pools of a token when each is simulated.
        max_tick_budget (int | Unset): The largest run accepted, in ticks, whatever its price.
        max_window_secs (int | Unset): The longest window the timeframe allows, in seconds. 0 means unlimited.
        mints_count (int | Unset): How many tokens the run would have: the ones you listed, or those the strategy's own
            selection finds over the window. On perpetual markets, how many markets: the ones it picks,
            or those its traders trade over the window.
        warnings (list[str] | Unset): What to know about the tokens or markets found, such as a selection that stopped
            at its limit.
        within_budget (bool | Unset): True when `estimated_ticks` is within `max_tick_budget`.
        within_window (bool | Unset): True when the window is within `max_window_secs`.
    """

    credits_: int | Unset = UNSET
    credits_hold: int | Unset = UNSET
    estimated_ticks: int | Unset = UNSET
    max_tick_budget: int | Unset = UNSET
    max_window_secs: int | Unset = UNSET
    mints_count: int | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    within_budget: bool | Unset = UNSET
    within_window: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credits_ = self.credits_

        credits_hold = self.credits_hold

        estimated_ticks = self.estimated_ticks

        max_tick_budget = self.max_tick_budget

        max_window_secs = self.max_window_secs

        mints_count = self.mints_count

        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings

        within_budget = self.within_budget

        within_window = self.within_window

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if credits_ is not UNSET:
            field_dict["credits"] = credits_
        if credits_hold is not UNSET:
            field_dict["credits_hold"] = credits_hold
        if estimated_ticks is not UNSET:
            field_dict["estimated_ticks"] = estimated_ticks
        if max_tick_budget is not UNSET:
            field_dict["max_tick_budget"] = max_tick_budget
        if max_window_secs is not UNSET:
            field_dict["max_window_secs"] = max_window_secs
        if mints_count is not UNSET:
            field_dict["mints_count"] = mints_count
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if within_budget is not UNSET:
            field_dict["within_budget"] = within_budget
        if within_window is not UNSET:
            field_dict["within_window"] = within_window

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        credits_ = d.pop("credits", UNSET)

        credits_hold = d.pop("credits_hold", UNSET)

        estimated_ticks = d.pop("estimated_ticks", UNSET)

        max_tick_budget = d.pop("max_tick_budget", UNSET)

        max_window_secs = d.pop("max_window_secs", UNSET)

        mints_count = d.pop("mints_count", UNSET)

        warnings = cast(list[str], d.pop("warnings", UNSET))

        within_budget = d.pop("within_budget", UNSET)

        within_window = d.pop("within_window", UNSET)

        pulsight_internal_core_usecases_backtest_backtest_estimate = cls(
            credits_=credits_,
            credits_hold=credits_hold,
            estimated_ticks=estimated_ticks,
            max_tick_budget=max_tick_budget,
            max_window_secs=max_window_secs,
            mints_count=mints_count,
            warnings=warnings,
            within_budget=within_budget,
            within_window=within_window,
        )

        pulsight_internal_core_usecases_backtest_backtest_estimate.additional_properties = d
        return pulsight_internal_core_usecases_backtest_backtest_estimate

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
