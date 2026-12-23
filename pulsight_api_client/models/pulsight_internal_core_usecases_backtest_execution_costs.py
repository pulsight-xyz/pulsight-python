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
        ata_rent_lamports (int | Unset): The deposit of the token account a position opens, in lamports. It leaves the
            cash when the
            position opens and comes back when it is entirely sold. Default 2039280.
        base_fee_lamports (int | Unset): The network fee of each transaction, in lamports. Default 5000.
        buy_dropped_rate (float | Unset): The share of buys that never reach the chain: nothing is bought and nothing is
            paid. 0 to 1,
            default 0.
        buy_failed_rate (float | Unset): The share of buys that land and fail: nothing is bought, and the priority and
            network fees
            are paid, not the tip. 0 to 1, default 0.
        landing_seed (int | Unset): Chooses which transactions are lost. The same request with the same seed loses the
            same ones.
            Default 0.
        sell_dropped_rate (float | Unset): The share of sales that never reach the chain: the position stays open and
            nothing is paid.
            The sale is sent again as `retry_attempts` allows. 0 to 1, default 0.
        sell_failed_rate (float | Unset): The share of sales that land and fail: the position stays open, and the
            priority and network
            fees are paid, not the tip. 0 to 1, default 0.
        tip_providers (list[str] | Unset): The services your transactions are sent through, such as helius, jito or
            nextblock. Each
            raises the tip to its minimum, and pays its default tip when the action sets none. Empty by
            default: the action's tip is charged as it is.
        tip_submission (PulsightInternalCoreUsecasesBacktestTipSubmission | Unset):
        wsol_rent_lamports (int | Unset): The deposit of the run's WSOL account, in lamports, taken at its first buy and
            locked until
            the end. Default 2039280.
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
