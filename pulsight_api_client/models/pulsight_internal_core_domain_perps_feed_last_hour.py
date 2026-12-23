from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_feed_count import (
        PulsightInternalCoreDomainPerpsFeedCount,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsFeedLastHour")


@_attrs_define
class PulsightInternalCoreDomainPerpsFeedLastHour:
    """
    Attributes:
        closed (PulsightInternalCoreDomainPerpsFeedCount | Unset):
        liquidated (PulsightInternalCoreDomainPerpsFeedCount | Unset):
        opened (PulsightInternalCoreDomainPerpsFeedCount | Unset):
    """

    closed: PulsightInternalCoreDomainPerpsFeedCount | Unset = UNSET
    liquidated: PulsightInternalCoreDomainPerpsFeedCount | Unset = UNSET
    opened: PulsightInternalCoreDomainPerpsFeedCount | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        closed: dict[str, Any] | Unset = UNSET
        if not isinstance(self.closed, Unset):
            closed = self.closed.to_dict()

        liquidated: dict[str, Any] | Unset = UNSET
        if not isinstance(self.liquidated, Unset):
            liquidated = self.liquidated.to_dict()

        opened: dict[str, Any] | Unset = UNSET
        if not isinstance(self.opened, Unset):
            opened = self.opened.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if closed is not UNSET:
            field_dict["closed"] = closed
        if liquidated is not UNSET:
            field_dict["liquidated"] = liquidated
        if opened is not UNSET:
            field_dict["opened"] = opened

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_feed_count import (
            PulsightInternalCoreDomainPerpsFeedCount,
        )

        d = dict(src_dict)
        _closed = d.pop("closed", UNSET)
        closed: PulsightInternalCoreDomainPerpsFeedCount | Unset
        if isinstance(_closed, Unset):
            closed = UNSET
        else:
            closed = PulsightInternalCoreDomainPerpsFeedCount.from_dict(_closed)

        _liquidated = d.pop("liquidated", UNSET)
        liquidated: PulsightInternalCoreDomainPerpsFeedCount | Unset
        if isinstance(_liquidated, Unset):
            liquidated = UNSET
        else:
            liquidated = PulsightInternalCoreDomainPerpsFeedCount.from_dict(_liquidated)

        _opened = d.pop("opened", UNSET)
        opened: PulsightInternalCoreDomainPerpsFeedCount | Unset
        if isinstance(_opened, Unset):
            opened = UNSET
        else:
            opened = PulsightInternalCoreDomainPerpsFeedCount.from_dict(_opened)

        pulsight_internal_core_domain_perps_feed_last_hour = cls(
            closed=closed,
            liquidated=liquidated,
            opened=opened,
        )

        pulsight_internal_core_domain_perps_feed_last_hour.additional_properties = d
        return pulsight_internal_core_domain_perps_feed_last_hour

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
