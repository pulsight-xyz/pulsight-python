from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_strategy_perp_venue_market import (
        PulsightInternalCoreDomainStrategyPerpVenueMarket,
    )
    from ..models.pulsight_internal_core_usecases_backtest_perp_open_position import (
        PulsightInternalCoreUsecasesBacktestPerpOpenPosition,
    )


T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestPerpSummary")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestPerpSummary:
    """
    Attributes:
        alerts (int | Unset):
        curve (list[list[float]] | Unset): What the run was worth over time: about 500 points, each an epoch second and
            dollars. A list
            of runs leaves it out.
        declined (int | Unset): The orders a limit refused.
        ending_usd (float | Unset): What the balance and the open positions are worth at the end.
        fees_usd (float | Unset):
        funding_usd (float | Unset): The funding received. Negative when it was paid.
        liquidated (int | Unset):
        lost (int | Unset):
        markets (list[PulsightInternalCoreDomainStrategyPerpVenueMarket] | Unset): The markets it traded: the ones you
            picked, or the ones your traders traded in the period.
        max_drawdown_pct (float | Unset):
        max_drawdown_usd (float | Unset): The largest fall from a high, in dollars and in percent.
        open_ (list[PulsightInternalCoreUsecasesBacktestPerpOpenPosition] | Unset): The positions still open at the end.
        positions (int | Unset): The positions closed, and how they ended.
        result_pct (float | Unset): The result in percent of the starting balance.
        result_usd (float | Unset):
        simulation_assumptions (list[str] | Unset): What the simulation leaves out, in plain sentences. A list of runs
            leaves it out.
        starting_usd (float | Unset):
        volume_usd (float | Unset):
        warnings (list[str] | Unset): What to know about this run's data, such as a market whose prices start later than
            the period.
        won (int | Unset):
    """

    alerts: int | Unset = UNSET
    curve: list[list[float]] | Unset = UNSET
    declined: int | Unset = UNSET
    ending_usd: float | Unset = UNSET
    fees_usd: float | Unset = UNSET
    funding_usd: float | Unset = UNSET
    liquidated: int | Unset = UNSET
    lost: int | Unset = UNSET
    markets: list[PulsightInternalCoreDomainStrategyPerpVenueMarket] | Unset = UNSET
    max_drawdown_pct: float | Unset = UNSET
    max_drawdown_usd: float | Unset = UNSET
    open_: list[PulsightInternalCoreUsecasesBacktestPerpOpenPosition] | Unset = UNSET
    positions: int | Unset = UNSET
    result_pct: float | Unset = UNSET
    result_usd: float | Unset = UNSET
    simulation_assumptions: list[str] | Unset = UNSET
    starting_usd: float | Unset = UNSET
    volume_usd: float | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    won: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alerts = self.alerts

        curve: list[list[float]] | Unset = UNSET
        if not isinstance(self.curve, Unset):
            curve = []
            for curve_item_data in self.curve:
                curve_item = curve_item_data

                curve.append(curve_item)

        declined = self.declined

        ending_usd = self.ending_usd

        fees_usd = self.fees_usd

        funding_usd = self.funding_usd

        liquidated = self.liquidated

        lost = self.lost

        markets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.markets, Unset):
            markets = []
            for markets_item_data in self.markets:
                markets_item = markets_item_data.to_dict()
                markets.append(markets_item)

        max_drawdown_pct = self.max_drawdown_pct

        max_drawdown_usd = self.max_drawdown_usd

        open_: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.open_, Unset):
            open_ = []
            for open_item_data in self.open_:
                open_item = open_item_data.to_dict()
                open_.append(open_item)

        positions = self.positions

        result_pct = self.result_pct

        result_usd = self.result_usd

        simulation_assumptions: list[str] | Unset = UNSET
        if not isinstance(self.simulation_assumptions, Unset):
            simulation_assumptions = self.simulation_assumptions

        starting_usd = self.starting_usd

        volume_usd = self.volume_usd

        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings

        won = self.won

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alerts is not UNSET:
            field_dict["alerts"] = alerts
        if curve is not UNSET:
            field_dict["curve"] = curve
        if declined is not UNSET:
            field_dict["declined"] = declined
        if ending_usd is not UNSET:
            field_dict["ending_usd"] = ending_usd
        if fees_usd is not UNSET:
            field_dict["fees_usd"] = fees_usd
        if funding_usd is not UNSET:
            field_dict["funding_usd"] = funding_usd
        if liquidated is not UNSET:
            field_dict["liquidated"] = liquidated
        if lost is not UNSET:
            field_dict["lost"] = lost
        if markets is not UNSET:
            field_dict["markets"] = markets
        if max_drawdown_pct is not UNSET:
            field_dict["max_drawdown_pct"] = max_drawdown_pct
        if max_drawdown_usd is not UNSET:
            field_dict["max_drawdown_usd"] = max_drawdown_usd
        if open_ is not UNSET:
            field_dict["open"] = open_
        if positions is not UNSET:
            field_dict["positions"] = positions
        if result_pct is not UNSET:
            field_dict["result_pct"] = result_pct
        if result_usd is not UNSET:
            field_dict["result_usd"] = result_usd
        if simulation_assumptions is not UNSET:
            field_dict["simulation_assumptions"] = simulation_assumptions
        if starting_usd is not UNSET:
            field_dict["starting_usd"] = starting_usd
        if volume_usd is not UNSET:
            field_dict["volume_usd"] = volume_usd
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if won is not UNSET:
            field_dict["won"] = won

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_strategy_perp_venue_market import (
            PulsightInternalCoreDomainStrategyPerpVenueMarket,
        )
        from ..models.pulsight_internal_core_usecases_backtest_perp_open_position import (
            PulsightInternalCoreUsecasesBacktestPerpOpenPosition,
        )

        d = dict(src_dict)
        alerts = d.pop("alerts", UNSET)

        _curve = d.pop("curve", UNSET)
        curve: list[list[float]] | Unset = UNSET
        if _curve is not UNSET:
            curve = []
            for curve_item_data in _curve:
                curve_item = cast(list[float], curve_item_data)

                curve.append(curve_item)

        declined = d.pop("declined", UNSET)

        ending_usd = d.pop("ending_usd", UNSET)

        fees_usd = d.pop("fees_usd", UNSET)

        funding_usd = d.pop("funding_usd", UNSET)

        liquidated = d.pop("liquidated", UNSET)

        lost = d.pop("lost", UNSET)

        _markets = d.pop("markets", UNSET)
        markets: list[PulsightInternalCoreDomainStrategyPerpVenueMarket] | Unset = UNSET
        if _markets is not UNSET:
            markets = []
            for markets_item_data in _markets:
                markets_item = (
                    PulsightInternalCoreDomainStrategyPerpVenueMarket.from_dict(
                        markets_item_data
                    )
                )

                markets.append(markets_item)

        max_drawdown_pct = d.pop("max_drawdown_pct", UNSET)

        max_drawdown_usd = d.pop("max_drawdown_usd", UNSET)

        _open_ = d.pop("open", UNSET)
        open_: list[PulsightInternalCoreUsecasesBacktestPerpOpenPosition] | Unset = (
            UNSET
        )
        if _open_ is not UNSET:
            open_ = []
            for open_item_data in _open_:
                open_item = (
                    PulsightInternalCoreUsecasesBacktestPerpOpenPosition.from_dict(
                        open_item_data
                    )
                )

                open_.append(open_item)

        positions = d.pop("positions", UNSET)

        result_pct = d.pop("result_pct", UNSET)

        result_usd = d.pop("result_usd", UNSET)

        simulation_assumptions = cast(list[str], d.pop("simulation_assumptions", UNSET))

        starting_usd = d.pop("starting_usd", UNSET)

        volume_usd = d.pop("volume_usd", UNSET)

        warnings = cast(list[str], d.pop("warnings", UNSET))

        won = d.pop("won", UNSET)

        pulsight_internal_core_usecases_backtest_perp_summary = cls(
            alerts=alerts,
            curve=curve,
            declined=declined,
            ending_usd=ending_usd,
            fees_usd=fees_usd,
            funding_usd=funding_usd,
            liquidated=liquidated,
            lost=lost,
            markets=markets,
            max_drawdown_pct=max_drawdown_pct,
            max_drawdown_usd=max_drawdown_usd,
            open_=open_,
            positions=positions,
            result_pct=result_pct,
            result_usd=result_usd,
            simulation_assumptions=simulation_assumptions,
            starting_usd=starting_usd,
            volume_usd=volume_usd,
            warnings=warnings,
            won=won,
        )

        pulsight_internal_core_usecases_backtest_perp_summary.additional_properties = d
        return pulsight_internal_core_usecases_backtest_perp_summary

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
