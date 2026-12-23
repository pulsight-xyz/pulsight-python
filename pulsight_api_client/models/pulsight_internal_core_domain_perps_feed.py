from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_feed_last_hour import (
        PulsightInternalCoreDomainPerpsFeedLastHour,
    )
    from ..models.pulsight_internal_core_domain_perps_feed_trade import (
        PulsightInternalCoreDomainPerpsFeedTrade,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsFeed")


@_attrs_define
class PulsightInternalCoreDomainPerpsFeed:
    """
    Attributes:
        at (str | Unset):
        closed (list[PulsightInternalCoreDomainPerpsFeedTrade] | Unset):
        last_hour (PulsightInternalCoreDomainPerpsFeedLastHour | Unset):
        liquidated (list[PulsightInternalCoreDomainPerpsFeedTrade] | Unset):
        opened (list[PulsightInternalCoreDomainPerpsFeedTrade] | Unset):
        through_slot (int | Unset): The last slot read. The live stream follows from there.
    """

    at: str | Unset = UNSET
    closed: list[PulsightInternalCoreDomainPerpsFeedTrade] | Unset = UNSET
    last_hour: PulsightInternalCoreDomainPerpsFeedLastHour | Unset = UNSET
    liquidated: list[PulsightInternalCoreDomainPerpsFeedTrade] | Unset = UNSET
    opened: list[PulsightInternalCoreDomainPerpsFeedTrade] | Unset = UNSET
    through_slot: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        closed: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.closed, Unset):
            closed = []
            for closed_item_data in self.closed:
                closed_item = closed_item_data.to_dict()
                closed.append(closed_item)

        last_hour: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_hour, Unset):
            last_hour = self.last_hour.to_dict()

        liquidated: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.liquidated, Unset):
            liquidated = []
            for liquidated_item_data in self.liquidated:
                liquidated_item = liquidated_item_data.to_dict()
                liquidated.append(liquidated_item)

        opened: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.opened, Unset):
            opened = []
            for opened_item_data in self.opened:
                opened_item = opened_item_data.to_dict()
                opened.append(opened_item)

        through_slot = self.through_slot

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if closed is not UNSET:
            field_dict["closed"] = closed
        if last_hour is not UNSET:
            field_dict["last_hour"] = last_hour
        if liquidated is not UNSET:
            field_dict["liquidated"] = liquidated
        if opened is not UNSET:
            field_dict["opened"] = opened
        if through_slot is not UNSET:
            field_dict["through_slot"] = through_slot

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_feed_last_hour import (
            PulsightInternalCoreDomainPerpsFeedLastHour,
        )
        from ..models.pulsight_internal_core_domain_perps_feed_trade import (
            PulsightInternalCoreDomainPerpsFeedTrade,
        )

        d = dict(src_dict)
        at = d.pop("at", UNSET)

        _closed = d.pop("closed", UNSET)
        closed: list[PulsightInternalCoreDomainPerpsFeedTrade] | Unset = UNSET
        if _closed is not UNSET:
            closed = []
            for closed_item_data in _closed:
                closed_item = PulsightInternalCoreDomainPerpsFeedTrade.from_dict(
                    closed_item_data
                )

                closed.append(closed_item)

        _last_hour = d.pop("last_hour", UNSET)
        last_hour: PulsightInternalCoreDomainPerpsFeedLastHour | Unset
        if isinstance(_last_hour, Unset):
            last_hour = UNSET
        else:
            last_hour = PulsightInternalCoreDomainPerpsFeedLastHour.from_dict(
                _last_hour
            )

        _liquidated = d.pop("liquidated", UNSET)
        liquidated: list[PulsightInternalCoreDomainPerpsFeedTrade] | Unset = UNSET
        if _liquidated is not UNSET:
            liquidated = []
            for liquidated_item_data in _liquidated:
                liquidated_item = PulsightInternalCoreDomainPerpsFeedTrade.from_dict(
                    liquidated_item_data
                )

                liquidated.append(liquidated_item)

        _opened = d.pop("opened", UNSET)
        opened: list[PulsightInternalCoreDomainPerpsFeedTrade] | Unset = UNSET
        if _opened is not UNSET:
            opened = []
            for opened_item_data in _opened:
                opened_item = PulsightInternalCoreDomainPerpsFeedTrade.from_dict(
                    opened_item_data
                )

                opened.append(opened_item)

        through_slot = d.pop("through_slot", UNSET)

        pulsight_internal_core_domain_perps_feed = cls(
            at=at,
            closed=closed,
            last_hour=last_hour,
            liquidated=liquidated,
            opened=opened,
            through_slot=through_slot,
        )

        pulsight_internal_core_domain_perps_feed.additional_properties = d
        return pulsight_internal_core_domain_perps_feed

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
