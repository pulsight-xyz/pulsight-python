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
    from ..models.pulsight_internal_core_domain_perps_rates import (
        PulsightInternalCoreDomainPerpsRates,
    )
    from ..models.pulsight_internal_core_domain_perps_side_share import (
        PulsightInternalCoreDomainPerpsSideShare,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsVenueState")


@_attrs_define
class PulsightInternalCoreDomainPerpsVenueState:
    """
    Attributes:
        has_book (bool | Unset):
        index_price (float | None | Unset):
        mark_price (float | None | Unset):
        marked_at (None | str | Unset):
        max_leverage (float | None | Unset):
        open_interest_usd (int | None | Unset): Null when the venue does not state it. An order book counts one side,
            which the
            other equals; a pool adds both.
        rates (PulsightInternalCoreDomainPerpsRates | Unset):
        side (PulsightInternalCoreDomainPerpsSideShare | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        volume_24h (PulsightInternalCoreDomainPerpsMoney | Unset):
    """

    has_book: bool | Unset = UNSET
    index_price: float | None | Unset = UNSET
    mark_price: float | None | Unset = UNSET
    marked_at: None | str | Unset = UNSET
    max_leverage: float | None | Unset = UNSET
    open_interest_usd: int | None | Unset = UNSET
    rates: PulsightInternalCoreDomainPerpsRates | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSideShare | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    volume_24h: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        has_book = self.has_book

        index_price: float | None | Unset
        if isinstance(self.index_price, Unset):
            index_price = UNSET
        else:
            index_price = self.index_price

        mark_price: float | None | Unset
        if isinstance(self.mark_price, Unset):
            mark_price = UNSET
        else:
            mark_price = self.mark_price

        marked_at: None | str | Unset
        if isinstance(self.marked_at, Unset):
            marked_at = UNSET
        else:
            marked_at = self.marked_at

        max_leverage: float | None | Unset
        if isinstance(self.max_leverage, Unset):
            max_leverage = UNSET
        else:
            max_leverage = self.max_leverage

        open_interest_usd: int | None | Unset
        if isinstance(self.open_interest_usd, Unset):
            open_interest_usd = UNSET
        else:
            open_interest_usd = self.open_interest_usd

        rates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rates, Unset):
            rates = self.rates.to_dict()

        side: dict[str, Any] | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.to_dict()

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        volume_24h: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume_24h, Unset):
            volume_24h = self.volume_24h.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if has_book is not UNSET:
            field_dict["has_book"] = has_book
        if index_price is not UNSET:
            field_dict["index_price"] = index_price
        if mark_price is not UNSET:
            field_dict["mark_price"] = mark_price
        if marked_at is not UNSET:
            field_dict["marked_at"] = marked_at
        if max_leverage is not UNSET:
            field_dict["max_leverage"] = max_leverage
        if open_interest_usd is not UNSET:
            field_dict["open_interest_usd"] = open_interest_usd
        if rates is not UNSET:
            field_dict["rates"] = rates
        if side is not UNSET:
            field_dict["side"] = side
        if venue is not UNSET:
            field_dict["venue"] = venue
        if volume_24h is not UNSET:
            field_dict["volume_24h"] = volume_24h

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )
        from ..models.pulsight_internal_core_domain_perps_rates import (
            PulsightInternalCoreDomainPerpsRates,
        )
        from ..models.pulsight_internal_core_domain_perps_side_share import (
            PulsightInternalCoreDomainPerpsSideShare,
        )

        d = dict(src_dict)
        has_book = d.pop("has_book", UNSET)

        def _parse_index_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        index_price = _parse_index_price(d.pop("index_price", UNSET))

        def _parse_mark_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mark_price = _parse_mark_price(d.pop("mark_price", UNSET))

        def _parse_marked_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        marked_at = _parse_marked_at(d.pop("marked_at", UNSET))

        def _parse_max_leverage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_leverage = _parse_max_leverage(d.pop("max_leverage", UNSET))

        def _parse_open_interest_usd(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        open_interest_usd = _parse_open_interest_usd(d.pop("open_interest_usd", UNSET))

        _rates = d.pop("rates", UNSET)
        rates: PulsightInternalCoreDomainPerpsRates | Unset
        if isinstance(_rates, Unset):
            rates = UNSET
        else:
            rates = PulsightInternalCoreDomainPerpsRates.from_dict(_rates)

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainPerpsSideShare | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainPerpsSideShare.from_dict(_side)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        _volume_24h = d.pop("volume_24h", UNSET)
        volume_24h: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume_24h, Unset):
            volume_24h = UNSET
        else:
            volume_24h = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume_24h)

        pulsight_internal_core_domain_perps_venue_state = cls(
            has_book=has_book,
            index_price=index_price,
            mark_price=mark_price,
            marked_at=marked_at,
            max_leverage=max_leverage,
            open_interest_usd=open_interest_usd,
            rates=rates,
            side=side,
            venue=venue,
            volume_24h=volume_24h,
        )

        pulsight_internal_core_domain_perps_venue_state.additional_properties = d
        return pulsight_internal_core_domain_perps_venue_state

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
