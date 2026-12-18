from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_aggregator_clause_figure import (
        PulsightInternalCoreDomainAggregatorClauseFigure,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorCashbackBoardRowFigures")


@_attrs_define
class PulsightInternalCoreDomainAggregatorCashbackBoardRowFigures:
    """Figures are the figures the request's `f=` clauses compared on this
    wallet, keyed by each clause's key as sent (`net_profit_7d`). Absent
    without a clause on a figure; a `tags` or `label` clause has none.

    """

    additional_properties: dict[
        str, PulsightInternalCoreDomainAggregatorClauseFigure
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_aggregator_clause_figure import (
            PulsightInternalCoreDomainAggregatorClauseFigure,
        )

        d = dict(src_dict)
        pulsight_internal_core_domain_aggregator_cashback_board_row_figures = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = (
                PulsightInternalCoreDomainAggregatorClauseFigure.from_dict(prop_dict)
            )

            additional_properties[prop_name] = additional_property

        pulsight_internal_core_domain_aggregator_cashback_board_row_figures.additional_properties = additional_properties
        return pulsight_internal_core_domain_aggregator_cashback_board_row_figures

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> PulsightInternalCoreDomainAggregatorClauseFigure:
        return self.additional_properties[key]

    def __setitem__(
        self, key: str, value: PulsightInternalCoreDomainAggregatorClauseFigure
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
