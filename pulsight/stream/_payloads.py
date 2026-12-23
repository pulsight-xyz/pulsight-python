from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Union

from ._spec import CurveAmount, absent, absent_or_null


@dataclass
class Money:
    """A figure in lamports and in micro-USD; None where that currency is unpriced, never 0."""

    sol: Optional[int]
    usd: Optional[int]


@dataclass
class Hop:
    """One pool a trade crossed, by ledger id."""

    pool_id: int
    mint_in_id: int
    mint_out_id: int


@dataclass
class Costs:
    """What a transaction cost its payer, once per transaction and payer."""

    payer: str
    base_fee: Money
    priority_fee: Money
    tip: Money
    tip_service: str
    dex_fee: Money
    cashback_on_top: Money
    platform_fee: Money
    platform: str
    topup: Money
    rent_paid: Money
    rent_refunded: Money


@dataclass
class Arb:
    """An arbitrage's figures."""

    kind: str
    take_home: Money
    funding: Money
    gross: Money
    notional: Money
    priced: bool
    pools: int
    program: Optional[str] = absent_or_null()
    compute_units: Optional[int] = absent()


@dataclass
class Trade:
    """A ledger trade row: one per transaction, trader and mint."""

    key: str
    slot: int
    tx_index: int
    ts_ms: int
    signature: str
    trader: str
    attribution: str
    mint: str
    mint_id: int
    decimals: int
    kind: str
    qty: int
    value: Money
    sol_usd: float
    v_source: str
    price_source: str
    price_age_ms: int
    counter_mint: Optional[str]
    counter_mint_id: int
    counter_amount: int
    carry_from_mint: Optional[str]
    carry_from_mint_id: int
    primary_pool: Optional[str]
    primary_pool_id: int
    route: List[Hop]
    costs: Optional[Costs]
    is_arb: bool
    arb: Optional[Arb]
    realized: Optional[Money]
    cashback_accrued: Money
    fees: Money
    sol_post_lamports: int
    wsol_post_lamports: int
    flags: int


@dataclass
class Leg:
    """One swap leg on one pool."""

    key: str
    slot: int
    tx_index: int
    ix_index: int
    ts_ms: int
    signature: str
    pool: Optional[str]
    pool_id: int
    dex: str
    trader: str
    attribution: str
    is_buy: bool
    mint: str
    mint_id: int
    quote_mint: Optional[str]
    quote_mint_id: int
    base_amount: int
    quote_amount: int
    base_reserve_pre: int
    quote_reserve_pre: int
    base_reserve_post: int
    quote_reserve_post: int
    price_quote: Optional[float]
    price_sol: Optional[float]
    price_usd: Optional[float]
    price_source: str
    value: Money
    depth: Money
    venue_fee: int
    venue_fee_mint_id: int
    swap_fee_bps: int
    flags: int


@dataclass
class Pnl:
    """A position change and the profit it realized."""

    key: str
    slot: int
    tx_index: int
    trader: str
    mint: str
    mint_id: int
    version: int
    realized: Money
    basis_delta: Money
    carry_to_mint: Optional[str]
    carry_to_mint_id: int
    carry_basis: Money
    unknown_cost: bool
    oversold: bool
    without_buy: bool


@dataclass
class Transfer:
    """A token transfer, mint or burn."""

    key: str
    slot: int
    tx_index: int
    ordinal: int
    ts_ms: int
    signature: str
    mint: str
    mint_id: int
    kind: str
    from_owner: Optional[str]
    to_owner: Optional[str]
    from_account: Optional[str]
    to_account: Optional[str]
    amount: int
    same_owner: bool


@dataclass
class Liquidity:
    """A liquidity add, remove or burn on a pool."""

    key: str
    slot: int
    tx_index: int
    ix_index: int
    ts_ms: int
    signature: str
    pool: str
    pool_id: int
    dex: str
    mint: str
    mint_id: int
    quote_mint: Optional[str]
    quote_mint_id: int
    signer: str
    op: str
    base_amount: int
    quote_amount: int
    lp_mint: Optional[str]
    lp_amount: int
    value: Money
    flags: int


@dataclass
class Safety:
    """A burn, an authority change, a freeze, a thaw or a mint on a token."""

    key: str
    slot: int
    tx_index: int
    ix_index: int
    ts_ms: int
    signature: str
    mint: str
    mint_id: int
    kind: str
    authority_type: Optional[str]
    new_authority: Optional[str]
    account: Optional[str]
    amount: int
    signer: Optional[str]


@dataclass
class LaunchPhase:
    """One phase of a launch pool; each point is None when the phase does not carry it."""

    mode: str
    target_increase_bps: Optional[int] = absent()
    swap_point: Optional[int] = absent()
    add_liquidity_point: Optional[int] = absent()
    remove_liquidity_point: Optional[int] = absent()


@dataclass
class PoolLaunch:
    """A launch pool's activation and phases."""

    initial_sqrt_price: CurveAmount
    activation_type: str
    activation_point: int
    phases: List[LaunchPhase]
    whitelisted_swap: Optional[str]
    whitelisted_add_liquidity: Optional[str]
    whitelisted_remove_liquidity: Optional[str]


@dataclass
class PoolCreated:
    """A pool's creation."""

    key: str
    slot: int
    tx_index: int
    ix_index: int
    ts_ms: int
    signature: str
    mint: str
    mint_id: int
    decimals: int
    token_program: Optional[str]
    pool: str
    pool_id: int
    dex: str
    quote_mint: Optional[str]
    quote_mint_id: Optional[int]
    initial_base: Optional[int]
    initial_quote: Optional[int]
    creator: Optional[str]
    mint_created: bool
    pool_type: Optional[str]
    launch: Optional[PoolLaunch]


@dataclass
class Graduation:
    """A token's move from its launch curve to a pool."""

    key: str
    slot: int
    tx_index: int
    ix_index: int
    ts_ms: int
    signature: str
    mint: str
    mint_id: int
    from_pool: Optional[str]
    from_pool_id: int
    from_dex: str
    to_pool: str
    to_pool_id: int
    to_dex: str


@dataclass
class Curve:
    """A launch curve's progress; ``done`` and ``target`` are whole integers of any width."""

    key: str
    slot: int
    tx_index: int
    ix_index: int
    ts_ms: int
    signature: str
    mint: str
    mint_id: int
    pool: str
    pool_id: int
    dex: str
    config: Optional[str]
    quote_mint: Optional[str]
    quote_mint_id: int
    measure: str
    done: Optional[CurveAmount]
    target: Optional[CurveAmount]
    progress_pct: Optional[float]
    complete: bool
    quote_reserve: Optional[int]
    quote_reserve_value: Optional[Money]
    target_value: Optional[Money]
    target_increase_bps: Optional[int]
    to_dex: Optional[str]


@dataclass
class CurveCross(Curve):
    """A launch curve crossing one of the progress thresholds."""

    threshold_pct: int


@dataclass
class Price:
    """A token's price after a trade."""

    slot: int
    tx_index: int
    ix_index: int
    ts_ms: int
    mint: str
    pool: str
    dex: str
    quote_mint: Optional[str]
    basis: str
    price_quote: Optional[float]
    price_sol: Optional[float]
    price_usd: Optional[float]


@dataclass
class PoolUpdate:
    """A pool's reserves, depth and price after a trade."""

    slot: int
    tx_index: int
    ix_index: int
    ts_ms: int
    pool: str
    dex: str
    mint: str
    quote_mint: Optional[str]
    base_reserve: int
    quote_reserve: int
    depth: Money
    price_quote: Optional[float]
    price_sol: Optional[float]
    price_usd: Optional[float]
    swap_fee_bps: int


@dataclass
class TokenUpdate:
    """A token's price, market cap and liquidity on its reference pool."""

    slot: int
    tx_index: int
    ix_index: int
    ts_ms: int
    mint: str
    pool: str
    reference_pool: Optional[str]
    price_sol: Optional[float]
    price_usd: Optional[float]
    market_cap_sol: Optional[float]
    market_cap_usd: Optional[float]
    liquidity_sol: Optional[float]
    liquidity_usd: Optional[float]


@dataclass
class Candle:
    """A candle of a token or a pool, open or closed."""

    mint: str
    pool: Optional[str]
    tf: str
    quote: str
    closed: bool
    time: int
    open: float
    high: float
    low: float
    close: float
    buy_volume_sol: int
    sell_volume_sol: int
    volume_sol: int
    buy_volume_usd: int
    sell_volume_usd: int
    volume_usd: int
    base_reserve: int
    quote_reserve: int
    depth_sol: int
    depth_usd: int
    swap_count: int
    slot: int
    tx_index: Optional[int]


@dataclass
class MintWindow:
    """One window of a token's statistics; a figure is None when the window does not carry it."""

    volume_sol: Optional[int] = absent_or_null()
    buy_volume_sol: Optional[int] = absent_or_null()
    sell_volume_sol: Optional[int] = absent_or_null()
    net_buy_sol: Optional[int] = absent_or_null()
    price_change_pct: Optional[float] = absent_or_null()
    swap_count: Optional[int] = absent_or_null()
    pool_sol: Optional[int] = absent_or_null()
    buy_swap_count: Optional[int] = absent_or_null()
    sell_swap_count: Optional[int] = absent_or_null()
    total_fees_sol: Optional[int] = absent_or_null()
    volume_usd: Optional[int] = absent_or_null()
    buy_volume_usd: Optional[int] = absent_or_null()
    sell_volume_usd: Optional[int] = absent_or_null()
    net_buy_usd: Optional[int] = absent_or_null()
    pool_usd: Optional[int] = absent_or_null()
    total_fees_usd: Optional[int] = absent_or_null()


@dataclass
class MintLifetime:
    """A token's lifetime totals; a figure is None when the event does not carry it."""

    swap_count: Optional[int] = absent()
    buy_swap_count: Optional[int] = absent()
    sell_swap_count: Optional[int] = absent()
    volume_sol: Optional[int] = absent()
    volume_usd: Optional[int] = absent()
    first_trade_ms: Optional[int] = absent_or_null()
    last_trade_ms: Optional[int] = absent_or_null()


@dataclass
class MintStats:
    """A token's statistics by window, ``as_of`` as the server wrote it."""

    mint: str
    as_of: str
    stats: Dict[str, MintWindow]
    total_fees_lifetime_sol: Optional[int] = absent_or_null()
    total_fees_lifetime_usd: Optional[int] = absent_or_null()
    total_tx_count_lifetime: Optional[int] = absent_or_null()
    lifetime: MintLifetime
    slot: int
    tx_index: Optional[int]


@dataclass
class VolumeWindow:
    """One window of volumes and swap counts."""

    volume_sol: int
    buy_volume_sol: int
    sell_volume_sol: int
    volume_usd: int
    buy_volume_usd: int
    sell_volume_usd: int
    swap_count: int


@dataclass
class PoolWindow(VolumeWindow):
    """One window of a pool's statistics."""

    price_change_pct: Optional[float] = absent_or_null()
    depth_sol: Optional[int] = absent_or_null()
    depth_usd: Optional[int] = absent_or_null()


@dataclass
class PoolStats:
    """A pool's statistics by window, ``as_of`` as the server wrote it."""

    pool: str
    mint: str
    quote_mint: Optional[str]
    as_of: str
    stats: Dict[str, PoolWindow]
    lifetime: VolumeWindow
    slot: int
    tx_index: Optional[int]


@dataclass
class Volume:
    """A token's or a pool's volumes by window, ``as_of`` as the server wrote it."""

    mint: Optional[str] = absent_or_null()
    pool: Optional[str] = absent_or_null()
    as_of: str
    windows: Dict[str, VolumeWindow]
    slot: int
    tx_index: Optional[int]


Payload = Union[
    Trade,
    Leg,
    Pnl,
    Transfer,
    Liquidity,
    Safety,
    PoolCreated,
    Graduation,
    Curve,
    CurveCross,
    Price,
    PoolUpdate,
    TokenUpdate,
    Candle,
    MintStats,
    PoolStats,
    Volume,
]

PAYLOADS: Dict[str, type] = {
    "trade": Trade,
    "leg": Leg,
    "pnl": Pnl,
    "transfer": Transfer,
    "liquidity": Liquidity,
    "safety": Safety,
    "pool_created": PoolCreated,
    "graduation": Graduation,
    "curve": Curve,
    "curve_cross": CurveCross,
    "price": Price,
    "pool_update": PoolUpdate,
    "token_update": TokenUpdate,
    "candle": Candle,
    "mint_stats": MintStats,
    "pool_stats": PoolStats,
    "volume": Volume,
}
