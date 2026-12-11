from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorMintSelectionStats")


@_attrs_define
class PulsightInternalCoreDomainAggregatorMintSelectionStats:
    """
    Attributes:
        bought_sol (int | Unset):
        bought_usd (int | Unset):
        buyers (int | Unset):
        buys (int | Unset):
        first_ts (str | Unset):
        last_ts (str | Unset):
        realized_sol (int | Unset):
        realized_usd (int | Unset):
        sellers (int | Unset):
        sells (int | Unset):
        sold_sol (int | Unset):
        sold_usd (int | Unset):
        tokens_net (str | Unset):
        traders (int | Unset):
    """

    bought_sol: int | Unset = UNSET
    bought_usd: int | Unset = UNSET
    buyers: int | Unset = UNSET
    buys: int | Unset = UNSET
    first_ts: str | Unset = UNSET
    last_ts: str | Unset = UNSET
    realized_sol: int | Unset = UNSET
    realized_usd: int | Unset = UNSET
    sellers: int | Unset = UNSET
    sells: int | Unset = UNSET
    sold_sol: int | Unset = UNSET
    sold_usd: int | Unset = UNSET
    tokens_net: str | Unset = UNSET
    traders: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bought_sol = self.bought_sol

        bought_usd = self.bought_usd

        buyers = self.buyers

        buys = self.buys

        first_ts = self.first_ts

        last_ts = self.last_ts

        realized_sol = self.realized_sol

        realized_usd = self.realized_usd

        sellers = self.sellers

        sells = self.sells

        sold_sol = self.sold_sol

        sold_usd = self.sold_usd

        tokens_net = self.tokens_net

        traders = self.traders

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bought_sol is not UNSET:
            field_dict["bought_sol"] = bought_sol
        if bought_usd is not UNSET:
            field_dict["bought_usd"] = bought_usd
        if buyers is not UNSET:
            field_dict["buyers"] = buyers
        if buys is not UNSET:
            field_dict["buys"] = buys
        if first_ts is not UNSET:
            field_dict["first_ts"] = first_ts
        if last_ts is not UNSET:
            field_dict["last_ts"] = last_ts
        if realized_sol is not UNSET:
            field_dict["realized_sol"] = realized_sol
        if realized_usd is not UNSET:
            field_dict["realized_usd"] = realized_usd
        if sellers is not UNSET:
            field_dict["sellers"] = sellers
        if sells is not UNSET:
            field_dict["sells"] = sells
        if sold_sol is not UNSET:
            field_dict["sold_sol"] = sold_sol
        if sold_usd is not UNSET:
            field_dict["sold_usd"] = sold_usd
        if tokens_net is not UNSET:
            field_dict["tokens_net"] = tokens_net
        if traders is not UNSET:
            field_dict["traders"] = traders

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        bought_sol = d.pop("bought_sol", UNSET)

        bought_usd = d.pop("bought_usd", UNSET)

        buyers = d.pop("buyers", UNSET)

        buys = d.pop("buys", UNSET)

        first_ts = d.pop("first_ts", UNSET)

        last_ts = d.pop("last_ts", UNSET)

        realized_sol = d.pop("realized_sol", UNSET)

        realized_usd = d.pop("realized_usd", UNSET)

        sellers = d.pop("sellers", UNSET)

        sells = d.pop("sells", UNSET)

        sold_sol = d.pop("sold_sol", UNSET)

        sold_usd = d.pop("sold_usd", UNSET)

        tokens_net = d.pop("tokens_net", UNSET)

        traders = d.pop("traders", UNSET)

        pulsight_internal_core_domain_aggregator_mint_selection_stats = cls(
            bought_sol=bought_sol,
            bought_usd=bought_usd,
            buyers=buyers,
            buys=buys,
            first_ts=first_ts,
            last_ts=last_ts,
            realized_sol=realized_sol,
            realized_usd=realized_usd,
            sellers=sellers,
            sells=sells,
            sold_sol=sold_sol,
            sold_usd=sold_usd,
            tokens_net=tokens_net,
            traders=traders,
        )

        pulsight_internal_core_domain_aggregator_mint_selection_stats.additional_properties = d
        return pulsight_internal_core_domain_aggregator_mint_selection_stats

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
