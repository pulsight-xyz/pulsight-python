from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_cause import (
    PulsightInternalCoreDomainPerpsCause,
)
from ..models.pulsight_internal_core_domain_perps_side import (
    PulsightInternalCoreDomainPerpsSide,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsClosedPosition")


@_attrs_define
class PulsightInternalCoreDomainPerpsClosedPosition:
    """
    Attributes:
        closed_at (str | Unset):
        closed_by (PulsightInternalCoreDomainPerpsCause | Unset):
        entry_price (float | None | Unset):
        exit_price (float | None | Unset):
        fees (PulsightInternalCoreDomainPerpsMoney | Unset):
        fills (int | Unset):
        funding (PulsightInternalCoreDomainPerpsMoney | Unset):
        hold_seconds (float | Unset):
        id (str | Unset):
        leverage (float | None | Unset):
        liquidated (bool | Unset):
        margin_usd (int | None | Unset):
        market (str | Unset):
        net (PulsightInternalCoreDomainPerpsMoney | Unset):
        opened_at (str | Unset):
        partial (bool | Unset): True when part of its cost or of its result is not known.
        realized (PulsightInternalCoreDomainPerpsMoney | Unset):
        return_ (float | None | Unset): `net` over the most margin it held, in dollars.
        side (PulsightInternalCoreDomainPerpsSide | Unset):
        signature (str | Unset): The transaction that closed it. Empty when it is not on record.
        size (float | Unset): The most the position reached, like `value_usd`.
        value_usd (int | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        volume (PulsightInternalCoreDomainPerpsMoney | Unset):
    """

    closed_at: str | Unset = UNSET
    closed_by: PulsightInternalCoreDomainPerpsCause | Unset = UNSET
    entry_price: float | None | Unset = UNSET
    exit_price: float | None | Unset = UNSET
    fees: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    fills: int | Unset = UNSET
    funding: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    hold_seconds: float | Unset = UNSET
    id: str | Unset = UNSET
    leverage: float | None | Unset = UNSET
    liquidated: bool | Unset = UNSET
    margin_usd: int | None | Unset = UNSET
    market: str | Unset = UNSET
    net: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    opened_at: str | Unset = UNSET
    partial: bool | Unset = UNSET
    realized: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    return_: float | None | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSide | Unset = UNSET
    signature: str | Unset = UNSET
    size: float | Unset = UNSET
    value_usd: int | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    volume: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        closed_at = self.closed_at

        closed_by: str | Unset = UNSET
        if not isinstance(self.closed_by, Unset):
            closed_by = self.closed_by.value

        entry_price: float | None | Unset
        if isinstance(self.entry_price, Unset):
            entry_price = UNSET
        else:
            entry_price = self.entry_price

        exit_price: float | None | Unset
        if isinstance(self.exit_price, Unset):
            exit_price = UNSET
        else:
            exit_price = self.exit_price

        fees: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = self.fees.to_dict()

        fills = self.fills

        funding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.funding, Unset):
            funding = self.funding.to_dict()

        hold_seconds = self.hold_seconds

        id = self.id

        leverage: float | None | Unset
        if isinstance(self.leverage, Unset):
            leverage = UNSET
        else:
            leverage = self.leverage

        liquidated = self.liquidated

        margin_usd: int | None | Unset
        if isinstance(self.margin_usd, Unset):
            margin_usd = UNSET
        else:
            margin_usd = self.margin_usd

        market = self.market

        net: dict[str, Any] | Unset = UNSET
        if not isinstance(self.net, Unset):
            net = self.net.to_dict()

        opened_at = self.opened_at

        partial = self.partial

        realized: dict[str, Any] | Unset = UNSET
        if not isinstance(self.realized, Unset):
            realized = self.realized.to_dict()

        return_: float | None | Unset
        if isinstance(self.return_, Unset):
            return_ = UNSET
        else:
            return_ = self.return_

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.value

        signature = self.signature

        size = self.size

        value_usd = self.value_usd

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        volume: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume, Unset):
            volume = self.volume.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if closed_at is not UNSET:
            field_dict["closed_at"] = closed_at
        if closed_by is not UNSET:
            field_dict["closed_by"] = closed_by
        if entry_price is not UNSET:
            field_dict["entry_price"] = entry_price
        if exit_price is not UNSET:
            field_dict["exit_price"] = exit_price
        if fees is not UNSET:
            field_dict["fees"] = fees
        if fills is not UNSET:
            field_dict["fills"] = fills
        if funding is not UNSET:
            field_dict["funding"] = funding
        if hold_seconds is not UNSET:
            field_dict["hold_seconds"] = hold_seconds
        if id is not UNSET:
            field_dict["id"] = id
        if leverage is not UNSET:
            field_dict["leverage"] = leverage
        if liquidated is not UNSET:
            field_dict["liquidated"] = liquidated
        if margin_usd is not UNSET:
            field_dict["margin_usd"] = margin_usd
        if market is not UNSET:
            field_dict["market"] = market
        if net is not UNSET:
            field_dict["net"] = net
        if opened_at is not UNSET:
            field_dict["opened_at"] = opened_at
        if partial is not UNSET:
            field_dict["partial"] = partial
        if realized is not UNSET:
            field_dict["realized"] = realized
        if return_ is not UNSET:
            field_dict["return"] = return_
        if side is not UNSET:
            field_dict["side"] = side
        if signature is not UNSET:
            field_dict["signature"] = signature
        if size is not UNSET:
            field_dict["size"] = size
        if value_usd is not UNSET:
            field_dict["value_usd"] = value_usd
        if venue is not UNSET:
            field_dict["venue"] = venue
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        d = dict(src_dict)
        closed_at = d.pop("closed_at", UNSET)

        _closed_by = d.pop("closed_by", UNSET)
        closed_by: PulsightInternalCoreDomainPerpsCause | Unset
        if isinstance(_closed_by, Unset):
            closed_by = UNSET
        else:
            closed_by = PulsightInternalCoreDomainPerpsCause(_closed_by)

        def _parse_entry_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        entry_price = _parse_entry_price(d.pop("entry_price", UNSET))

        def _parse_exit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        exit_price = _parse_exit_price(d.pop("exit_price", UNSET))

        _fees = d.pop("fees", UNSET)
        fees: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_fees, Unset):
            fees = UNSET
        else:
            fees = PulsightInternalCoreDomainPerpsMoney.from_dict(_fees)

        fills = d.pop("fills", UNSET)

        _funding = d.pop("funding", UNSET)
        funding: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_funding, Unset):
            funding = UNSET
        else:
            funding = PulsightInternalCoreDomainPerpsMoney.from_dict(_funding)

        hold_seconds = d.pop("hold_seconds", UNSET)

        id = d.pop("id", UNSET)

        def _parse_leverage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        leverage = _parse_leverage(d.pop("leverage", UNSET))

        liquidated = d.pop("liquidated", UNSET)

        def _parse_margin_usd(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        margin_usd = _parse_margin_usd(d.pop("margin_usd", UNSET))

        market = d.pop("market", UNSET)

        _net = d.pop("net", UNSET)
        net: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_net, Unset):
            net = UNSET
        else:
            net = PulsightInternalCoreDomainPerpsMoney.from_dict(_net)

        opened_at = d.pop("opened_at", UNSET)

        partial = d.pop("partial", UNSET)

        _realized = d.pop("realized", UNSET)
        realized: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_realized, Unset):
            realized = UNSET
        else:
            realized = PulsightInternalCoreDomainPerpsMoney.from_dict(_realized)

        def _parse_return_(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        return_ = _parse_return_(d.pop("return", UNSET))

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainPerpsSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainPerpsSide(_side)

        signature = d.pop("signature", UNSET)

        size = d.pop("size", UNSET)

        value_usd = d.pop("value_usd", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        _volume = d.pop("volume", UNSET)
        volume: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume, Unset):
            volume = UNSET
        else:
            volume = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume)

        pulsight_internal_core_domain_perps_closed_position = cls(
            closed_at=closed_at,
            closed_by=closed_by,
            entry_price=entry_price,
            exit_price=exit_price,
            fees=fees,
            fills=fills,
            funding=funding,
            hold_seconds=hold_seconds,
            id=id,
            leverage=leverage,
            liquidated=liquidated,
            margin_usd=margin_usd,
            market=market,
            net=net,
            opened_at=opened_at,
            partial=partial,
            realized=realized,
            return_=return_,
            side=side,
            signature=signature,
            size=size,
            value_usd=value_usd,
            venue=venue,
            volume=volume,
        )

        pulsight_internal_core_domain_perps_closed_position.additional_properties = d
        return pulsight_internal_core_domain_perps_closed_position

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
