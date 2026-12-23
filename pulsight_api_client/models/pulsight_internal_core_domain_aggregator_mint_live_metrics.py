from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_aggregator_tax import (
        PulsightInternalCoreDomainAggregatorTax,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorMintLiveMetrics")


@_attrs_define
class PulsightInternalCoreDomainAggregatorMintLiveMetrics:
    """
    Attributes:
        as_of (str | Unset):
        circulating_supply (float | Unset): The supply behind `market_cap_usd`, in whole tokens. When you update the
            price yourself,
            multiply it by this figure to get the market cap. Null when unknown.
        market_cap_usd (float | Unset):
        mint (str | Unset):
        price_basis_pool (str | Unset): The pool `price_usd` comes from, the token's main one. If you update the price
            from live
            swaps, use the swaps of this pool only. Null when there is no price.
        price_usd (float | Unset): The token's latest price in USD, as in `GET /api/mints/{pubkey}`. Null when it has
            none.
        tax (PulsightInternalCoreDomainAggregatorTax | Unset):
        unique_traders (int | Unset): The number of wallets that ever traded the token. Null when unknown, as for SOL
            and the
            dollar stablecoins.
    """

    as_of: str | Unset = UNSET
    circulating_supply: float | Unset = UNSET
    market_cap_usd: float | Unset = UNSET
    mint: str | Unset = UNSET
    price_basis_pool: str | Unset = UNSET
    price_usd: float | Unset = UNSET
    tax: PulsightInternalCoreDomainAggregatorTax | Unset = UNSET
    unique_traders: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        as_of = self.as_of

        circulating_supply = self.circulating_supply

        market_cap_usd = self.market_cap_usd

        mint = self.mint

        price_basis_pool = self.price_basis_pool

        price_usd = self.price_usd

        tax: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tax, Unset):
            tax = self.tax.to_dict()

        unique_traders = self.unique_traders

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if as_of is not UNSET:
            field_dict["as_of"] = as_of
        if circulating_supply is not UNSET:
            field_dict["circulating_supply"] = circulating_supply
        if market_cap_usd is not UNSET:
            field_dict["market_cap_usd"] = market_cap_usd
        if mint is not UNSET:
            field_dict["mint"] = mint
        if price_basis_pool is not UNSET:
            field_dict["price_basis_pool"] = price_basis_pool
        if price_usd is not UNSET:
            field_dict["price_usd"] = price_usd
        if tax is not UNSET:
            field_dict["tax"] = tax
        if unique_traders is not UNSET:
            field_dict["unique_traders"] = unique_traders

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_aggregator_tax import (
            PulsightInternalCoreDomainAggregatorTax,
        )

        d = dict(src_dict)
        as_of = d.pop("as_of", UNSET)

        circulating_supply = d.pop("circulating_supply", UNSET)

        market_cap_usd = d.pop("market_cap_usd", UNSET)

        mint = d.pop("mint", UNSET)

        price_basis_pool = d.pop("price_basis_pool", UNSET)

        price_usd = d.pop("price_usd", UNSET)

        _tax = d.pop("tax", UNSET)
        tax: PulsightInternalCoreDomainAggregatorTax | Unset
        if isinstance(_tax, Unset):
            tax = UNSET
        else:
            tax = PulsightInternalCoreDomainAggregatorTax.from_dict(_tax)

        unique_traders = d.pop("unique_traders", UNSET)

        pulsight_internal_core_domain_aggregator_mint_live_metrics = cls(
            as_of=as_of,
            circulating_supply=circulating_supply,
            market_cap_usd=market_cap_usd,
            mint=mint,
            price_basis_pool=price_basis_pool,
            price_usd=price_usd,
            tax=tax,
            unique_traders=unique_traders,
        )

        pulsight_internal_core_domain_aggregator_mint_live_metrics.additional_properties = d
        return pulsight_internal_core_domain_aggregator_mint_live_metrics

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
