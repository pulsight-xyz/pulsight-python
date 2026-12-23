from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_aggregator_tax_swap_fee_source import (
    PulsightInternalCoreDomainAggregatorTaxSwapFeeSource,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_aggregator_tax_part import (
        PulsightInternalCoreDomainAggregatorTaxPart,
    )
    from ..models.pulsight_internal_core_domain_aggregator_tax_via import (
        PulsightInternalCoreDomainAggregatorTaxVia,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorTax")


@_attrs_define
class PulsightInternalCoreDomainAggregatorTax:
    """
    Attributes:
        buy_bps (int | Unset): The tax on a buy, in basis points: `swap_fee_bps` plus `transfer_fee_bps`. Absent while
            either is unknown. The tax is then at least what is known, with `swap_fee_min_bps`.
        buy_ppm (int | Unset): The tax on a buy in millionths of the traded value: `buy_bps`, exactly. Absent while a
            part
            of it is unknown.
        dex (str | Unset): The pool's venue, with the same values as `dex`.
        holder_rewards (bool | Unset): True when the creator's share of the swap fee goes to the coin's holders: a
            pump.fun
            holder-rewards coin on its own curve or PumpSwap pool. Never set in the listing.
        pool (str | Unset): The pool the swap fee comes from: the token's main one. Absent in the listing, and on a
            market, which is its own pool.
        sell_bps (int | Unset): The tax on a sale, made of the same parts as `buy_bps`.
        sell_ppm (int | Unset): The tax on a sale in millionths, made of the same parts as `buy_ppm`.
        swap_fee_at (str | Unset): The minute the swap fee was recorded in. Absent in the listing and for a configured
            fee.
        swap_fee_bps (int | Unset): The pool's whole swap fee in basis points, rounded, with the shares of the LPs, the
            protocol,
            the creator and partners. Under half a basis point it reads 0, and `swap_fee_ppm` gives it
            exactly. Absent when unknown, which does not mean free.
        swap_fee_min_bps (int | Unset): The least the pool's swap fee can be, set only while `swap_fee_bps` is unknown.
            The venue may
            add a variable part.
        swap_fee_min_ppm (int | Unset): `swap_fee_min_bps` in millionths, exactly.
        swap_fee_parts (list[PulsightInternalCoreDomainAggregatorTaxPart] | Unset): How `swap_fee_bps` is shared, when
            the venue defines it. Absent when the swap fee is unknown,
            and in the listing.
        swap_fee_ppm (int | Unset): The pool's swap fee in millionths of the traded value. Set whenever `swap_fee_bps`
            is.
        swap_fee_source (PulsightInternalCoreDomainAggregatorTaxSwapFeeSource | Unset): Where the swap fee comes from:
            `recorded` from the pool's latest trades, or `configured` from
            the pool's settings on chain. Absent in the listing.
        transfer_fee_bps (int | Unset): The token's transfer fee, the higher of its current and scheduled rates, before
            any cap per
            transfer. 0 for a token without one, absent when unknown.
        via (PulsightInternalCoreDomainAggregatorTaxVia | Unset):
    """

    buy_bps: int | Unset = UNSET
    buy_ppm: int | Unset = UNSET
    dex: str | Unset = UNSET
    holder_rewards: bool | Unset = UNSET
    pool: str | Unset = UNSET
    sell_bps: int | Unset = UNSET
    sell_ppm: int | Unset = UNSET
    swap_fee_at: str | Unset = UNSET
    swap_fee_bps: int | Unset = UNSET
    swap_fee_min_bps: int | Unset = UNSET
    swap_fee_min_ppm: int | Unset = UNSET
    swap_fee_parts: list[PulsightInternalCoreDomainAggregatorTaxPart] | Unset = UNSET
    swap_fee_ppm: int | Unset = UNSET
    swap_fee_source: PulsightInternalCoreDomainAggregatorTaxSwapFeeSource | Unset = (
        UNSET
    )
    transfer_fee_bps: int | Unset = UNSET
    via: PulsightInternalCoreDomainAggregatorTaxVia | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        buy_bps = self.buy_bps

        buy_ppm = self.buy_ppm

        dex = self.dex

        holder_rewards = self.holder_rewards

        pool = self.pool

        sell_bps = self.sell_bps

        sell_ppm = self.sell_ppm

        swap_fee_at = self.swap_fee_at

        swap_fee_bps = self.swap_fee_bps

        swap_fee_min_bps = self.swap_fee_min_bps

        swap_fee_min_ppm = self.swap_fee_min_ppm

        swap_fee_parts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.swap_fee_parts, Unset):
            swap_fee_parts = []
            for swap_fee_parts_item_data in self.swap_fee_parts:
                swap_fee_parts_item = swap_fee_parts_item_data.to_dict()
                swap_fee_parts.append(swap_fee_parts_item)

        swap_fee_ppm = self.swap_fee_ppm

        swap_fee_source: str | Unset = UNSET
        if not isinstance(self.swap_fee_source, Unset):
            swap_fee_source = self.swap_fee_source.value

        transfer_fee_bps = self.transfer_fee_bps

        via: dict[str, Any] | Unset = UNSET
        if not isinstance(self.via, Unset):
            via = self.via.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if buy_bps is not UNSET:
            field_dict["buy_bps"] = buy_bps
        if buy_ppm is not UNSET:
            field_dict["buy_ppm"] = buy_ppm
        if dex is not UNSET:
            field_dict["dex"] = dex
        if holder_rewards is not UNSET:
            field_dict["holder_rewards"] = holder_rewards
        if pool is not UNSET:
            field_dict["pool"] = pool
        if sell_bps is not UNSET:
            field_dict["sell_bps"] = sell_bps
        if sell_ppm is not UNSET:
            field_dict["sell_ppm"] = sell_ppm
        if swap_fee_at is not UNSET:
            field_dict["swap_fee_at"] = swap_fee_at
        if swap_fee_bps is not UNSET:
            field_dict["swap_fee_bps"] = swap_fee_bps
        if swap_fee_min_bps is not UNSET:
            field_dict["swap_fee_min_bps"] = swap_fee_min_bps
        if swap_fee_min_ppm is not UNSET:
            field_dict["swap_fee_min_ppm"] = swap_fee_min_ppm
        if swap_fee_parts is not UNSET:
            field_dict["swap_fee_parts"] = swap_fee_parts
        if swap_fee_ppm is not UNSET:
            field_dict["swap_fee_ppm"] = swap_fee_ppm
        if swap_fee_source is not UNSET:
            field_dict["swap_fee_source"] = swap_fee_source
        if transfer_fee_bps is not UNSET:
            field_dict["transfer_fee_bps"] = transfer_fee_bps
        if via is not UNSET:
            field_dict["via"] = via

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_aggregator_tax_part import (
            PulsightInternalCoreDomainAggregatorTaxPart,
        )
        from ..models.pulsight_internal_core_domain_aggregator_tax_via import (
            PulsightInternalCoreDomainAggregatorTaxVia,
        )

        d = dict(src_dict)
        buy_bps = d.pop("buy_bps", UNSET)

        buy_ppm = d.pop("buy_ppm", UNSET)

        dex = d.pop("dex", UNSET)

        holder_rewards = d.pop("holder_rewards", UNSET)

        pool = d.pop("pool", UNSET)

        sell_bps = d.pop("sell_bps", UNSET)

        sell_ppm = d.pop("sell_ppm", UNSET)

        swap_fee_at = d.pop("swap_fee_at", UNSET)

        swap_fee_bps = d.pop("swap_fee_bps", UNSET)

        swap_fee_min_bps = d.pop("swap_fee_min_bps", UNSET)

        swap_fee_min_ppm = d.pop("swap_fee_min_ppm", UNSET)

        _swap_fee_parts = d.pop("swap_fee_parts", UNSET)
        swap_fee_parts: list[PulsightInternalCoreDomainAggregatorTaxPart] | Unset = (
            UNSET
        )
        if _swap_fee_parts is not UNSET:
            swap_fee_parts = []
            for swap_fee_parts_item_data in _swap_fee_parts:
                swap_fee_parts_item = (
                    PulsightInternalCoreDomainAggregatorTaxPart.from_dict(
                        swap_fee_parts_item_data
                    )
                )

                swap_fee_parts.append(swap_fee_parts_item)

        swap_fee_ppm = d.pop("swap_fee_ppm", UNSET)

        _swap_fee_source = d.pop("swap_fee_source", UNSET)
        swap_fee_source: PulsightInternalCoreDomainAggregatorTaxSwapFeeSource | Unset
        if isinstance(_swap_fee_source, Unset):
            swap_fee_source = UNSET
        else:
            swap_fee_source = PulsightInternalCoreDomainAggregatorTaxSwapFeeSource(
                _swap_fee_source
            )

        transfer_fee_bps = d.pop("transfer_fee_bps", UNSET)

        _via = d.pop("via", UNSET)
        via: PulsightInternalCoreDomainAggregatorTaxVia | Unset
        if isinstance(_via, Unset):
            via = UNSET
        else:
            via = PulsightInternalCoreDomainAggregatorTaxVia.from_dict(_via)

        pulsight_internal_core_domain_aggregator_tax = cls(
            buy_bps=buy_bps,
            buy_ppm=buy_ppm,
            dex=dex,
            holder_rewards=holder_rewards,
            pool=pool,
            sell_bps=sell_bps,
            sell_ppm=sell_ppm,
            swap_fee_at=swap_fee_at,
            swap_fee_bps=swap_fee_bps,
            swap_fee_min_bps=swap_fee_min_bps,
            swap_fee_min_ppm=swap_fee_min_ppm,
            swap_fee_parts=swap_fee_parts,
            swap_fee_ppm=swap_fee_ppm,
            swap_fee_source=swap_fee_source,
            transfer_fee_bps=transfer_fee_bps,
            via=via,
        )

        pulsight_internal_core_domain_aggregator_tax.additional_properties = d
        return pulsight_internal_core_domain_aggregator_tax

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
