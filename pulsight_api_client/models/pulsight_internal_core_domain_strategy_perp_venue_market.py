from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_strategy_perp_venue import (
    PulsightInternalCoreDomainStrategyPerpVenue,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainStrategyPerpVenueMarket")


@_attrs_define
class PulsightInternalCoreDomainStrategyPerpVenueMarket:
    """
    Attributes:
        market (str | Unset): The symbol, such as `SOL`.
        venue (PulsightInternalCoreDomainStrategyPerpVenue | Unset):
    """

    market: str | Unset = UNSET
    venue: PulsightInternalCoreDomainStrategyPerpVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        market = self.market

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if market is not UNSET:
            field_dict["market"] = market
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        market = d.pop("market", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainStrategyPerpVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainStrategyPerpVenue(_venue)

        pulsight_internal_core_domain_strategy_perp_venue_market = cls(
            market=market,
            venue=venue,
        )

        pulsight_internal_core_domain_strategy_perp_venue_market.additional_properties = d
        return pulsight_internal_core_domain_strategy_perp_venue_market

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
