from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_side import (
    PulsightInternalCoreDomainPerpsSide,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsPosition")


@_attrs_define
class PulsightInternalCoreDomainPerpsPosition:
    """
    Attributes:
        cost_usd (int | Unset):
        entry_price (float | None | Unset):
        fees_usd (int | Unset):
        funding_usd (int | Unset):
        id (str | Unset):
        label (str | Unset):
        label_type (str | Unset):
        leverage (float | None | Unset): The account's leverage when `shared_margin` is true.
        liquidation_distance (float | None | Unset): How far the mark price is from `liquidation_price`, as a share of
            the mark price.
        liquidation_price (float | None | Unset): The mark price that would close the position by force, every other
            market held
            still. Null when it is not known, or when this market alone cannot close it.
        margin_usd (int | None | Unset): What backs the position, or the whole account when `shared_margin` is true.
        mark_price (float | None | Unset):
        market (str | Unset):
        opened_at (None | str | Unset): Null for a position opened before the first trade on record.
        realized_usd (int | Unset):
        shared_margin (bool | Unset):
        side (PulsightInternalCoreDomainPerpsSide | Unset):
        size (float | Unset): In units of the market's asset.
        stop_price (float | None | Unset): The nearest stop loss waiting. Only a trader's own list states it, and
            `take_profit_price` with it.
        take_profit_price (float | None | Unset):
        unrealized_usd (int | None | Unset):
        updated_at (str | Unset):
        value_usd (int | Unset): The size at the mark price, or at its cost when no mark price is known.
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        wallet_address (str | Unset): Empty while the owner of the account is not known.
    """

    cost_usd: int | Unset = UNSET
    entry_price: float | None | Unset = UNSET
    fees_usd: int | Unset = UNSET
    funding_usd: int | Unset = UNSET
    id: str | Unset = UNSET
    label: str | Unset = UNSET
    label_type: str | Unset = UNSET
    leverage: float | None | Unset = UNSET
    liquidation_distance: float | None | Unset = UNSET
    liquidation_price: float | None | Unset = UNSET
    margin_usd: int | None | Unset = UNSET
    mark_price: float | None | Unset = UNSET
    market: str | Unset = UNSET
    opened_at: None | str | Unset = UNSET
    realized_usd: int | Unset = UNSET
    shared_margin: bool | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSide | Unset = UNSET
    size: float | Unset = UNSET
    stop_price: float | None | Unset = UNSET
    take_profit_price: float | None | Unset = UNSET
    unrealized_usd: int | None | Unset = UNSET
    updated_at: str | Unset = UNSET
    value_usd: int | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    wallet_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cost_usd = self.cost_usd

        entry_price: float | None | Unset
        if isinstance(self.entry_price, Unset):
            entry_price = UNSET
        else:
            entry_price = self.entry_price

        fees_usd = self.fees_usd

        funding_usd = self.funding_usd

        id = self.id

        label = self.label

        label_type = self.label_type

        leverage: float | None | Unset
        if isinstance(self.leverage, Unset):
            leverage = UNSET
        else:
            leverage = self.leverage

        liquidation_distance: float | None | Unset
        if isinstance(self.liquidation_distance, Unset):
            liquidation_distance = UNSET
        else:
            liquidation_distance = self.liquidation_distance

        liquidation_price: float | None | Unset
        if isinstance(self.liquidation_price, Unset):
            liquidation_price = UNSET
        else:
            liquidation_price = self.liquidation_price

        margin_usd: int | None | Unset
        if isinstance(self.margin_usd, Unset):
            margin_usd = UNSET
        else:
            margin_usd = self.margin_usd

        mark_price: float | None | Unset
        if isinstance(self.mark_price, Unset):
            mark_price = UNSET
        else:
            mark_price = self.mark_price

        market = self.market

        opened_at: None | str | Unset
        if isinstance(self.opened_at, Unset):
            opened_at = UNSET
        else:
            opened_at = self.opened_at

        realized_usd = self.realized_usd

        shared_margin = self.shared_margin

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.value

        size = self.size

        stop_price: float | None | Unset
        if isinstance(self.stop_price, Unset):
            stop_price = UNSET
        else:
            stop_price = self.stop_price

        take_profit_price: float | None | Unset
        if isinstance(self.take_profit_price, Unset):
            take_profit_price = UNSET
        else:
            take_profit_price = self.take_profit_price

        unrealized_usd: int | None | Unset
        if isinstance(self.unrealized_usd, Unset):
            unrealized_usd = UNSET
        else:
            unrealized_usd = self.unrealized_usd

        updated_at = self.updated_at

        value_usd = self.value_usd

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        wallet_address = self.wallet_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cost_usd is not UNSET:
            field_dict["cost_usd"] = cost_usd
        if entry_price is not UNSET:
            field_dict["entry_price"] = entry_price
        if fees_usd is not UNSET:
            field_dict["fees_usd"] = fees_usd
        if funding_usd is not UNSET:
            field_dict["funding_usd"] = funding_usd
        if id is not UNSET:
            field_dict["id"] = id
        if label is not UNSET:
            field_dict["label"] = label
        if label_type is not UNSET:
            field_dict["label_type"] = label_type
        if leverage is not UNSET:
            field_dict["leverage"] = leverage
        if liquidation_distance is not UNSET:
            field_dict["liquidation_distance"] = liquidation_distance
        if liquidation_price is not UNSET:
            field_dict["liquidation_price"] = liquidation_price
        if margin_usd is not UNSET:
            field_dict["margin_usd"] = margin_usd
        if mark_price is not UNSET:
            field_dict["mark_price"] = mark_price
        if market is not UNSET:
            field_dict["market"] = market
        if opened_at is not UNSET:
            field_dict["opened_at"] = opened_at
        if realized_usd is not UNSET:
            field_dict["realized_usd"] = realized_usd
        if shared_margin is not UNSET:
            field_dict["shared_margin"] = shared_margin
        if side is not UNSET:
            field_dict["side"] = side
        if size is not UNSET:
            field_dict["size"] = size
        if stop_price is not UNSET:
            field_dict["stop_price"] = stop_price
        if take_profit_price is not UNSET:
            field_dict["take_profit_price"] = take_profit_price
        if unrealized_usd is not UNSET:
            field_dict["unrealized_usd"] = unrealized_usd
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
        cost_usd = d.pop("cost_usd", UNSET)

        def _parse_entry_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        entry_price = _parse_entry_price(d.pop("entry_price", UNSET))

        fees_usd = d.pop("fees_usd", UNSET)

        funding_usd = d.pop("funding_usd", UNSET)

        id = d.pop("id", UNSET)

        label = d.pop("label", UNSET)

        label_type = d.pop("label_type", UNSET)

        def _parse_leverage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        leverage = _parse_leverage(d.pop("leverage", UNSET))

        def _parse_liquidation_distance(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        liquidation_distance = _parse_liquidation_distance(
            d.pop("liquidation_distance", UNSET)
        )

        def _parse_liquidation_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        liquidation_price = _parse_liquidation_price(d.pop("liquidation_price", UNSET))

        def _parse_margin_usd(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        margin_usd = _parse_margin_usd(d.pop("margin_usd", UNSET))

        def _parse_mark_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mark_price = _parse_mark_price(d.pop("mark_price", UNSET))

        market = d.pop("market", UNSET)

        def _parse_opened_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        opened_at = _parse_opened_at(d.pop("opened_at", UNSET))

        realized_usd = d.pop("realized_usd", UNSET)

        shared_margin = d.pop("shared_margin", UNSET)

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainPerpsSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainPerpsSide(_side)

        size = d.pop("size", UNSET)

        def _parse_stop_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        stop_price = _parse_stop_price(d.pop("stop_price", UNSET))

        def _parse_take_profit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        take_profit_price = _parse_take_profit_price(d.pop("take_profit_price", UNSET))

        def _parse_unrealized_usd(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        unrealized_usd = _parse_unrealized_usd(d.pop("unrealized_usd", UNSET))

        updated_at = d.pop("updated_at", UNSET)

        value_usd = d.pop("value_usd", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        wallet_address = d.pop("wallet_address", UNSET)

        pulsight_internal_core_domain_perps_position = cls(
            cost_usd=cost_usd,
            entry_price=entry_price,
            fees_usd=fees_usd,
            funding_usd=funding_usd,
            id=id,
            label=label,
            label_type=label_type,
            leverage=leverage,
            liquidation_distance=liquidation_distance,
            liquidation_price=liquidation_price,
            margin_usd=margin_usd,
            mark_price=mark_price,
            market=market,
            opened_at=opened_at,
            realized_usd=realized_usd,
            shared_margin=shared_margin,
            side=side,
            size=size,
            stop_price=stop_price,
            take_profit_price=take_profit_price,
            unrealized_usd=unrealized_usd,
            updated_at=updated_at,
            value_usd=value_usd,
            venue=venue,
            wallet_address=wallet_address,
        )

        pulsight_internal_core_domain_perps_position.additional_properties = d
        return pulsight_internal_core_domain_perps_position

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
