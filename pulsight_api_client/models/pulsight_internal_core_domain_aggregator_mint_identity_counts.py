from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorMintIdentityCounts")


@_attrs_define
class PulsightInternalCoreDomainAggregatorMintIdentityCounts:
    """
    Attributes:
        fomo (int | Unset):
        kol (int | Unset):
        pumpfun (int | Unset):
    """

    fomo: int | Unset = UNSET
    kol: int | Unset = UNSET
    pumpfun: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fomo = self.fomo

        kol = self.kol

        pumpfun = self.pumpfun

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fomo is not UNSET:
            field_dict["fomo"] = fomo
        if kol is not UNSET:
            field_dict["kol"] = kol
        if pumpfun is not UNSET:
            field_dict["pumpfun"] = pumpfun

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        fomo = d.pop("fomo", UNSET)

        kol = d.pop("kol", UNSET)

        pumpfun = d.pop("pumpfun", UNSET)

        pulsight_internal_core_domain_aggregator_mint_identity_counts = cls(
            fomo=fomo,
            kol=kol,
            pumpfun=pumpfun,
        )

        pulsight_internal_core_domain_aggregator_mint_identity_counts.additional_properties = d
        return pulsight_internal_core_domain_aggregator_mint_identity_counts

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
