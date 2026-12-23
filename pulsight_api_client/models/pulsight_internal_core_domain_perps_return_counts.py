from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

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

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsReturnCounts")


@_attrs_define
class PulsightInternalCoreDomainPerpsReturnCounts:
    """
    Attributes:
        gain_0_to_25 (int | Unset):
        gain_25_to_100 (int | Unset):
        gain_over_100 (int | Unset): Positions that made more than their margin.
        loss_0_to_25 (int | Unset): Positions that lost up to a quarter of their margin, or ended level.
        loss_over_25 (int | Unset):
        period (PulsightInternalCoreDomainPerpsPeriod | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    gain_0_to_25: int | Unset = UNSET
    gain_25_to_100: int | Unset = UNSET
    gain_over_100: int | Unset = UNSET
    loss_0_to_25: int | Unset = UNSET
    loss_over_25: int | Unset = UNSET
    period: PulsightInternalCoreDomainPerpsPeriod | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gain_0_to_25 = self.gain_0_to_25

        gain_25_to_100 = self.gain_25_to_100

        gain_over_100 = self.gain_over_100

        loss_0_to_25 = self.loss_0_to_25

        loss_over_25 = self.loss_over_25

        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.value

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gain_0_to_25 is not UNSET:
            field_dict["gain_0_to_25"] = gain_0_to_25
        if gain_25_to_100 is not UNSET:
            field_dict["gain_25_to_100"] = gain_25_to_100
        if gain_over_100 is not UNSET:
            field_dict["gain_over_100"] = gain_over_100
        if loss_0_to_25 is not UNSET:
            field_dict["loss_0_to_25"] = loss_0_to_25
        if loss_over_25 is not UNSET:
            field_dict["loss_over_25"] = loss_over_25
        if period is not UNSET:
            field_dict["period"] = period
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        gain_0_to_25 = d.pop("gain_0_to_25", UNSET)

        gain_25_to_100 = d.pop("gain_25_to_100", UNSET)

        gain_over_100 = d.pop("gain_over_100", UNSET)

        loss_0_to_25 = d.pop("loss_0_to_25", UNSET)

        loss_over_25 = d.pop("loss_over_25", UNSET)

        _period = d.pop("period", UNSET)
        period: PulsightInternalCoreDomainPerpsPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = PulsightInternalCoreDomainPerpsPeriod(_period)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_return_counts = cls(
            gain_0_to_25=gain_0_to_25,
            gain_25_to_100=gain_25_to_100,
            gain_over_100=gain_over_100,
            loss_0_to_25=loss_0_to_25,
            loss_over_25=loss_over_25,
            period=period,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_return_counts.additional_properties = d
        return pulsight_internal_core_domain_perps_return_counts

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
