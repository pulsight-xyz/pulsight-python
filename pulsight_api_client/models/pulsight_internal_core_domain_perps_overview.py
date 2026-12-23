from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_period import (
    PulsightInternalCoreDomainPerpsPeriod,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )
    from ..models.pulsight_internal_core_domain_perps_overview_figures import (
        PulsightInternalCoreDomainPerpsOverviewFigures,
    )
    from ..models.pulsight_internal_core_domain_perps_side_share import (
        PulsightInternalCoreDomainPerpsSideShare,
    )
    from ..models.pulsight_internal_core_domain_perps_venue_overview import (
        PulsightInternalCoreDomainPerpsVenueOverview,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsOverview")


@_attrs_define
class PulsightInternalCoreDomainPerpsOverview:
    """
    Attributes:
        fees_usd (int | Unset):
        from_ (int | Unset): The start of the first point, in Unix seconds. `to` is the end of the last one.
        liquidated_long_usd (int | Unset):
        liquidated_short_usd (int | Unset):
        markets (int | Unset): How many markets are listed. One listed on several venues counts once.
        open_interest_usd (int | Unset): What was open at the end of the period.
        period (PulsightInternalCoreDomainPerpsPeriod | Unset):
        previous (None | PulsightInternalCoreDomainPerpsOverviewFigures | Unset): The same length of time just before.
            Null for all time, and while the data does
            not reach back that far.
        side (PulsightInternalCoreDomainPerpsSideShare | Unset):
        step_seconds (int | Unset): The length of a point.
        to (int | Unset):
        traders (int | Unset): Wallets with a trade over the period.
        venues (list[PulsightInternalCoreDomainPerpsVenueOverview] | Unset):
        volume (PulsightInternalCoreDomainPerpsMoney | Unset):
    """

    fees_usd: int | Unset = UNSET
    from_: int | Unset = UNSET
    liquidated_long_usd: int | Unset = UNSET
    liquidated_short_usd: int | Unset = UNSET
    markets: int | Unset = UNSET
    open_interest_usd: int | Unset = UNSET
    period: PulsightInternalCoreDomainPerpsPeriod | Unset = UNSET
    previous: None | PulsightInternalCoreDomainPerpsOverviewFigures | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSideShare | Unset = UNSET
    step_seconds: int | Unset = UNSET
    to: int | Unset = UNSET
    traders: int | Unset = UNSET
    venues: list[PulsightInternalCoreDomainPerpsVenueOverview] | Unset = UNSET
    volume: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.pulsight_internal_core_domain_perps_overview_figures import (
            PulsightInternalCoreDomainPerpsOverviewFigures,
        )

        fees_usd = self.fees_usd

        from_ = self.from_

        liquidated_long_usd = self.liquidated_long_usd

        liquidated_short_usd = self.liquidated_short_usd

        markets = self.markets

        open_interest_usd = self.open_interest_usd

        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.value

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

        step_seconds = self.step_seconds

        to = self.to

        traders = self.traders

        venues: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.venues, Unset):
            venues = []
            for venues_item_data in self.venues:
                venues_item = venues_item_data.to_dict()
                venues.append(venues_item)

        volume: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume, Unset):
            volume = self.volume.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fees_usd is not UNSET:
            field_dict["fees_usd"] = fees_usd
        if from_ is not UNSET:
            field_dict["from"] = from_
        if liquidated_long_usd is not UNSET:
            field_dict["liquidated_long_usd"] = liquidated_long_usd
        if liquidated_short_usd is not UNSET:
            field_dict["liquidated_short_usd"] = liquidated_short_usd
        if markets is not UNSET:
            field_dict["markets"] = markets
        if open_interest_usd is not UNSET:
            field_dict["open_interest_usd"] = open_interest_usd
        if period is not UNSET:
            field_dict["period"] = period
        if previous is not UNSET:
            field_dict["previous"] = previous
        if side is not UNSET:
            field_dict["side"] = side
        if step_seconds is not UNSET:
            field_dict["step_seconds"] = step_seconds
        if to is not UNSET:
            field_dict["to"] = to
        if traders is not UNSET:
            field_dict["traders"] = traders
        if venues is not UNSET:
            field_dict["venues"] = venues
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
        from ..models.pulsight_internal_core_domain_perps_side_share import (
            PulsightInternalCoreDomainPerpsSideShare,
        )
        from ..models.pulsight_internal_core_domain_perps_venue_overview import (
            PulsightInternalCoreDomainPerpsVenueOverview,
        )

        d = dict(src_dict)
        fees_usd = d.pop("fees_usd", UNSET)

        from_ = d.pop("from", UNSET)

        liquidated_long_usd = d.pop("liquidated_long_usd", UNSET)

        liquidated_short_usd = d.pop("liquidated_short_usd", UNSET)

        markets = d.pop("markets", UNSET)

        open_interest_usd = d.pop("open_interest_usd", UNSET)

        _period = d.pop("period", UNSET)
        period: PulsightInternalCoreDomainPerpsPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = PulsightInternalCoreDomainPerpsPeriod(_period)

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

        step_seconds = d.pop("step_seconds", UNSET)

        to = d.pop("to", UNSET)

        traders = d.pop("traders", UNSET)

        _venues = d.pop("venues", UNSET)
        venues: list[PulsightInternalCoreDomainPerpsVenueOverview] | Unset = UNSET
        if _venues is not UNSET:
            venues = []
            for venues_item_data in _venues:
                venues_item = PulsightInternalCoreDomainPerpsVenueOverview.from_dict(
                    venues_item_data
                )

                venues.append(venues_item)

        _volume = d.pop("volume", UNSET)
        volume: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume, Unset):
            volume = UNSET
        else:
            volume = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume)

        pulsight_internal_core_domain_perps_overview = cls(
            fees_usd=fees_usd,
            from_=from_,
            liquidated_long_usd=liquidated_long_usd,
            liquidated_short_usd=liquidated_short_usd,
            markets=markets,
            open_interest_usd=open_interest_usd,
            period=period,
            previous=previous,
            side=side,
            step_seconds=step_seconds,
            to=to,
            traders=traders,
            venues=venues,
            volume=volume,
        )

        pulsight_internal_core_domain_perps_overview.additional_properties = d
        return pulsight_internal_core_domain_perps_overview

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
