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
from ..models.pulsight_internal_core_usecases_backtest_perp_decline_reason import (
    PulsightInternalCoreUsecasesBacktestPerpDeclineReason,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_usecases_backtest_order_rule import (
        PulsightInternalCoreUsecasesBacktestOrderRule,
    )


T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestPerpDecline")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestPerpDecline:
    """
    Attributes:
        detail (str | Unset): The reason in a few words, such as the limit that was reached.
        idx (int | Unset):
        margin_usd (float | Unset): The margin the order would have put in, in dollars.
        market (str | Unset):
        reason (PulsightInternalCoreUsecasesBacktestPerpDeclineReason | Unset):
        rule (PulsightInternalCoreUsecasesBacktestOrderRule | Unset):
        side (PulsightInternalCoreDomainStrategyPerpSide | Unset):
        signature (str | Unset):
        trader (str | Unset):
        ts (int | Unset):
        venue (PulsightInternalCoreDomainStrategyPerpVenue | Unset):
    """

    detail: str | Unset = UNSET
    idx: int | Unset = UNSET
    margin_usd: float | Unset = UNSET
    market: str | Unset = UNSET
    reason: PulsightInternalCoreUsecasesBacktestPerpDeclineReason | Unset = UNSET
    rule: PulsightInternalCoreUsecasesBacktestOrderRule | Unset = UNSET
    side: PulsightInternalCoreDomainStrategyPerpSide | Unset = UNSET
    signature: str | Unset = UNSET
    trader: str | Unset = UNSET
    ts: int | Unset = UNSET
    venue: PulsightInternalCoreDomainStrategyPerpVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        idx = self.idx

        margin_usd = self.margin_usd

        market = self.market

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.value

        rule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rule, Unset):
            rule = self.rule.to_dict()

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.value

        signature = self.signature

        trader = self.trader

        ts = self.ts

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if detail is not UNSET:
            field_dict["detail"] = detail
        if idx is not UNSET:
            field_dict["idx"] = idx
        if margin_usd is not UNSET:
            field_dict["margin_usd"] = margin_usd
        if market is not UNSET:
            field_dict["market"] = market
        if reason is not UNSET:
            field_dict["reason"] = reason
        if rule is not UNSET:
            field_dict["rule"] = rule
        if side is not UNSET:
            field_dict["side"] = side
        if signature is not UNSET:
            field_dict["signature"] = signature
        if trader is not UNSET:
            field_dict["trader"] = trader
        if ts is not UNSET:
            field_dict["ts"] = ts
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_usecases_backtest_order_rule import (
            PulsightInternalCoreUsecasesBacktestOrderRule,
        )

        d = dict(src_dict)
        detail = d.pop("detail", UNSET)

        idx = d.pop("idx", UNSET)

        margin_usd = d.pop("margin_usd", UNSET)

        market = d.pop("market", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: PulsightInternalCoreUsecasesBacktestPerpDeclineReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = PulsightInternalCoreUsecasesBacktestPerpDeclineReason(_reason)

        _rule = d.pop("rule", UNSET)
        rule: PulsightInternalCoreUsecasesBacktestOrderRule | Unset
        if isinstance(_rule, Unset):
            rule = UNSET
        else:
            rule = PulsightInternalCoreUsecasesBacktestOrderRule.from_dict(_rule)

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainStrategyPerpSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainStrategyPerpSide(_side)

        signature = d.pop("signature", UNSET)

        trader = d.pop("trader", UNSET)

        ts = d.pop("ts", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainStrategyPerpVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainStrategyPerpVenue(_venue)

        pulsight_internal_core_usecases_backtest_perp_decline = cls(
            detail=detail,
            idx=idx,
            margin_usd=margin_usd,
            market=market,
            reason=reason,
            rule=rule,
            side=side,
            signature=signature,
            trader=trader,
            ts=ts,
            venue=venue,
        )

        pulsight_internal_core_usecases_backtest_perp_decline.additional_properties = d
        return pulsight_internal_core_usecases_backtest_perp_decline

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
