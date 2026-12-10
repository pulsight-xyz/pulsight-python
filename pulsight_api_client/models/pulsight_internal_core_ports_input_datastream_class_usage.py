from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCorePortsInputDatastreamClassUsage")


@_attrs_define
class PulsightInternalCorePortsInputDatastreamClassUsage:
    """
    Attributes:
        bytes_ (int | Unset): Bytes is the uncompressed event bytes the class's rooms carried, before its multiplier.
            Example: 1000000.
        multiplier (float | Unset): Multiplier is the class's multiplier in force now, the figure the class's bytes are
            weighted by before they are charged; null while the stream settings cannot be read. Example: 10.
        weighted (int | Unset): Weighted is the bytes times the class's multiplier when they were metered, rounded down.
            Example: 3000000.
    """

    bytes_: int | Unset = UNSET
    multiplier: float | Unset = UNSET
    weighted: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        multiplier = self.multiplier

        weighted = self.weighted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bytes_ is not UNSET:
            field_dict["bytes"] = bytes_
        if multiplier is not UNSET:
            field_dict["multiplier"] = multiplier
        if weighted is not UNSET:
            field_dict["weighted"] = weighted

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        bytes_ = d.pop("bytes", UNSET)

        multiplier = d.pop("multiplier", UNSET)

        weighted = d.pop("weighted", UNSET)

        pulsight_internal_core_ports_input_datastream_class_usage = cls(
            bytes_=bytes_,
            multiplier=multiplier,
            weighted=weighted,
        )

        pulsight_internal_core_ports_input_datastream_class_usage.additional_properties = d
        return pulsight_internal_core_ports_input_datastream_class_usage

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
