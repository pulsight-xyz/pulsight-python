from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_ports_input_datastream_class_usage import (
        PulsightInternalCorePortsInputDatastreamClassUsage,
    )


T = TypeVar("T", bound="PulsightInternalCorePortsInputDatastreamClassesUsage")


@_attrs_define
class PulsightInternalCorePortsInputDatastreamClassesUsage:
    """
    Attributes:
        bulk (PulsightInternalCorePortsInputDatastreamClassUsage | Unset):
        conflated (PulsightInternalCorePortsInputDatastreamClassUsage | Unset):
        discovery (PulsightInternalCorePortsInputDatastreamClassUsage | Unset):
    """

    bulk: PulsightInternalCorePortsInputDatastreamClassUsage | Unset = UNSET
    conflated: PulsightInternalCorePortsInputDatastreamClassUsage | Unset = UNSET
    discovery: PulsightInternalCorePortsInputDatastreamClassUsage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bulk: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bulk, Unset):
            bulk = self.bulk.to_dict()

        conflated: dict[str, Any] | Unset = UNSET
        if not isinstance(self.conflated, Unset):
            conflated = self.conflated.to_dict()

        discovery: dict[str, Any] | Unset = UNSET
        if not isinstance(self.discovery, Unset):
            discovery = self.discovery.to_dict()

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
        from ..models.pulsight_internal_core_ports_input_datastream_class_usage import (
            PulsightInternalCorePortsInputDatastreamClassUsage,
        )

        d = dict(src_dict)
        _bulk = d.pop("bulk", UNSET)
        bulk: PulsightInternalCorePortsInputDatastreamClassUsage | Unset
        if isinstance(_bulk, Unset):
            bulk = UNSET
        else:
            bulk = PulsightInternalCorePortsInputDatastreamClassUsage.from_dict(_bulk)

        _conflated = d.pop("conflated", UNSET)
        conflated: PulsightInternalCorePortsInputDatastreamClassUsage | Unset
        if isinstance(_conflated, Unset):
            conflated = UNSET
        else:
            conflated = PulsightInternalCorePortsInputDatastreamClassUsage.from_dict(
                _conflated
            )

        _discovery = d.pop("discovery", UNSET)
        discovery: PulsightInternalCorePortsInputDatastreamClassUsage | Unset
        if isinstance(_discovery, Unset):
            discovery = UNSET
        else:
            discovery = PulsightInternalCorePortsInputDatastreamClassUsage.from_dict(
                _discovery
            )

        pulsight_internal_core_ports_input_datastream_classes_usage = cls(
            bulk=bulk,
            conflated=conflated,
            discovery=discovery,
        )

        pulsight_internal_core_ports_input_datastream_classes_usage.additional_properties = d
        return pulsight_internal_core_ports_input_datastream_classes_usage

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
