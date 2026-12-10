from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_aggregator_bonding_curve_state_measure import (
    PulsightInternalCoreDomainAggregatorBondingCurveStateMeasure,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorBondingCurveState")


@_attrs_define
class PulsightInternalCoreDomainAggregatorBondingCurveState:
    """
    Attributes:
        complete (bool | Unset): The curve's condition is met: its program latched it, a price-target pool
            reached its target, or a graduation out of this curve is on file. It never
            returns to false.
        done (str | Unset): How far the curve has gone, in its measure (decimal string): the tokens
            sold, the quote held, or the sqrt price's rise above the pool's opening
            one, 0 below it. null when no event of the curve stated it.
        graduated (bool | Unset): True iff a graduation is on file for this mint.
        graduation_target_dex (str | Unset): Destination dex of the graduation; nil when not graduated.
        launchpad (str | Unset): Curve venue slug — pumpfun_amm | raydium_launchpad | meteora_dbc | meteora_dlmm_pro.
        measure (PulsightInternalCoreDomainAggregatorBondingCurveStateMeasure | Unset): The quantity done and target
            count: the base token's raw units for
            base_sold, the quote token's for quote_reserve, the pool's Q64.64 sqrt
            price for price_target.
        pool (str | Unset): The curve's pool address, the value a Datastream curve frame carries in
            pool: this is the curve a frame reports when the two are equal. null when
            the address cannot be resolved, as for a graduation with no curve on file.
        progress_pct (float | Unset): How far the curve is toward completion, 0–100: the tokens sold over the
            sale allocation on a base_sold curve, the quote raised over the migration
            threshold on a quote_reserve one, the sqrt price's rise above the pool's
            opening one over the rise its price-target phase requires on a
            price_target one, as min(done ÷ target, 1) × 100, and 100 once complete.
            null when it is unknown, never 0.
        target (str | Unset): The quantity at which the curve completes, in its measure (decimal
            string): the sale allocation, the migration threshold, or the rise of the
            sqrt price the pool's price-target phase requires, the opening sqrt price
            × (target_increase_bps − 10 000) ÷ 10 000. null when no event of the
            curve stated it.
        virtual_sol_lamports (int | Unset): Latest observed quote reserve of a pump.fun, LaunchLab or DBC curve, in
            lamports. 0 on a DLMM Pro pool and for a graduation with no curve trade on file.
        virtual_token (str | Unset): Latest observed base reserve of the curve (decimal string for JSON
            safety). "0" when no curve trade is on file.
    """

    complete: bool | Unset = UNSET
    done: str | Unset = UNSET
    graduated: bool | Unset = UNSET
    graduation_target_dex: str | Unset = UNSET
    launchpad: str | Unset = UNSET
    measure: PulsightInternalCoreDomainAggregatorBondingCurveStateMeasure | Unset = (
        UNSET
    )
    pool: str | Unset = UNSET
    progress_pct: float | Unset = UNSET
    target: str | Unset = UNSET
    virtual_sol_lamports: int | Unset = UNSET
    virtual_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        complete = self.complete

        done = self.done

        graduated = self.graduated

        graduation_target_dex = self.graduation_target_dex

        launchpad = self.launchpad

        measure: str | Unset = UNSET
        if not isinstance(self.measure, Unset):
            measure = self.measure.value

        pool = self.pool

        progress_pct = self.progress_pct

        target = self.target

        virtual_sol_lamports = self.virtual_sol_lamports

        virtual_token = self.virtual_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if complete is not UNSET:
            field_dict["complete"] = complete
        if done is not UNSET:
            field_dict["done"] = done
        if graduated is not UNSET:
            field_dict["graduated"] = graduated
        if graduation_target_dex is not UNSET:
            field_dict["graduation_target_dex"] = graduation_target_dex
        if launchpad is not UNSET:
            field_dict["launchpad"] = launchpad
        if measure is not UNSET:
            field_dict["measure"] = measure
        if pool is not UNSET:
            field_dict["pool"] = pool
        if progress_pct is not UNSET:
            field_dict["progress_pct"] = progress_pct
        if target is not UNSET:
            field_dict["target"] = target
        if virtual_sol_lamports is not UNSET:
            field_dict["virtual_sol_lamports"] = virtual_sol_lamports
        if virtual_token is not UNSET:
            field_dict["virtual_token"] = virtual_token

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        complete = d.pop("complete", UNSET)

        done = d.pop("done", UNSET)

        graduated = d.pop("graduated", UNSET)

        graduation_target_dex = d.pop("graduation_target_dex", UNSET)

        launchpad = d.pop("launchpad", UNSET)

        _measure = d.pop("measure", UNSET)
        measure: PulsightInternalCoreDomainAggregatorBondingCurveStateMeasure | Unset
        if isinstance(_measure, Unset):
            measure = UNSET
        else:
            measure = PulsightInternalCoreDomainAggregatorBondingCurveStateMeasure(
                _measure
            )

        pool = d.pop("pool", UNSET)

        progress_pct = d.pop("progress_pct", UNSET)

        target = d.pop("target", UNSET)

        virtual_sol_lamports = d.pop("virtual_sol_lamports", UNSET)

        virtual_token = d.pop("virtual_token", UNSET)

        pulsight_internal_core_domain_aggregator_bonding_curve_state = cls(
            complete=complete,
            done=done,
            graduated=graduated,
            graduation_target_dex=graduation_target_dex,
            launchpad=launchpad,
            measure=measure,
            pool=pool,
            progress_pct=progress_pct,
            target=target,
            virtual_sol_lamports=virtual_sol_lamports,
            virtual_token=virtual_token,
        )

        pulsight_internal_core_domain_aggregator_bonding_curve_state.additional_properties = d
        return pulsight_internal_core_domain_aggregator_bonding_curve_state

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
