from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_price_kind import (
    PulsightInternalCoreDomainPerpsPriceKind,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_candle import (
        PulsightInternalCoreDomainPerpsCandle,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsCandlePage")


@_attrs_define
class PulsightInternalCoreDomainPerpsCandlePage:
    """
    Attributes:
        at_start (bool | Unset): True when nothing older is stored.
        interval (str | Unset):
        items (list[PulsightInternalCoreDomainPerpsCandle] | Unset):
        market (str | Unset):
        price (PulsightInternalCoreDomainPerpsPriceKind | Unset):
        price_venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    at_start: bool | Unset = UNSET
    interval: str | Unset = UNSET
    items: list[PulsightInternalCoreDomainPerpsCandle] | Unset = UNSET
    market: str | Unset = UNSET
    price: PulsightInternalCoreDomainPerpsPriceKind | Unset = UNSET
    price_venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at_start = self.at_start

        interval = self.interval

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        market = self.market

        price: str | Unset = UNSET
        if not isinstance(self.price, Unset):
            price = self.price.value

        price_venue: str | Unset = UNSET
        if not isinstance(self.price_venue, Unset):
            price_venue = self.price_venue.value

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at_start is not UNSET:
            field_dict["at_start"] = at_start
        if interval is not UNSET:
            field_dict["interval"] = interval
        if items is not UNSET:
            field_dict["items"] = items
        if market is not UNSET:
            field_dict["market"] = market
        if price is not UNSET:
            field_dict["price"] = price
        if price_venue is not UNSET:
            field_dict["price_venue"] = price_venue
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_candle import (
            PulsightInternalCoreDomainPerpsCandle,
        )

        d = dict(src_dict)
        at_start = d.pop("at_start", UNSET)

        interval = d.pop("interval", UNSET)

        _items = d.pop("items", UNSET)
        items: list[PulsightInternalCoreDomainPerpsCandle] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = PulsightInternalCoreDomainPerpsCandle.from_dict(
                    items_item_data
                )

                items.append(items_item)

        market = d.pop("market", UNSET)

        _price = d.pop("price", UNSET)
        price: PulsightInternalCoreDomainPerpsPriceKind | Unset
        if isinstance(_price, Unset):
            price = UNSET
        else:
            price = PulsightInternalCoreDomainPerpsPriceKind(_price)

        _price_venue = d.pop("price_venue", UNSET)
        price_venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_price_venue, Unset):
            price_venue = UNSET
        else:
            price_venue = PulsightInternalCoreDomainPerpsVenue(_price_venue)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_candle_page = cls(
            at_start=at_start,
            interval=interval,
            items=items,
            market=market,
            price=price,
            price_venue=price_venue,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_candle_page.additional_properties = d
        return pulsight_internal_core_domain_perps_candle_page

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
