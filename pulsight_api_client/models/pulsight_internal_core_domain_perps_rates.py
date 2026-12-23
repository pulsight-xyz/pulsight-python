from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsRates")


@_attrs_define
class PulsightInternalCoreDomainPerpsRates:
    """
    Attributes:
        borrow_long (float | None | Unset): What the longs pay the pool. `borrow_short` is what the shorts pay it.
        borrow_short (float | None | Unset):
        funding (float | None | Unset): What passes between longs and shorts. Positive when the longs pay the shorts.
    """

    borrow_long: float | None | Unset = UNSET
    borrow_short: float | None | Unset = UNSET
    funding: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        borrow_long: float | None | Unset
        if isinstance(self.borrow_long, Unset):
            borrow_long = UNSET
        else:
            borrow_long = self.borrow_long

        borrow_short: float | None | Unset
        if isinstance(self.borrow_short, Unset):
            borrow_short = UNSET
        else:
            borrow_short = self.borrow_short

        funding: float | None | Unset
        if isinstance(self.funding, Unset):
            funding = UNSET
        else:
            funding = self.funding

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if borrow_long is not UNSET:
            field_dict["borrow_long"] = borrow_long
        if borrow_short is not UNSET:
            field_dict["borrow_short"] = borrow_short
        if funding is not UNSET:
            field_dict["funding"] = funding

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_borrow_long(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        borrow_long = _parse_borrow_long(d.pop("borrow_long", UNSET))

        def _parse_borrow_short(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        borrow_short = _parse_borrow_short(d.pop("borrow_short", UNSET))

        def _parse_funding(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        funding = _parse_funding(d.pop("funding", UNSET))

        pulsight_internal_core_domain_perps_rates = cls(
            borrow_long=borrow_long,
            borrow_short=borrow_short,
            funding=funding,
        )

        pulsight_internal_core_domain_perps_rates.additional_properties = d
        return pulsight_internal_core_domain_perps_rates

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
