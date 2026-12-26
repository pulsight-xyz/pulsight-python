from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_usecases_backtest_rule_reading import (
        PulsightInternalCoreUsecasesBacktestRuleReading,
    )


T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestRuleCause")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestRuleCause:
    """
    Attributes:
        node (str | Unset): The id of the condition, in the same graph.
        read (PulsightInternalCoreUsecasesBacktestRuleReading | Unset):
        trader (str | Unset): The trader who acted. Present when the condition follows several traders.
    """

    node: str | Unset = UNSET
    read: PulsightInternalCoreUsecasesBacktestRuleReading | Unset = UNSET
    trader: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        node = self.node

        read: dict[str, Any] | Unset = UNSET
        if not isinstance(self.read, Unset):
            read = self.read.to_dict()

        trader = self.trader

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if node is not UNSET:
            field_dict["node"] = node
        if read is not UNSET:
            field_dict["read"] = read
        if trader is not UNSET:
            field_dict["trader"] = trader

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_usecases_backtest_rule_reading import (
            PulsightInternalCoreUsecasesBacktestRuleReading,
        )

        d = dict(src_dict)
        node = d.pop("node", UNSET)

        _read = d.pop("read", UNSET)
        read: PulsightInternalCoreUsecasesBacktestRuleReading | Unset
        if isinstance(_read, Unset):
            read = UNSET
        else:
            read = PulsightInternalCoreUsecasesBacktestRuleReading.from_dict(_read)

        trader = d.pop("trader", UNSET)

        pulsight_internal_core_usecases_backtest_rule_cause = cls(
            node=node,
            read=read,
            trader=trader,
        )

        pulsight_internal_core_usecases_backtest_rule_cause.additional_properties = d
        return pulsight_internal_core_usecases_backtest_rule_cause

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
