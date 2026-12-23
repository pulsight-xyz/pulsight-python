from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsSideShare")


@_attrs_define
class PulsightInternalCoreDomainPerpsSideShare:
    """
    Attributes:
        long_share (float | None | Unset): The long side's share of both. Null when nothing is held.
        long_usd (int | Unset):
        short_usd (int | Unset):
    """

    long_share: float | None | Unset = UNSET
    long_usd: int | Unset = UNSET
    short_usd: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        long_share: float | None | Unset
        if isinstance(self.long_share, Unset):
            long_share = UNSET
        else:
            long_share = self.long_share

        long_usd = self.long_usd

        short_usd = self.short_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if long_share is not UNSET:
            field_dict["long_share"] = long_share
        if long_usd is not UNSET:
            field_dict["long_usd"] = long_usd
        if short_usd is not UNSET:
            field_dict["short_usd"] = short_usd

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_long_share(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        long_share = _parse_long_share(d.pop("long_share", UNSET))

        long_usd = d.pop("long_usd", UNSET)

        short_usd = d.pop("short_usd", UNSET)

        pulsight_internal_core_domain_perps_side_share = cls(
            long_share=long_share,
            long_usd=long_usd,
            short_usd=short_usd,
        )

        pulsight_internal_core_domain_perps_side_share.additional_properties = d
        return pulsight_internal_core_domain_perps_side_share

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
