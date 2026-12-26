from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestRunResult")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestRunResult:
    """
    Attributes:
        curve (list[float] | Unset): What the run was worth over its period: 60 values at regular times. Absent when it
            did not trade.
        losses (int | Unset):
        max_drawdown (float | Unset): The largest fall from a high.
        pnl (float | Unset):
        roi_pct (float | Unset):
        tokens_traded (int | Unset): How many tokens it traded. Absent on perpetual markets.
        trades (int | Unset): Every fill, buys included. On perpetual markets, the positions it closed.
        wins (int | Unset):
    """

    curve: list[float] | Unset = UNSET
    losses: int | Unset = UNSET
    max_drawdown: float | Unset = UNSET
    pnl: float | Unset = UNSET
    roi_pct: float | Unset = UNSET
    tokens_traded: int | Unset = UNSET
    trades: int | Unset = UNSET
    wins: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        curve: list[float] | Unset = UNSET
        if not isinstance(self.curve, Unset):
            curve = self.curve

        losses = self.losses

        max_drawdown = self.max_drawdown

        pnl = self.pnl

        roi_pct = self.roi_pct

        tokens_traded = self.tokens_traded

        trades = self.trades

        wins = self.wins

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if curve is not UNSET:
            field_dict["curve"] = curve
        if losses is not UNSET:
            field_dict["losses"] = losses
        if max_drawdown is not UNSET:
            field_dict["max_drawdown"] = max_drawdown
        if pnl is not UNSET:
            field_dict["pnl"] = pnl
        if roi_pct is not UNSET:
            field_dict["roi_pct"] = roi_pct
        if tokens_traded is not UNSET:
            field_dict["tokens_traded"] = tokens_traded
        if trades is not UNSET:
            field_dict["trades"] = trades
        if wins is not UNSET:
            field_dict["wins"] = wins

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        curve = cast(list[float], d.pop("curve", UNSET))

        losses = d.pop("losses", UNSET)

        max_drawdown = d.pop("max_drawdown", UNSET)

        pnl = d.pop("pnl", UNSET)

        roi_pct = d.pop("roi_pct", UNSET)

        tokens_traded = d.pop("tokens_traded", UNSET)

        trades = d.pop("trades", UNSET)

        wins = d.pop("wins", UNSET)

        pulsight_internal_core_usecases_backtest_run_result = cls(
            curve=curve,
            losses=losses,
            max_drawdown=max_drawdown,
            pnl=pnl,
            roi_pct=roi_pct,
            tokens_traded=tokens_traded,
            trades=trades,
            wins=wins,
        )

        pulsight_internal_core_usecases_backtest_run_result.additional_properties = d
        return pulsight_internal_core_usecases_backtest_run_result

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
