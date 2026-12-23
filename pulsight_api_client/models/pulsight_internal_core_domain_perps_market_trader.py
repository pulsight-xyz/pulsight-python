from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_held_position import (
        PulsightInternalCoreDomainPerpsHeldPosition,
    )
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsMarketTrader")


@_attrs_define
class PulsightInternalCoreDomainPerpsMarketTrader:
    """
    Attributes:
        closed (int | Unset):
        held (list[PulsightInternalCoreDomainPerpsHeldPosition] | Unset): What the trader has open on this market now.
        label (str | Unset):
        label_type (str | Unset):
        liquidations (int | Unset):
        long_net (PulsightInternalCoreDomainPerpsMoney | Unset):
        market (str | Unset):
        name (str | Unset):
        net (PulsightInternalCoreDomainPerpsMoney | Unset):
        peak_leverage (float | None | Unset):
        rank (int | Unset):
        short_net (PulsightInternalCoreDomainPerpsMoney | Unset):
        venues (list[PulsightInternalCoreDomainPerpsVenue] | Unset):
        volume (PulsightInternalCoreDomainPerpsMoney | Unset):
        wallet_address (str | Unset):
        win_rate (float | None | Unset):
        win_rate_sol (float | None | Unset):
        won (int | Unset):
        won_sol (int | Unset):
    """

    closed: int | Unset = UNSET
    held: list[PulsightInternalCoreDomainPerpsHeldPosition] | Unset = UNSET
    label: str | Unset = UNSET
    label_type: str | Unset = UNSET
    liquidations: int | Unset = UNSET
    long_net: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    market: str | Unset = UNSET
    name: str | Unset = UNSET
    net: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    peak_leverage: float | None | Unset = UNSET
    rank: int | Unset = UNSET
    short_net: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    venues: list[PulsightInternalCoreDomainPerpsVenue] | Unset = UNSET
    volume: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    wallet_address: str | Unset = UNSET
    win_rate: float | None | Unset = UNSET
    win_rate_sol: float | None | Unset = UNSET
    won: int | Unset = UNSET
    won_sol: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        closed = self.closed

        held: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.held, Unset):
            held = []
            for held_item_data in self.held:
                held_item = held_item_data.to_dict()
                held.append(held_item)

        label = self.label

        label_type = self.label_type

        liquidations = self.liquidations

        long_net: dict[str, Any] | Unset = UNSET
        if not isinstance(self.long_net, Unset):
            long_net = self.long_net.to_dict()

        market = self.market

        name = self.name

        net: dict[str, Any] | Unset = UNSET
        if not isinstance(self.net, Unset):
            net = self.net.to_dict()

        peak_leverage: float | None | Unset
        if isinstance(self.peak_leverage, Unset):
            peak_leverage = UNSET
        else:
            peak_leverage = self.peak_leverage

        rank = self.rank

        short_net: dict[str, Any] | Unset = UNSET
        if not isinstance(self.short_net, Unset):
            short_net = self.short_net.to_dict()

        venues: list[str] | Unset = UNSET
        if not isinstance(self.venues, Unset):
            venues = []
            for venues_item_data in self.venues:
                venues_item = venues_item_data.value
                venues.append(venues_item)

        volume: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume, Unset):
            volume = self.volume.to_dict()

        wallet_address = self.wallet_address

        win_rate: float | None | Unset
        if isinstance(self.win_rate, Unset):
            win_rate = UNSET
        else:
            win_rate = self.win_rate

        win_rate_sol: float | None | Unset
        if isinstance(self.win_rate_sol, Unset):
            win_rate_sol = UNSET
        else:
            win_rate_sol = self.win_rate_sol

        won = self.won

        won_sol = self.won_sol

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if closed is not UNSET:
            field_dict["closed"] = closed
        if held is not UNSET:
            field_dict["held"] = held
        if label is not UNSET:
            field_dict["label"] = label
        if label_type is not UNSET:
            field_dict["label_type"] = label_type
        if liquidations is not UNSET:
            field_dict["liquidations"] = liquidations
        if long_net is not UNSET:
            field_dict["long_net"] = long_net
        if market is not UNSET:
            field_dict["market"] = market
        if name is not UNSET:
            field_dict["name"] = name
        if net is not UNSET:
            field_dict["net"] = net
        if peak_leverage is not UNSET:
            field_dict["peak_leverage"] = peak_leverage
        if rank is not UNSET:
            field_dict["rank"] = rank
        if short_net is not UNSET:
            field_dict["short_net"] = short_net
        if venues is not UNSET:
            field_dict["venues"] = venues
        if volume is not UNSET:
            field_dict["volume"] = volume
        if wallet_address is not UNSET:
            field_dict["wallet_address"] = wallet_address
        if win_rate is not UNSET:
            field_dict["win_rate"] = win_rate
        if win_rate_sol is not UNSET:
            field_dict["win_rate_sol"] = win_rate_sol
        if won is not UNSET:
            field_dict["won"] = won
        if won_sol is not UNSET:
            field_dict["won_sol"] = won_sol

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_held_position import (
            PulsightInternalCoreDomainPerpsHeldPosition,
        )
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        d = dict(src_dict)
        closed = d.pop("closed", UNSET)

        _held = d.pop("held", UNSET)
        held: list[PulsightInternalCoreDomainPerpsHeldPosition] | Unset = UNSET
        if _held is not UNSET:
            held = []
            for held_item_data in _held:
                held_item = PulsightInternalCoreDomainPerpsHeldPosition.from_dict(
                    held_item_data
                )

                held.append(held_item)

        label = d.pop("label", UNSET)

        label_type = d.pop("label_type", UNSET)

        liquidations = d.pop("liquidations", UNSET)

        _long_net = d.pop("long_net", UNSET)
        long_net: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_long_net, Unset):
            long_net = UNSET
        else:
            long_net = PulsightInternalCoreDomainPerpsMoney.from_dict(_long_net)

        market = d.pop("market", UNSET)

        name = d.pop("name", UNSET)

        _net = d.pop("net", UNSET)
        net: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_net, Unset):
            net = UNSET
        else:
            net = PulsightInternalCoreDomainPerpsMoney.from_dict(_net)

        def _parse_peak_leverage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        peak_leverage = _parse_peak_leverage(d.pop("peak_leverage", UNSET))

        rank = d.pop("rank", UNSET)

        _short_net = d.pop("short_net", UNSET)
        short_net: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_short_net, Unset):
            short_net = UNSET
        else:
            short_net = PulsightInternalCoreDomainPerpsMoney.from_dict(_short_net)

        _venues = d.pop("venues", UNSET)
        venues: list[PulsightInternalCoreDomainPerpsVenue] | Unset = UNSET
        if _venues is not UNSET:
            venues = []
            for venues_item_data in _venues:
                venues_item = PulsightInternalCoreDomainPerpsVenue(venues_item_data)

                venues.append(venues_item)

        _volume = d.pop("volume", UNSET)
        volume: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume, Unset):
            volume = UNSET
        else:
            volume = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume)

        wallet_address = d.pop("wallet_address", UNSET)

        def _parse_win_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        win_rate = _parse_win_rate(d.pop("win_rate", UNSET))

        def _parse_win_rate_sol(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        win_rate_sol = _parse_win_rate_sol(d.pop("win_rate_sol", UNSET))

        won = d.pop("won", UNSET)

        won_sol = d.pop("won_sol", UNSET)

        pulsight_internal_core_domain_perps_market_trader = cls(
            closed=closed,
            held=held,
            label=label,
            label_type=label_type,
            liquidations=liquidations,
            long_net=long_net,
            market=market,
            name=name,
            net=net,
            peak_leverage=peak_leverage,
            rank=rank,
            short_net=short_net,
            venues=venues,
            volume=volume,
            wallet_address=wallet_address,
            win_rate=win_rate,
            win_rate_sol=win_rate_sol,
            won=won,
            won_sol=won_sol,
        )

        pulsight_internal_core_domain_perps_market_trader.additional_properties = d
        return pulsight_internal_core_domain_perps_market_trader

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
