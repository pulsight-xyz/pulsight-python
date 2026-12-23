from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsLevel")


@_attrs_define
class PulsightInternalCoreDomainPerpsLevel:
    """
    Attributes:
        order_size (float | Unset): The part of `size` that is orders left in the book. The rest is what market makers
            quote.
        price (float | Unset):
        size (float | Unset):
        total_usd (int | Unset): The value of every level from the best price to this one.
    """

    order_size: float | Unset = UNSET
    price: float | Unset = UNSET
    size: float | Unset = UNSET
    total_usd: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        order_size = self.order_size

        price = self.price

        size = self.size

        total_usd = self.total_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if order_size is not UNSET:
            field_dict["order_size"] = order_size
        if price is not UNSET:
            field_dict["price"] = price
        if size is not UNSET:
            field_dict["size"] = size
        if total_usd is not UNSET:
            field_dict["total_usd"] = total_usd

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        order_size = d.pop("order_size", UNSET)

        price = d.pop("price", UNSET)

        size = d.pop("size", UNSET)

        total_usd = d.pop("total_usd", UNSET)

        pulsight_internal_core_domain_perps_level = cls(
            order_size=order_size,
            price=price,
            size=size,
            total_usd=total_usd,
        )

        pulsight_internal_core_domain_perps_level.additional_properties = d
        return pulsight_internal_core_domain_perps_level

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
