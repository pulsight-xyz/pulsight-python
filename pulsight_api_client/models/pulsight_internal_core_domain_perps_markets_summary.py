from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_funding_extreme import (
        PulsightInternalCoreDomainPerpsFundingExtreme,
    )
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )
    from ..models.pulsight_internal_core_domain_perps_side_share import (
        PulsightInternalCoreDomainPerpsSideShare,
    )
    from ..models.pulsight_internal_core_domain_perps_venue_volume import (
        PulsightInternalCoreDomainPerpsVenueVolume,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsMarketsSummary")


@_attrs_define
class PulsightInternalCoreDomainPerpsMarketsSummary:
    """
    Attributes:
        by_venue (list[PulsightInternalCoreDomainPerpsVenueVolume] | Unset): The volume of the last day by venue,
            largest first.
        highest_funding (None | PulsightInternalCoreDomainPerpsFundingExtreme | Unset):
        liquidated_24h_long_usd (int | Unset):
        liquidated_24h_short_usd (int | Unset):
        lowest_funding (None | PulsightInternalCoreDomainPerpsFundingExtreme | Unset):
        markets (int | Unset):
        open_interest_usd (int | Unset):
        side (PulsightInternalCoreDomainPerpsSideShare | Unset):
        traders_24h (int | Unset):
        venues (int | Unset):
        volume_24h (PulsightInternalCoreDomainPerpsMoney | Unset):
    """

    by_venue: list[PulsightInternalCoreDomainPerpsVenueVolume] | Unset = UNSET
    highest_funding: None | PulsightInternalCoreDomainPerpsFundingExtreme | Unset = (
        UNSET
    )
    liquidated_24h_long_usd: int | Unset = UNSET
    liquidated_24h_short_usd: int | Unset = UNSET
    lowest_funding: None | PulsightInternalCoreDomainPerpsFundingExtreme | Unset = UNSET
    markets: int | Unset = UNSET
    open_interest_usd: int | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSideShare | Unset = UNSET
    traders_24h: int | Unset = UNSET
    venues: int | Unset = UNSET
    volume_24h: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.pulsight_internal_core_domain_perps_funding_extreme import (
            PulsightInternalCoreDomainPerpsFundingExtreme,
        )

        by_venue: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.by_venue, Unset):
            by_venue = []
            for by_venue_item_data in self.by_venue:
                by_venue_item = by_venue_item_data.to_dict()
                by_venue.append(by_venue_item)

        highest_funding: dict[str, Any] | None | Unset
        if isinstance(self.highest_funding, Unset):
            highest_funding = UNSET
        elif isinstance(
            self.highest_funding, PulsightInternalCoreDomainPerpsFundingExtreme
        ):
            highest_funding = self.highest_funding.to_dict()
        else:
            highest_funding = self.highest_funding

        liquidated_24h_long_usd = self.liquidated_24h_long_usd

        liquidated_24h_short_usd = self.liquidated_24h_short_usd

        lowest_funding: dict[str, Any] | None | Unset
        if isinstance(self.lowest_funding, Unset):
            lowest_funding = UNSET
        elif isinstance(
            self.lowest_funding, PulsightInternalCoreDomainPerpsFundingExtreme
        ):
            lowest_funding = self.lowest_funding.to_dict()
        else:
            lowest_funding = self.lowest_funding

        markets = self.markets

        open_interest_usd = self.open_interest_usd

        side: dict[str, Any] | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.to_dict()

        traders_24h = self.traders_24h

        venues = self.venues

        volume_24h: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume_24h, Unset):
            volume_24h = self.volume_24h.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if by_venue is not UNSET:
            field_dict["by_venue"] = by_venue
        if highest_funding is not UNSET:
            field_dict["highest_funding"] = highest_funding
        if liquidated_24h_long_usd is not UNSET:
            field_dict["liquidated_24h_long_usd"] = liquidated_24h_long_usd
        if liquidated_24h_short_usd is not UNSET:
            field_dict["liquidated_24h_short_usd"] = liquidated_24h_short_usd
        if lowest_funding is not UNSET:
            field_dict["lowest_funding"] = lowest_funding
        if markets is not UNSET:
            field_dict["markets"] = markets
        if open_interest_usd is not UNSET:
            field_dict["open_interest_usd"] = open_interest_usd
        if side is not UNSET:
            field_dict["side"] = side
        if traders_24h is not UNSET:
            field_dict["traders_24h"] = traders_24h
        if venues is not UNSET:
            field_dict["venues"] = venues
        if volume_24h is not UNSET:
            field_dict["volume_24h"] = volume_24h

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_funding_extreme import (
            PulsightInternalCoreDomainPerpsFundingExtreme,
        )
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )
        from ..models.pulsight_internal_core_domain_perps_side_share import (
            PulsightInternalCoreDomainPerpsSideShare,
        )
        from ..models.pulsight_internal_core_domain_perps_venue_volume import (
            PulsightInternalCoreDomainPerpsVenueVolume,
        )

        d = dict(src_dict)
        _by_venue = d.pop("by_venue", UNSET)
        by_venue: list[PulsightInternalCoreDomainPerpsVenueVolume] | Unset = UNSET
        if _by_venue is not UNSET:
            by_venue = []
            for by_venue_item_data in _by_venue:
                by_venue_item = PulsightInternalCoreDomainPerpsVenueVolume.from_dict(
                    by_venue_item_data
                )

                by_venue.append(by_venue_item)

        def _parse_highest_funding(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsFundingExtreme | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                highest_funding_type_1 = (
                    PulsightInternalCoreDomainPerpsFundingExtreme.from_dict(data)
                )

                return highest_funding_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | PulsightInternalCoreDomainPerpsFundingExtreme | Unset, data
            )

        highest_funding = _parse_highest_funding(d.pop("highest_funding", UNSET))

        liquidated_24h_long_usd = d.pop("liquidated_24h_long_usd", UNSET)

        liquidated_24h_short_usd = d.pop("liquidated_24h_short_usd", UNSET)

        def _parse_lowest_funding(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsFundingExtreme | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                lowest_funding_type_1 = (
                    PulsightInternalCoreDomainPerpsFundingExtreme.from_dict(data)
                )

                return lowest_funding_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | PulsightInternalCoreDomainPerpsFundingExtreme | Unset, data
            )

        lowest_funding = _parse_lowest_funding(d.pop("lowest_funding", UNSET))

        markets = d.pop("markets", UNSET)

        open_interest_usd = d.pop("open_interest_usd", UNSET)

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainPerpsSideShare | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainPerpsSideShare.from_dict(_side)

        traders_24h = d.pop("traders_24h", UNSET)

        venues = d.pop("venues", UNSET)

        _volume_24h = d.pop("volume_24h", UNSET)
        volume_24h: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume_24h, Unset):
            volume_24h = UNSET
        else:
            volume_24h = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume_24h)

        pulsight_internal_core_domain_perps_markets_summary = cls(
            by_venue=by_venue,
            highest_funding=highest_funding,
            liquidated_24h_long_usd=liquidated_24h_long_usd,
            liquidated_24h_short_usd=liquidated_24h_short_usd,
            lowest_funding=lowest_funding,
            markets=markets,
            open_interest_usd=open_interest_usd,
            side=side,
            traders_24h=traders_24h,
            venues=venues,
            volume_24h=volume_24h,
        )

        pulsight_internal_core_domain_perps_markets_summary.additional_properties = d
        return pulsight_internal_core_domain_perps_markets_summary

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
