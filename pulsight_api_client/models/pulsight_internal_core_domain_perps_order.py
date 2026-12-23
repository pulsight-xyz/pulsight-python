from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_order_state import (
    PulsightInternalCoreDomainPerpsOrderState,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsOrder")


@_attrs_define
class PulsightInternalCoreDomainPerpsOrder:
    """
    Attributes:
        entire_position (bool | Unset):
        filled_size (float | None | Unset): How much of an order book's order traded. Null on the other venues.
        id (str | Unset):
        kind (str | Unset): `market`, `limit`, `post_only`, `immediate_or_cancel`, `stop_loss` or
            `take_profit`.
        label (str | Unset):
        label_type (str | Unset):
        limit_price (float | None | Unset):
        market (str | Unset):
        placed_at (str | Unset):
        reason (str | Unset): The venue's own word for the last change. Empty when it gives none.
        reduce_only (bool | Unset):
        side (str | Unset): `buy` or `sell`. Empty when the venue does not say.
        signature (str | Unset):
        size (float | None | Unset):
        size_percent (int | None | Unset): The share of the position it closes, for an order sized that way.
        state (PulsightInternalCoreDomainPerpsOrderState | Unset):
        trigger_price (float | None | Unset):
        updated_at (str | Unset): When it last changed or traded.
        value_usd (int | None | Unset): The size at the order's own price. Null when it has none.
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        wallet_address (str | Unset):
    """

    entire_position: bool | Unset = UNSET
    filled_size: float | None | Unset = UNSET
    id: str | Unset = UNSET
    kind: str | Unset = UNSET
    label: str | Unset = UNSET
    label_type: str | Unset = UNSET
    limit_price: float | None | Unset = UNSET
    market: str | Unset = UNSET
    placed_at: str | Unset = UNSET
    reason: str | Unset = UNSET
    reduce_only: bool | Unset = UNSET
    side: str | Unset = UNSET
    signature: str | Unset = UNSET
    size: float | None | Unset = UNSET
    size_percent: int | None | Unset = UNSET
    state: PulsightInternalCoreDomainPerpsOrderState | Unset = UNSET
    trigger_price: float | None | Unset = UNSET
    updated_at: str | Unset = UNSET
    value_usd: int | None | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    wallet_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entire_position = self.entire_position

        filled_size: float | None | Unset
        if isinstance(self.filled_size, Unset):
            filled_size = UNSET
        else:
            filled_size = self.filled_size

        id = self.id

        kind = self.kind

        label = self.label

        label_type = self.label_type

        limit_price: float | None | Unset
        if isinstance(self.limit_price, Unset):
            limit_price = UNSET
        else:
            limit_price = self.limit_price

        market = self.market

        placed_at = self.placed_at

        reason = self.reason

        reduce_only = self.reduce_only

        side = self.side

        signature = self.signature

        size: float | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        size_percent: int | None | Unset
        if isinstance(self.size_percent, Unset):
            size_percent = UNSET
        else:
            size_percent = self.size_percent

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        trigger_price: float | None | Unset
        if isinstance(self.trigger_price, Unset):
            trigger_price = UNSET
        else:
            trigger_price = self.trigger_price

        updated_at = self.updated_at

        value_usd: int | None | Unset
        if isinstance(self.value_usd, Unset):
            value_usd = UNSET
        else:
            value_usd = self.value_usd

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        wallet_address = self.wallet_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if entire_position is not UNSET:
            field_dict["entire_position"] = entire_position
        if filled_size is not UNSET:
            field_dict["filled_size"] = filled_size
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if label is not UNSET:
            field_dict["label"] = label
        if label_type is not UNSET:
            field_dict["label_type"] = label_type
        if limit_price is not UNSET:
            field_dict["limit_price"] = limit_price
        if market is not UNSET:
            field_dict["market"] = market
        if placed_at is not UNSET:
            field_dict["placed_at"] = placed_at
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reduce_only is not UNSET:
            field_dict["reduce_only"] = reduce_only
        if side is not UNSET:
            field_dict["side"] = side
        if signature is not UNSET:
            field_dict["signature"] = signature
        if size is not UNSET:
            field_dict["size"] = size
        if size_percent is not UNSET:
            field_dict["size_percent"] = size_percent
        if state is not UNSET:
            field_dict["state"] = state
        if trigger_price is not UNSET:
            field_dict["trigger_price"] = trigger_price
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if value_usd is not UNSET:
            field_dict["value_usd"] = value_usd
        if venue is not UNSET:
            field_dict["venue"] = venue
        if wallet_address is not UNSET:
            field_dict["wallet_address"] = wallet_address

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        entire_position = d.pop("entire_position", UNSET)

        def _parse_filled_size(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        filled_size = _parse_filled_size(d.pop("filled_size", UNSET))

        id = d.pop("id", UNSET)

        kind = d.pop("kind", UNSET)

        label = d.pop("label", UNSET)

        label_type = d.pop("label_type", UNSET)

        def _parse_limit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        limit_price = _parse_limit_price(d.pop("limit_price", UNSET))

        market = d.pop("market", UNSET)

        placed_at = d.pop("placed_at", UNSET)

        reason = d.pop("reason", UNSET)

        reduce_only = d.pop("reduce_only", UNSET)

        side = d.pop("side", UNSET)

        signature = d.pop("signature", UNSET)

        def _parse_size(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        def _parse_size_percent(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size_percent = _parse_size_percent(d.pop("size_percent", UNSET))

        _state = d.pop("state", UNSET)
        state: PulsightInternalCoreDomainPerpsOrderState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = PulsightInternalCoreDomainPerpsOrderState(_state)

        def _parse_trigger_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        trigger_price = _parse_trigger_price(d.pop("trigger_price", UNSET))

        updated_at = d.pop("updated_at", UNSET)

        def _parse_value_usd(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        value_usd = _parse_value_usd(d.pop("value_usd", UNSET))

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        wallet_address = d.pop("wallet_address", UNSET)

        pulsight_internal_core_domain_perps_order = cls(
            entire_position=entire_position,
            filled_size=filled_size,
            id=id,
            kind=kind,
            label=label,
            label_type=label_type,
            limit_price=limit_price,
            market=market,
            placed_at=placed_at,
            reason=reason,
            reduce_only=reduce_only,
            side=side,
            signature=signature,
            size=size,
            size_percent=size_percent,
            state=state,
            trigger_price=trigger_price,
            updated_at=updated_at,
            value_usd=value_usd,
            venue=venue,
            wallet_address=wallet_address,
        )

        pulsight_internal_core_domain_perps_order.additional_properties = d
        return pulsight_internal_core_domain_perps_order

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
