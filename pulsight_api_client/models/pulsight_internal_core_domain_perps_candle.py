from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsCandle")


@_attrs_define
class PulsightInternalCoreDomainPerpsCandle:
    """
    Attributes:
        bought_usd (int | Unset):
        close (float | Unset):
        high (float | Unset):
        liquidated_long_usd (int | Unset):
        liquidated_short_usd (int | Unset):
        low (float | Unset):
        open_ (float | Unset):
        open_interest_usd (int | None | Unset): What is open at the end of the candle. Null until a venue states it.
        time (int | Unset): When the candle starts, in Unix seconds.
        trades (int | Unset):
        volume (PulsightInternalCoreDomainPerpsMoney | Unset):
    """

    bought_usd: int | Unset = UNSET
    close: float | Unset = UNSET
    high: float | Unset = UNSET
    liquidated_long_usd: int | Unset = UNSET
    liquidated_short_usd: int | Unset = UNSET
    low: float | Unset = UNSET
    open_: float | Unset = UNSET
    open_interest_usd: int | None | Unset = UNSET
    time: int | Unset = UNSET
    trades: int | Unset = UNSET
    volume: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bought_usd = self.bought_usd

        close = self.close

        high = self.high

        liquidated_long_usd = self.liquidated_long_usd

        liquidated_short_usd = self.liquidated_short_usd

        low = self.low

        open_ = self.open_

        open_interest_usd: int | None | Unset
        if isinstance(self.open_interest_usd, Unset):
            open_interest_usd = UNSET
        else:
            open_interest_usd = self.open_interest_usd

        time = self.time

        trades = self.trades

        volume: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume, Unset):
            volume = self.volume.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bought_usd is not UNSET:
            field_dict["bought_usd"] = bought_usd
        if close is not UNSET:
            field_dict["close"] = close
        if high is not UNSET:
            field_dict["high"] = high
        if liquidated_long_usd is not UNSET:
            field_dict["liquidated_long_usd"] = liquidated_long_usd
        if liquidated_short_usd is not UNSET:
            field_dict["liquidated_short_usd"] = liquidated_short_usd
        if low is not UNSET:
            field_dict["low"] = low
        if open_ is not UNSET:
            field_dict["open"] = open_
        if open_interest_usd is not UNSET:
            field_dict["open_interest_usd"] = open_interest_usd
        if time is not UNSET:
            field_dict["time"] = time
        if trades is not UNSET:
            field_dict["trades"] = trades
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        d = dict(src_dict)
        bought_usd = d.pop("bought_usd", UNSET)

        close = d.pop("close", UNSET)

        high = d.pop("high", UNSET)

        liquidated_long_usd = d.pop("liquidated_long_usd", UNSET)

        liquidated_short_usd = d.pop("liquidated_short_usd", UNSET)

        low = d.pop("low", UNSET)

        open_ = d.pop("open", UNSET)

        def _parse_open_interest_usd(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        open_interest_usd = _parse_open_interest_usd(d.pop("open_interest_usd", UNSET))

        time = d.pop("time", UNSET)

        trades = d.pop("trades", UNSET)

        _volume = d.pop("volume", UNSET)
        volume: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume, Unset):
            volume = UNSET
        else:
            volume = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume)

        pulsight_internal_core_domain_perps_candle = cls(
            bought_usd=bought_usd,
            close=close,
            high=high,
            liquidated_long_usd=liquidated_long_usd,
            liquidated_short_usd=liquidated_short_usd,
            low=low,
            open_=open_,
            open_interest_usd=open_interest_usd,
            time=time,
            trades=trades,
            volume=volume,
        )

        pulsight_internal_core_domain_perps_candle.additional_properties = d
        return pulsight_internal_core_domain_perps_candle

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
