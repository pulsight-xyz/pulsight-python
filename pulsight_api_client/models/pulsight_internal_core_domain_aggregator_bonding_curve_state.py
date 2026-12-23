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
        complete (bool | Unset): True once the curve is complete, or the token graduated from it. It never goes back to
            false.
        done (str | Unset): How far the curve has gone, as a decimal string: the tokens sold, the quote raised, or the
            rise of the price, according to the curve's measure. Null when unknown.
        graduated (bool | Unset): True when the token graduated.
        graduation_target_dex (str | Unset): The DEX the token graduated to. Null when it has not graduated.
        launchpad (str | Unset): The launch venue: pumpfun_amm, raydium_launchpad, meteora_dbc or meteora_dlmm_pro.
        measure (PulsightInternalCoreDomainAggregatorBondingCurveStateMeasure | Unset): What `done` and `target` count:
            `base_sold` for tokens sold, in raw units, `quote_reserve`
            for the quote raised, in raw units, `price_target` for the pool's square root price, in
            Q64.64.
        pool (str | Unset): The curve's pool address. It is the `pool` of the curve's Datastream events. Null when
            unknown.
        progress_pct (float | Unset): How close the curve is to completion, from 0 to 100. Null when unknown, never 0.
        target (str | Unset): The amount at which the curve completes, in the same measure as `done`, as a decimal
            string.
            Null when unknown.
        virtual_sol_lamports (int | Unset): The latest SOL reserve of a pump.fun, LaunchLab or DBC curve, virtual SOL
            included, in
            lamports. 0 on a DLMM Pro pool, and when the curve has no known trade.
        virtual_token (str | Unset): The latest token reserve of the curve, as a decimal string. "0" when it has no
            known trade.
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
