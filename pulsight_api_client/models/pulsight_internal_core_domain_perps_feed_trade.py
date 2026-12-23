from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_action import (
    PulsightInternalCoreDomainPerpsAction,
)
from ..models.pulsight_internal_core_domain_perps_cause import (
    PulsightInternalCoreDomainPerpsCause,
)
from ..models.pulsight_internal_core_domain_perps_feed_trade_filled_as import (
    PulsightInternalCoreDomainPerpsFeedTradeFilledAs,
)
from ..models.pulsight_internal_core_domain_perps_side import (
    PulsightInternalCoreDomainPerpsSide,
)
from ..models.pulsight_internal_core_domain_perps_tag import (
    PulsightInternalCoreDomainPerpsTag,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsFeedTrade")


@_attrs_define
class PulsightInternalCoreDomainPerpsFeedTrade:
    """
    Attributes:
        action (PulsightInternalCoreDomainPerpsAction | Unset):
        at (str | Unset):
        cause (PulsightInternalCoreDomainPerpsCause | Unset):
        fees (PulsightInternalCoreDomainPerpsMoney | Unset):
        filled_as (PulsightInternalCoreDomainPerpsFeedTradeFilledAs | Unset): The trader's part in the trade: `taker`,
            `maker`, `quoter` (a market maker's
            quote) or `matched` (the venue moved the position itself).
        id (str | Unset):
        label (str | Unset):
        label_type (str | Unset):
        leverage (float | None | Unset): What the position uses after the trade or, once closed, what it used until
            then.
        margin_usd (int | None | Unset):
        market (str | Unset):
        price (float | None | Unset):
        realized (None | PulsightInternalCoreDomainPerpsMoney | Unset): The result before fees and funding. Null when
            nothing was closed, or when the cost
            of what was closed is not known.
        return_ (float | None | Unset): What was realized, less the fees, over the margin behind the part closed. Null
            when its cost or its leverage is not known.
        side (PulsightInternalCoreDomainPerpsSide | Unset):
        signature (str | Unset): Empty when the transaction is not on record.
        size (float | Unset):
        tags (list[PulsightInternalCoreDomainPerpsTag] | Unset): The trader's tags, from the last 30 days and from what
            they hold now.
        value (PulsightInternalCoreDomainPerpsMoney | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        wallet_address (str | Unset):
    """

    action: PulsightInternalCoreDomainPerpsAction | Unset = UNSET
    at: str | Unset = UNSET
    cause: PulsightInternalCoreDomainPerpsCause | Unset = UNSET
    fees: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    filled_as: PulsightInternalCoreDomainPerpsFeedTradeFilledAs | Unset = UNSET
    id: str | Unset = UNSET
    label: str | Unset = UNSET
    label_type: str | Unset = UNSET
    leverage: float | None | Unset = UNSET
    margin_usd: int | None | Unset = UNSET
    market: str | Unset = UNSET
    price: float | None | Unset = UNSET
    realized: None | PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    return_: float | None | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSide | Unset = UNSET
    signature: str | Unset = UNSET
    size: float | Unset = UNSET
    tags: list[PulsightInternalCoreDomainPerpsTag] | Unset = UNSET
    value: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    wallet_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action.value

        at = self.at

        cause: str | Unset = UNSET
        if not isinstance(self.cause, Unset):
            cause = self.cause.value

        fees: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = self.fees.to_dict()

        filled_as: str | Unset = UNSET
        if not isinstance(self.filled_as, Unset):
            filled_as = self.filled_as.value

        id = self.id

        label = self.label

        label_type = self.label_type

        leverage: float | None | Unset
        if isinstance(self.leverage, Unset):
            leverage = UNSET
        else:
            leverage = self.leverage

        margin_usd: int | None | Unset
        if isinstance(self.margin_usd, Unset):
            margin_usd = UNSET
        else:
            margin_usd = self.margin_usd

        market = self.market

        price: float | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        realized: dict[str, Any] | None | Unset
        if isinstance(self.realized, Unset):
            realized = UNSET
        elif isinstance(self.realized, PulsightInternalCoreDomainPerpsMoney):
            realized = self.realized.to_dict()
        else:
            realized = self.realized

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

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = []
            for tags_item_data in self.tags:
                tags_item = tags_item_data.value
                tags.append(tags_item)

        value: dict[str, Any] | Unset = UNSET
        if not isinstance(self.value, Unset):
            value = self.value.to_dict()

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        wallet_address = self.wallet_address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action is not UNSET:
            field_dict["action"] = action
        if at is not UNSET:
            field_dict["at"] = at
        if cause is not UNSET:
            field_dict["cause"] = cause
        if fees is not UNSET:
            field_dict["fees"] = fees
        if filled_as is not UNSET:
            field_dict["filled_as"] = filled_as
        if id is not UNSET:
            field_dict["id"] = id
        if label is not UNSET:
            field_dict["label"] = label
        if label_type is not UNSET:
            field_dict["label_type"] = label_type
        if leverage is not UNSET:
            field_dict["leverage"] = leverage
        if margin_usd is not UNSET:
            field_dict["margin_usd"] = margin_usd
        if market is not UNSET:
            field_dict["market"] = market
        if price is not UNSET:
            field_dict["price"] = price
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
        if tags is not UNSET:
            field_dict["tags"] = tags
        if value is not UNSET:
            field_dict["value"] = value
        if venue is not UNSET:
            field_dict["venue"] = venue
        if wallet_address is not UNSET:
            field_dict["wallet_address"] = wallet_address

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        d = dict(src_dict)
        _action = d.pop("action", UNSET)
        action: PulsightInternalCoreDomainPerpsAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = PulsightInternalCoreDomainPerpsAction(_action)

        at = d.pop("at", UNSET)

        _cause = d.pop("cause", UNSET)
        cause: PulsightInternalCoreDomainPerpsCause | Unset
        if isinstance(_cause, Unset):
            cause = UNSET
        else:
            cause = PulsightInternalCoreDomainPerpsCause(_cause)

        _fees = d.pop("fees", UNSET)
        fees: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_fees, Unset):
            fees = UNSET
        else:
            fees = PulsightInternalCoreDomainPerpsMoney.from_dict(_fees)

        _filled_as = d.pop("filled_as", UNSET)
        filled_as: PulsightInternalCoreDomainPerpsFeedTradeFilledAs | Unset
        if isinstance(_filled_as, Unset):
            filled_as = UNSET
        else:
            filled_as = PulsightInternalCoreDomainPerpsFeedTradeFilledAs(_filled_as)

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

        def _parse_margin_usd(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        margin_usd = _parse_margin_usd(d.pop("margin_usd", UNSET))

        market = d.pop("market", UNSET)

        def _parse_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))

        def _parse_realized(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsMoney | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                realized_type_1 = PulsightInternalCoreDomainPerpsMoney.from_dict(data)

                return realized_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PulsightInternalCoreDomainPerpsMoney | Unset, data)

        realized = _parse_realized(d.pop("realized", UNSET))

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

        _tags = d.pop("tags", UNSET)
        tags: list[PulsightInternalCoreDomainPerpsTag] | Unset = UNSET
        if _tags is not UNSET:
            tags = []
            for tags_item_data in _tags:
                tags_item = PulsightInternalCoreDomainPerpsTag(tags_item_data)

                tags.append(tags_item)

        _value = d.pop("value", UNSET)
        value: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_value, Unset):
            value = UNSET
        else:
            value = PulsightInternalCoreDomainPerpsMoney.from_dict(_value)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        wallet_address = d.pop("wallet_address", UNSET)

        pulsight_internal_core_domain_perps_feed_trade = cls(
            action=action,
            at=at,
            cause=cause,
            fees=fees,
            filled_as=filled_as,
            id=id,
            label=label,
            label_type=label_type,
            leverage=leverage,
            margin_usd=margin_usd,
            market=market,
            price=price,
            realized=realized,
            return_=return_,
            side=side,
            signature=signature,
            size=size,
            tags=tags,
            value=value,
            venue=venue,
            wallet_address=wallet_address,
        )

        pulsight_internal_core_domain_perps_feed_trade.additional_properties = d
        return pulsight_internal_core_domain_perps_feed_trade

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
