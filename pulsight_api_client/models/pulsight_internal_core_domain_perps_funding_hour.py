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
    from ..models.pulsight_internal_core_domain_perps_rates import (
        PulsightInternalCoreDomainPerpsRates,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsFundingHour")


@_attrs_define
class PulsightInternalCoreDomainPerpsFundingHour:
    """
    Attributes:
        hour (str | Unset):
        mark_price (float | None | Unset):
        open_interest_usd (int | None | Unset):
        rates (PulsightInternalCoreDomainPerpsRates | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    hour: str | Unset = UNSET
    mark_price: float | None | Unset = UNSET
    open_interest_usd: int | None | Unset = UNSET
    rates: PulsightInternalCoreDomainPerpsRates | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hour = self.hour

        mark_price: float | None | Unset
        if isinstance(self.mark_price, Unset):
            mark_price = UNSET
        else:
            mark_price = self.mark_price

        open_interest_usd: int | None | Unset
        if isinstance(self.open_interest_usd, Unset):
            open_interest_usd = UNSET
        else:
            open_interest_usd = self.open_interest_usd

        rates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rates, Unset):
            rates = self.rates.to_dict()

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hour is not UNSET:
            field_dict["hour"] = hour
        if mark_price is not UNSET:
            field_dict["mark_price"] = mark_price
        if open_interest_usd is not UNSET:
            field_dict["open_interest_usd"] = open_interest_usd
        if rates is not UNSET:
            field_dict["rates"] = rates
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_rates import (
            PulsightInternalCoreDomainPerpsRates,
        )

        d = dict(src_dict)
        hour = d.pop("hour", UNSET)

        def _parse_mark_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mark_price = _parse_mark_price(d.pop("mark_price", UNSET))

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

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_funding_hour = cls(
            hour=hour,
            mark_price=mark_price,
            open_interest_usd=open_interest_usd,
            rates=rates,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_funding_hour.additional_properties = d
        return pulsight_internal_core_domain_perps_funding_hour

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
