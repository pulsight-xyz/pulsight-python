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
    from ..models.pulsight_internal_core_domain_perps_market_positioning import (
        PulsightInternalCoreDomainPerpsMarketPositioning,
    )
    from ..models.pulsight_internal_core_domain_perps_side_share import (
        PulsightInternalCoreDomainPerpsSideShare,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsPositioning")


@_attrs_define
class PulsightInternalCoreDomainPerpsPositioning:
    """
    Attributes:
        at (str | Unset):
        everyone (PulsightInternalCoreDomainPerpsSideShare | Unset):
        holding (int | Unset):
        markets (list[PulsightInternalCoreDomainPerpsMarketPositioning] | Unset):
        period (PulsightInternalCoreDomainPerpsPeriod | Unset):
        top (PulsightInternalCoreDomainPerpsSideShare | Unset):
        traders (int | Unset): How many traders were read. `holding` counts those with an open position.
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    at: str | Unset = UNSET
    everyone: PulsightInternalCoreDomainPerpsSideShare | Unset = UNSET
    holding: int | Unset = UNSET
    markets: list[PulsightInternalCoreDomainPerpsMarketPositioning] | Unset = UNSET
    period: PulsightInternalCoreDomainPerpsPeriod | Unset = UNSET
    top: PulsightInternalCoreDomainPerpsSideShare | Unset = UNSET
    traders: int | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        everyone: dict[str, Any] | Unset = UNSET
        if not isinstance(self.everyone, Unset):
            everyone = self.everyone.to_dict()

        holding = self.holding

        markets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.markets, Unset):
            markets = []
            for markets_item_data in self.markets:
                markets_item = markets_item_data.to_dict()
                markets.append(markets_item)

        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.value

        top: dict[str, Any] | Unset = UNSET
        if not isinstance(self.top, Unset):
            top = self.top.to_dict()

        traders = self.traders

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if everyone is not UNSET:
            field_dict["everyone"] = everyone
        if holding is not UNSET:
            field_dict["holding"] = holding
        if markets is not UNSET:
            field_dict["markets"] = markets
        if period is not UNSET:
            field_dict["period"] = period
        if top is not UNSET:
            field_dict["top"] = top
        if traders is not UNSET:
            field_dict["traders"] = traders
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_market_positioning import (
            PulsightInternalCoreDomainPerpsMarketPositioning,
        )
        from ..models.pulsight_internal_core_domain_perps_side_share import (
            PulsightInternalCoreDomainPerpsSideShare,
        )

        d = dict(src_dict)
        at = d.pop("at", UNSET)

        _everyone = d.pop("everyone", UNSET)
        everyone: PulsightInternalCoreDomainPerpsSideShare | Unset
        if isinstance(_everyone, Unset):
            everyone = UNSET
        else:
            everyone = PulsightInternalCoreDomainPerpsSideShare.from_dict(_everyone)

        holding = d.pop("holding", UNSET)

        _markets = d.pop("markets", UNSET)
        markets: list[PulsightInternalCoreDomainPerpsMarketPositioning] | Unset = UNSET
        if _markets is not UNSET:
            markets = []
            for markets_item_data in _markets:
                markets_item = (
                    PulsightInternalCoreDomainPerpsMarketPositioning.from_dict(
                        markets_item_data
                    )
                )

                markets.append(markets_item)

        _period = d.pop("period", UNSET)
        period: PulsightInternalCoreDomainPerpsPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = PulsightInternalCoreDomainPerpsPeriod(_period)

        _top = d.pop("top", UNSET)
        top: PulsightInternalCoreDomainPerpsSideShare | Unset
        if isinstance(_top, Unset):
            top = UNSET
        else:
            top = PulsightInternalCoreDomainPerpsSideShare.from_dict(_top)

        traders = d.pop("traders", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_positioning = cls(
            at=at,
            everyone=everyone,
            holding=holding,
            markets=markets,
            period=period,
            top=top,
            traders=traders,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_positioning.additional_properties = d
        return pulsight_internal_core_domain_perps_positioning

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
