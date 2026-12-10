from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_usecases_backtest_side import (
    PulsightInternalCoreUsecasesBacktestSide,
)
from ..models.pulsight_internal_core_usecases_backtest_trade_source import (
    PulsightInternalCoreUsecasesBacktestTradeSource,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestBacktestTrade")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestBacktestTrade:
    """
    Attributes:
        backtest_id (str | Unset):
        base_fee_sol (float | Unset): BaseFeeSol is the network fee this fill's transaction paid per
            signature, folded out of realized PnL like FeeSol.
        fee_sol (float | Unset):
        idx (int | Unset):
        landing_drift_bps (float | Unset): LandingDriftBps is the ADVERSE-signed price drift this copy actually
            crossed between the target's post-swap price and the landing price it
            filled at, in basis points (positive = the gap cost you, for buys and
            sells alike). Set only on fills of a latency_slots > 0 run; 0 means
            nobody traded the pool inside the gap. Nil on zero-latency runs and
            candle-driven fills.
        mint (str | Unset):
        platform_fee_sol (float | Unset): PlatformFeeSol is the platform fee this fill pays, in SOL.
        pool (str | Unset): Pool is the AMM market this trade executed in. For a COPY trade it's the
            pool the mirrored target actually swapped in (per-leg dex_swaps); for an
            EMIT trade it's the run's pinned pool (SingleMint pin) or nil when the
            run resolved the mint's dominant pool (whose identity isn't surfaced).
        pool_sol_at_trigger (float | Unset):
        price_impact_pct (float | Unset): PriceImpactPct is OUR own price impact on this fill, as a percent of the
            mid price (size / pool_sol, the constant-product average-fill premium).
            Nil when the engine had no pool snapshot at the tick (impact unknown →
            pricing degraded to slippage-only). A buy moves price up, a sell down;
            the magnitude is recorded either way.
        price_per_token (float | Unset):
        realized_pnl_sol (float | Unset):
        rent_sol (float | Unset): RentSol is the account rent this fill moved out of the cash: the token
            account's on the buy that opens a position, plus the WSOL account's on
            the run's first buy; negative on the sale that closes the position, when
            the token account's rent comes back. Locked capital, never P&L.
        side (PulsightInternalCoreUsecasesBacktestSide | Unset):
        sol_amount (float | Unset):
        source (PulsightInternalCoreUsecasesBacktestTradeSource | Unset):
        swap_fee_bps (int | Unset): SwapFeeBps is the venue swap fee this fill paid, rounded to the nearest
            basis point; the fill itself is charged to the millionth.
        target_price_impact_pct (float | Unset): TargetPriceImpactPct is the MIRRORED trader's own price impact on the
            swap we copied — set on copy trades triggered by a target swap, measured
            against the reconstructed pre-swap reserve. It describes THEIR fill, so
            it is reported the same under a landing-latency run; it is never folded
            into our own price. Nil for candle-driven emit trades.
        tip_sol (float | Unset):
        token_amount (float | Unset):
        transfer_fee_sol (float | Unset): TransferFeeSol is the SOL value the token's Token-2022 transfer fee took
            from this fill.
        triggering_swap_sig (str | Unset):
        ts (str | Unset):
    """

    backtest_id: str | Unset = UNSET
    base_fee_sol: float | Unset = UNSET
    fee_sol: float | Unset = UNSET
    idx: int | Unset = UNSET
    landing_drift_bps: float | Unset = UNSET
    mint: str | Unset = UNSET
    platform_fee_sol: float | Unset = UNSET
    pool: str | Unset = UNSET
    pool_sol_at_trigger: float | Unset = UNSET
    price_impact_pct: float | Unset = UNSET
    price_per_token: float | Unset = UNSET
    realized_pnl_sol: float | Unset = UNSET
    rent_sol: float | Unset = UNSET
    side: PulsightInternalCoreUsecasesBacktestSide | Unset = UNSET
    sol_amount: float | Unset = UNSET
    source: PulsightInternalCoreUsecasesBacktestTradeSource | Unset = UNSET
    swap_fee_bps: int | Unset = UNSET
    target_price_impact_pct: float | Unset = UNSET
    tip_sol: float | Unset = UNSET
    token_amount: float | Unset = UNSET
    transfer_fee_sol: float | Unset = UNSET
    triggering_swap_sig: str | Unset = UNSET
    ts: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backtest_id = self.backtest_id

        base_fee_sol = self.base_fee_sol

        fee_sol = self.fee_sol

        idx = self.idx

        landing_drift_bps = self.landing_drift_bps

        mint = self.mint

        platform_fee_sol = self.platform_fee_sol

        pool = self.pool

        pool_sol_at_trigger = self.pool_sol_at_trigger

        price_impact_pct = self.price_impact_pct

        price_per_token = self.price_per_token

        realized_pnl_sol = self.realized_pnl_sol

        rent_sol = self.rent_sol

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.value

        sol_amount = self.sol_amount

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        swap_fee_bps = self.swap_fee_bps

        target_price_impact_pct = self.target_price_impact_pct

        tip_sol = self.tip_sol

        token_amount = self.token_amount

        transfer_fee_sol = self.transfer_fee_sol

        triggering_swap_sig = self.triggering_swap_sig

        ts = self.ts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backtest_id is not UNSET:
            field_dict["backtest_id"] = backtest_id
        if base_fee_sol is not UNSET:
            field_dict["base_fee_sol"] = base_fee_sol
        if fee_sol is not UNSET:
            field_dict["fee_sol"] = fee_sol
        if idx is not UNSET:
            field_dict["idx"] = idx
        if landing_drift_bps is not UNSET:
            field_dict["landing_drift_bps"] = landing_drift_bps
        if mint is not UNSET:
            field_dict["mint"] = mint
        if platform_fee_sol is not UNSET:
            field_dict["platform_fee_sol"] = platform_fee_sol
        if pool is not UNSET:
            field_dict["pool"] = pool
        if pool_sol_at_trigger is not UNSET:
            field_dict["pool_sol_at_trigger"] = pool_sol_at_trigger
        if price_impact_pct is not UNSET:
            field_dict["price_impact_pct"] = price_impact_pct
        if price_per_token is not UNSET:
            field_dict["price_per_token"] = price_per_token
        if realized_pnl_sol is not UNSET:
            field_dict["realized_pnl_sol"] = realized_pnl_sol
        if rent_sol is not UNSET:
            field_dict["rent_sol"] = rent_sol
        if side is not UNSET:
            field_dict["side"] = side
        if sol_amount is not UNSET:
            field_dict["sol_amount"] = sol_amount
        if source is not UNSET:
            field_dict["source"] = source
        if swap_fee_bps is not UNSET:
            field_dict["swap_fee_bps"] = swap_fee_bps
        if target_price_impact_pct is not UNSET:
            field_dict["target_price_impact_pct"] = target_price_impact_pct
        if tip_sol is not UNSET:
            field_dict["tip_sol"] = tip_sol
        if token_amount is not UNSET:
            field_dict["token_amount"] = token_amount
        if transfer_fee_sol is not UNSET:
            field_dict["transfer_fee_sol"] = transfer_fee_sol
        if triggering_swap_sig is not UNSET:
            field_dict["triggering_swap_sig"] = triggering_swap_sig
        if ts is not UNSET:
            field_dict["ts"] = ts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        backtest_id = d.pop("backtest_id", UNSET)

        base_fee_sol = d.pop("base_fee_sol", UNSET)

        fee_sol = d.pop("fee_sol", UNSET)

        idx = d.pop("idx", UNSET)

        landing_drift_bps = d.pop("landing_drift_bps", UNSET)

        mint = d.pop("mint", UNSET)

        platform_fee_sol = d.pop("platform_fee_sol", UNSET)

        pool = d.pop("pool", UNSET)

        pool_sol_at_trigger = d.pop("pool_sol_at_trigger", UNSET)

        price_impact_pct = d.pop("price_impact_pct", UNSET)

        price_per_token = d.pop("price_per_token", UNSET)

        realized_pnl_sol = d.pop("realized_pnl_sol", UNSET)

        rent_sol = d.pop("rent_sol", UNSET)

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreUsecasesBacktestSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreUsecasesBacktestSide(_side)

        sol_amount = d.pop("sol_amount", UNSET)

        _source = d.pop("source", UNSET)
        source: PulsightInternalCoreUsecasesBacktestTradeSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = PulsightInternalCoreUsecasesBacktestTradeSource(_source)

        swap_fee_bps = d.pop("swap_fee_bps", UNSET)

        target_price_impact_pct = d.pop("target_price_impact_pct", UNSET)

        tip_sol = d.pop("tip_sol", UNSET)

        token_amount = d.pop("token_amount", UNSET)

        transfer_fee_sol = d.pop("transfer_fee_sol", UNSET)

        triggering_swap_sig = d.pop("triggering_swap_sig", UNSET)

        ts = d.pop("ts", UNSET)

        pulsight_internal_core_usecases_backtest_backtest_trade = cls(
            backtest_id=backtest_id,
            base_fee_sol=base_fee_sol,
            fee_sol=fee_sol,
            idx=idx,
            landing_drift_bps=landing_drift_bps,
            mint=mint,
            platform_fee_sol=platform_fee_sol,
            pool=pool,
            pool_sol_at_trigger=pool_sol_at_trigger,
            price_impact_pct=price_impact_pct,
            price_per_token=price_per_token,
            realized_pnl_sol=realized_pnl_sol,
            rent_sol=rent_sol,
            side=side,
            sol_amount=sol_amount,
            source=source,
            swap_fee_bps=swap_fee_bps,
            target_price_impact_pct=target_price_impact_pct,
            tip_sol=tip_sol,
            token_amount=token_amount,
            transfer_fee_sol=transfer_fee_sol,
            triggering_swap_sig=triggering_swap_sig,
            ts=ts,
        )

        pulsight_internal_core_usecases_backtest_backtest_trade.additional_properties = d
        return pulsight_internal_core_usecases_backtest_backtest_trade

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
