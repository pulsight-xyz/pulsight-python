from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestPerpHeld")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestPerpHeld:
    """
    Attributes:
        entry_price (float | Unset):
        liquidation_price (float | Unset): The mark price that would close it by force. Absent when none would.
        margin_usd (float | Unset):
        size (float | Unset):
    """

    entry_price: float | Unset = UNSET
    liquidation_price: float | Unset = UNSET
    margin_usd: float | Unset = UNSET
    size: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entry_price = self.entry_price

        liquidation_price = self.liquidation_price

        margin_usd = self.margin_usd

        size = self.size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if entry_price is not UNSET:
            field_dict["entry_price"] = entry_price
        if liquidation_price is not UNSET:
            field_dict["liquidation_price"] = liquidation_price
        if margin_usd is not UNSET:
            field_dict["margin_usd"] = margin_usd
        if size is not UNSET:
            field_dict["size"] = size

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        entry_price = d.pop("entry_price", UNSET)

        liquidation_price = d.pop("liquidation_price", UNSET)

        margin_usd = d.pop("margin_usd", UNSET)

        size = d.pop("size", UNSET)

        pulsight_internal_core_usecases_backtest_perp_held = cls(
            entry_price=entry_price,
            liquidation_price=liquidation_price,
            margin_usd=margin_usd,
            size=size,
        )

        pulsight_internal_core_usecases_backtest_perp_held.additional_properties = d
        return pulsight_internal_core_usecases_backtest_perp_held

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
