from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_window import (
    PulsightInternalCoreDomainPerpsWindow,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsActivity")


@_attrs_define
class PulsightInternalCoreDomainPerpsActivity:
    """
    Attributes:
        bought_usd (int | Unset):
        change (float | None | Unset): The move of the mark price. Null when the price at the start of the window is not
            known.
        liquidated_long_usd (int | Unset):
        liquidated_short_usd (int | Unset):
        sold_usd (int | Unset):
        traders (int | Unset):
        trades (int | Unset):
        volume (PulsightInternalCoreDomainPerpsMoney | Unset):
        window (PulsightInternalCoreDomainPerpsWindow | Unset):
    """

    bought_usd: int | Unset = UNSET
    change: float | None | Unset = UNSET
    liquidated_long_usd: int | Unset = UNSET
    liquidated_short_usd: int | Unset = UNSET
    sold_usd: int | Unset = UNSET
    traders: int | Unset = UNSET
    trades: int | Unset = UNSET
    volume: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    window: PulsightInternalCoreDomainPerpsWindow | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bought_usd = self.bought_usd

        change: float | None | Unset
        if isinstance(self.change, Unset):
            change = UNSET
        else:
            change = self.change

        liquidated_long_usd = self.liquidated_long_usd

        liquidated_short_usd = self.liquidated_short_usd

        sold_usd = self.sold_usd

        traders = self.traders

        trades = self.trades

        volume: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume, Unset):
            volume = self.volume.to_dict()

        window: str | Unset = UNSET
        if not isinstance(self.window, Unset):
            window = self.window.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bought_usd is not UNSET:
            field_dict["bought_usd"] = bought_usd
        if change is not UNSET:
            field_dict["change"] = change
        if liquidated_long_usd is not UNSET:
            field_dict["liquidated_long_usd"] = liquidated_long_usd
        if liquidated_short_usd is not UNSET:
            field_dict["liquidated_short_usd"] = liquidated_short_usd
        if sold_usd is not UNSET:
            field_dict["sold_usd"] = sold_usd
        if traders is not UNSET:
            field_dict["traders"] = traders
        if trades is not UNSET:
            field_dict["trades"] = trades
        if volume is not UNSET:
            field_dict["volume"] = volume
        if window is not UNSET:
            field_dict["window"] = window

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        d = dict(src_dict)
        bought_usd = d.pop("bought_usd", UNSET)

        def _parse_change(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        change = _parse_change(d.pop("change", UNSET))

        liquidated_long_usd = d.pop("liquidated_long_usd", UNSET)

        liquidated_short_usd = d.pop("liquidated_short_usd", UNSET)

        sold_usd = d.pop("sold_usd", UNSET)

        traders = d.pop("traders", UNSET)

        trades = d.pop("trades", UNSET)

        _volume = d.pop("volume", UNSET)
        volume: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume, Unset):
            volume = UNSET
        else:
            volume = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume)

        _window = d.pop("window", UNSET)
        window: PulsightInternalCoreDomainPerpsWindow | Unset
        if isinstance(_window, Unset):
            window = UNSET
        else:
            window = PulsightInternalCoreDomainPerpsWindow(_window)

        pulsight_internal_core_domain_perps_activity = cls(
            bought_usd=bought_usd,
            change=change,
            liquidated_long_usd=liquidated_long_usd,
            liquidated_short_usd=liquidated_short_usd,
            sold_usd=sold_usd,
            traders=traders,
            trades=trades,
            volume=volume,
            window=window,
        )

        pulsight_internal_core_domain_perps_activity.additional_properties = d
        return pulsight_internal_core_domain_perps_activity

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
