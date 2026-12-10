from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_usecases_backtest_tip_submission import (
    PulsightInternalCoreUsecasesBacktestTipSubmission,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestExecutionCosts")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestExecutionCosts:
    """
    Attributes:
        ata_rent_lamports (int | Unset): AtaRentLamports is the rent deposit of the token account a position
            opens: it leaves the cash at the position's opening fill and comes back
            when a sale closes the position entirely, so it is locked capital, never
            P&L, and stays locked while any remainder rides. Default 2039280.
        base_fee_lamports (int | Unset): BaseFeeLamports is the network fee each transaction pays per signature,
            on every fill and every reverted fill. Default 5000.
        buy_dropped_rate (float | Unset): BuyDroppedRate is the share of sent buys that never reach the chain
            (dropped or expired): the buy fills nothing and pays nothing. 0..1,
            default 0 until the live calibration is validated.
        buy_failed_rate (float | Unset): BuyFailedRate is the share of sent buys that land on chain and fail for
            a cause the run does not simulate itself: the buy fills nothing, burns
            its priority fee and base fee, and its tip rolls back with it. 0..1,
            default 0.
        landing_seed (int | Unset): LandingSeed seeds the draw that decides which transactions do not land:
            each one is drawn from the seed, the mint, the side, the attempt and the
            triggering swap's signature (a candle-driven fill's second otherwise),
            so a run and its re-run lose the same transactions. Default 0.
        sell_dropped_rate (float | Unset): SellDroppedRate is the share of sent sales that never reach the chain:
            the position stays open and nothing is paid; the sale is sent again as
            the exit's retry_attempts allow (3 times for a scope exit), else its
            exit re-arms. 0..1, default 0.
        sell_failed_rate (float | Unset): SellFailedRate is the share of sent sales that land on chain and fail:
            as a dropped sale, plus its priority fee and base fee burned and its tip
            rolled back. 0..1, default 0.
        tip_providers (list[str] | Unset): TipProviders names the landing providers a live transaction is sent
            through (helius, jito, nextblock, …). Each raises the exec node's tip to
            its floor and, when the node sets none, pays its default tip. Empty
            (default) charges the exec node's tip as it stands.
        tip_submission (PulsightInternalCoreUsecasesBacktestTipSubmission | Unset):
        wsol_rent_lamports (int | Unset): WsolRentLamports is the rent deposit of the run's WSOL account, taken
            from the cash once, at the run's first buy, and locked for the rest of
            the run. Default 2039280.
    """

    ata_rent_lamports: int | Unset = UNSET
    base_fee_lamports: int | Unset = UNSET
    buy_dropped_rate: float | Unset = UNSET
    buy_failed_rate: float | Unset = UNSET
    landing_seed: int | Unset = UNSET
    sell_dropped_rate: float | Unset = UNSET
    sell_failed_rate: float | Unset = UNSET
    tip_providers: list[str] | Unset = UNSET
    tip_submission: PulsightInternalCoreUsecasesBacktestTipSubmission | Unset = UNSET
    wsol_rent_lamports: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ata_rent_lamports = self.ata_rent_lamports

        base_fee_lamports = self.base_fee_lamports

        buy_dropped_rate = self.buy_dropped_rate

        buy_failed_rate = self.buy_failed_rate

        landing_seed = self.landing_seed

        sell_dropped_rate = self.sell_dropped_rate

        sell_failed_rate = self.sell_failed_rate

        tip_providers: list[str] | Unset = UNSET
        if not isinstance(self.tip_providers, Unset):
            tip_providers = self.tip_providers

        tip_submission: str | Unset = UNSET
        if not isinstance(self.tip_submission, Unset):
            tip_submission = self.tip_submission.value

        wsol_rent_lamports = self.wsol_rent_lamports

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ata_rent_lamports is not UNSET:
            field_dict["ata_rent_lamports"] = ata_rent_lamports
        if base_fee_lamports is not UNSET:
            field_dict["base_fee_lamports"] = base_fee_lamports
        if buy_dropped_rate is not UNSET:
            field_dict["buy_dropped_rate"] = buy_dropped_rate
        if buy_failed_rate is not UNSET:
            field_dict["buy_failed_rate"] = buy_failed_rate
        if landing_seed is not UNSET:
            field_dict["landing_seed"] = landing_seed
        if sell_dropped_rate is not UNSET:
            field_dict["sell_dropped_rate"] = sell_dropped_rate
        if sell_failed_rate is not UNSET:
            field_dict["sell_failed_rate"] = sell_failed_rate
        if tip_providers is not UNSET:
            field_dict["tip_providers"] = tip_providers
        if tip_submission is not UNSET:
            field_dict["tip_submission"] = tip_submission
        if wsol_rent_lamports is not UNSET:
            field_dict["wsol_rent_lamports"] = wsol_rent_lamports

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        ata_rent_lamports = d.pop("ata_rent_lamports", UNSET)

        base_fee_lamports = d.pop("base_fee_lamports", UNSET)

        buy_dropped_rate = d.pop("buy_dropped_rate", UNSET)

        buy_failed_rate = d.pop("buy_failed_rate", UNSET)

        landing_seed = d.pop("landing_seed", UNSET)

        sell_dropped_rate = d.pop("sell_dropped_rate", UNSET)

        sell_failed_rate = d.pop("sell_failed_rate", UNSET)

        tip_providers = cast(list[str], d.pop("tip_providers", UNSET))

        _tip_submission = d.pop("tip_submission", UNSET)
        tip_submission: PulsightInternalCoreUsecasesBacktestTipSubmission | Unset
        if isinstance(_tip_submission, Unset):
            tip_submission = UNSET
        else:
            tip_submission = PulsightInternalCoreUsecasesBacktestTipSubmission(
                _tip_submission
            )

        wsol_rent_lamports = d.pop("wsol_rent_lamports", UNSET)

        pulsight_internal_core_usecases_backtest_execution_costs = cls(
            ata_rent_lamports=ata_rent_lamports,
            base_fee_lamports=base_fee_lamports,
            buy_dropped_rate=buy_dropped_rate,
            buy_failed_rate=buy_failed_rate,
            landing_seed=landing_seed,
            sell_dropped_rate=sell_dropped_rate,
            sell_failed_rate=sell_failed_rate,
            tip_providers=tip_providers,
            tip_submission=tip_submission,
            wsol_rent_lamports=wsol_rent_lamports,
        )

        pulsight_internal_core_usecases_backtest_execution_costs.additional_properties = d
        return pulsight_internal_core_usecases_backtest_execution_costs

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
