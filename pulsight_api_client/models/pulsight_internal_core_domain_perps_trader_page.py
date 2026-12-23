from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_tag import (
    PulsightInternalCoreDomainPerpsTag,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_figures import (
        PulsightInternalCoreDomainPerpsFigures,
    )
    from ..models.pulsight_internal_core_domain_perps_held import (
        PulsightInternalCoreDomainPerpsHeld,
    )
    from ..models.pulsight_internal_core_domain_perps_return_counts import (
        PulsightInternalCoreDomainPerpsReturnCounts,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsTraderPage")


@_attrs_define
class PulsightInternalCoreDomainPerpsTraderPage:
    """
    Attributes:
        computed_at (None | str | Unset):
        figures (list[PulsightInternalCoreDomainPerpsFigures] | Unset):
        held (PulsightInternalCoreDomainPerpsHeld | Unset):
        held_tags (list[PulsightInternalCoreDomainPerpsTag] | Unset): The tags of the positions open now. Those of each
            period are in `figures`.
        label (str | Unset):
        label_type (str | Unset):
        returns (list[PulsightInternalCoreDomainPerpsReturnCounts] | Unset): One entry for each period and venue with a
            closed position.
        traded (bool | Unset): False for a wallet with no perpetual trade on record.
        wallet_address (str | Unset):
    """

    computed_at: None | str | Unset = UNSET
    figures: list[PulsightInternalCoreDomainPerpsFigures] | Unset = UNSET
    held: PulsightInternalCoreDomainPerpsHeld | Unset = UNSET
    held_tags: list[PulsightInternalCoreDomainPerpsTag] | Unset = UNSET
    label: str | Unset = UNSET
    label_type: str | Unset = UNSET
    returns: list[PulsightInternalCoreDomainPerpsReturnCounts] | Unset = UNSET
    traded: bool | Unset = UNSET
    wallet_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        computed_at: None | str | Unset
        if isinstance(self.computed_at, Unset):
            computed_at = UNSET
        else:
            computed_at = self.computed_at

        figures: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.figures, Unset):
            figures = []
            for figures_item_data in self.figures:
                figures_item = figures_item_data.to_dict()
                figures.append(figures_item)

        held: dict[str, Any] | Unset = UNSET
        if not isinstance(self.held, Unset):
            held = self.held.to_dict()

        held_tags: list[str] | Unset = UNSET
        if not isinstance(self.held_tags, Unset):
            held_tags = []
            for held_tags_item_data in self.held_tags:
                held_tags_item = held_tags_item_data.value
                held_tags.append(held_tags_item)

        label = self.label

        label_type = self.label_type

        returns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.returns, Unset):
            returns = []
            for returns_item_data in self.returns:
                returns_item = returns_item_data.to_dict()
                returns.append(returns_item)

        traded = self.traded

        wallet_address = self.wallet_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if computed_at is not UNSET:
            field_dict["computed_at"] = computed_at
        if figures is not UNSET:
            field_dict["figures"] = figures
        if held is not UNSET:
            field_dict["held"] = held
        if held_tags is not UNSET:
            field_dict["held_tags"] = held_tags
        if label is not UNSET:
            field_dict["label"] = label
        if label_type is not UNSET:
            field_dict["label_type"] = label_type
        if returns is not UNSET:
            field_dict["returns"] = returns
        if traded is not UNSET:
            field_dict["traded"] = traded
        if wallet_address is not UNSET:
            field_dict["wallet_address"] = wallet_address

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_figures import (
            PulsightInternalCoreDomainPerpsFigures,
        )
        from ..models.pulsight_internal_core_domain_perps_held import (
            PulsightInternalCoreDomainPerpsHeld,
        )
        from ..models.pulsight_internal_core_domain_perps_return_counts import (
            PulsightInternalCoreDomainPerpsReturnCounts,
        )

        d = dict(src_dict)

        def _parse_computed_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        computed_at = _parse_computed_at(d.pop("computed_at", UNSET))

        _figures = d.pop("figures", UNSET)
        figures: list[PulsightInternalCoreDomainPerpsFigures] | Unset = UNSET
        if _figures is not UNSET:
            figures = []
            for figures_item_data in _figures:
                figures_item = PulsightInternalCoreDomainPerpsFigures.from_dict(
                    figures_item_data
                )

                figures.append(figures_item)

        _held = d.pop("held", UNSET)
        held: PulsightInternalCoreDomainPerpsHeld | Unset
        if isinstance(_held, Unset):
            held = UNSET
        else:
            held = PulsightInternalCoreDomainPerpsHeld.from_dict(_held)

        _held_tags = d.pop("held_tags", UNSET)
        held_tags: list[PulsightInternalCoreDomainPerpsTag] | Unset = UNSET
        if _held_tags is not UNSET:
            held_tags = []
            for held_tags_item_data in _held_tags:
                held_tags_item = PulsightInternalCoreDomainPerpsTag(held_tags_item_data)

                held_tags.append(held_tags_item)

        label = d.pop("label", UNSET)

        label_type = d.pop("label_type", UNSET)

        _returns = d.pop("returns", UNSET)
        returns: list[PulsightInternalCoreDomainPerpsReturnCounts] | Unset = UNSET
        if _returns is not UNSET:
            returns = []
            for returns_item_data in _returns:
                returns_item = PulsightInternalCoreDomainPerpsReturnCounts.from_dict(
                    returns_item_data
                )

                returns.append(returns_item)

        traded = d.pop("traded", UNSET)

        wallet_address = d.pop("wallet_address", UNSET)

        pulsight_internal_core_domain_perps_trader_page = cls(
            computed_at=computed_at,
            figures=figures,
            held=held,
            held_tags=held_tags,
            label=label,
            label_type=label_type,
            returns=returns,
            traded=traded,
            wallet_address=wallet_address,
        )

        pulsight_internal_core_domain_perps_trader_page.additional_properties = d
        return pulsight_internal_core_domain_perps_trader_page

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
