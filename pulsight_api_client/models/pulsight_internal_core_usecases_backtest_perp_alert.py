from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_strategy_perp_venue import (
    PulsightInternalCoreDomainStrategyPerpVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_usecases_backtest_order_rule import (
        PulsightInternalCoreUsecasesBacktestOrderRule,
    )


T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestPerpAlert")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestPerpAlert:
    """
    Attributes:
        market (str | Unset):
        rule (PulsightInternalCoreUsecasesBacktestOrderRule | Unset):
        text (str | Unset):
        ts (int | Unset):
        venue (PulsightInternalCoreDomainStrategyPerpVenue | Unset):
    """

    market: str | Unset = UNSET
    rule: PulsightInternalCoreUsecasesBacktestOrderRule | Unset = UNSET
    text: str | Unset = UNSET
    ts: int | Unset = UNSET
    venue: PulsightInternalCoreDomainStrategyPerpVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        market = self.market

        rule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rule, Unset):
            rule = self.rule.to_dict()

        text = self.text

        ts = self.ts

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if market is not UNSET:
            field_dict["market"] = market
        if rule is not UNSET:
            field_dict["rule"] = rule
        if text is not UNSET:
            field_dict["text"] = text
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
        market = d.pop("market", UNSET)

        _rule = d.pop("rule", UNSET)
        rule: PulsightInternalCoreUsecasesBacktestOrderRule | Unset
        if isinstance(_rule, Unset):
            rule = UNSET
        else:
            rule = PulsightInternalCoreUsecasesBacktestOrderRule.from_dict(_rule)

        text = d.pop("text", UNSET)

        ts = d.pop("ts", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainStrategyPerpVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainStrategyPerpVenue(_venue)

        pulsight_internal_core_usecases_backtest_perp_alert = cls(
            market=market,
            rule=rule,
            text=text,
            ts=ts,
            venue=venue,
        )

        pulsight_internal_core_usecases_backtest_perp_alert.additional_properties = d
        return pulsight_internal_core_usecases_backtest_perp_alert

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
