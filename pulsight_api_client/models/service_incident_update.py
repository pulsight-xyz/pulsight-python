from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.service_incident_update_status import ServiceIncidentUpdateStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceIncidentUpdate")


@_attrs_define
class ServiceIncidentUpdate:
    """
    Attributes:
        created_at (str | Unset): CreatedAt is when it was posted.
        message (str | Unset): Message is the update's text.
        status (ServiceIncidentUpdateStatus | Unset): Status is the status the update moved the incident to.
    """

    created_at: str | Unset = UNSET
    message: str | Unset = UNSET
    status: ServiceIncidentUpdateStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        message = self.message

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if message is not UNSET:
            field_dict["message"] = message
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        message = d.pop("message", UNSET)

        _status = d.pop("status", UNSET)
        status: ServiceIncidentUpdateStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ServiceIncidentUpdateStatus(_status)

        service_incident_update = cls(
            created_at=created_at,
            message=message,
            status=status,
        )

        service_incident_update.additional_properties = d
        return service_incident_update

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
