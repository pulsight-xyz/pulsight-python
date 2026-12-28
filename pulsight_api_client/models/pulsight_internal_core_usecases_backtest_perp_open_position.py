from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_strategy_perp_side import (
    PulsightInternalCoreDomainStrategyPerpSide,
)
from ..models.pulsight_internal_core_domain_strategy_perp_venue import (
    PulsightInternalCoreDomainStrategyPerpVenue,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestPerpOpenPosition")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestPerpOpenPosition:
    """
    Attributes:
        entry_price (float | Unset):
        funding_usd (float | Unset):
        leverage (float | Unset):
        liquidation_price (float | Unset): The mark price that would close it by force. Absent when none would.
        margin_usd (float | Unset):
        mark (float | Unset): The mark price at the end.
        market (str | Unset):
        opened_at (int | Unset): When it was opened, in epoch seconds.
        result_pct (float | Unset): The result in percent of the margin.
        result_usd (float | Unset):
        side (PulsightInternalCoreDomainStrategyPerpSide | Unset):
        size (float | Unset):
        venue (PulsightInternalCoreDomainStrategyPerpVenue | Unset):
    """

    entry_price: float | Unset = UNSET
    funding_usd: float | Unset = UNSET
    leverage: float | Unset = UNSET
    liquidation_price: float | Unset = UNSET
    margin_usd: float | Unset = UNSET
    mark: float | Unset = UNSET
    market: str | Unset = UNSET
    opened_at: int | Unset = UNSET
    result_pct: float | Unset = UNSET
    result_usd: float | Unset = UNSET
    side: PulsightInternalCoreDomainStrategyPerpSide | Unset = UNSET
    size: float | Unset = UNSET
    venue: PulsightInternalCoreDomainStrategyPerpVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entry_price = self.entry_price

        funding_usd = self.funding_usd

        leverage = self.leverage

        liquidation_price = self.liquidation_price

        margin_usd = self.margin_usd

        mark = self.mark

        market = self.market

        opened_at = self.opened_at

        result_pct = self.result_pct

        result_usd = self.result_usd

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.value

        size = self.size

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if entry_price is not UNSET:
            field_dict["entry_price"] = entry_price
        if funding_usd is not UNSET:
            field_dict["funding_usd"] = funding_usd
        if leverage is not UNSET:
            field_dict["leverage"] = leverage
        if liquidation_price is not UNSET:
            field_dict["liquidation_price"] = liquidation_price
        if margin_usd is not UNSET:
            field_dict["margin_usd"] = margin_usd
        if mark is not UNSET:
            field_dict["mark"] = mark
        if market is not UNSET:
            field_dict["market"] = market
        if opened_at is not UNSET:
            field_dict["opened_at"] = opened_at
        if result_pct is not UNSET:
            field_dict["result_pct"] = result_pct
        if result_usd is not UNSET:
            field_dict["result_usd"] = result_usd
        if side is not UNSET:
            field_dict["side"] = side
        if size is not UNSET:
            field_dict["size"] = size
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        entry_price = d.pop("entry_price", UNSET)

        funding_usd = d.pop("funding_usd", UNSET)

        leverage = d.pop("leverage", UNSET)

        liquidation_price = d.pop("liquidation_price", UNSET)

        margin_usd = d.pop("margin_usd", UNSET)

        mark = d.pop("mark", UNSET)

        market = d.pop("market", UNSET)

        opened_at = d.pop("opened_at", UNSET)

        result_pct = d.pop("result_pct", UNSET)

        result_usd = d.pop("result_usd", UNSET)

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainStrategyPerpSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainStrategyPerpSide(_side)

        size = d.pop("size", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainStrategyPerpVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainStrategyPerpVenue(_venue)

        pulsight_internal_core_usecases_backtest_perp_open_position = cls(
            entry_price=entry_price,
            funding_usd=funding_usd,
            leverage=leverage,
            liquidation_price=liquidation_price,
            margin_usd=margin_usd,
            mark=mark,
            market=market,
            opened_at=opened_at,
            result_pct=result_pct,
            result_usd=result_usd,
            side=side,
            size=size,
            venue=venue,
        )

        pulsight_internal_core_usecases_backtest_perp_open_position.additional_properties = d
        return pulsight_internal_core_usecases_backtest_perp_open_position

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
