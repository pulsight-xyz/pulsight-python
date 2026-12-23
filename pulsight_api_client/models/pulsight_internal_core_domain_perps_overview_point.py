from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsOverviewPoint")


@_attrs_define
class PulsightInternalCoreDomainPerpsOverviewPoint:
    """
    Attributes:
        liquidated_long_usd (int | Unset):
        liquidated_short_usd (int | Unset):
        open_interest_usd (int | None | Unset): What is open at the end of the step. Null before the first one on
            record.
        time (int | Unset): When the step starts, in Unix seconds.
        volume_usd (int | Unset):
    """

    liquidated_long_usd: int | Unset = UNSET
    liquidated_short_usd: int | Unset = UNSET
    open_interest_usd: int | None | Unset = UNSET
    time: int | Unset = UNSET
    volume_usd: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        liquidated_long_usd = self.liquidated_long_usd

        liquidated_short_usd = self.liquidated_short_usd

        open_interest_usd: int | None | Unset
        if isinstance(self.open_interest_usd, Unset):
            open_interest_usd = UNSET
        else:
            open_interest_usd = self.open_interest_usd

        time = self.time

        volume_usd = self.volume_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if liquidated_long_usd is not UNSET:
            field_dict["liquidated_long_usd"] = liquidated_long_usd
        if liquidated_short_usd is not UNSET:
            field_dict["liquidated_short_usd"] = liquidated_short_usd
        if open_interest_usd is not UNSET:
            field_dict["open_interest_usd"] = open_interest_usd
        if time is not UNSET:
            field_dict["time"] = time
        if volume_usd is not UNSET:
            field_dict["volume_usd"] = volume_usd

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        liquidated_long_usd = d.pop("liquidated_long_usd", UNSET)

        liquidated_short_usd = d.pop("liquidated_short_usd", UNSET)

        def _parse_open_interest_usd(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        open_interest_usd = _parse_open_interest_usd(d.pop("open_interest_usd", UNSET))

        time = d.pop("time", UNSET)

        volume_usd = d.pop("volume_usd", UNSET)

        pulsight_internal_core_domain_perps_overview_point = cls(
            liquidated_long_usd=liquidated_long_usd,
            liquidated_short_usd=liquidated_short_usd,
            open_interest_usd=open_interest_usd,
            time=time,
            volume_usd=volume_usd,
        )

        pulsight_internal_core_domain_perps_overview_point.additional_properties = d
        return pulsight_internal_core_domain_perps_overview_point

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
