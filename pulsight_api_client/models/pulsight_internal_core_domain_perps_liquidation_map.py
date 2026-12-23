from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_liquidation_group import (
    PulsightInternalCoreDomainPerpsLiquidationGroup,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_liquidation_bucket import (
        PulsightInternalCoreDomainPerpsLiquidationBucket,
    )
    from ..models.pulsight_internal_core_domain_perps_liquidation_move import (
        PulsightInternalCoreDomainPerpsLiquidationMove,
    )
    from ..models.pulsight_internal_core_domain_perps_side_share import (
        PulsightInternalCoreDomainPerpsSideShare,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsLiquidationMap")


@_attrs_define
class PulsightInternalCoreDomainPerpsLiquidationMap:
    """
    Attributes:
        at (str | Unset):
        buckets (list[PulsightInternalCoreDomainPerpsLiquidationBucket] | Unset):
        group (PulsightInternalCoreDomainPerpsLiquidationGroup | Unset):
        mark_price (float | None | Unset):
        market (str | Unset):
        moves (list[PulsightInternalCoreDomainPerpsLiquidationMove] | Unset):
        positions (int | Unset):
        side (PulsightInternalCoreDomainPerpsSideShare | Unset):
        step (float | Unset): The width of a bucket, as a share of the mark price.
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        without_price_usd (int | Unset): The value of the positions whose liquidation price is not known, or that this
            market alone cannot close.
    """

    at: str | Unset = UNSET
    buckets: list[PulsightInternalCoreDomainPerpsLiquidationBucket] | Unset = UNSET
    group: PulsightInternalCoreDomainPerpsLiquidationGroup | Unset = UNSET
    mark_price: float | None | Unset = UNSET
    market: str | Unset = UNSET
    moves: list[PulsightInternalCoreDomainPerpsLiquidationMove] | Unset = UNSET
    positions: int | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSideShare | Unset = UNSET
    step: float | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    without_price_usd: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        buckets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.buckets, Unset):
            buckets = []
            for buckets_item_data in self.buckets:
                buckets_item = buckets_item_data.to_dict()
                buckets.append(buckets_item)

        group: str | Unset = UNSET
        if not isinstance(self.group, Unset):
            group = self.group.value

        mark_price: float | None | Unset
        if isinstance(self.mark_price, Unset):
            mark_price = UNSET
        else:
            mark_price = self.mark_price

        market = self.market

        moves: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.moves, Unset):
            moves = []
            for moves_item_data in self.moves:
                moves_item = moves_item_data.to_dict()
                moves.append(moves_item)

        positions = self.positions

        side: dict[str, Any] | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.to_dict()

        step = self.step

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        without_price_usd = self.without_price_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if buckets is not UNSET:
            field_dict["buckets"] = buckets
        if group is not UNSET:
            field_dict["group"] = group
        if mark_price is not UNSET:
            field_dict["mark_price"] = mark_price
        if market is not UNSET:
            field_dict["market"] = market
        if moves is not UNSET:
            field_dict["moves"] = moves
        if positions is not UNSET:
            field_dict["positions"] = positions
        if side is not UNSET:
            field_dict["side"] = side
        if step is not UNSET:
            field_dict["step"] = step
        if venue is not UNSET:
            field_dict["venue"] = venue
        if without_price_usd is not UNSET:
            field_dict["without_price_usd"] = without_price_usd

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_liquidation_bucket import (
            PulsightInternalCoreDomainPerpsLiquidationBucket,
        )
        from ..models.pulsight_internal_core_domain_perps_liquidation_move import (
            PulsightInternalCoreDomainPerpsLiquidationMove,
        )
        from ..models.pulsight_internal_core_domain_perps_side_share import (
            PulsightInternalCoreDomainPerpsSideShare,
        )

        d = dict(src_dict)
        at = d.pop("at", UNSET)

        _buckets = d.pop("buckets", UNSET)
        buckets: list[PulsightInternalCoreDomainPerpsLiquidationBucket] | Unset = UNSET
        if _buckets is not UNSET:
            buckets = []
            for buckets_item_data in _buckets:
                buckets_item = (
                    PulsightInternalCoreDomainPerpsLiquidationBucket.from_dict(
                        buckets_item_data
                    )
                )

                buckets.append(buckets_item)

        _group = d.pop("group", UNSET)
        group: PulsightInternalCoreDomainPerpsLiquidationGroup | Unset
        if isinstance(_group, Unset):
            group = UNSET
        else:
            group = PulsightInternalCoreDomainPerpsLiquidationGroup(_group)

        def _parse_mark_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mark_price = _parse_mark_price(d.pop("mark_price", UNSET))

        market = d.pop("market", UNSET)

        _moves = d.pop("moves", UNSET)
        moves: list[PulsightInternalCoreDomainPerpsLiquidationMove] | Unset = UNSET
        if _moves is not UNSET:
            moves = []
            for moves_item_data in _moves:
                moves_item = PulsightInternalCoreDomainPerpsLiquidationMove.from_dict(
                    moves_item_data
                )

                moves.append(moves_item)

        positions = d.pop("positions", UNSET)

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainPerpsSideShare | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainPerpsSideShare.from_dict(_side)

        step = d.pop("step", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        without_price_usd = d.pop("without_price_usd", UNSET)

        pulsight_internal_core_domain_perps_liquidation_map = cls(
            at=at,
            buckets=buckets,
            group=group,
            mark_price=mark_price,
            market=market,
            moves=moves,
            positions=positions,
            side=side,
            step=step,
            venue=venue,
            without_price_usd=without_price_usd,
        )

        pulsight_internal_core_domain_perps_liquidation_map.additional_properties = d
        return pulsight_internal_core_domain_perps_liquidation_map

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
