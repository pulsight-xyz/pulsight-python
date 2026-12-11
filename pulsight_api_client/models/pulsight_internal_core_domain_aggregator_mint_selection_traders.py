from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_aggregator_mint_selection_stats import (
        PulsightInternalCoreDomainAggregatorMintSelectionStats,
    )
    from ..models.pulsight_internal_core_domain_aggregator_mint_selection_trader import (
        PulsightInternalCoreDomainAggregatorMintSelectionTrader,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorMintSelectionTraders")


@_attrs_define
class PulsightInternalCoreDomainAggregatorMintSelectionTraders:
    """
    Attributes:
        has_more (bool | Unset):
        ranked_within (int | Unset):
        stats (PulsightInternalCoreDomainAggregatorMintSelectionStats | Unset):
        traders (list[PulsightInternalCoreDomainAggregatorMintSelectionTrader] | Unset):
    """

    has_more: bool | Unset = UNSET
    ranked_within: int | Unset = UNSET
    stats: PulsightInternalCoreDomainAggregatorMintSelectionStats | Unset = UNSET
    traders: list[PulsightInternalCoreDomainAggregatorMintSelectionTrader] | Unset = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        has_more = self.has_more

        ranked_within = self.ranked_within

        stats: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stats, Unset):
            stats = self.stats.to_dict()

        traders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.traders, Unset):
            traders = []
            for traders_item_data in self.traders:
                traders_item = traders_item_data.to_dict()
                traders.append(traders_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if has_more is not UNSET:
            field_dict["has_more"] = has_more
        if ranked_within is not UNSET:
            field_dict["ranked_within"] = ranked_within
        if stats is not UNSET:
            field_dict["stats"] = stats
        if traders is not UNSET:
            field_dict["traders"] = traders

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_aggregator_mint_selection_stats import (
            PulsightInternalCoreDomainAggregatorMintSelectionStats,
        )
        from ..models.pulsight_internal_core_domain_aggregator_mint_selection_trader import (
            PulsightInternalCoreDomainAggregatorMintSelectionTrader,
        )

        d = dict(src_dict)
        has_more = d.pop("has_more", UNSET)

        ranked_within = d.pop("ranked_within", UNSET)

        _stats = d.pop("stats", UNSET)
        stats: PulsightInternalCoreDomainAggregatorMintSelectionStats | Unset
        if isinstance(_stats, Unset):
            stats = UNSET
        else:
            stats = PulsightInternalCoreDomainAggregatorMintSelectionStats.from_dict(
                _stats
            )

        _traders = d.pop("traders", UNSET)
        traders: (
            list[PulsightInternalCoreDomainAggregatorMintSelectionTrader] | Unset
        ) = UNSET
        if _traders is not UNSET:
            traders = []
            for traders_item_data in _traders:
                traders_item = (
                    PulsightInternalCoreDomainAggregatorMintSelectionTrader.from_dict(
                        traders_item_data
                    )
                )

                traders.append(traders_item)

        pulsight_internal_core_domain_aggregator_mint_selection_traders = cls(
            has_more=has_more,
            ranked_within=ranked_within,
            stats=stats,
            traders=traders,
        )

        pulsight_internal_core_domain_aggregator_mint_selection_traders.additional_properties = d
        return pulsight_internal_core_domain_aggregator_mint_selection_traders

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
