from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCorePortsInputStreamMultipliers")


@_attrs_define
class PulsightInternalCorePortsInputStreamMultipliers:
    """
    Attributes:
        bulk (float | Unset): Bulk is the multiplier of the bulk rooms, which deliver every matching event. Example: 1.
        conflated (float | Unset): Conflated is the multiplier of the conflated rooms, which deliver the latest state.
            Example: 3.
        discovery (float | Unset): Discovery is the multiplier of the discovery rooms, which deliver new tokens, pools
            and other finds. Example: 10.
    """

    bulk: float | Unset = UNSET
    conflated: float | Unset = UNSET
    discovery: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bulk = self.bulk

        conflated = self.conflated

        discovery = self.discovery

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bulk is not UNSET:
            field_dict["bulk"] = bulk
        if conflated is not UNSET:
            field_dict["conflated"] = conflated
        if discovery is not UNSET:
            field_dict["discovery"] = discovery

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        bulk = d.pop("bulk", UNSET)

        conflated = d.pop("conflated", UNSET)

        discovery = d.pop("discovery", UNSET)

        pulsight_internal_core_ports_input_stream_multipliers = cls(
            bulk=bulk,
            conflated=conflated,
            discovery=discovery,
        )

        pulsight_internal_core_ports_input_stream_multipliers.additional_properties = d
        return pulsight_internal_core_ports_input_stream_multipliers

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
