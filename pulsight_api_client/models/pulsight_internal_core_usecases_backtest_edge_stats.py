from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestEdgeStats")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestEdgeStats:
    """
    Attributes:
        closed_positions (int | Unset): The number of positions opened and entirely sold.
        deflated_sharpe (float | Unset): The chance, 0 to 1, that the true Sharpe beats the best one luck would give
            over `trials`
            runs of the strategy.
        expectancy_pct (float | Unset): The average return of a position, in percent of the SOL put in.
        expectancy_sol (float | Unset): The average net PnL per closed position, in SOL.
        probabilistic_sharpe (float | Unset): The chance, 0 to 1, that the true Sharpe is above zero.
        return_kurtosis (float | Unset): The kurtosis of the returns. Above 3, a few extreme positions weigh a lot.
        return_skewness (float | Unset): The skewness of the returns. Positive when a few large wins carry the result.
        sharpe (float | Unset): The average return of a position divided by its standard deviation. Not annualised.
        t_stat (float | Unset): The t-statistic of the average return. Above 2, it is unlikely to be zero by chance.
        trials (int | Unset): The number of finished runs of the strategy, this one included, that `deflated_sharpe`
            takes
            into account.
    """

    closed_positions: int | Unset = UNSET
    deflated_sharpe: float | Unset = UNSET
    expectancy_pct: float | Unset = UNSET
    expectancy_sol: float | Unset = UNSET
    probabilistic_sharpe: float | Unset = UNSET
    return_kurtosis: float | Unset = UNSET
    return_skewness: float | Unset = UNSET
    sharpe: float | Unset = UNSET
    t_stat: float | Unset = UNSET
    trials: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        closed_positions = self.closed_positions

        deflated_sharpe = self.deflated_sharpe

        expectancy_pct = self.expectancy_pct

        expectancy_sol = self.expectancy_sol

        probabilistic_sharpe = self.probabilistic_sharpe

        return_kurtosis = self.return_kurtosis

        return_skewness = self.return_skewness

        sharpe = self.sharpe

        t_stat = self.t_stat

        trials = self.trials

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if closed_positions is not UNSET:
            field_dict["closed_positions"] = closed_positions
        if deflated_sharpe is not UNSET:
            field_dict["deflated_sharpe"] = deflated_sharpe
        if expectancy_pct is not UNSET:
            field_dict["expectancy_pct"] = expectancy_pct
        if expectancy_sol is not UNSET:
            field_dict["expectancy_sol"] = expectancy_sol
        if probabilistic_sharpe is not UNSET:
            field_dict["probabilistic_sharpe"] = probabilistic_sharpe
        if return_kurtosis is not UNSET:
            field_dict["return_kurtosis"] = return_kurtosis
        if return_skewness is not UNSET:
            field_dict["return_skewness"] = return_skewness
        if sharpe is not UNSET:
            field_dict["sharpe"] = sharpe
        if t_stat is not UNSET:
            field_dict["t_stat"] = t_stat
        if trials is not UNSET:
            field_dict["trials"] = trials

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        closed_positions = d.pop("closed_positions", UNSET)

        deflated_sharpe = d.pop("deflated_sharpe", UNSET)

        expectancy_pct = d.pop("expectancy_pct", UNSET)

        expectancy_sol = d.pop("expectancy_sol", UNSET)

        probabilistic_sharpe = d.pop("probabilistic_sharpe", UNSET)

        return_kurtosis = d.pop("return_kurtosis", UNSET)

        return_skewness = d.pop("return_skewness", UNSET)

        sharpe = d.pop("sharpe", UNSET)

        t_stat = d.pop("t_stat", UNSET)

        trials = d.pop("trials", UNSET)

        pulsight_internal_core_usecases_backtest_edge_stats = cls(
            closed_positions=closed_positions,
            deflated_sharpe=deflated_sharpe,
            expectancy_pct=expectancy_pct,
            expectancy_sol=expectancy_sol,
            probabilistic_sharpe=probabilistic_sharpe,
            return_kurtosis=return_kurtosis,
            return_skewness=return_skewness,
            sharpe=sharpe,
            t_stat=t_stat,
            trials=trials,
        )

        pulsight_internal_core_usecases_backtest_edge_stats.additional_properties = d
        return pulsight_internal_core_usecases_backtest_edge_stats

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
