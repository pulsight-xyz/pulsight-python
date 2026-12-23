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

T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsHeldPosition")


@_attrs_define
class PulsightInternalCoreDomainPerpsHeldPosition:
    """
    Attributes:
        leverage (float | None | Unset):
        liquidation_distance (float | None | Unset):
        market (str | Unset):
        side (PulsightInternalCoreDomainPerpsSide | Unset):
        unrealized_usd (int | None | Unset):
        value_usd (int | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    leverage: float | None | Unset = UNSET
    liquidation_distance: float | None | Unset = UNSET
    market: str | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSide | Unset = UNSET
    unrealized_usd: int | None | Unset = UNSET
    value_usd: int | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        market = self.market

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.value

        unrealized_usd: int | None | Unset
        if isinstance(self.unrealized_usd, Unset):
            unrealized_usd = UNSET
        else:
            unrealized_usd = self.unrealized_usd

        value_usd = self.value_usd

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if leverage is not UNSET:
            field_dict["leverage"] = leverage
        if liquidation_distance is not UNSET:
            field_dict["liquidation_distance"] = liquidation_distance
        if market is not UNSET:
            field_dict["market"] = market
        if side is not UNSET:
            field_dict["side"] = side
        if unrealized_usd is not UNSET:
            field_dict["unrealized_usd"] = unrealized_usd
        if value_usd is not UNSET:
            field_dict["value_usd"] = value_usd
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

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

        market = d.pop("market", UNSET)

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainPerpsSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainPerpsSide(_side)

        def _parse_unrealized_usd(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        unrealized_usd = _parse_unrealized_usd(d.pop("unrealized_usd", UNSET))

        value_usd = d.pop("value_usd", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_held_position = cls(
            leverage=leverage,
            liquidation_distance=liquidation_distance,
            market=market,
            side=side,
            unrealized_usd=unrealized_usd,
            value_usd=value_usd,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_held_position.additional_properties = d
        return pulsight_internal_core_domain_perps_held_position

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
