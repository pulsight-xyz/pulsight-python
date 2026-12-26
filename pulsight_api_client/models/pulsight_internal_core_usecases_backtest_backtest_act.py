from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_usecases_backtest_backtest_act_kind import (
    PulsightInternalCoreUsecasesBacktestBacktestActKind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_usecases_backtest_order_rule import (
        PulsightInternalCoreUsecasesBacktestOrderRule,
    )


T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestBacktestAct")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestBacktestAct:
    """
    Attributes:
        act (PulsightInternalCoreUsecasesBacktestBacktestActKind | Unset):
        mint (str | Unset): The token whose rule acted.
        rule (PulsightInternalCoreUsecasesBacktestOrderRule | Unset):
        sells_first (bool | Unset): Whether a stop sold every open position first.
        text (str | Unset): The message of an alert.
        ts (int | Unset): When it happened, in epoch seconds.
        until (int | Unset): The end of a pause, in epoch seconds.
    """

    act: PulsightInternalCoreUsecasesBacktestBacktestActKind | Unset = UNSET
    mint: str | Unset = UNSET
    rule: PulsightInternalCoreUsecasesBacktestOrderRule | Unset = UNSET
    sells_first: bool | Unset = UNSET
    text: str | Unset = UNSET
    ts: int | Unset = UNSET
    until: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        act: str | Unset = UNSET
        if not isinstance(self.act, Unset):
            act = self.act.value

        mint = self.mint

        rule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rule, Unset):
            rule = self.rule.to_dict()

        sells_first = self.sells_first

        text = self.text

        ts = self.ts

        until = self.until

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if act is not UNSET:
            field_dict["act"] = act
        if mint is not UNSET:
            field_dict["mint"] = mint
        if rule is not UNSET:
            field_dict["rule"] = rule
        if sells_first is not UNSET:
            field_dict["sells_first"] = sells_first
        if text is not UNSET:
            field_dict["text"] = text
        if ts is not UNSET:
            field_dict["ts"] = ts
        if until is not UNSET:
            field_dict["until"] = until

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_usecases_backtest_order_rule import (
            PulsightInternalCoreUsecasesBacktestOrderRule,
        )

        d = dict(src_dict)
        _act = d.pop("act", UNSET)
        act: PulsightInternalCoreUsecasesBacktestBacktestActKind | Unset
        if isinstance(_act, Unset):
            act = UNSET
        else:
            act = PulsightInternalCoreUsecasesBacktestBacktestActKind(_act)

        mint = d.pop("mint", UNSET)

        _rule = d.pop("rule", UNSET)
        rule: PulsightInternalCoreUsecasesBacktestOrderRule | Unset
        if isinstance(_rule, Unset):
            rule = UNSET
        else:
            rule = PulsightInternalCoreUsecasesBacktestOrderRule.from_dict(_rule)

        sells_first = d.pop("sells_first", UNSET)

        text = d.pop("text", UNSET)

        ts = d.pop("ts", UNSET)

        until = d.pop("until", UNSET)

        pulsight_internal_core_usecases_backtest_backtest_act = cls(
            act=act,
            mint=mint,
            rule=rule,
            sells_first=sells_first,
            text=text,
            ts=ts,
            until=until,
        )

        pulsight_internal_core_usecases_backtest_backtest_act.additional_properties = d
        return pulsight_internal_core_usecases_backtest_backtest_act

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
