from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_class import (
    PulsightInternalCoreDomainPerpsClass,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsTradedMarket")


@_attrs_define
class PulsightInternalCoreDomainPerpsTradedMarket:
    """
    Attributes:
        class_ (PulsightInternalCoreDomainPerpsClass | Unset):
        closed (int | Unset):
        market (str | Unset):
        name (str | Unset):
        net (PulsightInternalCoreDomainPerpsMoney | Unset):
        open_ (int | Unset): Positions the wallets have open on it now.
        traders (list[str] | Unset): The wallets that traded it over the period or hold it now, the largest volume
            first.
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        volume (PulsightInternalCoreDomainPerpsMoney | Unset):
    """

    class_: PulsightInternalCoreDomainPerpsClass | Unset = UNSET
    closed: int | Unset = UNSET
    market: str | Unset = UNSET
    name: str | Unset = UNSET
    net: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    open_: int | Unset = UNSET
    traders: list[str] | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    volume: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        class_: str | Unset = UNSET
        if not isinstance(self.class_, Unset):
            class_ = self.class_.value

        closed = self.closed

        market = self.market

        name = self.name

        net: dict[str, Any] | Unset = UNSET
        if not isinstance(self.net, Unset):
            net = self.net.to_dict()

        open_ = self.open_

        traders: list[str] | Unset = UNSET
        if not isinstance(self.traders, Unset):
            traders = self.traders

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        volume: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume, Unset):
            volume = self.volume.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if class_ is not UNSET:
            field_dict["class"] = class_
        if closed is not UNSET:
            field_dict["closed"] = closed
        if market is not UNSET:
            field_dict["market"] = market
        if name is not UNSET:
            field_dict["name"] = name
        if net is not UNSET:
            field_dict["net"] = net
        if open_ is not UNSET:
            field_dict["open"] = open_
        if traders is not UNSET:
            field_dict["traders"] = traders
        if venue is not UNSET:
            field_dict["venue"] = venue
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        d = dict(src_dict)
        _class_ = d.pop("class", UNSET)
        class_: PulsightInternalCoreDomainPerpsClass | Unset
        if isinstance(_class_, Unset):
            class_ = UNSET
        else:
            class_ = PulsightInternalCoreDomainPerpsClass(_class_)

        closed = d.pop("closed", UNSET)

        market = d.pop("market", UNSET)

        name = d.pop("name", UNSET)

        _net = d.pop("net", UNSET)
        net: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_net, Unset):
            net = UNSET
        else:
            net = PulsightInternalCoreDomainPerpsMoney.from_dict(_net)

        open_ = d.pop("open", UNSET)

        traders = cast(list[str], d.pop("traders", UNSET))

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        _volume = d.pop("volume", UNSET)
        volume: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume, Unset):
            volume = UNSET
        else:
            volume = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume)

        pulsight_internal_core_domain_perps_traded_market = cls(
            class_=class_,
            closed=closed,
            market=market,
            name=name,
            net=net,
            open_=open_,
            traders=traders,
            venue=venue,
            volume=volume,
        )

        pulsight_internal_core_domain_perps_traded_market.additional_properties = d
        return pulsight_internal_core_domain_perps_traded_market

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
