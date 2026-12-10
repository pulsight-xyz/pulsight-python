from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorCopyRelation")


@_attrs_define
class PulsightInternalCoreDomainAggregatorCopyRelation:
    """
    Attributes:
        avg_lag_slots (float | Unset): AvgLagSlots is the copier's mean delay behind the leader, in slots
            (0 = the same slot).
        days_seen (int | Unset): DaysSeen is the number of days of the window the relation was seen on.
        reverse_tokens (int | Unset): ReverseTokens is the same count in the other direction, at most a
            quarter of Tokens.
        same_slot_share (float | Unset): SameSlotShare is the share of Tokens bought in the leader's own slot,
            0..1.
        tokens (int | Unset): Tokens is the number of tokens the copier bought within 25 slots after
            the leader over the window.
        wallet (str | Unset): Wallet is the other wallet of the relation.
    """

    avg_lag_slots: float | Unset = UNSET
    days_seen: int | Unset = UNSET
    reverse_tokens: int | Unset = UNSET
    same_slot_share: float | Unset = UNSET
    tokens: int | Unset = UNSET
    wallet: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avg_lag_slots = self.avg_lag_slots

        days_seen = self.days_seen

        reverse_tokens = self.reverse_tokens

        same_slot_share = self.same_slot_share

        tokens = self.tokens

        wallet = self.wallet

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avg_lag_slots is not UNSET:
            field_dict["avg_lag_slots"] = avg_lag_slots
        if days_seen is not UNSET:
            field_dict["days_seen"] = days_seen
        if reverse_tokens is not UNSET:
            field_dict["reverse_tokens"] = reverse_tokens
        if same_slot_share is not UNSET:
            field_dict["same_slot_share"] = same_slot_share
        if tokens is not UNSET:
            field_dict["tokens"] = tokens
        if wallet is not UNSET:
            field_dict["wallet"] = wallet

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        avg_lag_slots = d.pop("avg_lag_slots", UNSET)

        days_seen = d.pop("days_seen", UNSET)

        reverse_tokens = d.pop("reverse_tokens", UNSET)

        same_slot_share = d.pop("same_slot_share", UNSET)

        tokens = d.pop("tokens", UNSET)

        wallet = d.pop("wallet", UNSET)

        pulsight_internal_core_domain_aggregator_copy_relation = cls(
            avg_lag_slots=avg_lag_slots,
            days_seen=days_seen,
            reverse_tokens=reverse_tokens,
            same_slot_share=same_slot_share,
            tokens=tokens,
            wallet=wallet,
        )

        pulsight_internal_core_domain_aggregator_copy_relation.additional_properties = d
        return pulsight_internal_core_domain_aggregator_copy_relation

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
