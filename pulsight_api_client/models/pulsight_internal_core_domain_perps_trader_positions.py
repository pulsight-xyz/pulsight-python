from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_held import (
        PulsightInternalCoreDomainPerpsHeld,
    )
    from ..models.pulsight_internal_core_domain_perps_position import (
        PulsightInternalCoreDomainPerpsPosition,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsTraderPositions")


@_attrs_define
class PulsightInternalCoreDomainPerpsTraderPositions:
    """
    Attributes:
        at (str | Unset): When the positions were read.
        held (PulsightInternalCoreDomainPerpsHeld | Unset):
        items (list[PulsightInternalCoreDomainPerpsPosition] | Unset):
    """

    at: str | Unset = UNSET
    held: PulsightInternalCoreDomainPerpsHeld | Unset = UNSET
    items: list[PulsightInternalCoreDomainPerpsPosition] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        held: dict[str, Any] | Unset = UNSET
        if not isinstance(self.held, Unset):
            held = self.held.to_dict()

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if held is not UNSET:
            field_dict["held"] = held
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_held import (
            PulsightInternalCoreDomainPerpsHeld,
        )
        from ..models.pulsight_internal_core_domain_perps_position import (
            PulsightInternalCoreDomainPerpsPosition,
        )

        d = dict(src_dict)
        at = d.pop("at", UNSET)

        _held = d.pop("held", UNSET)
        held: PulsightInternalCoreDomainPerpsHeld | Unset
        if isinstance(_held, Unset):
            held = UNSET
        else:
            held = PulsightInternalCoreDomainPerpsHeld.from_dict(_held)

        _items = d.pop("items", UNSET)
        items: list[PulsightInternalCoreDomainPerpsPosition] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = PulsightInternalCoreDomainPerpsPosition.from_dict(
                    items_item_data
                )

                items.append(items_item)

        pulsight_internal_core_domain_perps_trader_positions = cls(
            at=at,
            held=held,
            items=items,
        )

        pulsight_internal_core_domain_perps_trader_positions.additional_properties = d
        return pulsight_internal_core_domain_perps_trader_positions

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
