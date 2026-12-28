from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_strategy_perp_side import (
    PulsightInternalCoreDomainStrategyPerpSide,
)
from ..models.pulsight_internal_core_domain_strategy_perp_venue import (
    PulsightInternalCoreDomainStrategyPerpVenue,
)
from ..models.pulsight_internal_core_usecases_backtest_perp_act import (
    PulsightInternalCoreUsecasesBacktestPerpAct,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_usecases_backtest_order_rule import (
        PulsightInternalCoreUsecasesBacktestOrderRule,
    )
    from ..models.pulsight_internal_core_usecases_backtest_perp_held import (
        PulsightInternalCoreUsecasesBacktestPerpHeld,
    )


T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestPerpOrder")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestPerpOrder:
    """
    Attributes:
        act (PulsightInternalCoreUsecasesBacktestPerpAct | Unset):
        fee_usd (float | Unset):
        funding_usd (float | Unset): The funding received on the part it closed. Negative when it was paid.
        held (PulsightInternalCoreUsecasesBacktestPerpHeld | Unset):
        idx (int | Unset):
        leverage (float | Unset):
        margin_usd (float | Unset): The margin it put in, or the part of the margin it gave back.
        mark (float | Unset): The mark price at that moment.
        market (str | Unset):
        price (float | Unset): The price it was filled at.
        result_pct (float | Unset): The same result, in percent of the margin of that part.
        result_usd (float | Unset): What the part it closed earned, fees and funding included. Absent on an opening.
        rule (PulsightInternalCoreUsecasesBacktestOrderRule | Unset):
        share (float | Unset): The part of the position it closed, from 0 to 1.
        side (PulsightInternalCoreDomainStrategyPerpSide | Unset):
        signature (str | Unset):
        size (float | Unset): The size of the order, in units of the market's asset.
        trader (str | Unset): The trader it follows, and the transaction it follows.
        ts (int | Unset): When it was filled, in epoch seconds.
        usd (float | Unset): The size of the order in dollars.
        venue (PulsightInternalCoreDomainStrategyPerpVenue | Unset):
    """

    act: PulsightInternalCoreUsecasesBacktestPerpAct | Unset = UNSET
    fee_usd: float | Unset = UNSET
    funding_usd: float | Unset = UNSET
    held: PulsightInternalCoreUsecasesBacktestPerpHeld | Unset = UNSET
    idx: int | Unset = UNSET
    leverage: float | Unset = UNSET
    margin_usd: float | Unset = UNSET
    mark: float | Unset = UNSET
    market: str | Unset = UNSET
    price: float | Unset = UNSET
    result_pct: float | Unset = UNSET
    result_usd: float | Unset = UNSET
    rule: PulsightInternalCoreUsecasesBacktestOrderRule | Unset = UNSET
    share: float | Unset = UNSET
    side: PulsightInternalCoreDomainStrategyPerpSide | Unset = UNSET
    signature: str | Unset = UNSET
    size: float | Unset = UNSET
    trader: str | Unset = UNSET
    ts: int | Unset = UNSET
    usd: float | Unset = UNSET
    venue: PulsightInternalCoreDomainStrategyPerpVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        act: str | Unset = UNSET
        if not isinstance(self.act, Unset):
            act = self.act.value

        fee_usd = self.fee_usd

        funding_usd = self.funding_usd

        held: dict[str, Any] | Unset = UNSET
        if not isinstance(self.held, Unset):
            held = self.held.to_dict()

        idx = self.idx

        leverage = self.leverage

        margin_usd = self.margin_usd

        mark = self.mark

        market = self.market

        price = self.price

        result_pct = self.result_pct

        result_usd = self.result_usd

        rule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rule, Unset):
            rule = self.rule.to_dict()

        share = self.share

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.value

        signature = self.signature

        size = self.size

        trader = self.trader

        ts = self.ts

        usd = self.usd

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if act is not UNSET:
            field_dict["act"] = act
        if fee_usd is not UNSET:
            field_dict["fee_usd"] = fee_usd
        if funding_usd is not UNSET:
            field_dict["funding_usd"] = funding_usd
        if held is not UNSET:
            field_dict["held"] = held
        if idx is not UNSET:
            field_dict["idx"] = idx
        if leverage is not UNSET:
            field_dict["leverage"] = leverage
        if margin_usd is not UNSET:
            field_dict["margin_usd"] = margin_usd
        if mark is not UNSET:
            field_dict["mark"] = mark
        if market is not UNSET:
            field_dict["market"] = market
        if price is not UNSET:
            field_dict["price"] = price
        if result_pct is not UNSET:
            field_dict["result_pct"] = result_pct
        if result_usd is not UNSET:
            field_dict["result_usd"] = result_usd
        if rule is not UNSET:
            field_dict["rule"] = rule
        if share is not UNSET:
            field_dict["share"] = share
        if side is not UNSET:
            field_dict["side"] = side
        if signature is not UNSET:
            field_dict["signature"] = signature
        if size is not UNSET:
            field_dict["size"] = size
        if trader is not UNSET:
            field_dict["trader"] = trader
        if ts is not UNSET:
            field_dict["ts"] = ts
        if usd is not UNSET:
            field_dict["usd"] = usd
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_usecases_backtest_order_rule import (
            PulsightInternalCoreUsecasesBacktestOrderRule,
        )
        from ..models.pulsight_internal_core_usecases_backtest_perp_held import (
            PulsightInternalCoreUsecasesBacktestPerpHeld,
        )

        d = dict(src_dict)
        _act = d.pop("act", UNSET)
        act: PulsightInternalCoreUsecasesBacktestPerpAct | Unset
        if isinstance(_act, Unset):
            act = UNSET
        else:
            act = PulsightInternalCoreUsecasesBacktestPerpAct(_act)

        fee_usd = d.pop("fee_usd", UNSET)

        funding_usd = d.pop("funding_usd", UNSET)

        _held = d.pop("held", UNSET)
        held: PulsightInternalCoreUsecasesBacktestPerpHeld | Unset
        if isinstance(_held, Unset):
            held = UNSET
        else:
            held = PulsightInternalCoreUsecasesBacktestPerpHeld.from_dict(_held)

        idx = d.pop("idx", UNSET)

        leverage = d.pop("leverage", UNSET)

        margin_usd = d.pop("margin_usd", UNSET)

        mark = d.pop("mark", UNSET)

        market = d.pop("market", UNSET)

        price = d.pop("price", UNSET)

        result_pct = d.pop("result_pct", UNSET)

        result_usd = d.pop("result_usd", UNSET)

        _rule = d.pop("rule", UNSET)
        rule: PulsightInternalCoreUsecasesBacktestOrderRule | Unset
        if isinstance(_rule, Unset):
            rule = UNSET
        else:
            rule = PulsightInternalCoreUsecasesBacktestOrderRule.from_dict(_rule)

        share = d.pop("share", UNSET)

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainStrategyPerpSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainStrategyPerpSide(_side)

        signature = d.pop("signature", UNSET)

        size = d.pop("size", UNSET)

        trader = d.pop("trader", UNSET)

        ts = d.pop("ts", UNSET)

        usd = d.pop("usd", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainStrategyPerpVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainStrategyPerpVenue(_venue)

        pulsight_internal_core_usecases_backtest_perp_order = cls(
            act=act,
            fee_usd=fee_usd,
            funding_usd=funding_usd,
            held=held,
            idx=idx,
            leverage=leverage,
            margin_usd=margin_usd,
            mark=mark,
            market=market,
            price=price,
            result_pct=result_pct,
            result_usd=result_usd,
            rule=rule,
            share=share,
            side=side,
            signature=signature,
            size=size,
            trader=trader,
            ts=ts,
            usd=usd,
            venue=venue,
        )

        pulsight_internal_core_usecases_backtest_perp_order.additional_properties = d
        return pulsight_internal_core_usecases_backtest_perp_order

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
