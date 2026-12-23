from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsOverviewFigures")


@_attrs_define
class PulsightInternalCoreDomainPerpsOverviewFigures:
    """
    Attributes:
        fees_usd (int | Unset):
        liquidated_long_usd (int | Unset):
        liquidated_short_usd (int | Unset):
        open_interest_usd (int | Unset): What was open at the end of the period.
        traders (int | Unset): Wallets with a trade over the period.
        volume (PulsightInternalCoreDomainPerpsMoney | Unset):
    """

    fees_usd: int | Unset = UNSET
    liquidated_long_usd: int | Unset = UNSET
    liquidated_short_usd: int | Unset = UNSET
    open_interest_usd: int | Unset = UNSET
    traders: int | Unset = UNSET
    volume: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fees_usd = self.fees_usd

        liquidated_long_usd = self.liquidated_long_usd

        liquidated_short_usd = self.liquidated_short_usd

        open_interest_usd = self.open_interest_usd

        traders = self.traders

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
        if open_interest_usd is not UNSET:
            field_dict["open_interest_usd"] = open_interest_usd
        if traders is not UNSET:
            field_dict["traders"] = traders
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        d = dict(src_dict)
        fees_usd = d.pop("fees_usd", UNSET)

        liquidated_long_usd = d.pop("liquidated_long_usd", UNSET)

        liquidated_short_usd = d.pop("liquidated_short_usd", UNSET)

        open_interest_usd = d.pop("open_interest_usd", UNSET)

        traders = d.pop("traders", UNSET)

        _volume = d.pop("volume", UNSET)
        volume: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume, Unset):
            volume = UNSET
        else:
            volume = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume)

        pulsight_internal_core_domain_perps_overview_figures = cls(
            fees_usd=fees_usd,
            liquidated_long_usd=liquidated_long_usd,
            liquidated_short_usd=liquidated_short_usd,
            open_interest_usd=open_interest_usd,
            traders=traders,
            volume=volume,
        )

        pulsight_internal_core_domain_perps_overview_figures.additional_properties = d
        return pulsight_internal_core_domain_perps_overview_figures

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
