from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainStrategyGlobalConstraints")


@_attrs_define
class PulsightInternalCoreDomainStrategyGlobalConstraints:
    """
    Attributes:
        budget_sol (float | Unset): The most SOL the strategy can have spent, over all its tokens. What sales bring back
            can be
            spent again, and a loss stays spent. Absent means the whole balance.
        daily_loss_stop_sol (float | Unset): The loss of one day, in SOL and fees included, after which the strategy
            stops buying until
            midnight UTC. Its sales go on. Absent means never.
        daily_loss_stop_usd (float | Unset): The loss of one day, in dollars, after which the strategy opens nothing
            until midnight UTC. It
            still closes. Absent means never.
        max_buy_sol (float | Unset):
        max_buys_per_open_position (int | Unset): The most buys one position can take, the first included. When absent,
            an `emit_buy` action
            never adds to an open position, and a `copy_buy` one has no limit.
        max_buys_per_token_per_hour (int | Unset):
        max_buys_per_token_per_minute (int | Unset):
        max_concurrent_tokens (int | Unset): The most tokens the strategy may hold at once. Absent means 10 and 0 means
            no limit. A
            strategy that scans the market holds 100 at most.
        max_margin_usd (float | Unset): The most margin in one market, in dollars. Absent means unlimited.
        max_open_positions (int | Unset): The most positions open at once. Absent means unlimited.
        max_opens_per_market_per_hour (int | Unset): The most orders that open or add in one market over an hour. Absent
            means unlimited.
        max_opens_per_position (int | Unset): On perpetual markets, the most orders that open or add to one position.
            Absent means one, or
            no limit when the rule follows a trader. The limits below are for perpetual markets too, and
            the ones in SOL are for tokens.
        max_position_exposure_sol (float | Unset): The most SOL one position can cost. 0 means unlimited. A buy that
            would go past it is
            skipped.
        max_total_exposure_sol (float | Unset): The most SOL all open positions can cost together. Absent means
            unlimited.
        max_total_margin_usd (float | Unset): The most margin in all markets together, in dollars. Absent means
            unlimited.
        min_buy_sol (float | Unset):
    """

    budget_sol: float | Unset = UNSET
    daily_loss_stop_sol: float | Unset = UNSET
    daily_loss_stop_usd: float | Unset = UNSET
    max_buy_sol: float | Unset = UNSET
    max_buys_per_open_position: int | Unset = UNSET
    max_buys_per_token_per_hour: int | Unset = UNSET
    max_buys_per_token_per_minute: int | Unset = UNSET
    max_concurrent_tokens: int | Unset = UNSET
    max_margin_usd: float | Unset = UNSET
    max_open_positions: int | Unset = UNSET
    max_opens_per_market_per_hour: int | Unset = UNSET
    max_opens_per_position: int | Unset = UNSET
    max_position_exposure_sol: float | Unset = UNSET
    max_total_exposure_sol: float | Unset = UNSET
    max_total_margin_usd: float | Unset = UNSET
    min_buy_sol: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        budget_sol = self.budget_sol

        daily_loss_stop_sol = self.daily_loss_stop_sol

        daily_loss_stop_usd = self.daily_loss_stop_usd

        max_buy_sol = self.max_buy_sol

        max_buys_per_open_position = self.max_buys_per_open_position

        max_buys_per_token_per_hour = self.max_buys_per_token_per_hour

        max_buys_per_token_per_minute = self.max_buys_per_token_per_minute

        max_concurrent_tokens = self.max_concurrent_tokens

        max_margin_usd = self.max_margin_usd

        max_open_positions = self.max_open_positions

        max_opens_per_market_per_hour = self.max_opens_per_market_per_hour

        max_opens_per_position = self.max_opens_per_position

        max_position_exposure_sol = self.max_position_exposure_sol

        max_total_exposure_sol = self.max_total_exposure_sol

        max_total_margin_usd = self.max_total_margin_usd

        min_buy_sol = self.min_buy_sol

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if budget_sol is not UNSET:
            field_dict["budget_sol"] = budget_sol
        if daily_loss_stop_sol is not UNSET:
            field_dict["daily_loss_stop_sol"] = daily_loss_stop_sol
        if daily_loss_stop_usd is not UNSET:
            field_dict["daily_loss_stop_usd"] = daily_loss_stop_usd
        if max_buy_sol is not UNSET:
            field_dict["max_buy_sol"] = max_buy_sol
        if max_buys_per_open_position is not UNSET:
            field_dict["max_buys_per_open_position"] = max_buys_per_open_position
        if max_buys_per_token_per_hour is not UNSET:
            field_dict["max_buys_per_token_per_hour"] = max_buys_per_token_per_hour
        if max_buys_per_token_per_minute is not UNSET:
            field_dict["max_buys_per_token_per_minute"] = max_buys_per_token_per_minute
        if max_concurrent_tokens is not UNSET:
            field_dict["max_concurrent_tokens"] = max_concurrent_tokens
        if max_margin_usd is not UNSET:
            field_dict["max_margin_usd"] = max_margin_usd
        if max_open_positions is not UNSET:
            field_dict["max_open_positions"] = max_open_positions
        if max_opens_per_market_per_hour is not UNSET:
            field_dict["max_opens_per_market_per_hour"] = max_opens_per_market_per_hour
        if max_opens_per_position is not UNSET:
            field_dict["max_opens_per_position"] = max_opens_per_position
        if max_position_exposure_sol is not UNSET:
            field_dict["max_position_exposure_sol"] = max_position_exposure_sol
        if max_total_exposure_sol is not UNSET:
            field_dict["max_total_exposure_sol"] = max_total_exposure_sol
        if max_total_margin_usd is not UNSET:
            field_dict["max_total_margin_usd"] = max_total_margin_usd
        if min_buy_sol is not UNSET:
            field_dict["min_buy_sol"] = min_buy_sol

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        budget_sol = d.pop("budget_sol", UNSET)

        daily_loss_stop_sol = d.pop("daily_loss_stop_sol", UNSET)

        daily_loss_stop_usd = d.pop("daily_loss_stop_usd", UNSET)

        max_buy_sol = d.pop("max_buy_sol", UNSET)

        max_buys_per_open_position = d.pop("max_buys_per_open_position", UNSET)

        max_buys_per_token_per_hour = d.pop("max_buys_per_token_per_hour", UNSET)

        max_buys_per_token_per_minute = d.pop("max_buys_per_token_per_minute", UNSET)

        max_concurrent_tokens = d.pop("max_concurrent_tokens", UNSET)

        max_margin_usd = d.pop("max_margin_usd", UNSET)

        max_open_positions = d.pop("max_open_positions", UNSET)

        max_opens_per_market_per_hour = d.pop("max_opens_per_market_per_hour", UNSET)

        max_opens_per_position = d.pop("max_opens_per_position", UNSET)

        max_position_exposure_sol = d.pop("max_position_exposure_sol", UNSET)

        max_total_exposure_sol = d.pop("max_total_exposure_sol", UNSET)

        max_total_margin_usd = d.pop("max_total_margin_usd", UNSET)

        min_buy_sol = d.pop("min_buy_sol", UNSET)

        pulsight_internal_core_domain_strategy_global_constraints = cls(
            budget_sol=budget_sol,
            daily_loss_stop_sol=daily_loss_stop_sol,
            daily_loss_stop_usd=daily_loss_stop_usd,
            max_buy_sol=max_buy_sol,
            max_buys_per_open_position=max_buys_per_open_position,
            max_buys_per_token_per_hour=max_buys_per_token_per_hour,
            max_buys_per_token_per_minute=max_buys_per_token_per_minute,
            max_concurrent_tokens=max_concurrent_tokens,
            max_margin_usd=max_margin_usd,
            max_open_positions=max_open_positions,
            max_opens_per_market_per_hour=max_opens_per_market_per_hour,
            max_opens_per_position=max_opens_per_position,
            max_position_exposure_sol=max_position_exposure_sol,
            max_total_exposure_sol=max_total_exposure_sol,
            max_total_margin_usd=max_total_margin_usd,
            min_buy_sol=min_buy_sol,
        )

        pulsight_internal_core_domain_strategy_global_constraints.additional_properties = d
        return pulsight_internal_core_domain_strategy_global_constraints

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
