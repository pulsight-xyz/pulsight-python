from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsLiquidationBucket")


@_attrs_define
class PulsightInternalCoreDomainPerpsLiquidationBucket:
    """
    Attributes:
        distance (float | Unset): The far edge of the step, as a share of the mark price. Negative below it.
        long_usd (int | Unset):
        positions (int | Unset):
        price (float | None | Unset):
        short_usd (int | Unset):
    """

    distance: float | Unset = UNSET
    long_usd: int | Unset = UNSET
    positions: int | Unset = UNSET
    price: float | None | Unset = UNSET
    short_usd: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        distance = self.distance

        long_usd = self.long_usd

        positions = self.positions

        price: float | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        short_usd = self.short_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if distance is not UNSET:
            field_dict["distance"] = distance
        if long_usd is not UNSET:
            field_dict["long_usd"] = long_usd
        if positions is not UNSET:
            field_dict["positions"] = positions
        if price is not UNSET:
            field_dict["price"] = price
        if short_usd is not UNSET:
            field_dict["short_usd"] = short_usd

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        distance = d.pop("distance", UNSET)

        long_usd = d.pop("long_usd", UNSET)

        positions = d.pop("positions", UNSET)

        def _parse_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))

        short_usd = d.pop("short_usd", UNSET)

        pulsight_internal_core_domain_perps_liquidation_bucket = cls(
            distance=distance,
            long_usd=long_usd,
            positions=positions,
            price=price,
            short_usd=short_usd,
        )

        pulsight_internal_core_domain_perps_liquidation_bucket.additional_properties = d
        return pulsight_internal_core_domain_perps_liquidation_bucket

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
