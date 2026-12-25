from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_aggregator_bonding_curve_state import (
        PulsightInternalCoreDomainAggregatorBondingCurveState,
    )
    from ..models.pulsight_internal_core_domain_aggregator_dev_holdings import (
        PulsightInternalCoreDomainAggregatorDevHoldings,
    )
    from ..models.pulsight_internal_core_domain_aggregator_mint_bundled import (
        PulsightInternalCoreDomainAggregatorMintBundled,
    )
    from ..models.pulsight_internal_core_domain_aggregator_mint_honeypot import (
        PulsightInternalCoreDomainAggregatorMintHoneypot,
    )
    from ..models.pulsight_internal_core_domain_aggregator_mint_insiders import (
        PulsightInternalCoreDomainAggregatorMintInsiders,
    )
    from ..models.pulsight_internal_core_domain_aggregator_mint_matched_pool import (
        PulsightInternalCoreDomainAggregatorMintMatchedPool,
    )
    from ..models.pulsight_internal_core_domain_aggregator_mint_stats_by_window import (
        PulsightInternalCoreDomainAggregatorMintStatsByWindow,
    )
    from ..models.pulsight_internal_core_domain_aggregator_mint_trader_quality import (
        PulsightInternalCoreDomainAggregatorMintTraderQuality,
    )
    from ..models.pulsight_internal_core_domain_aggregator_price_sparkline_grid import (
        PulsightInternalCoreDomainAggregatorPriceSparklineGrid,
    )
    from ..models.pulsight_internal_core_domain_aggregator_tax import (
        PulsightInternalCoreDomainAggregatorTax,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorMintRow")


@_attrs_define
class PulsightInternalCoreDomainAggregatorMintRow:
    """
    Attributes:
        authorities_observed_at (str | Unset):
        bonding_curve (PulsightInternalCoreDomainAggregatorBondingCurveState | Unset):
        bundled (PulsightInternalCoreDomainAggregatorMintBundled | Unset):
        buy_count (int | Unset):
        creator (str | Unset):
        decimals (int | Unset):
        dev_holdings (PulsightInternalCoreDomainAggregatorDevHoldings | Unset):
        dust_float (bool | Unset): True when holders have less than 0.1% of the supply in circulation. The shares held
            by the
            top 10 and by insiders then mean little, and the risk score ignores them.
        fetch_status (str | Unset):
        first_seen_ts (str | Unset):
        freeze_authority (str | Unset):
        holder_count (int | Unset): The number of wallets that hold the token. Null until it is known.
        honeypot (PulsightInternalCoreDomainAggregatorMintHoneypot | Unset):
        insiders (PulsightInternalCoreDomainAggregatorMintInsiders | Unset):
        is_mayhem_mode (bool | Unset): True for a token in pump.fun's Mayhem mode. Absent when false.
        last_trade_ts (str | Unset):
        logo_uri (str | Unset):
        lp_burned (bool | Unset): True when some of the token's LP was burned, as the `lp_burned=1` filter reads it.
        market_cap_usd (float | Unset): The latest price × the supply, in USD. Null when either is unknown.
        markets_count (int | Unset):
        matched_pool (PulsightInternalCoreDomainAggregatorMintMatchedPool | Unset):
        metadata_uri (str | Unset): The link to the token's metadata. `fetch_status` says whether it could be read. Only
            on the
            detail of a token.
        mint (str | Unset):
        mint_authority (str | Unset): The address that can still mint the token. Null means renounced when
            `authorities_observed_at` is set, and unknown when it is not. `freeze_authority` works the
            same way.
        name (str | Unset):
        price_basis_pool (str | Unset): The pool behind `price_usd`, `market_cap_usd` and the liquidity: the token's
            main one. Null
            when it has none with a price.
        price_sparkline (list[float] | Unset): The token's recent prices in USD per whole token, oldest first, to draw a
            small chart. In the
            listing, one price per step of `price_sparkline_grid`, 96 at most; a step without a trade
            repeats the price before it. On the detail of a token, the closes of the last 24 hours, 96 at
            most. Absent under 2 points.
        price_sparkline_grid (PulsightInternalCoreDomainAggregatorPriceSparklineGrid | Unset):
        price_usd (float | Unset): The latest price in USD per whole token. Null when unknown.
        risk_score (int | Unset): How risky the token looks, from 0 to 100, with `risk_verdict` in words: low, caution,
            high or
            critical. In the listing it leaves out snipers, insiders and liquidity, so the score on
            `/risk` can be higher. Null when it could not be computed.
        risk_verdict (str | Unset):
        sell_count (int | Unset):
        short_windows_through (str | Unset): The second up to which the 1m, 5m and 1h windows count trades. Only in the
            listing.
        sniper_pct (float | Unset): The share of the supply the token's launch snipers hold, in percent. Null until it
            is known.
        stats (PulsightInternalCoreDomainAggregatorMintStatsByWindow | Unset):
        supply (str | Unset): The token's total supply on chain, in raw units, as a decimal string. Null until it is
            known.
        swap_count (int | Unset): The number of trades: a wallet's buy or sell of the token in one transaction, through
            any
            number of pools, arbitrage left out. In the listing, the counts cover the last `hours`. On
            the detail of a token, they cover its whole life, and `trader_count` is 0.
        symbol (str | Unset):
        tax (PulsightInternalCoreDomainAggregatorTax | Unset):
        tipped_share_pct (float | Unset): The share of the token's trades that paid a landing tip, in percent, arbitrage
            left out. Null
            under 20 trades.
        top10_pct (float | Unset): The share of the circulating supply the 10 largest holders have, in percent, the
            accounts of
            programs and the Mayhem agent left out. Null until it is known.
        top_dex (str | Unset): The DEX the token mostly trades on, with the same values as `dex`. After a graduation, it
            is
            the DEX of the new pool. Absent when unknown.
        total_fees_sol (int | Unset): The network fees and tips paid to trade the token since its creation, in lamports.
            Null when
            it never traded.
        total_fees_usd (int | Unset): The same figure in micro-USD.
        total_tx_count (int | Unset): The number of trades since the token's creation, on the same basis as
            `total_fees_sol`:
            divide one by the other to get the fee per trade. Null when it never traded.
        trader_count (int | Unset):
        trader_quality (PulsightInternalCoreDomainAggregatorMintTraderQuality | Unset):
        unique_traders (int | Unset): The number of wallets that ever traded the token, where `trader_count` covers the
            last
            `hours`. Null when unknown.
        verified (bool | Unset): True for a token on Jupiter's verified list. Absent when false.
    """

    authorities_observed_at: str | Unset = UNSET
    bonding_curve: PulsightInternalCoreDomainAggregatorBondingCurveState | Unset = UNSET
    bundled: PulsightInternalCoreDomainAggregatorMintBundled | Unset = UNSET
    buy_count: int | Unset = UNSET
    creator: str | Unset = UNSET
    decimals: int | Unset = UNSET
    dev_holdings: PulsightInternalCoreDomainAggregatorDevHoldings | Unset = UNSET
    dust_float: bool | Unset = UNSET
    fetch_status: str | Unset = UNSET
    first_seen_ts: str | Unset = UNSET
    freeze_authority: str | Unset = UNSET
    holder_count: int | Unset = UNSET
    honeypot: PulsightInternalCoreDomainAggregatorMintHoneypot | Unset = UNSET
    insiders: PulsightInternalCoreDomainAggregatorMintInsiders | Unset = UNSET
    is_mayhem_mode: bool | Unset = UNSET
    last_trade_ts: str | Unset = UNSET
    logo_uri: str | Unset = UNSET
    lp_burned: bool | Unset = UNSET
    market_cap_usd: float | Unset = UNSET
    markets_count: int | Unset = UNSET
    matched_pool: PulsightInternalCoreDomainAggregatorMintMatchedPool | Unset = UNSET
    metadata_uri: str | Unset = UNSET
    mint: str | Unset = UNSET
    mint_authority: str | Unset = UNSET
    name: str | Unset = UNSET
    price_basis_pool: str | Unset = UNSET
    price_sparkline: list[float] | Unset = UNSET
    price_sparkline_grid: (
        PulsightInternalCoreDomainAggregatorPriceSparklineGrid | Unset
    ) = UNSET
    price_usd: float | Unset = UNSET
    risk_score: int | Unset = UNSET
    risk_verdict: str | Unset = UNSET
    sell_count: int | Unset = UNSET
    short_windows_through: str | Unset = UNSET
    sniper_pct: float | Unset = UNSET
    stats: PulsightInternalCoreDomainAggregatorMintStatsByWindow | Unset = UNSET
    supply: str | Unset = UNSET
    swap_count: int | Unset = UNSET
    symbol: str | Unset = UNSET
    tax: PulsightInternalCoreDomainAggregatorTax | Unset = UNSET
    tipped_share_pct: float | Unset = UNSET
    top10_pct: float | Unset = UNSET
    top_dex: str | Unset = UNSET
    total_fees_sol: int | Unset = UNSET
    total_fees_usd: int | Unset = UNSET
    total_tx_count: int | Unset = UNSET
    trader_count: int | Unset = UNSET
    trader_quality: PulsightInternalCoreDomainAggregatorMintTraderQuality | Unset = (
        UNSET
    )
    unique_traders: int | Unset = UNSET
    verified: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        authorities_observed_at = self.authorities_observed_at

        bonding_curve: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bonding_curve, Unset):
            bonding_curve = self.bonding_curve.to_dict()

        bundled: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bundled, Unset):
            bundled = self.bundled.to_dict()

        buy_count = self.buy_count

        creator = self.creator

        decimals = self.decimals

        dev_holdings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dev_holdings, Unset):
            dev_holdings = self.dev_holdings.to_dict()

        dust_float = self.dust_float

        fetch_status = self.fetch_status

        first_seen_ts = self.first_seen_ts

        freeze_authority = self.freeze_authority

        holder_count = self.holder_count

        honeypot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.honeypot, Unset):
            honeypot = self.honeypot.to_dict()

        insiders: dict[str, Any] | Unset = UNSET
        if not isinstance(self.insiders, Unset):
            insiders = self.insiders.to_dict()

        is_mayhem_mode = self.is_mayhem_mode

        last_trade_ts = self.last_trade_ts

        logo_uri = self.logo_uri

        lp_burned = self.lp_burned

        market_cap_usd = self.market_cap_usd

        markets_count = self.markets_count

        matched_pool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.matched_pool, Unset):
            matched_pool = self.matched_pool.to_dict()

        metadata_uri = self.metadata_uri

        mint = self.mint

        mint_authority = self.mint_authority

        name = self.name

        price_basis_pool = self.price_basis_pool

        price_sparkline: list[float] | Unset = UNSET
        if not isinstance(self.price_sparkline, Unset):
            price_sparkline = self.price_sparkline

        price_sparkline_grid: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price_sparkline_grid, Unset):
            price_sparkline_grid = self.price_sparkline_grid.to_dict()

        price_usd = self.price_usd

        risk_score = self.risk_score

        risk_verdict = self.risk_verdict

        sell_count = self.sell_count

        short_windows_through = self.short_windows_through

        sniper_pct = self.sniper_pct

        stats: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stats, Unset):
            stats = self.stats.to_dict()

        supply = self.supply

        swap_count = self.swap_count

        symbol = self.symbol

        tax: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tax, Unset):
            tax = self.tax.to_dict()

        tipped_share_pct = self.tipped_share_pct

        top10_pct = self.top10_pct

        top_dex = self.top_dex

        total_fees_sol = self.total_fees_sol

        total_fees_usd = self.total_fees_usd

        total_tx_count = self.total_tx_count

        trader_count = self.trader_count

        trader_quality: dict[str, Any] | Unset = UNSET
        if not isinstance(self.trader_quality, Unset):
            trader_quality = self.trader_quality.to_dict()

        unique_traders = self.unique_traders

        verified = self.verified

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if authorities_observed_at is not UNSET:
            field_dict["authorities_observed_at"] = authorities_observed_at
        if bonding_curve is not UNSET:
            field_dict["bonding_curve"] = bonding_curve
        if bundled is not UNSET:
            field_dict["bundled"] = bundled
        if buy_count is not UNSET:
            field_dict["buy_count"] = buy_count
        if creator is not UNSET:
            field_dict["creator"] = creator
        if decimals is not UNSET:
            field_dict["decimals"] = decimals
        if dev_holdings is not UNSET:
            field_dict["dev_holdings"] = dev_holdings
        if dust_float is not UNSET:
            field_dict["dust_float"] = dust_float
        if fetch_status is not UNSET:
            field_dict["fetch_status"] = fetch_status
        if first_seen_ts is not UNSET:
            field_dict["first_seen_ts"] = first_seen_ts
        if freeze_authority is not UNSET:
            field_dict["freeze_authority"] = freeze_authority
        if holder_count is not UNSET:
            field_dict["holder_count"] = holder_count
        if honeypot is not UNSET:
            field_dict["honeypot"] = honeypot
        if insiders is not UNSET:
            field_dict["insiders"] = insiders
        if is_mayhem_mode is not UNSET:
            field_dict["is_mayhem_mode"] = is_mayhem_mode
        if last_trade_ts is not UNSET:
            field_dict["last_trade_ts"] = last_trade_ts
        if logo_uri is not UNSET:
            field_dict["logo_uri"] = logo_uri
        if lp_burned is not UNSET:
            field_dict["lp_burned"] = lp_burned
        if market_cap_usd is not UNSET:
            field_dict["market_cap_usd"] = market_cap_usd
        if markets_count is not UNSET:
            field_dict["markets_count"] = markets_count
        if matched_pool is not UNSET:
            field_dict["matched_pool"] = matched_pool
        if metadata_uri is not UNSET:
            field_dict["metadata_uri"] = metadata_uri
        if mint is not UNSET:
            field_dict["mint"] = mint
        if mint_authority is not UNSET:
            field_dict["mint_authority"] = mint_authority
        if name is not UNSET:
            field_dict["name"] = name
        if price_basis_pool is not UNSET:
            field_dict["price_basis_pool"] = price_basis_pool
        if price_sparkline is not UNSET:
            field_dict["price_sparkline"] = price_sparkline
        if price_sparkline_grid is not UNSET:
            field_dict["price_sparkline_grid"] = price_sparkline_grid
        if price_usd is not UNSET:
            field_dict["price_usd"] = price_usd
        if risk_score is not UNSET:
            field_dict["risk_score"] = risk_score
        if risk_verdict is not UNSET:
            field_dict["risk_verdict"] = risk_verdict
        if sell_count is not UNSET:
            field_dict["sell_count"] = sell_count
        if short_windows_through is not UNSET:
            field_dict["short_windows_through"] = short_windows_through
        if sniper_pct is not UNSET:
            field_dict["sniper_pct"] = sniper_pct
        if stats is not UNSET:
            field_dict["stats"] = stats
        if supply is not UNSET:
            field_dict["supply"] = supply
        if swap_count is not UNSET:
            field_dict["swap_count"] = swap_count
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if tax is not UNSET:
            field_dict["tax"] = tax
        if tipped_share_pct is not UNSET:
            field_dict["tipped_share_pct"] = tipped_share_pct
        if top10_pct is not UNSET:
            field_dict["top10_pct"] = top10_pct
        if top_dex is not UNSET:
            field_dict["top_dex"] = top_dex
        if total_fees_sol is not UNSET:
            field_dict["total_fees_sol"] = total_fees_sol
        if total_fees_usd is not UNSET:
            field_dict["total_fees_usd"] = total_fees_usd
        if total_tx_count is not UNSET:
            field_dict["total_tx_count"] = total_tx_count
        if trader_count is not UNSET:
            field_dict["trader_count"] = trader_count
        if trader_quality is not UNSET:
            field_dict["trader_quality"] = trader_quality
        if unique_traders is not UNSET:
            field_dict["unique_traders"] = unique_traders
        if verified is not UNSET:
            field_dict["verified"] = verified

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_aggregator_bonding_curve_state import (
            PulsightInternalCoreDomainAggregatorBondingCurveState,
        )
        from ..models.pulsight_internal_core_domain_aggregator_dev_holdings import (
            PulsightInternalCoreDomainAggregatorDevHoldings,
        )
        from ..models.pulsight_internal_core_domain_aggregator_mint_bundled import (
            PulsightInternalCoreDomainAggregatorMintBundled,
        )
        from ..models.pulsight_internal_core_domain_aggregator_mint_honeypot import (
            PulsightInternalCoreDomainAggregatorMintHoneypot,
        )
        from ..models.pulsight_internal_core_domain_aggregator_mint_insiders import (
            PulsightInternalCoreDomainAggregatorMintInsiders,
        )
        from ..models.pulsight_internal_core_domain_aggregator_mint_matched_pool import (
            PulsightInternalCoreDomainAggregatorMintMatchedPool,
        )
        from ..models.pulsight_internal_core_domain_aggregator_mint_stats_by_window import (
            PulsightInternalCoreDomainAggregatorMintStatsByWindow,
        )
        from ..models.pulsight_internal_core_domain_aggregator_mint_trader_quality import (
            PulsightInternalCoreDomainAggregatorMintTraderQuality,
        )
        from ..models.pulsight_internal_core_domain_aggregator_price_sparkline_grid import (
            PulsightInternalCoreDomainAggregatorPriceSparklineGrid,
        )
        from ..models.pulsight_internal_core_domain_aggregator_tax import (
            PulsightInternalCoreDomainAggregatorTax,
        )

        d = dict(src_dict)
        authorities_observed_at = d.pop("authorities_observed_at", UNSET)

        _bonding_curve = d.pop("bonding_curve", UNSET)
        bonding_curve: PulsightInternalCoreDomainAggregatorBondingCurveState | Unset
        if isinstance(_bonding_curve, Unset):
            bonding_curve = UNSET
        else:
            bonding_curve = (
                PulsightInternalCoreDomainAggregatorBondingCurveState.from_dict(
                    _bonding_curve
                )
            )

        _bundled = d.pop("bundled", UNSET)
        bundled: PulsightInternalCoreDomainAggregatorMintBundled | Unset
        if isinstance(_bundled, Unset):
            bundled = UNSET
        else:
            bundled = PulsightInternalCoreDomainAggregatorMintBundled.from_dict(
                _bundled
            )

        buy_count = d.pop("buy_count", UNSET)

        creator = d.pop("creator", UNSET)

        decimals = d.pop("decimals", UNSET)

        _dev_holdings = d.pop("dev_holdings", UNSET)
        dev_holdings: PulsightInternalCoreDomainAggregatorDevHoldings | Unset
        if isinstance(_dev_holdings, Unset):
            dev_holdings = UNSET
        else:
            dev_holdings = PulsightInternalCoreDomainAggregatorDevHoldings.from_dict(
                _dev_holdings
            )

        dust_float = d.pop("dust_float", UNSET)

        fetch_status = d.pop("fetch_status", UNSET)

        first_seen_ts = d.pop("first_seen_ts", UNSET)

        freeze_authority = d.pop("freeze_authority", UNSET)

        holder_count = d.pop("holder_count", UNSET)

        _honeypot = d.pop("honeypot", UNSET)
        honeypot: PulsightInternalCoreDomainAggregatorMintHoneypot | Unset
        if isinstance(_honeypot, Unset):
            honeypot = UNSET
        else:
            honeypot = PulsightInternalCoreDomainAggregatorMintHoneypot.from_dict(
                _honeypot
            )

        _insiders = d.pop("insiders", UNSET)
        insiders: PulsightInternalCoreDomainAggregatorMintInsiders | Unset
        if isinstance(_insiders, Unset):
            insiders = UNSET
        else:
            insiders = PulsightInternalCoreDomainAggregatorMintInsiders.from_dict(
                _insiders
            )

        is_mayhem_mode = d.pop("is_mayhem_mode", UNSET)

        last_trade_ts = d.pop("last_trade_ts", UNSET)

        logo_uri = d.pop("logo_uri", UNSET)

        lp_burned = d.pop("lp_burned", UNSET)

        market_cap_usd = d.pop("market_cap_usd", UNSET)

        markets_count = d.pop("markets_count", UNSET)

        _matched_pool = d.pop("matched_pool", UNSET)
        matched_pool: PulsightInternalCoreDomainAggregatorMintMatchedPool | Unset
        if isinstance(_matched_pool, Unset):
            matched_pool = UNSET
        else:
            matched_pool = (
                PulsightInternalCoreDomainAggregatorMintMatchedPool.from_dict(
                    _matched_pool
                )
            )

        metadata_uri = d.pop("metadata_uri", UNSET)

        mint = d.pop("mint", UNSET)

        mint_authority = d.pop("mint_authority", UNSET)

        name = d.pop("name", UNSET)

        price_basis_pool = d.pop("price_basis_pool", UNSET)

        price_sparkline = cast(list[float], d.pop("price_sparkline", UNSET))

        _price_sparkline_grid = d.pop("price_sparkline_grid", UNSET)
        price_sparkline_grid: (
            PulsightInternalCoreDomainAggregatorPriceSparklineGrid | Unset
        )
        if isinstance(_price_sparkline_grid, Unset):
            price_sparkline_grid = UNSET
        else:
            price_sparkline_grid = (
                PulsightInternalCoreDomainAggregatorPriceSparklineGrid.from_dict(
                    _price_sparkline_grid
                )
            )

        price_usd = d.pop("price_usd", UNSET)

        risk_score = d.pop("risk_score", UNSET)

        risk_verdict = d.pop("risk_verdict", UNSET)

        sell_count = d.pop("sell_count", UNSET)

        short_windows_through = d.pop("short_windows_through", UNSET)

        sniper_pct = d.pop("sniper_pct", UNSET)

        _stats = d.pop("stats", UNSET)
        stats: PulsightInternalCoreDomainAggregatorMintStatsByWindow | Unset
        if isinstance(_stats, Unset):
            stats = UNSET
        else:
            stats = PulsightInternalCoreDomainAggregatorMintStatsByWindow.from_dict(
                _stats
            )

        supply = d.pop("supply", UNSET)

        swap_count = d.pop("swap_count", UNSET)

        symbol = d.pop("symbol", UNSET)

        _tax = d.pop("tax", UNSET)
        tax: PulsightInternalCoreDomainAggregatorTax | Unset
        if isinstance(_tax, Unset):
            tax = UNSET
        else:
            tax = PulsightInternalCoreDomainAggregatorTax.from_dict(_tax)

        tipped_share_pct = d.pop("tipped_share_pct", UNSET)

        top10_pct = d.pop("top10_pct", UNSET)

        top_dex = d.pop("top_dex", UNSET)

        total_fees_sol = d.pop("total_fees_sol", UNSET)

        total_fees_usd = d.pop("total_fees_usd", UNSET)

        total_tx_count = d.pop("total_tx_count", UNSET)

        trader_count = d.pop("trader_count", UNSET)

        _trader_quality = d.pop("trader_quality", UNSET)
        trader_quality: PulsightInternalCoreDomainAggregatorMintTraderQuality | Unset
        if isinstance(_trader_quality, Unset):
            trader_quality = UNSET
        else:
            trader_quality = (
                PulsightInternalCoreDomainAggregatorMintTraderQuality.from_dict(
                    _trader_quality
                )
            )

        unique_traders = d.pop("unique_traders", UNSET)

        verified = d.pop("verified", UNSET)

        pulsight_internal_core_domain_aggregator_mint_row = cls(
            authorities_observed_at=authorities_observed_at,
            bonding_curve=bonding_curve,
            bundled=bundled,
            buy_count=buy_count,
            creator=creator,
            decimals=decimals,
            dev_holdings=dev_holdings,
            dust_float=dust_float,
            fetch_status=fetch_status,
            first_seen_ts=first_seen_ts,
            freeze_authority=freeze_authority,
            holder_count=holder_count,
            honeypot=honeypot,
            insiders=insiders,
            is_mayhem_mode=is_mayhem_mode,
            last_trade_ts=last_trade_ts,
            logo_uri=logo_uri,
            lp_burned=lp_burned,
            market_cap_usd=market_cap_usd,
            markets_count=markets_count,
            matched_pool=matched_pool,
            metadata_uri=metadata_uri,
            mint=mint,
            mint_authority=mint_authority,
            name=name,
            price_basis_pool=price_basis_pool,
            price_sparkline=price_sparkline,
            price_sparkline_grid=price_sparkline_grid,
            price_usd=price_usd,
            risk_score=risk_score,
            risk_verdict=risk_verdict,
            sell_count=sell_count,
            short_windows_through=short_windows_through,
            sniper_pct=sniper_pct,
            stats=stats,
            supply=supply,
            swap_count=swap_count,
            symbol=symbol,
            tax=tax,
            tipped_share_pct=tipped_share_pct,
            top10_pct=top10_pct,
            top_dex=top_dex,
            total_fees_sol=total_fees_sol,
            total_fees_usd=total_fees_usd,
            total_tx_count=total_tx_count,
            trader_count=trader_count,
            trader_quality=trader_quality,
            unique_traders=unique_traders,
            verified=verified,
        )

        pulsight_internal_core_domain_aggregator_mint_row.additional_properties = d
        return pulsight_internal_core_domain_aggregator_mint_row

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
