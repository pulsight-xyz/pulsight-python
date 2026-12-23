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
    from ..models.pulsight_internal_core_domain_perps_level import (
        PulsightInternalCoreDomainPerpsLevel,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsLadder")


@_attrs_define
class PulsightInternalCoreDomainPerpsLadder:
    """
    Attributes:
        asks (list[PulsightInternalCoreDomainPerpsLevel] | Unset):
        at (str | Unset):
        bids (list[PulsightInternalCoreDomainPerpsLevel] | Unset):
        market (str | Unset):
        mid (float | None | Unset):
        spread_bps (float | None | Unset): The distance between the best prices, in hundredths of a percent.
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    asks: list[PulsightInternalCoreDomainPerpsLevel] | Unset = UNSET
    at: str | Unset = UNSET
    bids: list[PulsightInternalCoreDomainPerpsLevel] | Unset = UNSET
    market: str | Unset = UNSET
    mid: float | None | Unset = UNSET
    spread_bps: float | None | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        asks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.asks, Unset):
            asks = []
            for asks_item_data in self.asks:
                asks_item = asks_item_data.to_dict()
                asks.append(asks_item)

        at = self.at

        bids: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bids, Unset):
            bids = []
            for bids_item_data in self.bids:
                bids_item = bids_item_data.to_dict()
                bids.append(bids_item)

        market = self.market

        mid: float | None | Unset
        if isinstance(self.mid, Unset):
            mid = UNSET
        else:
            mid = self.mid

        spread_bps: float | None | Unset
        if isinstance(self.spread_bps, Unset):
            spread_bps = UNSET
        else:
            spread_bps = self.spread_bps

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if asks is not UNSET:
            field_dict["asks"] = asks
        if at is not UNSET:
            field_dict["at"] = at
        if bids is not UNSET:
            field_dict["bids"] = bids
        if market is not UNSET:
            field_dict["market"] = market
        if mid is not UNSET:
            field_dict["mid"] = mid
        if spread_bps is not UNSET:
            field_dict["spread_bps"] = spread_bps
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_level import (
            PulsightInternalCoreDomainPerpsLevel,
        )

        d = dict(src_dict)
        _asks = d.pop("asks", UNSET)
        asks: list[PulsightInternalCoreDomainPerpsLevel] | Unset = UNSET
        if _asks is not UNSET:
            asks = []
            for asks_item_data in _asks:
                asks_item = PulsightInternalCoreDomainPerpsLevel.from_dict(
                    asks_item_data
                )

                asks.append(asks_item)

        at = d.pop("at", UNSET)

        _bids = d.pop("bids", UNSET)
        bids: list[PulsightInternalCoreDomainPerpsLevel] | Unset = UNSET
        if _bids is not UNSET:
            bids = []
            for bids_item_data in _bids:
                bids_item = PulsightInternalCoreDomainPerpsLevel.from_dict(
                    bids_item_data
                )

                bids.append(bids_item)

        market = d.pop("market", UNSET)

        def _parse_mid(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        mid = _parse_mid(d.pop("mid", UNSET))

        def _parse_spread_bps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        spread_bps = _parse_spread_bps(d.pop("spread_bps", UNSET))

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_ladder = cls(
            asks=asks,
            at=at,
            bids=bids,
            market=market,
            mid=mid,
            spread_bps=spread_bps,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_ladder.additional_properties = d
        return pulsight_internal_core_domain_perps_ladder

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
