from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.service_incident_impact import ServiceIncidentImpact
from ..models.service_incident_status import ServiceIncidentStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_incident_update import ServiceIncidentUpdate


T = TypeVar("T", bound="ServiceIncident")


@_attrs_define
class ServiceIncident:
    """
    Attributes:
        id (str | Unset): ID identifies the incident.
        impact (ServiceIncidentImpact | Unset): Impact is how badly the named services are affected while the incident
            is open.
        resolved_at (str | Unset): ResolvedAt is when it was resolved; null while open.
        services (list[str] | Unset): Services are the keys of the services affected.
        started_at (str | Unset): StartedAt is when the incident was opened.
        status (ServiceIncidentStatus | Unset): Status is where the incident stands.
        title (str | Unset): Title names the incident.
        updates (list[ServiceIncidentUpdate] | Unset): Updates are the incident's messages, newest first.
    """

    id: str | Unset = UNSET
    impact: ServiceIncidentImpact | Unset = UNSET
    resolved_at: str | Unset = UNSET
    services: list[str] | Unset = UNSET
    started_at: str | Unset = UNSET
    status: ServiceIncidentStatus | Unset = UNSET
    title: str | Unset = UNSET
    updates: list[ServiceIncidentUpdate] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        impact: str | Unset = UNSET
        if not isinstance(self.impact, Unset):
            impact = self.impact.value

        resolved_at = self.resolved_at

        services: list[str] | Unset = UNSET
        if not isinstance(self.services, Unset):
            services = self.services

        started_at = self.started_at

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        title = self.title

        updates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.updates, Unset):
            updates = []
            for updates_item_data in self.updates:
                updates_item = updates_item_data.to_dict()
                updates.append(updates_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if impact is not UNSET:
            field_dict["impact"] = impact
        if resolved_at is not UNSET:
            field_dict["resolved_at"] = resolved_at
        if services is not UNSET:
            field_dict["services"] = services
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if status is not UNSET:
            field_dict["status"] = status
        if title is not UNSET:
            field_dict["title"] = title
        if updates is not UNSET:
            field_dict["updates"] = updates

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.service_incident_update import ServiceIncidentUpdate

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _impact = d.pop("impact", UNSET)
        impact: ServiceIncidentImpact | Unset
        if isinstance(_impact, Unset):
            impact = UNSET
        else:
            impact = ServiceIncidentImpact(_impact)

        resolved_at = d.pop("resolved_at", UNSET)

        services = cast(list[str], d.pop("services", UNSET))

        started_at = d.pop("started_at", UNSET)

        _status = d.pop("status", UNSET)
        status: ServiceIncidentStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ServiceIncidentStatus(_status)

        title = d.pop("title", UNSET)

        _updates = d.pop("updates", UNSET)
        updates: list[ServiceIncidentUpdate] | Unset = UNSET
        if _updates is not UNSET:
            updates = []
            for updates_item_data in _updates:
                updates_item = ServiceIncidentUpdate.from_dict(updates_item_data)

                updates.append(updates_item)

        service_incident = cls(
            id=id,
            impact=impact,
            resolved_at=resolved_at,
            services=services,
            started_at=started_at,
            status=status,
            title=title,
            updates=updates,
        )

        service_incident.additional_properties = d
        return service_incident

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
