from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorLegsExportCatalog")


@_attrs_define
class PulsightInternalCoreDomainAggregatorLegsExportCatalog:
    """
    Attributes:
        days (list[str] | Unset): The UTC days you can download, newest first (YYYY-MM-DD).
        facts (list[str] | Unset): The token facts files of each day.
        insiders_since_ms (int | Unset): When Pulsight found its first insider, in unix milliseconds, 0 before that. No
            insider is
            known before it.
        ledger_start_ms (int | Unset): The time of the oldest swap Pulsight holds, in unix milliseconds, 0 when it holds
            none. A
            pool's swaps before it are unknown.
        parts (int | Unset): How many parts each day is split into. A pool is always in part `pool_id % parts`. Example:
            16.
    """

    days: list[str] | Unset = UNSET
    facts: list[str] | Unset = UNSET
    insiders_since_ms: int | Unset = UNSET
    ledger_start_ms: int | Unset = UNSET
    parts: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        days: list[str] | Unset = UNSET
        if not isinstance(self.days, Unset):
            days = self.days

        facts: list[str] | Unset = UNSET
        if not isinstance(self.facts, Unset):
            facts = self.facts

        insiders_since_ms = self.insiders_since_ms

        ledger_start_ms = self.ledger_start_ms

        parts = self.parts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if days is not UNSET:
            field_dict["days"] = days
        if facts is not UNSET:
            field_dict["facts"] = facts
        if insiders_since_ms is not UNSET:
            field_dict["insiders_since_ms"] = insiders_since_ms
        if ledger_start_ms is not UNSET:
            field_dict["ledger_start_ms"] = ledger_start_ms
        if parts is not UNSET:
            field_dict["parts"] = parts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        days = cast(list[str], d.pop("days", UNSET))

        facts = cast(list[str], d.pop("facts", UNSET))

        insiders_since_ms = d.pop("insiders_since_ms", UNSET)

        ledger_start_ms = d.pop("ledger_start_ms", UNSET)

        parts = d.pop("parts", UNSET)

        pulsight_internal_core_domain_aggregator_legs_export_catalog = cls(
            days=days,
            facts=facts,
            insiders_since_ms=insiders_since_ms,
            ledger_start_ms=ledger_start_ms,
            parts=parts,
        )

        pulsight_internal_core_domain_aggregator_legs_export_catalog.additional_properties = d
        return pulsight_internal_core_domain_aggregator_legs_export_catalog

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
