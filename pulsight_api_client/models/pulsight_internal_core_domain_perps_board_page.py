from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_period import (
    PulsightInternalCoreDomainPerpsPeriod,
)
from ..models.pulsight_internal_core_domain_perps_scope import (
    PulsightInternalCoreDomainPerpsScope,
)
from ..models.pulsight_internal_core_domain_perps_unit import (
    PulsightInternalCoreDomainPerpsUnit,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_board_row import (
        PulsightInternalCoreDomainPerpsBoardRow,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsBoardPage")


@_attrs_define
class PulsightInternalCoreDomainPerpsBoardPage:
    """
    Attributes:
        computed_at (None | str | Unset): When the period's figures were last computed.
        items (list[PulsightInternalCoreDomainPerpsBoardRow] | Unset):
        min_closed (int | Unset): How many closed positions a trader needs to rank on win rate, return, profit
            factor, hold time or leverage.
        period (PulsightInternalCoreDomainPerpsPeriod | Unset):
        scope (PulsightInternalCoreDomainPerpsScope | Unset):
        total (int | Unset):
        unit (PulsightInternalCoreDomainPerpsUnit | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    computed_at: None | str | Unset = UNSET
    items: list[PulsightInternalCoreDomainPerpsBoardRow] | Unset = UNSET
    min_closed: int | Unset = UNSET
    period: PulsightInternalCoreDomainPerpsPeriod | Unset = UNSET
    scope: PulsightInternalCoreDomainPerpsScope | Unset = UNSET
    total: int | Unset = UNSET
    unit: PulsightInternalCoreDomainPerpsUnit | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        computed_at: None | str | Unset
        if isinstance(self.computed_at, Unset):
            computed_at = UNSET
        else:
            computed_at = self.computed_at

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        min_closed = self.min_closed

        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.value

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        total = self.total

        unit: str | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit.value

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if computed_at is not UNSET:
            field_dict["computed_at"] = computed_at
        if items is not UNSET:
            field_dict["items"] = items
        if min_closed is not UNSET:
            field_dict["min_closed"] = min_closed
        if period is not UNSET:
            field_dict["period"] = period
        if scope is not UNSET:
            field_dict["scope"] = scope
        if total is not UNSET:
            field_dict["total"] = total
        if unit is not UNSET:
            field_dict["unit"] = unit
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_board_row import (
            PulsightInternalCoreDomainPerpsBoardRow,
        )

        d = dict(src_dict)

        def _parse_computed_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        computed_at = _parse_computed_at(d.pop("computed_at", UNSET))

        _items = d.pop("items", UNSET)
        items: list[PulsightInternalCoreDomainPerpsBoardRow] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = PulsightInternalCoreDomainPerpsBoardRow.from_dict(
                    items_item_data
                )

                items.append(items_item)

        min_closed = d.pop("min_closed", UNSET)

        _period = d.pop("period", UNSET)
        period: PulsightInternalCoreDomainPerpsPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = PulsightInternalCoreDomainPerpsPeriod(_period)

        _scope = d.pop("scope", UNSET)
        scope: PulsightInternalCoreDomainPerpsScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = PulsightInternalCoreDomainPerpsScope(_scope)

        total = d.pop("total", UNSET)

        _unit = d.pop("unit", UNSET)
        unit: PulsightInternalCoreDomainPerpsUnit | Unset
        if isinstance(_unit, Unset):
            unit = UNSET
        else:
            unit = PulsightInternalCoreDomainPerpsUnit(_unit)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_board_page = cls(
            computed_at=computed_at,
            items=items,
            min_closed=min_closed,
            period=period,
            scope=scope,
            total=total,
            unit=unit,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_board_page.additional_properties = d
        return pulsight_internal_core_domain_perps_board_page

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
