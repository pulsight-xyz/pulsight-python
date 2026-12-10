from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_aggregator_copy_relation import (
        PulsightInternalCoreDomainAggregatorCopyRelation,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorTraderCopyRelations")


@_attrs_define
class PulsightInternalCoreDomainAggregatorTraderCopyRelations:
    """
    Attributes:
        available (bool | Unset): Available is false while the ledger does not serve copy relations:
            every count then reads 0 and both lists are empty.
        copied_by (list[PulsightInternalCoreDomainAggregatorCopyRelation] | Unset): CopiedBy lists the wallets that copy
            this one, most tokens first, at
            most CopiedByCount and 10 rows.
        copied_by_count (int | Unset): CopiedByCount is the number of wallets that copy this one.
        copied_tokens (int | Unset): CopiedTokens is the number of tokens this wallet bought right after a
            wallet it copies, summed over those wallets.
        copies (list[PulsightInternalCoreDomainAggregatorCopyRelation] | Unset): Copies lists the wallets this one
            copies, most tokens first, at most
            CopiesCount and 10 rows.
        copies_count (int | Unset): CopiesCount is the number of wallets this one copies.
        mature_tokens (int | Unset): MatureTokens is the number of distinct mature tokens this wallet
            bought over the window: the denominator of its copy share.
        wallet (str | Unset): Wallet is the subject wallet.
        window_end (str | Unset): WindowEnd is the last UTC day (YYYY-MM-DD) the relations cover; null
            when the wallet has no copy relation.
    """

    available: bool | Unset = UNSET
    copied_by: list[PulsightInternalCoreDomainAggregatorCopyRelation] | Unset = UNSET
    copied_by_count: int | Unset = UNSET
    copied_tokens: int | Unset = UNSET
    copies: list[PulsightInternalCoreDomainAggregatorCopyRelation] | Unset = UNSET
    copies_count: int | Unset = UNSET
    mature_tokens: int | Unset = UNSET
    wallet: str | Unset = UNSET
    window_end: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        copied_by: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.copied_by, Unset):
            copied_by = []
            for copied_by_item_data in self.copied_by:
                copied_by_item = copied_by_item_data.to_dict()
                copied_by.append(copied_by_item)

        copied_by_count = self.copied_by_count

        copied_tokens = self.copied_tokens

        copies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.copies, Unset):
            copies = []
            for copies_item_data in self.copies:
                copies_item = copies_item_data.to_dict()
                copies.append(copies_item)

        copies_count = self.copies_count

        mature_tokens = self.mature_tokens

        wallet = self.wallet

        window_end = self.window_end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if available is not UNSET:
            field_dict["available"] = available
        if copied_by is not UNSET:
            field_dict["copied_by"] = copied_by
        if copied_by_count is not UNSET:
            field_dict["copied_by_count"] = copied_by_count
        if copied_tokens is not UNSET:
            field_dict["copied_tokens"] = copied_tokens
        if copies is not UNSET:
            field_dict["copies"] = copies
        if copies_count is not UNSET:
            field_dict["copies_count"] = copies_count
        if mature_tokens is not UNSET:
            field_dict["mature_tokens"] = mature_tokens
        if wallet is not UNSET:
            field_dict["wallet"] = wallet
        if window_end is not UNSET:
            field_dict["window_end"] = window_end

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_aggregator_copy_relation import (
            PulsightInternalCoreDomainAggregatorCopyRelation,
        )

        d = dict(src_dict)
        available = d.pop("available", UNSET)

        _copied_by = d.pop("copied_by", UNSET)
        copied_by: list[PulsightInternalCoreDomainAggregatorCopyRelation] | Unset = (
            UNSET
        )
        if _copied_by is not UNSET:
            copied_by = []
            for copied_by_item_data in _copied_by:
                copied_by_item = (
                    PulsightInternalCoreDomainAggregatorCopyRelation.from_dict(
                        copied_by_item_data
                    )
                )

                copied_by.append(copied_by_item)

        copied_by_count = d.pop("copied_by_count", UNSET)

        copied_tokens = d.pop("copied_tokens", UNSET)

        _copies = d.pop("copies", UNSET)
        copies: list[PulsightInternalCoreDomainAggregatorCopyRelation] | Unset = UNSET
        if _copies is not UNSET:
            copies = []
            for copies_item_data in _copies:
                copies_item = (
                    PulsightInternalCoreDomainAggregatorCopyRelation.from_dict(
                        copies_item_data
                    )
                )

                copies.append(copies_item)

        copies_count = d.pop("copies_count", UNSET)

        mature_tokens = d.pop("mature_tokens", UNSET)

        wallet = d.pop("wallet", UNSET)

        window_end = d.pop("window_end", UNSET)

        pulsight_internal_core_domain_aggregator_trader_copy_relations = cls(
            available=available,
            copied_by=copied_by,
            copied_by_count=copied_by_count,
            copied_tokens=copied_tokens,
            copies=copies,
            copies_count=copies_count,
            mature_tokens=mature_tokens,
            wallet=wallet,
            window_end=window_end,
        )

        pulsight_internal_core_domain_aggregator_trader_copy_relations.additional_properties = d
        return pulsight_internal_core_domain_aggregator_trader_copy_relations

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
