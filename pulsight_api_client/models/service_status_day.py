from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.service_status_day_state import ServiceStatusDayState
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceStatusDay")


@_attrs_define
class ServiceStatusDay:
    """
    Attributes:
        date (str | Unset): Date is the UTC date, YYYY-MM-DD.
        degraded_minutes (int | Unset): DegradedMinutes counts the minutes checked degraded.
        outage_minutes (int | Unset): OutageMinutes counts the minutes checked in outage.
        state (ServiceStatusDayState | Unset): State colours the day: outage from 10 minutes of outage, degraded from 5
            minutes of either, no_data without checks.
        uptime (float | Unset): Uptime is the percentage of the day's checked minutes not in outage; null without any.
    """

    date: str | Unset = UNSET
    degraded_minutes: int | Unset = UNSET
    outage_minutes: int | Unset = UNSET
    state: ServiceStatusDayState | Unset = UNSET
    uptime: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date = self.date

        degraded_minutes = self.degraded_minutes

        outage_minutes = self.outage_minutes

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        uptime = self.uptime

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if date is not UNSET:
            field_dict["date"] = date
        if degraded_minutes is not UNSET:
            field_dict["degraded_minutes"] = degraded_minutes
        if outage_minutes is not UNSET:
            field_dict["outage_minutes"] = outage_minutes
        if state is not UNSET:
            field_dict["state"] = state
        if uptime is not UNSET:
            field_dict["uptime"] = uptime

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = d.pop("date", UNSET)

        degraded_minutes = d.pop("degraded_minutes", UNSET)

        outage_minutes = d.pop("outage_minutes", UNSET)

        _state = d.pop("state", UNSET)
        state: ServiceStatusDayState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ServiceStatusDayState(_state)

        uptime = d.pop("uptime", UNSET)

        service_status_day = cls(
            date=date,
            degraded_minutes=degraded_minutes,
            outage_minutes=outage_minutes,
            state=state,
            uptime=uptime,
        )

        service_status_day.additional_properties = d
        return service_status_day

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
