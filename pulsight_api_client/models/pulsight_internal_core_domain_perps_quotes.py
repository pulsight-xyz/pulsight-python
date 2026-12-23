from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsQuotes")


@_attrs_define
class PulsightInternalCoreDomainPerpsQuotes:
    """
    Attributes:
        best_price_share (float | Unset): The share of the quoted sides that were the book's best price.
        depth_usd (int | Unset):
        minutes (int | Unset): Minutes with a quote in the book, counted once per market.
        spread_bps (float | Unset):
    """

    best_price_share: float | Unset = UNSET
    depth_usd: int | Unset = UNSET
    minutes: int | Unset = UNSET
    spread_bps: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        best_price_share = self.best_price_share

        depth_usd = self.depth_usd

        minutes = self.minutes

        spread_bps = self.spread_bps

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if best_price_share is not UNSET:
            field_dict["best_price_share"] = best_price_share
        if depth_usd is not UNSET:
            field_dict["depth_usd"] = depth_usd
        if minutes is not UNSET:
            field_dict["minutes"] = minutes
        if spread_bps is not UNSET:
            field_dict["spread_bps"] = spread_bps

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        best_price_share = d.pop("best_price_share", UNSET)

        depth_usd = d.pop("depth_usd", UNSET)

        minutes = d.pop("minutes", UNSET)

        spread_bps = d.pop("spread_bps", UNSET)

        pulsight_internal_core_domain_perps_quotes = cls(
            best_price_share=best_price_share,
            depth_usd=depth_usd,
            minutes=minutes,
            spread_bps=spread_bps,
        )

        pulsight_internal_core_domain_perps_quotes.additional_properties = d
        return pulsight_internal_core_domain_perps_quotes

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
