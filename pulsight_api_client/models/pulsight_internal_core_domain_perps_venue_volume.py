from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsVenueVolume")


@_attrs_define
class PulsightInternalCoreDomainPerpsVenueVolume:
    """
    Attributes:
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        volume_24h (PulsightInternalCoreDomainPerpsMoney | Unset):
    """

    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    volume_24h: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        volume_24h: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume_24h, Unset):
            volume_24h = self.volume_24h.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if venue is not UNSET:
            field_dict["venue"] = venue
        if volume_24h is not UNSET:
            field_dict["volume_24h"] = volume_24h

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        d = dict(src_dict)
        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        _volume_24h = d.pop("volume_24h", UNSET)
        volume_24h: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume_24h, Unset):
            volume_24h = UNSET
        else:
            volume_24h = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume_24h)

        pulsight_internal_core_domain_perps_venue_volume = cls(
            venue=venue,
            volume_24h=volume_24h,
        )

        pulsight_internal_core_domain_perps_venue_volume.additional_properties = d
        return pulsight_internal_core_domain_perps_venue_volume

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
