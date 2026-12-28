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
    from ..models.pulsight_internal_core_domain_perps_activity import (
        PulsightInternalCoreDomainPerpsActivity,
    )
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )
    from ..models.pulsight_internal_core_domain_perps_rates import (
        PulsightInternalCoreDomainPerpsRates,
    )
    from ..models.pulsight_internal_core_domain_perps_side_share import (
        PulsightInternalCoreDomainPerpsSideShare,
    )
    from ..models.pulsight_internal_core_domain_perps_venue_state import (
        PulsightInternalCoreDomainPerpsVenueState,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsMarketDetail")


@_attrs_define
class PulsightInternalCoreDomainPerpsMarketDetail:
    """
    Attributes:
        activity (list[PulsightInternalCoreDomainPerpsActivity] | Unset):
        at (str | Unset):
        by_venue (list[PulsightInternalCoreDomainPerpsVenueState] | Unset): Every venue that lists the market, whichever
            one the request names.
        change_24h (float | None | Unset):
        class_ (PulsightInternalCoreDomainPerpsClass | Unset):
        funding_hourly (float | None | Unset): The last hour's funding on `funding_venue`, the venue with the most open
            interest
            among those that have one.
        funding_venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        liquidated_24h_long_usd (int | Unset):
        liquidated_24h_short_usd (int | Unset):
        liquidated_24h_usd (int | Unset):
        mark_price (float | None | Unset):
        max_leverage (float | None | Unset):
        name (str | Unset):
        open_interest_usd (int | None | Unset):
        price_venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        rates (None | PulsightInternalCoreDomainPerpsRates | Unset): The rates of the last hour on the venue that lists
            the market. Null when several
            venues are added up.
        reopens_at (None | str | Unset): When the market takes orders again. Null while a venue takes them.
        side (PulsightInternalCoreDomainPerpsSideShare | Unset):
        symbol (str | Unset):
        traders_24h (int | Unset):
        trend (list[float] | Unset): The mark price at the end of each of the last hours, oldest first.
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        venues (list[PulsightInternalCoreDomainPerpsVenue] | Unset):
        volume_24h (PulsightInternalCoreDomainPerpsMoney | Unset):
    """

    activity: list[PulsightInternalCoreDomainPerpsActivity] | Unset = UNSET
    at: str | Unset = UNSET
    by_venue: list[PulsightInternalCoreDomainPerpsVenueState] | Unset = UNSET
    change_24h: float | None | Unset = UNSET
    class_: PulsightInternalCoreDomainPerpsClass | Unset = UNSET
    funding_hourly: float | None | Unset = UNSET
    funding_venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    liquidated_24h_long_usd: int | Unset = UNSET
    liquidated_24h_short_usd: int | Unset = UNSET
    liquidated_24h_usd: int | Unset = UNSET
    mark_price: float | None | Unset = UNSET
    max_leverage: float | None | Unset = UNSET
    name: str | Unset = UNSET
    open_interest_usd: int | None | Unset = UNSET
    price_venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    rates: None | PulsightInternalCoreDomainPerpsRates | Unset = UNSET
    reopens_at: None | str | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSideShare | Unset = UNSET
    symbol: str | Unset = UNSET
    traders_24h: int | Unset = UNSET
    trend: list[float] | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    venues: list[PulsightInternalCoreDomainPerpsVenue] | Unset = UNSET
    volume_24h: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.pulsight_internal_core_domain_perps_rates import (
            PulsightInternalCoreDomainPerpsRates,
        )

        activity: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.activity, Unset):
            activity = []
            for activity_item_data in self.activity:
                activity_item = activity_item_data.to_dict()
                activity.append(activity_item)

        at = self.at

        by_venue: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.by_venue, Unset):
            by_venue = []
            for by_venue_item_data in self.by_venue:
                by_venue_item = by_venue_item_data.to_dict()
                by_venue.append(by_venue_item)

        change_24h: float | None | Unset
        if isinstance(self.change_24h, Unset):
            change_24h = UNSET
        else:
            change_24h = self.change_24h

        class_: str | Unset = UNSET
        if not isinstance(self.class_, Unset):
            class_ = self.class_.value

        funding_hourly: float | None | Unset
        if isinstance(self.funding_hourly, Unset):
            funding_hourly = UNSET
        else:
            funding_hourly = self.funding_hourly

        funding_venue: str | Unset = UNSET
        if not isinstance(self.funding_venue, Unset):
            funding_venue = self.funding_venue.value

        liquidated_24h_long_usd = self.liquidated_24h_long_usd

        liquidated_24h_short_usd = self.liquidated_24h_short_usd

        liquidated_24h_usd = self.liquidated_24h_usd

        mark_price: float | None | Unset
        if isinstance(self.mark_price, Unset):
            mark_price = UNSET
        else:
            mark_price = self.mark_price

        max_leverage: float | None | Unset
        if isinstance(self.max_leverage, Unset):
            max_leverage = UNSET
        else:
            max_leverage = self.max_leverage

        name = self.name

        open_interest_usd: int | None | Unset
        if isinstance(self.open_interest_usd, Unset):
            open_interest_usd = UNSET
        else:
            open_interest_usd = self.open_interest_usd

        price_venue: str | Unset = UNSET
        if not isinstance(self.price_venue, Unset):
            price_venue = self.price_venue.value

        rates: dict[str, Any] | None | Unset
        if isinstance(self.rates, Unset):
            rates = UNSET
        elif isinstance(self.rates, PulsightInternalCoreDomainPerpsRates):
            rates = self.rates.to_dict()
        else:
            rates = self.rates

        reopens_at: None | str | Unset
        if isinstance(self.reopens_at, Unset):
            reopens_at = UNSET
        else:
            reopens_at = self.reopens_at

        side: dict[str, Any] | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.to_dict()

        symbol = self.symbol

        traders_24h = self.traders_24h

        trend: list[float] | Unset = UNSET
        if not isinstance(self.trend, Unset):
            trend = self.trend

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        venues: list[str] | Unset = UNSET
        if not isinstance(self.venues, Unset):
            venues = []
            for venues_item_data in self.venues:
                venues_item = venues_item_data.value
                venues.append(venues_item)

        volume_24h: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume_24h, Unset):
            volume_24h = self.volume_24h.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if activity is not UNSET:
            field_dict["activity"] = activity
        if at is not UNSET:
            field_dict["at"] = at
        if by_venue is not UNSET:
            field_dict["by_venue"] = by_venue
        if change_24h is not UNSET:
            field_dict["change_24h"] = change_24h
        if class_ is not UNSET:
            field_dict["class"] = class_
        if funding_hourly is not UNSET:
            field_dict["funding_hourly"] = funding_hourly
        if funding_venue is not UNSET:
            field_dict["funding_venue"] = funding_venue
        if liquidated_24h_long_usd is not UNSET:
            field_dict["liquidated_24h_long_usd"] = liquidated_24h_long_usd
        if liquidated_24h_short_usd is not UNSET:
            field_dict["liquidated_24h_short_usd"] = liquidated_24h_short_usd
        if liquidated_24h_usd is not UNSET:
            field_dict["liquidated_24h_usd"] = liquidated_24h_usd
        if mark_price is not UNSET:
            field_dict["mark_price"] = mark_price
        if max_leverage is not UNSET:
            field_dict["max_leverage"] = max_leverage
        if name is not UNSET:
            field_dict["name"] = name
        if open_interest_usd is not UNSET:
            field_dict["open_interest_usd"] = open_interest_usd
        if price_venue is not UNSET:
            field_dict["price_venue"] = price_venue
        if rates is not UNSET:
            field_dict["rates"] = rates
        if reopens_at is not UNSET:
            field_dict["reopens_at"] = reopens_at
        if side is not UNSET:
            field_dict["side"] = side
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if traders_24h is not UNSET:
            field_dict["traders_24h"] = traders_24h
        if trend is not UNSET:
            field_dict["trend"] = trend
        if venue is not UNSET:
            field_dict["venue"] = venue
        if venues is not UNSET:
            field_dict["venues"] = venues
        if volume_24h is not UNSET:
            field_dict["volume_24h"] = volume_24h

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_activity import (
            PulsightInternalCoreDomainPerpsActivity,
        )
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )
        from ..models.pulsight_internal_core_domain_perps_rates import (
            PulsightInternalCoreDomainPerpsRates,
        )
        from ..models.pulsight_internal_core_domain_perps_side_share import (
            PulsightInternalCoreDomainPerpsSideShare,
        )
        from ..models.pulsight_internal_core_domain_perps_venue_state import (
            PulsightInternalCoreDomainPerpsVenueState,
        )

        d = dict(src_dict)
        _activity = d.pop("activity", UNSET)
        activity: list[PulsightInternalCoreDomainPerpsActivity] | Unset = UNSET
        if _activity is not UNSET:
            activity = []
            for activity_item_data in _activity:
                activity_item = PulsightInternalCoreDomainPerpsActivity.from_dict(
                    activity_item_data
                )

                activity.append(activity_item)

        at = d.pop("at", UNSET)

        _by_venue = d.pop("by_venue", UNSET)
        by_venue: list[PulsightInternalCoreDomainPerpsVenueState] | Unset = UNSET
        if _by_venue is not UNSET:
            by_venue = []
            for by_venue_item_data in _by_venue:
                by_venue_item = PulsightInternalCoreDomainPerpsVenueState.from_dict(
                    by_venue_item_data
                )

                by_venue.append(by_venue_item)

        def _parse_change_24h(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        change_24h = _parse_change_24h(d.pop("change_24h", UNSET))

        _class_ = d.pop("class", UNSET)
        class_: PulsightInternalCoreDomainPerpsClass | Unset
        if isinstance(_class_, Unset):
            class_ = UNSET
        else:
            class_ = PulsightInternalCoreDomainPerpsClass(_class_)

        def _parse_funding_hourly(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        funding_hourly = _parse_funding_hourly(d.pop("funding_hourly", UNSET))

        _funding_venue = d.pop("funding_venue", UNSET)
        funding_venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_funding_venue, Unset):
            funding_venue = UNSET
        else:
            funding_venue = PulsightInternalCoreDomainPerpsVenue(_funding_venue)

        liquidated_24h_long_usd = d.pop("liquidated_24h_long_usd", UNSET)

        liquidated_24h_short_usd = d.pop("liquidated_24h_short_usd", UNSET)

        liquidated_24h_usd = d.pop("liquidated_24h_usd", UNSET)

        def _parse_mark_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mark_price = _parse_mark_price(d.pop("mark_price", UNSET))

        def _parse_max_leverage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_leverage = _parse_max_leverage(d.pop("max_leverage", UNSET))

        name = d.pop("name", UNSET)

        def _parse_open_interest_usd(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        open_interest_usd = _parse_open_interest_usd(d.pop("open_interest_usd", UNSET))

        _price_venue = d.pop("price_venue", UNSET)
        price_venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_price_venue, Unset):
            price_venue = UNSET
        else:
            price_venue = PulsightInternalCoreDomainPerpsVenue(_price_venue)

        def _parse_rates(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsRates | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rates_type_1 = PulsightInternalCoreDomainPerpsRates.from_dict(data)

                return rates_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PulsightInternalCoreDomainPerpsRates | Unset, data)

        rates = _parse_rates(d.pop("rates", UNSET))

        def _parse_reopens_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reopens_at = _parse_reopens_at(d.pop("reopens_at", UNSET))

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainPerpsSideShare | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainPerpsSideShare.from_dict(_side)

        symbol = d.pop("symbol", UNSET)

        traders_24h = d.pop("traders_24h", UNSET)

        trend = cast(list[float], d.pop("trend", UNSET))

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        _venues = d.pop("venues", UNSET)
        venues: list[PulsightInternalCoreDomainPerpsVenue] | Unset = UNSET
        if _venues is not UNSET:
            venues = []
            for venues_item_data in _venues:
                venues_item = PulsightInternalCoreDomainPerpsVenue(venues_item_data)

                venues.append(venues_item)

        _volume_24h = d.pop("volume_24h", UNSET)
        volume_24h: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume_24h, Unset):
            volume_24h = UNSET
        else:
            volume_24h = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume_24h)

        pulsight_internal_core_domain_perps_market_detail = cls(
            activity=activity,
            at=at,
            by_venue=by_venue,
            change_24h=change_24h,
            class_=class_,
            funding_hourly=funding_hourly,
            funding_venue=funding_venue,
            liquidated_24h_long_usd=liquidated_24h_long_usd,
            liquidated_24h_short_usd=liquidated_24h_short_usd,
            liquidated_24h_usd=liquidated_24h_usd,
            mark_price=mark_price,
            max_leverage=max_leverage,
            name=name,
            open_interest_usd=open_interest_usd,
            price_venue=price_venue,
            rates=rates,
            reopens_at=reopens_at,
            side=side,
            symbol=symbol,
            traders_24h=traders_24h,
            trend=trend,
            venue=venue,
            venues=venues,
            volume_24h=volume_24h,
        )

        pulsight_internal_core_domain_perps_market_detail.additional_properties = d
        return pulsight_internal_core_domain_perps_market_detail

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
