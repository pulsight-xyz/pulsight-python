from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_side import (
    PulsightInternalCoreDomainPerpsSide,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsExtreme")


@_attrs_define
class PulsightInternalCoreDomainPerpsExtreme:
    """
    Attributes:
        closed_at (str | Unset):
        market (str | Unset):
        net (PulsightInternalCoreDomainPerpsMoney | Unset):
        side (PulsightInternalCoreDomainPerpsSide | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    closed_at: str | Unset = UNSET
    market: str | Unset = UNSET
    net: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSide | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        closed_at = self.closed_at

        market = self.market

        net: dict[str, Any] | Unset = UNSET
        if not isinstance(self.net, Unset):
            net = self.net.to_dict()

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.value

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if closed_at is not UNSET:
            field_dict["closed_at"] = closed_at
        if market is not UNSET:
            field_dict["market"] = market
        if net is not UNSET:
            field_dict["net"] = net
        if side is not UNSET:
            field_dict["side"] = side
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        d = dict(src_dict)
        closed_at = d.pop("closed_at", UNSET)

        market = d.pop("market", UNSET)

        _net = d.pop("net", UNSET)
        net: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_net, Unset):
            net = UNSET
        else:
            net = PulsightInternalCoreDomainPerpsMoney.from_dict(_net)

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainPerpsSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainPerpsSide(_side)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_extreme = cls(
            closed_at=closed_at,
            market=market,
            net=net,
            side=side,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_extreme.additional_properties = d
        return pulsight_internal_core_domain_perps_extreme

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
