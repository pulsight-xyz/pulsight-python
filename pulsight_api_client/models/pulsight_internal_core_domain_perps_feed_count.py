from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsFeedCount")


@_attrs_define
class PulsightInternalCoreDomainPerpsFeedCount:
    """
    Attributes:
        count (int | Unset):
        value_usd (int | Unset):
    """

    count: int | Unset = UNSET
    value_usd: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        value_usd = self.value_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if value_usd is not UNSET:
            field_dict["value_usd"] = value_usd

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        count = d.pop("count", UNSET)

        value_usd = d.pop("value_usd", UNSET)

        pulsight_internal_core_domain_perps_feed_count = cls(
            count=count,
            value_usd=value_usd,
        )

        pulsight_internal_core_domain_perps_feed_count.additional_properties = d
        return pulsight_internal_core_domain_perps_feed_count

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
