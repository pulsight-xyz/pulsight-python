from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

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
    from ..models.pulsight_internal_core_domain_perps_overview_figures import (
        PulsightInternalCoreDomainPerpsOverviewFigures,
    )
    from ..models.pulsight_internal_core_domain_perps_overview_point import (
        PulsightInternalCoreDomainPerpsOverviewPoint,
    )
    from ..models.pulsight_internal_core_domain_perps_side_share import (
        PulsightInternalCoreDomainPerpsSideShare,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsVenueOverview")


@_attrs_define
class PulsightInternalCoreDomainPerpsVenueOverview:
    """
    Attributes:
        fees_usd (int | Unset):
        liquidated_long_usd (int | Unset):
        liquidated_short_usd (int | Unset):
        markets (int | Unset): How many markets the venue lists.
        open_interest_usd (int | Unset): What was open at the end of the period.
        points (list[PulsightInternalCoreDomainPerpsOverviewPoint] | Unset): One entry per step, oldest first.
        previous (None | PulsightInternalCoreDomainPerpsOverviewFigures | Unset):
        side (PulsightInternalCoreDomainPerpsSideShare | Unset):
        traders (int | Unset): Wallets with a trade over the period.
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        volume (PulsightInternalCoreDomainPerpsMoney | Unset):
    """

    fees_usd: int | Unset = UNSET
    liquidated_long_usd: int | Unset = UNSET
    liquidated_short_usd: int | Unset = UNSET
    markets: int | Unset = UNSET
    open_interest_usd: int | Unset = UNSET
    points: list[PulsightInternalCoreDomainPerpsOverviewPoint] | Unset = UNSET
    previous: None | PulsightInternalCoreDomainPerpsOverviewFigures | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSideShare | Unset = UNSET
    traders: int | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    volume: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.pulsight_internal_core_domain_perps_overview_figures import (
            PulsightInternalCoreDomainPerpsOverviewFigures,
        )

        fees_usd = self.fees_usd

        liquidated_long_usd = self.liquidated_long_usd

        liquidated_short_usd = self.liquidated_short_usd

        markets = self.markets

        open_interest_usd = self.open_interest_usd

        points: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.points, Unset):
            points = []
            for points_item_data in self.points:
                points_item = points_item_data.to_dict()
                points.append(points_item)

        previous: dict[str, Any] | None | Unset
        if isinstance(self.previous, Unset):
            previous = UNSET
        elif isinstance(self.previous, PulsightInternalCoreDomainPerpsOverviewFigures):
            previous = self.previous.to_dict()
        else:
            previous = self.previous

        side: dict[str, Any] | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.to_dict()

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
        if fees_usd is not UNSET:
            field_dict["fees_usd"] = fees_usd
        if liquidated_long_usd is not UNSET:
            field_dict["liquidated_long_usd"] = liquidated_long_usd
        if liquidated_short_usd is not UNSET:
            field_dict["liquidated_short_usd"] = liquidated_short_usd
        if markets is not UNSET:
            field_dict["markets"] = markets
        if open_interest_usd is not UNSET:
            field_dict["open_interest_usd"] = open_interest_usd
        if points is not UNSET:
            field_dict["points"] = points
        if previous is not UNSET:
            field_dict["previous"] = previous
        if side is not UNSET:
            field_dict["side"] = side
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
        from ..models.pulsight_internal_core_domain_perps_overview_figures import (
            PulsightInternalCoreDomainPerpsOverviewFigures,
        )
        from ..models.pulsight_internal_core_domain_perps_overview_point import (
            PulsightInternalCoreDomainPerpsOverviewPoint,
        )
        from ..models.pulsight_internal_core_domain_perps_side_share import (
            PulsightInternalCoreDomainPerpsSideShare,
        )

        d = dict(src_dict)
        fees_usd = d.pop("fees_usd", UNSET)

        liquidated_long_usd = d.pop("liquidated_long_usd", UNSET)

        liquidated_short_usd = d.pop("liquidated_short_usd", UNSET)

        markets = d.pop("markets", UNSET)

        open_interest_usd = d.pop("open_interest_usd", UNSET)

        _points = d.pop("points", UNSET)
        points: list[PulsightInternalCoreDomainPerpsOverviewPoint] | Unset = UNSET
        if _points is not UNSET:
            points = []
            for points_item_data in _points:
                points_item = PulsightInternalCoreDomainPerpsOverviewPoint.from_dict(
                    points_item_data
                )

                points.append(points_item)

        def _parse_previous(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsOverviewFigures | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                previous_type_1 = (
                    PulsightInternalCoreDomainPerpsOverviewFigures.from_dict(data)
                )

                return previous_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | PulsightInternalCoreDomainPerpsOverviewFigures | Unset, data
            )

        previous = _parse_previous(d.pop("previous", UNSET))

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainPerpsSideShare | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainPerpsSideShare.from_dict(_side)

        traders = d.pop("traders", UNSET)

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

        pulsight_internal_core_domain_perps_venue_overview = cls(
            fees_usd=fees_usd,
            liquidated_long_usd=liquidated_long_usd,
            liquidated_short_usd=liquidated_short_usd,
            markets=markets,
            open_interest_usd=open_interest_usd,
            points=points,
            previous=previous,
            side=side,
            traders=traders,
            venue=venue,
            volume=volume,
        )

        pulsight_internal_core_domain_perps_venue_overview.additional_properties = d
        return pulsight_internal_core_domain_perps_venue_overview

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
