from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorClauseFigure")


@_attrs_define
class PulsightInternalCoreDomainAggregatorClauseFigure:
    """
    Attributes:
        value (float | Unset): Value is null when the wallet has no such measure.
        value_usd (float | Unset): ValueUsd is the same figure read in USD (micro-USD for money), present
            only where the currency changes it.
    """

    value: float | Unset = UNSET
    value_usd: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        value_usd = self.value_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if value is not UNSET:
            field_dict["value"] = value
        if value_usd is not UNSET:
            field_dict["value_usd"] = value_usd

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        value = d.pop("value", UNSET)

        value_usd = d.pop("value_usd", UNSET)

        pulsight_internal_core_domain_aggregator_clause_figure = cls(
            value=value,
            value_usd=value_usd,
        )

        pulsight_internal_core_domain_aggregator_clause_figure.additional_properties = d
        return pulsight_internal_core_domain_aggregator_clause_figure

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
