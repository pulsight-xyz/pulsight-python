from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_ports_input_datastream_usage_mode import (
    PulsightInternalCorePortsInputDatastreamUsageMode,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_ports_input_datastream_classes_usage import (
        PulsightInternalCorePortsInputDatastreamClassesUsage,
    )
    from ..models.pulsight_internal_core_ports_input_datastream_credits_usage import (
        PulsightInternalCorePortsInputDatastreamCreditsUsage,
    )
    from ..models.pulsight_internal_core_ports_input_datastream_streams_usage import (
        PulsightInternalCorePortsInputDatastreamStreamsUsage,
    )


T = TypeVar("T", bound="PulsightInternalCorePortsInputDatastreamUsage")


@_attrs_define
class PulsightInternalCorePortsInputDatastreamUsage:
    """
    Attributes:
        classes (PulsightInternalCorePortsInputDatastreamClassesUsage | Unset):
        credits_ (PulsightInternalCorePortsInputDatastreamCreditsUsage | Unset):
        mode (PulsightInternalCorePortsInputDatastreamUsageMode | Unset): Mode is the metering mode the streams run
            under: off counts nothing, shadow counts and debits nothing, enforce debits the credits. Example: shadow.
        month (str | Unset): Month is the first instant of the UTC month the figures cover.
        month_bytes (int | Unset): MonthBytes is the month's unweighted bytes over every class: the figure the monthly
            cap counts, and the month_bytes a stream's usage message reports. Example: 1500000.
        monthly_cap_bytes (int | Unset): MonthlyCapBytes is the plan's monthly data cap in bytes; null when the plan has
            none. Example: 100000000.
        monthly_cap_left_bytes (int | Unset): MonthlyCapLeftBytes is what is left of the monthly data cap in bytes, 0
            once it is reached; null when the plan has none. Example: 98500000.
        streams (PulsightInternalCorePortsInputDatastreamStreamsUsage | Unset):
        weighted_total (int | Unset): WeightedTotal is the sum of the classes' weighted bytes. Example: 3500000.
    """

    classes: PulsightInternalCorePortsInputDatastreamClassesUsage | Unset = UNSET
    credits_: PulsightInternalCorePortsInputDatastreamCreditsUsage | Unset = UNSET
    mode: PulsightInternalCorePortsInputDatastreamUsageMode | Unset = UNSET
    month: str | Unset = UNSET
    month_bytes: int | Unset = UNSET
    monthly_cap_bytes: int | Unset = UNSET
    monthly_cap_left_bytes: int | Unset = UNSET
    streams: PulsightInternalCorePortsInputDatastreamStreamsUsage | Unset = UNSET
    weighted_total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        classes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.classes, Unset):
            classes = self.classes.to_dict()

        credits_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credits_, Unset):
            credits_ = self.credits_.to_dict()

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        month = self.month

        month_bytes = self.month_bytes

        monthly_cap_bytes = self.monthly_cap_bytes

        monthly_cap_left_bytes = self.monthly_cap_left_bytes

        streams: dict[str, Any] | Unset = UNSET
        if not isinstance(self.streams, Unset):
            streams = self.streams.to_dict()

        weighted_total = self.weighted_total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if classes is not UNSET:
            field_dict["classes"] = classes
        if credits_ is not UNSET:
            field_dict["credits"] = credits_
        if mode is not UNSET:
            field_dict["mode"] = mode
        if month is not UNSET:
            field_dict["month"] = month
        if month_bytes is not UNSET:
            field_dict["month_bytes"] = month_bytes
        if monthly_cap_bytes is not UNSET:
            field_dict["monthly_cap_bytes"] = monthly_cap_bytes
        if monthly_cap_left_bytes is not UNSET:
            field_dict["monthly_cap_left_bytes"] = monthly_cap_left_bytes
        if streams is not UNSET:
            field_dict["streams"] = streams
        if weighted_total is not UNSET:
            field_dict["weighted_total"] = weighted_total

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_ports_input_datastream_classes_usage import (
            PulsightInternalCorePortsInputDatastreamClassesUsage,
        )
        from ..models.pulsight_internal_core_ports_input_datastream_credits_usage import (
            PulsightInternalCorePortsInputDatastreamCreditsUsage,
        )
        from ..models.pulsight_internal_core_ports_input_datastream_streams_usage import (
            PulsightInternalCorePortsInputDatastreamStreamsUsage,
        )

        d = dict(src_dict)
        _classes = d.pop("classes", UNSET)
        classes: PulsightInternalCorePortsInputDatastreamClassesUsage | Unset
        if isinstance(_classes, Unset):
            classes = UNSET
        else:
            classes = PulsightInternalCorePortsInputDatastreamClassesUsage.from_dict(
                _classes
            )

        _credits_ = d.pop("credits", UNSET)
        credits_: PulsightInternalCorePortsInputDatastreamCreditsUsage | Unset
        if isinstance(_credits_, Unset):
            credits_ = UNSET
        else:
            credits_ = PulsightInternalCorePortsInputDatastreamCreditsUsage.from_dict(
                _credits_
            )

        _mode = d.pop("mode", UNSET)
        mode: PulsightInternalCorePortsInputDatastreamUsageMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = PulsightInternalCorePortsInputDatastreamUsageMode(_mode)

        month = d.pop("month", UNSET)

        month_bytes = d.pop("month_bytes", UNSET)

        monthly_cap_bytes = d.pop("monthly_cap_bytes", UNSET)

        monthly_cap_left_bytes = d.pop("monthly_cap_left_bytes", UNSET)

        _streams = d.pop("streams", UNSET)
        streams: PulsightInternalCorePortsInputDatastreamStreamsUsage | Unset
        if isinstance(_streams, Unset):
            streams = UNSET
        else:
            streams = PulsightInternalCorePortsInputDatastreamStreamsUsage.from_dict(
                _streams
            )

        weighted_total = d.pop("weighted_total", UNSET)

        pulsight_internal_core_ports_input_datastream_usage = cls(
            classes=classes,
            credits_=credits_,
            mode=mode,
            month=month,
            month_bytes=month_bytes,
            monthly_cap_bytes=monthly_cap_bytes,
            monthly_cap_left_bytes=monthly_cap_left_bytes,
            streams=streams,
            weighted_total=weighted_total,
        )

        pulsight_internal_core_ports_input_datastream_usage.additional_properties = d
        return pulsight_internal_core_ports_input_datastream_usage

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
