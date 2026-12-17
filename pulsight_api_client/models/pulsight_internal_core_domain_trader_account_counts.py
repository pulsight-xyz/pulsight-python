from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainTraderAccountCounts")


@_attrs_define
class PulsightInternalCoreDomainTraderAccountCounts:
    """
    Attributes:
        favorited (int | Unset): Favorited counts the accounts that have the wallet in their favorites.
        renamed (int | Unset): Renamed counts the accounts that gave the wallet a name of their own.
        tracked (int | Unset): Tracked counts the accounts whose live tracker list holds the wallet, whatever its
            switches.
    """

    favorited: int | Unset = UNSET
    renamed: int | Unset = UNSET
    tracked: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        favorited = self.favorited

        renamed = self.renamed

        tracked = self.tracked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if favorited is not UNSET:
            field_dict["favorited"] = favorited
        if renamed is not UNSET:
            field_dict["renamed"] = renamed
        if tracked is not UNSET:
            field_dict["tracked"] = tracked

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        favorited = d.pop("favorited", UNSET)

        renamed = d.pop("renamed", UNSET)

        tracked = d.pop("tracked", UNSET)

        pulsight_internal_core_domain_trader_account_counts = cls(
            favorited=favorited,
            renamed=renamed,
            tracked=tracked,
        )

        pulsight_internal_core_domain_trader_account_counts.additional_properties = d
        return pulsight_internal_core_domain_trader_account_counts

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
