from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_usecases_backtest_rule_cause import (
        PulsightInternalCoreUsecasesBacktestRuleCause,
    )


T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestOrderRule")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestOrderRule:
    """
    Attributes:
        because (list[PulsightInternalCoreUsecasesBacktestRuleCause] | Unset): The conditions that made it act, each
            with what it read. On a refused order, the conditions that
            were met.
        graph (str | Unset): The graph of the block, such as `entry` or `exit`.
        node (str | Unset): The id of the block in that graph.
    """

    because: list[PulsightInternalCoreUsecasesBacktestRuleCause] | Unset = UNSET
    graph: str | Unset = UNSET
    node: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        because: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.because, Unset):
            because = []
            for because_item_data in self.because:
                because_item = because_item_data.to_dict()
                because.append(because_item)

        graph = self.graph

        node = self.node

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if because is not UNSET:
            field_dict["because"] = because
        if graph is not UNSET:
            field_dict["graph"] = graph
        if node is not UNSET:
            field_dict["node"] = node

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_usecases_backtest_rule_cause import (
            PulsightInternalCoreUsecasesBacktestRuleCause,
        )

        d = dict(src_dict)
        _because = d.pop("because", UNSET)
        because: list[PulsightInternalCoreUsecasesBacktestRuleCause] | Unset = UNSET
        if _because is not UNSET:
            because = []
            for because_item_data in _because:
                because_item = PulsightInternalCoreUsecasesBacktestRuleCause.from_dict(
                    because_item_data
                )

                because.append(because_item)

        graph = d.pop("graph", UNSET)

        node = d.pop("node", UNSET)

        pulsight_internal_core_usecases_backtest_order_rule = cls(
            because=because,
            graph=graph,
            node=node,
        )

        pulsight_internal_core_usecases_backtest_order_rule.additional_properties = d
        return pulsight_internal_core_usecases_backtest_order_rule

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
