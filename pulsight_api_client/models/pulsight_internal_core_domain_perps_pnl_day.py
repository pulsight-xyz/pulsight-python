from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsPnlDay")


@_attrs_define
class PulsightInternalCoreDomainPerpsPnlDay:
    """
    Attributes:
        closed (int | Unset):
        day (str | Unset):
        net (PulsightInternalCoreDomainPerpsMoney | Unset):
        volume (PulsightInternalCoreDomainPerpsMoney | Unset):
        won (int | Unset):
        won_sol (int | Unset):
    """

    closed: int | Unset = UNSET
    day: str | Unset = UNSET
    net: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    volume: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    won: int | Unset = UNSET
    won_sol: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        closed = self.closed

        day = self.day

        net: dict[str, Any] | Unset = UNSET
        if not isinstance(self.net, Unset):
            net = self.net.to_dict()

        volume: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume, Unset):
            volume = self.volume.to_dict()

        won = self.won

        won_sol = self.won_sol

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if closed is not UNSET:
            field_dict["closed"] = closed
        if day is not UNSET:
            field_dict["day"] = day
        if net is not UNSET:
            field_dict["net"] = net
        if volume is not UNSET:
            field_dict["volume"] = volume
        if won is not UNSET:
            field_dict["won"] = won
        if won_sol is not UNSET:
            field_dict["won_sol"] = won_sol

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        d = dict(src_dict)
        closed = d.pop("closed", UNSET)

        day = d.pop("day", UNSET)

        _net = d.pop("net", UNSET)
        net: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_net, Unset):
            net = UNSET
        else:
            net = PulsightInternalCoreDomainPerpsMoney.from_dict(_net)

        _volume = d.pop("volume", UNSET)
        volume: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume, Unset):
            volume = UNSET
        else:
            volume = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume)

        won = d.pop("won", UNSET)

        won_sol = d.pop("won_sol", UNSET)

        pulsight_internal_core_domain_perps_pnl_day = cls(
            closed=closed,
            day=day,
            net=net,
            volume=volume,
            won=won,
            won_sol=won_sol,
        )

        pulsight_internal_core_domain_perps_pnl_day.additional_properties = d
        return pulsight_internal_core_domain_perps_pnl_day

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
