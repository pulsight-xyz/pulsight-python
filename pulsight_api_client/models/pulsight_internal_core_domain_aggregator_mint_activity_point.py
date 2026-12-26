from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorMintActivityPoint")


@_attrs_define
class PulsightInternalCoreDomainAggregatorMintActivityPoint:
    """
    Attributes:
        apart (bool | Unset): True on the point of the wallets named in `apart`. A minute then has up to two points:
            theirs,
            and everyone else's.
        buy_lamports (int | Unset): What the buys and the sells were worth, in lamports. Served with the `volumes`
            field.
        buyers (str | Unset): The wallets that bought in the minute, packed as in `traders`. Served with the `buyers`
            field.
        buys (int | Unset): The minute's buys and sells, counted apart. Served with the `volumes` field.
        fees_lamports (int | Unset):
        fees_micro_usd (int | Unset):
        last_buy_ts (int | Unset): The minute's last buy and last sell, in unix seconds. Absent when there was none.
            Served with
            the `volumes` field.
        last_sell_ts (int | Unset):
        sell_lamports (int | Unset):
        sellers (str | Unset): The wallets that sold in the minute, packed as in `traders`. Served with the `sellers`
            field.
        sells (int | Unset):
        swaps (int | Unset):
        tip_trades (int | Unset): The minute's buys and sells whose landing tip is known, arbitrage left out: what the
            tipped
            share is counted over. Served with the `tips` field.
        tipped_trades (int | Unset): How many of `tip_trades` paid a landing tip. Served with the `tips` field.
        traders (str | Unset): The wallets that traded in the minute, one key of 8 bytes each, base64-encoded. The same
            wallet always has the same key, so you can count distinct wallets over several minutes.
            Served with the `traders` field.
        ts (int | Unset):
        volume_micro_usd (int | Unset): What the buys and the sells were worth together, in micro-USD. Served with the
            `volumes`
            field.
    """

    apart: bool | Unset = UNSET
    buy_lamports: int | Unset = UNSET
    buyers: str | Unset = UNSET
    buys: int | Unset = UNSET
    fees_lamports: int | Unset = UNSET
    fees_micro_usd: int | Unset = UNSET
    last_buy_ts: int | Unset = UNSET
    last_sell_ts: int | Unset = UNSET
    sell_lamports: int | Unset = UNSET
    sellers: str | Unset = UNSET
    sells: int | Unset = UNSET
    swaps: int | Unset = UNSET
    tip_trades: int | Unset = UNSET
    tipped_trades: int | Unset = UNSET
    traders: str | Unset = UNSET
    ts: int | Unset = UNSET
    volume_micro_usd: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        apart = self.apart

        buy_lamports = self.buy_lamports

        buyers = self.buyers

        buys = self.buys

        fees_lamports = self.fees_lamports

        fees_micro_usd = self.fees_micro_usd

        last_buy_ts = self.last_buy_ts

        last_sell_ts = self.last_sell_ts

        sell_lamports = self.sell_lamports

        sellers = self.sellers

        sells = self.sells

        swaps = self.swaps

        tip_trades = self.tip_trades

        tipped_trades = self.tipped_trades

        traders = self.traders

        ts = self.ts

        volume_micro_usd = self.volume_micro_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if apart is not UNSET:
            field_dict["apart"] = apart
        if buy_lamports is not UNSET:
            field_dict["buy_lamports"] = buy_lamports
        if buyers is not UNSET:
            field_dict["buyers"] = buyers
        if buys is not UNSET:
            field_dict["buys"] = buys
        if fees_lamports is not UNSET:
            field_dict["fees_lamports"] = fees_lamports
        if fees_micro_usd is not UNSET:
            field_dict["fees_micro_usd"] = fees_micro_usd
        if last_buy_ts is not UNSET:
            field_dict["last_buy_ts"] = last_buy_ts
        if last_sell_ts is not UNSET:
            field_dict["last_sell_ts"] = last_sell_ts
        if sell_lamports is not UNSET:
            field_dict["sell_lamports"] = sell_lamports
        if sellers is not UNSET:
            field_dict["sellers"] = sellers
        if sells is not UNSET:
            field_dict["sells"] = sells
        if swaps is not UNSET:
            field_dict["swaps"] = swaps
        if tip_trades is not UNSET:
            field_dict["tip_trades"] = tip_trades
        if tipped_trades is not UNSET:
            field_dict["tipped_trades"] = tipped_trades
        if traders is not UNSET:
            field_dict["traders"] = traders
        if ts is not UNSET:
            field_dict["ts"] = ts
        if volume_micro_usd is not UNSET:
            field_dict["volume_micro_usd"] = volume_micro_usd

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        apart = d.pop("apart", UNSET)

        buy_lamports = d.pop("buy_lamports", UNSET)

        buyers = d.pop("buyers", UNSET)

        buys = d.pop("buys", UNSET)

        fees_lamports = d.pop("fees_lamports", UNSET)

        fees_micro_usd = d.pop("fees_micro_usd", UNSET)

        last_buy_ts = d.pop("last_buy_ts", UNSET)

        last_sell_ts = d.pop("last_sell_ts", UNSET)

        sell_lamports = d.pop("sell_lamports", UNSET)

        sellers = d.pop("sellers", UNSET)

        sells = d.pop("sells", UNSET)

        swaps = d.pop("swaps", UNSET)

        tip_trades = d.pop("tip_trades", UNSET)

        tipped_trades = d.pop("tipped_trades", UNSET)

        traders = d.pop("traders", UNSET)

        ts = d.pop("ts", UNSET)

        volume_micro_usd = d.pop("volume_micro_usd", UNSET)

        pulsight_internal_core_domain_aggregator_mint_activity_point = cls(
            apart=apart,
            buy_lamports=buy_lamports,
            buyers=buyers,
            buys=buys,
            fees_lamports=fees_lamports,
            fees_micro_usd=fees_micro_usd,
            last_buy_ts=last_buy_ts,
            last_sell_ts=last_sell_ts,
            sell_lamports=sell_lamports,
            sellers=sellers,
            sells=sells,
            swaps=swaps,
            tip_trades=tip_trades,
            tipped_trades=tipped_trades,
            traders=traders,
            ts=ts,
            volume_micro_usd=volume_micro_usd,
        )

        pulsight_internal_core_domain_aggregator_mint_activity_point.additional_properties = d
        return pulsight_internal_core_domain_aggregator_mint_activity_point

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
