from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsHeld")


@_attrs_define
class PulsightInternalCoreDomainPerpsHeld:
    """
    Attributes:
        long_usd (int | Unset):
        nearest_liquidation (float | None | Unset): The smallest distance to a liquidation price, as a share of the mark
            price.
        nearest_market (str | Unset): The market of that liquidation price. Empty when there is none.
        positions (int | Unset):
        short_usd (int | Unset):
        unpriced (int | Unset):
        unrealized_usd (int | Unset): Leaves out the positions counted in `unpriced`.
    """

    long_usd: int | Unset = UNSET
    nearest_liquidation: float | None | Unset = UNSET
    nearest_market: str | Unset = UNSET
    positions: int | Unset = UNSET
    short_usd: int | Unset = UNSET
    unpriced: int | Unset = UNSET
    unrealized_usd: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        long_usd = self.long_usd

        nearest_liquidation: float | None | Unset
        if isinstance(self.nearest_liquidation, Unset):
            nearest_liquidation = UNSET
        else:
            nearest_liquidation = self.nearest_liquidation

        nearest_market = self.nearest_market

        positions = self.positions

        short_usd = self.short_usd

        unpriced = self.unpriced

        unrealized_usd = self.unrealized_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if long_usd is not UNSET:
            field_dict["long_usd"] = long_usd
        if nearest_liquidation is not UNSET:
            field_dict["nearest_liquidation"] = nearest_liquidation
        if nearest_market is not UNSET:
            field_dict["nearest_market"] = nearest_market
        if positions is not UNSET:
            field_dict["positions"] = positions
        if short_usd is not UNSET:
            field_dict["short_usd"] = short_usd
        if unpriced is not UNSET:
            field_dict["unpriced"] = unpriced
        if unrealized_usd is not UNSET:
            field_dict["unrealized_usd"] = unrealized_usd

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        long_usd = d.pop("long_usd", UNSET)

        def _parse_nearest_liquidation(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        nearest_liquidation = _parse_nearest_liquidation(
            d.pop("nearest_liquidation", UNSET)
        )

        nearest_market = d.pop("nearest_market", UNSET)

        positions = d.pop("positions", UNSET)

        short_usd = d.pop("short_usd", UNSET)

        unpriced = d.pop("unpriced", UNSET)

        unrealized_usd = d.pop("unrealized_usd", UNSET)

        pulsight_internal_core_domain_perps_held = cls(
            long_usd=long_usd,
            nearest_liquidation=nearest_liquidation,
            nearest_market=nearest_market,
            positions=positions,
            short_usd=short_usd,
            unpriced=unpriced,
            unrealized_usd=unrealized_usd,
        )

        pulsight_internal_core_domain_perps_held.additional_properties = d
        return pulsight_internal_core_domain_perps_held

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
