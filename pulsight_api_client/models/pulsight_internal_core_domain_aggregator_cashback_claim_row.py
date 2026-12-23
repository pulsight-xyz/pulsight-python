from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorCashbackClaimRow")


@_attrs_define
class PulsightInternalCoreDomainAggregatorCashbackClaimRow:
    """
    Attributes:
        amount (int | Unset): The amount, in base units of `quote_mint`: what the wallet kept from a claim, or received
            from a payout. `priced` says whether `amount_lamports` gives its value in SOL.
        amount_gross (int | Unset): The whole cashback taken out by a claim, where `amount` is what the wallet kept: the
            two
            differ when it put a part back at once. Zero on a payout.
        amount_lamports (int | Unset):
        amount_usd (int | Unset): The reward's value at execution, in micro-USD.
        kind (str | Unset): The reward: a cashback claim or a holder reward.
        logo_uri (str | Unset):
        mint (str | Unset): The coin that paid a holder reward. Empty on a cashback claim.
        name (str | Unset):
        price_basis (str | Unset): How `amount_lamports` was found: `money` for a reward paid in SOL or a dollar
            stablecoin,
            `pool` for one valued at its market price, `unpriced` for one with no SOL value.
        priced (bool | Unset):
        program (str | Unset):
        quote_decimals (int | Unset):
        quote_logo_uri (str | Unset):
        quote_mint (str | Unset):
        quote_name (str | Unset):
        quote_symbol (str | Unset): The symbol of the token the reward was paid in, with its name and logo.
            `quote_decimals`
            turns `amount` into whole tokens and is -1 when unknown. It differs from one token to
            another.
        signature (str | Unset):
        symbol (str | Unset): The symbol of the coin that paid the reward, with its name and logo. Empty on a claim, and
            on
            a coin whose details are not known yet.
        timestamp (str | Unset):
    """

    amount: int | Unset = UNSET
    amount_gross: int | Unset = UNSET
    amount_lamports: int | Unset = UNSET
    amount_usd: int | Unset = UNSET
    kind: str | Unset = UNSET
    logo_uri: str | Unset = UNSET
    mint: str | Unset = UNSET
    name: str | Unset = UNSET
    price_basis: str | Unset = UNSET
    priced: bool | Unset = UNSET
    program: str | Unset = UNSET
    quote_decimals: int | Unset = UNSET
    quote_logo_uri: str | Unset = UNSET
    quote_mint: str | Unset = UNSET
    quote_name: str | Unset = UNSET
    quote_symbol: str | Unset = UNSET
    signature: str | Unset = UNSET
    symbol: str | Unset = UNSET
    timestamp: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        amount_gross = self.amount_gross

        amount_lamports = self.amount_lamports

        amount_usd = self.amount_usd

        kind = self.kind

        logo_uri = self.logo_uri

        mint = self.mint

        name = self.name

        price_basis = self.price_basis

        priced = self.priced

        program = self.program

        quote_decimals = self.quote_decimals

        quote_logo_uri = self.quote_logo_uri

        quote_mint = self.quote_mint

        quote_name = self.quote_name

        quote_symbol = self.quote_symbol

        signature = self.signature

        symbol = self.symbol

        timestamp = self.timestamp

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if amount_gross is not UNSET:
            field_dict["amount_gross"] = amount_gross
        if amount_lamports is not UNSET:
            field_dict["amount_lamports"] = amount_lamports
        if amount_usd is not UNSET:
            field_dict["amount_usd"] = amount_usd
        if kind is not UNSET:
            field_dict["kind"] = kind
        if logo_uri is not UNSET:
            field_dict["logo_uri"] = logo_uri
        if mint is not UNSET:
            field_dict["mint"] = mint
        if name is not UNSET:
            field_dict["name"] = name
        if price_basis is not UNSET:
            field_dict["price_basis"] = price_basis
        if priced is not UNSET:
            field_dict["priced"] = priced
        if program is not UNSET:
            field_dict["program"] = program
        if quote_decimals is not UNSET:
            field_dict["quote_decimals"] = quote_decimals
        if quote_logo_uri is not UNSET:
            field_dict["quote_logo_uri"] = quote_logo_uri
        if quote_mint is not UNSET:
            field_dict["quote_mint"] = quote_mint
        if quote_name is not UNSET:
            field_dict["quote_name"] = quote_name
        if quote_symbol is not UNSET:
            field_dict["quote_symbol"] = quote_symbol
        if signature is not UNSET:
            field_dict["signature"] = signature
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        amount_gross = d.pop("amount_gross", UNSET)

        amount_lamports = d.pop("amount_lamports", UNSET)

        amount_usd = d.pop("amount_usd", UNSET)

        kind = d.pop("kind", UNSET)

        logo_uri = d.pop("logo_uri", UNSET)

        mint = d.pop("mint", UNSET)

        name = d.pop("name", UNSET)

        price_basis = d.pop("price_basis", UNSET)

        priced = d.pop("priced", UNSET)

        program = d.pop("program", UNSET)

        quote_decimals = d.pop("quote_decimals", UNSET)

        quote_logo_uri = d.pop("quote_logo_uri", UNSET)

        quote_mint = d.pop("quote_mint", UNSET)

        quote_name = d.pop("quote_name", UNSET)

        quote_symbol = d.pop("quote_symbol", UNSET)

        signature = d.pop("signature", UNSET)

        symbol = d.pop("symbol", UNSET)

        timestamp = d.pop("timestamp", UNSET)

        pulsight_internal_core_domain_aggregator_cashback_claim_row = cls(
            amount=amount,
            amount_gross=amount_gross,
            amount_lamports=amount_lamports,
            amount_usd=amount_usd,
            kind=kind,
            logo_uri=logo_uri,
            mint=mint,
            name=name,
            price_basis=price_basis,
            priced=priced,
            program=program,
            quote_decimals=quote_decimals,
            quote_logo_uri=quote_logo_uri,
            quote_mint=quote_mint,
            quote_name=quote_name,
            quote_symbol=quote_symbol,
            signature=signature,
            symbol=symbol,
            timestamp=timestamp,
        )

        pulsight_internal_core_domain_aggregator_cashback_claim_row.additional_properties = d
        return pulsight_internal_core_domain_aggregator_cashback_claim_row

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
