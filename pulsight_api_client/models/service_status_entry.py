from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.service_status_entry_key import ServiceStatusEntryKey
from ..models.service_status_entry_state import ServiceStatusEntryState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_status_day import ServiceStatusDay


T = TypeVar("T", bound="ServiceStatusEntry")


@_attrs_define
class ServiceStatusEntry:
    """
    Attributes:
        days (list[ServiceStatusDay] | Unset): Days is the history, oldest first, one day per UTC date; empty while the
            history is unreadable.
        key (ServiceStatusEntryKey | Unset): Key identifies the service.
        name (str | Unset): Name is the service's public name.
        state (ServiceStatusEntryState | Unset): State is the service's state now, an open incident naming it included.
        uptime (float | Unset): Uptime is the percentage of checked minutes not in outage over the history window; null
            without any.
    """

    days: list[ServiceStatusDay] | Unset = UNSET
    key: ServiceStatusEntryKey | Unset = UNSET
    name: str | Unset = UNSET
    state: ServiceStatusEntryState | Unset = UNSET
    uptime: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        days: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.days, Unset):
            days = []
            for days_item_data in self.days:
                days_item = days_item_data.to_dict()
                days.append(days_item)

        key: str | Unset = UNSET
        if not isinstance(self.key, Unset):
            key = self.key.value

        name = self.name

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        uptime = self.uptime

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if days is not UNSET:
            field_dict["days"] = days
        if key is not UNSET:
            field_dict["key"] = key
        if name is not UNSET:
            field_dict["name"] = name
        if state is not UNSET:
            field_dict["state"] = state
        if uptime is not UNSET:
            field_dict["uptime"] = uptime

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.service_status_day import ServiceStatusDay

        d = dict(src_dict)
        _days = d.pop("days", UNSET)
        days: list[ServiceStatusDay] | Unset = UNSET
        if _days is not UNSET:
            days = []
            for days_item_data in _days:
                days_item = ServiceStatusDay.from_dict(days_item_data)

                days.append(days_item)

        _key = d.pop("key", UNSET)
        key: ServiceStatusEntryKey | Unset
        if isinstance(_key, Unset):
            key = UNSET
        else:
            key = ServiceStatusEntryKey(_key)

        name = d.pop("name", UNSET)

        _state = d.pop("state", UNSET)
        state: ServiceStatusEntryState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = ServiceStatusEntryState(_state)

        uptime = d.pop("uptime", UNSET)

        service_status_entry = cls(
            days=days,
            key=key,
            name=name,
            state=state,
            uptime=uptime,
        )

        service_status_entry.additional_properties = d
        return service_status_entry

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
