from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCorePortsInputDatastreamStreamsUsage")


@_attrs_define
class PulsightInternalCorePortsInputDatastreamStreamsUsage:
    """
    Attributes:
        cap (int | Unset): Cap is the plan's cap on concurrent streams; 0 means the plan has no stream. Example: 3.
        open_ (int | Unset): Open is the account's streams open now across every gateway replica; null when they cannot
            be read. Example: 1.
    """

    cap: int | Unset = UNSET
    open_: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cap = self.cap

        open_ = self.open_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cap is not UNSET:
            field_dict["cap"] = cap
        if open_ is not UNSET:
            field_dict["open"] = open_

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        cap = d.pop("cap", UNSET)

        open_ = d.pop("open", UNSET)

        pulsight_internal_core_ports_input_datastream_streams_usage = cls(
            cap=cap,
            open_=open_,
        )

        pulsight_internal_core_ports_input_datastream_streams_usage.additional_properties = d
        return pulsight_internal_core_ports_input_datastream_streams_usage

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
