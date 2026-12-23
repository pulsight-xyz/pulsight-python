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
    from ..models.pulsight_internal_core_domain_perps_funding_hour import (
        PulsightInternalCoreDomainPerpsFundingHour,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsFundingHistory")


@_attrs_define
class PulsightInternalCoreDomainPerpsFundingHistory:
    """
    Attributes:
        items (list[PulsightInternalCoreDomainPerpsFundingHour] | Unset):
        market (str | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    items: list[PulsightInternalCoreDomainPerpsFundingHour] | Unset = UNSET
    market: str | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        market = self.market

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if items is not UNSET:
            field_dict["items"] = items
        if market is not UNSET:
            field_dict["market"] = market
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_funding_hour import (
            PulsightInternalCoreDomainPerpsFundingHour,
        )

        d = dict(src_dict)
        _items = d.pop("items", UNSET)
        items: list[PulsightInternalCoreDomainPerpsFundingHour] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = PulsightInternalCoreDomainPerpsFundingHour.from_dict(
                    items_item_data
                )

                items.append(items_item)

        market = d.pop("market", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_funding_history = cls(
            items=items,
            market=market,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_funding_history.additional_properties = d
        return pulsight_internal_core_domain_perps_funding_history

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
