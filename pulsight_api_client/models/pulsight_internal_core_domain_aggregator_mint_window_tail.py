from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_aggregator_mint_window_tail_bucket import (
        PulsightInternalCoreDomainAggregatorMintWindowTailBucket,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorMintWindowTail")


@_attrs_define
class PulsightInternalCoreDomainAggregatorMintWindowTail:
    """
    Attributes:
        buckets (list[PulsightInternalCoreDomainAggregatorMintWindowTailBucket] | Unset): Buckets are the window's
            buckets with a trade that start before Until,
            oldest first.
        next_open_usd (float | Unset): NextOpenUsd is the opening price in USD per whole token of the window's
            first priced bucket starting at or after Until: the window's open once
            every priced bucket of Buckets has left it. Omitted when no trade of the
            window from Until on is priced.
        step_secs (int | Unset): StepSecs is the width of one bucket in seconds: 1 on the 1m window, 60
            on the 5m and 1h windows, which sum whole minutes.
        until (str | Unset): Until is the first second Buckets do not cover: every bucket of the
            window that starts before it is in Buckets, and the next one starts at
            or after it.
    """

    buckets: list[PulsightInternalCoreDomainAggregatorMintWindowTailBucket] | Unset = (
        UNSET
    )
    next_open_usd: float | Unset = UNSET
    step_secs: int | Unset = UNSET
    until: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        buckets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.buckets, Unset):
            buckets = []
            for buckets_item_data in self.buckets:
                buckets_item = buckets_item_data.to_dict()
                buckets.append(buckets_item)

        next_open_usd = self.next_open_usd

        step_secs = self.step_secs

        until = self.until

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if buckets is not UNSET:
            field_dict["buckets"] = buckets
        if next_open_usd is not UNSET:
            field_dict["next_open_usd"] = next_open_usd
        if step_secs is not UNSET:
            field_dict["step_secs"] = step_secs
        if until is not UNSET:
            field_dict["until"] = until

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_aggregator_mint_window_tail_bucket import (
            PulsightInternalCoreDomainAggregatorMintWindowTailBucket,
        )

        d = dict(src_dict)
        _buckets = d.pop("buckets", UNSET)
        buckets: (
            list[PulsightInternalCoreDomainAggregatorMintWindowTailBucket] | Unset
        ) = UNSET
        if _buckets is not UNSET:
            buckets = []
            for buckets_item_data in _buckets:
                buckets_item = (
                    PulsightInternalCoreDomainAggregatorMintWindowTailBucket.from_dict(
                        buckets_item_data
                    )
                )

                buckets.append(buckets_item)

        next_open_usd = d.pop("next_open_usd", UNSET)

        step_secs = d.pop("step_secs", UNSET)

        until = d.pop("until", UNSET)

        pulsight_internal_core_domain_aggregator_mint_window_tail = cls(
            buckets=buckets,
            next_open_usd=next_open_usd,
            step_secs=step_secs,
            until=until,
        )

        pulsight_internal_core_domain_aggregator_mint_window_tail.additional_properties = d
        return pulsight_internal_core_domain_aggregator_mint_window_tail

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
