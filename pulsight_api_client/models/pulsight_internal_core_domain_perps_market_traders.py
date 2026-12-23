from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_period import (
    PulsightInternalCoreDomainPerpsPeriod,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_market_trader import (
        PulsightInternalCoreDomainPerpsMarketTrader,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsMarketTraders")


@_attrs_define
class PulsightInternalCoreDomainPerpsMarketTraders:
    """
    Attributes:
        items (list[PulsightInternalCoreDomainPerpsMarketTrader] | Unset):
        market (str | Unset):
        period (PulsightInternalCoreDomainPerpsPeriod | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    items: list[PulsightInternalCoreDomainPerpsMarketTrader] | Unset = UNSET
    market: str | Unset = UNSET
    period: PulsightInternalCoreDomainPerpsPeriod | Unset = UNSET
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

        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.value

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
        if period is not UNSET:
            field_dict["period"] = period
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_market_trader import (
            PulsightInternalCoreDomainPerpsMarketTrader,
        )

        d = dict(src_dict)
        _items = d.pop("items", UNSET)
        items: list[PulsightInternalCoreDomainPerpsMarketTrader] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = PulsightInternalCoreDomainPerpsMarketTrader.from_dict(
                    items_item_data
                )

                items.append(items_item)

        market = d.pop("market", UNSET)

        _period = d.pop("period", UNSET)
        period: PulsightInternalCoreDomainPerpsPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = PulsightInternalCoreDomainPerpsPeriod(_period)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_market_traders = cls(
            items=items,
            market=market,
            period=period,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_market_traders.additional_properties = d
        return pulsight_internal_core_domain_perps_market_traders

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
