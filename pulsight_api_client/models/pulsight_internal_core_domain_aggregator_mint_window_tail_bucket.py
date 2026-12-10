from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorMintWindowTailBucket")


@_attrs_define
class PulsightInternalCoreDomainAggregatorMintWindowTailBucket:
    """
    Attributes:
        open_usd (float | Unset): OpenUsd is the price in USD per whole token of the bucket's first priced
            trade, the window's open while the bucket is its oldest priced one.
            Omitted when no trade of the bucket is priced.
        s (int | Unset): S is the bucket's first second, in unix seconds.
        volume_sol (int | Unset): VolumeSol is the bucket's traded volume in lamports.
        volume_usd (int | Unset): VolumeUsd is the bucket's traded volume in micro-USD, the stored twin of
            VolumeSol.
    """

    open_usd: float | Unset = UNSET
    s: int | Unset = UNSET
    volume_sol: int | Unset = UNSET
    volume_usd: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        open_usd = self.open_usd

        s = self.s

        volume_sol = self.volume_sol

        volume_usd = self.volume_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if open_usd is not UNSET:
            field_dict["open_usd"] = open_usd
        if s is not UNSET:
            field_dict["s"] = s
        if volume_sol is not UNSET:
            field_dict["volume_sol"] = volume_sol
        if volume_usd is not UNSET:
            field_dict["volume_usd"] = volume_usd

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        open_usd = d.pop("open_usd", UNSET)

        s = d.pop("s", UNSET)

        volume_sol = d.pop("volume_sol", UNSET)

        volume_usd = d.pop("volume_usd", UNSET)

        pulsight_internal_core_domain_aggregator_mint_window_tail_bucket = cls(
            open_usd=open_usd,
            s=s,
            volume_sol=volume_sol,
            volume_usd=volume_usd,
        )

        pulsight_internal_core_domain_aggregator_mint_window_tail_bucket.additional_properties = d
        return pulsight_internal_core_domain_aggregator_mint_window_tail_bucket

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
