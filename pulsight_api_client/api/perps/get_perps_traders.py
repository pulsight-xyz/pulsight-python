from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_traders_extra_periods_item import (
    GetPerpsTradersExtraPeriodsItem,
)
from ...models.get_perps_traders_order import GetPerpsTradersOrder
from ...models.get_perps_traders_period import GetPerpsTradersPeriod
from ...models.get_perps_traders_scope import GetPerpsTradersScope
from ...models.get_perps_traders_side import GetPerpsTradersSide
from ...models.get_perps_traders_sort import GetPerpsTradersSort
from ...models.get_perps_traders_tag_item import GetPerpsTradersTagItem
from ...models.get_perps_traders_unit import GetPerpsTradersUnit
from ...models.get_perps_traders_venue import GetPerpsTradersVenue
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_board_page import (
    PulsightInternalCoreDomainPerpsBoardPage,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    period: GetPerpsTradersPeriod | Unset = GetPerpsTradersPeriod.VALUE_1,
    extra_periods: list[GetPerpsTradersExtraPeriodsItem] | Unset = UNSET,
    venue: GetPerpsTradersVenue | Unset = UNSET,
    unit: GetPerpsTradersUnit | Unset = GetPerpsTradersUnit.USD,
    scope: GetPerpsTradersScope | Unset = UNSET,
    search: str | Unset = UNSET,
    trader: list[str] | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsTradersSide | Unset = UNSET,
    tag: list[GetPerpsTradersTagItem] | Unset = UNSET,
    sort: GetPerpsTradersSort | Unset = GetPerpsTradersSort.NET_PNL,
    order: GetPerpsTradersOrder | Unset = UNSET,
    min_net_pnl: float | Unset = UNSET,
    max_net_pnl: float | Unset = UNSET,
    min_return: float | Unset = UNSET,
    max_return: float | Unset = UNSET,
    min_win_rate: float | Unset = UNSET,
    max_win_rate: float | Unset = UNSET,
    min_profit_factor: float | Unset = UNSET,
    max_profit_factor: float | Unset = UNSET,
    min_volume: float | Unset = UNSET,
    max_volume: float | Unset = UNSET,
    min_funding: float | Unset = UNSET,
    max_funding: float | Unset = UNSET,
    min_maker_share: float | Unset = UNSET,
    max_maker_share: float | Unset = UNSET,
    min_long_share: float | Unset = UNSET,
    max_long_share: float | Unset = UNSET,
    min_closed: float | Unset = UNSET,
    max_closed: float | Unset = UNSET,
    min_fills: float | Unset = UNSET,
    max_fills: float | Unset = UNSET,
    min_active_days: float | Unset = UNSET,
    max_active_days: float | Unset = UNSET,
    min_markets: float | Unset = UNSET,
    max_markets: float | Unset = UNSET,
    min_median_hold: float | Unset = UNSET,
    max_median_hold: float | Unset = UNSET,
    min_median_leverage: float | Unset = UNSET,
    max_median_leverage: float | Unset = UNSET,
    min_drawdown: float | Unset = UNSET,
    max_drawdown: float | Unset = UNSET,
    min_liquidations: float | Unset = UNSET,
    max_liquidations: float | Unset = UNSET,
    min_size_held: float | Unset = UNSET,
    max_size_held: float | Unset = UNSET,
    min_open_pnl: float | Unset = UNSET,
    max_open_pnl: float | Unset = UNSET,
    min_nearest_liquidation: float | Unset = UNSET,
    max_nearest_liquidation: float | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    json_extra_periods: list[str] | Unset = UNSET
    if not isinstance(extra_periods, Unset):
        json_extra_periods = []
        for extra_periods_item_data in extra_periods:
            extra_periods_item = extra_periods_item_data.value
            json_extra_periods.append(extra_periods_item)

    params["extra_periods"] = json_extra_periods

    json_venue: str | Unset = UNSET
    if not isinstance(venue, Unset):
        json_venue = venue.value

    params["venue"] = json_venue

    json_unit: str | Unset = UNSET
    if not isinstance(unit, Unset):
        json_unit = unit.value

    params["unit"] = json_unit

    json_scope: str | Unset = UNSET
    if not isinstance(scope, Unset):
        json_scope = scope.value

    params["scope"] = json_scope

    params["search"] = search

    json_trader: list[str] | Unset = UNSET
    if not isinstance(trader, Unset):
        json_trader = trader

    params["trader"] = json_trader

    params["market"] = market

    json_side: str | Unset = UNSET
    if not isinstance(side, Unset):
        json_side = side.value

    params["side"] = json_side

    json_tag: list[str] | Unset = UNSET
    if not isinstance(tag, Unset):
        json_tag = []
        for tag_item_data in tag:
            tag_item = tag_item_data.value
            json_tag.append(tag_item)

    params["tag"] = json_tag

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort.value

    params["sort"] = json_sort

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order.value

    params["order"] = json_order

    params["min_net_pnl"] = min_net_pnl

    params["max_net_pnl"] = max_net_pnl

    params["min_return"] = min_return

    params["max_return"] = max_return

    params["min_win_rate"] = min_win_rate

    params["max_win_rate"] = max_win_rate

    params["min_profit_factor"] = min_profit_factor

    params["max_profit_factor"] = max_profit_factor

    params["min_volume"] = min_volume

    params["max_volume"] = max_volume

    params["min_funding"] = min_funding

    params["max_funding"] = max_funding

    params["min_maker_share"] = min_maker_share

    params["max_maker_share"] = max_maker_share

    params["min_long_share"] = min_long_share

    params["max_long_share"] = max_long_share

    params["min_closed"] = min_closed

    params["max_closed"] = max_closed

    params["min_fills"] = min_fills

    params["max_fills"] = max_fills

    params["min_active_days"] = min_active_days

    params["max_active_days"] = max_active_days

    params["min_markets"] = min_markets

    params["max_markets"] = max_markets

    params["min_median_hold"] = min_median_hold

    params["max_median_hold"] = max_median_hold

    params["min_median_leverage"] = min_median_leverage

    params["max_median_leverage"] = max_median_leverage

    params["min_drawdown"] = min_drawdown

    params["max_drawdown"] = max_drawdown

    params["min_liquidations"] = min_liquidations

    params["max_liquidations"] = max_liquidations

    params["min_size_held"] = min_size_held

    params["max_size_held"] = max_size_held

    params["min_open_pnl"] = min_open_pnl

    params["max_open_pnl"] = max_open_pnl

    params["min_nearest_liquidation"] = min_nearest_liquidation

    params["max_nearest_liquidation"] = max_nearest_liquidation

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/traders",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsBoardPage
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsBoardPage.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 404:
        response_404 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_404

    if response.status_code == 500:
        response_500 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsBoardPage
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    period: GetPerpsTradersPeriod | Unset = GetPerpsTradersPeriod.VALUE_1,
    extra_periods: list[GetPerpsTradersExtraPeriodsItem] | Unset = UNSET,
    venue: GetPerpsTradersVenue | Unset = UNSET,
    unit: GetPerpsTradersUnit | Unset = GetPerpsTradersUnit.USD,
    scope: GetPerpsTradersScope | Unset = UNSET,
    search: str | Unset = UNSET,
    trader: list[str] | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsTradersSide | Unset = UNSET,
    tag: list[GetPerpsTradersTagItem] | Unset = UNSET,
    sort: GetPerpsTradersSort | Unset = GetPerpsTradersSort.NET_PNL,
    order: GetPerpsTradersOrder | Unset = UNSET,
    min_net_pnl: float | Unset = UNSET,
    max_net_pnl: float | Unset = UNSET,
    min_return: float | Unset = UNSET,
    max_return: float | Unset = UNSET,
    min_win_rate: float | Unset = UNSET,
    max_win_rate: float | Unset = UNSET,
    min_profit_factor: float | Unset = UNSET,
    max_profit_factor: float | Unset = UNSET,
    min_volume: float | Unset = UNSET,
    max_volume: float | Unset = UNSET,
    min_funding: float | Unset = UNSET,
    max_funding: float | Unset = UNSET,
    min_maker_share: float | Unset = UNSET,
    max_maker_share: float | Unset = UNSET,
    min_long_share: float | Unset = UNSET,
    max_long_share: float | Unset = UNSET,
    min_closed: float | Unset = UNSET,
    max_closed: float | Unset = UNSET,
    min_fills: float | Unset = UNSET,
    max_fills: float | Unset = UNSET,
    min_active_days: float | Unset = UNSET,
    max_active_days: float | Unset = UNSET,
    min_markets: float | Unset = UNSET,
    max_markets: float | Unset = UNSET,
    min_median_hold: float | Unset = UNSET,
    max_median_hold: float | Unset = UNSET,
    min_median_leverage: float | Unset = UNSET,
    max_median_leverage: float | Unset = UNSET,
    min_drawdown: float | Unset = UNSET,
    max_drawdown: float | Unset = UNSET,
    min_liquidations: float | Unset = UNSET,
    max_liquidations: float | Unset = UNSET,
    min_size_held: float | Unset = UNSET,
    max_size_held: float | Unset = UNSET,
    min_open_pnl: float | Unset = UNSET,
    max_open_pnl: float | Unset = UNSET,
    min_nearest_liquidation: float | Unset = UNSET,
    max_nearest_liquidation: float | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsBoardPage
]:
    """Perps leaderboard

     Perps traders ranked on one figure of a period, with what each holds now. Net PnL is realized PnL
    plus funding minus fees. A rank on win rate, return, profit factor, hold or leverage needs
    `min_closed` closed positions. Money is a `{sol, usd}` pair in lamports and micro-dollars, or micro-
    dollars alone when its name ends in `_usd`.

    Args:
        period (GetPerpsTradersPeriod | Unset):  Default: GetPerpsTradersPeriod.VALUE_1.
        extra_periods (list[GetPerpsTradersExtraPeriodsItem] | Unset):
        venue (GetPerpsTradersVenue | Unset):
        unit (GetPerpsTradersUnit | Unset):  Default: GetPerpsTradersUnit.USD.
        scope (GetPerpsTradersScope | Unset):
        search (str | Unset):
        trader (list[str] | Unset):
        market (str | Unset):
        side (GetPerpsTradersSide | Unset):
        tag (list[GetPerpsTradersTagItem] | Unset):
        sort (GetPerpsTradersSort | Unset):  Default: GetPerpsTradersSort.NET_PNL.
        order (GetPerpsTradersOrder | Unset):
        min_net_pnl (float | Unset):
        max_net_pnl (float | Unset):
        min_return (float | Unset):
        max_return (float | Unset):
        min_win_rate (float | Unset):
        max_win_rate (float | Unset):
        min_profit_factor (float | Unset):
        max_profit_factor (float | Unset):
        min_volume (float | Unset):
        max_volume (float | Unset):
        min_funding (float | Unset):
        max_funding (float | Unset):
        min_maker_share (float | Unset):
        max_maker_share (float | Unset):
        min_long_share (float | Unset):
        max_long_share (float | Unset):
        min_closed (float | Unset):
        max_closed (float | Unset):
        min_fills (float | Unset):
        max_fills (float | Unset):
        min_active_days (float | Unset):
        max_active_days (float | Unset):
        min_markets (float | Unset):
        max_markets (float | Unset):
        min_median_hold (float | Unset):
        max_median_hold (float | Unset):
        min_median_leverage (float | Unset):
        max_median_leverage (float | Unset):
        min_drawdown (float | Unset):
        max_drawdown (float | Unset):
        min_liquidations (float | Unset):
        max_liquidations (float | Unset):
        min_size_held (float | Unset):
        max_size_held (float | Unset):
        min_open_pnl (float | Unset):
        max_open_pnl (float | Unset):
        min_nearest_liquidation (float | Unset):
        max_nearest_liquidation (float | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsBoardPage]
    """

    kwargs = _get_kwargs(
        period=period,
        extra_periods=extra_periods,
        venue=venue,
        unit=unit,
        scope=scope,
        search=search,
        trader=trader,
        market=market,
        side=side,
        tag=tag,
        sort=sort,
        order=order,
        min_net_pnl=min_net_pnl,
        max_net_pnl=max_net_pnl,
        min_return=min_return,
        max_return=max_return,
        min_win_rate=min_win_rate,
        max_win_rate=max_win_rate,
        min_profit_factor=min_profit_factor,
        max_profit_factor=max_profit_factor,
        min_volume=min_volume,
        max_volume=max_volume,
        min_funding=min_funding,
        max_funding=max_funding,
        min_maker_share=min_maker_share,
        max_maker_share=max_maker_share,
        min_long_share=min_long_share,
        max_long_share=max_long_share,
        min_closed=min_closed,
        max_closed=max_closed,
        min_fills=min_fills,
        max_fills=max_fills,
        min_active_days=min_active_days,
        max_active_days=max_active_days,
        min_markets=min_markets,
        max_markets=max_markets,
        min_median_hold=min_median_hold,
        max_median_hold=max_median_hold,
        min_median_leverage=min_median_leverage,
        max_median_leverage=max_median_leverage,
        min_drawdown=min_drawdown,
        max_drawdown=max_drawdown,
        min_liquidations=min_liquidations,
        max_liquidations=max_liquidations,
        min_size_held=min_size_held,
        max_size_held=max_size_held,
        min_open_pnl=min_open_pnl,
        max_open_pnl=max_open_pnl,
        min_nearest_liquidation=min_nearest_liquidation,
        max_nearest_liquidation=max_nearest_liquidation,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    period: GetPerpsTradersPeriod | Unset = GetPerpsTradersPeriod.VALUE_1,
    extra_periods: list[GetPerpsTradersExtraPeriodsItem] | Unset = UNSET,
    venue: GetPerpsTradersVenue | Unset = UNSET,
    unit: GetPerpsTradersUnit | Unset = GetPerpsTradersUnit.USD,
    scope: GetPerpsTradersScope | Unset = UNSET,
    search: str | Unset = UNSET,
    trader: list[str] | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsTradersSide | Unset = UNSET,
    tag: list[GetPerpsTradersTagItem] | Unset = UNSET,
    sort: GetPerpsTradersSort | Unset = GetPerpsTradersSort.NET_PNL,
    order: GetPerpsTradersOrder | Unset = UNSET,
    min_net_pnl: float | Unset = UNSET,
    max_net_pnl: float | Unset = UNSET,
    min_return: float | Unset = UNSET,
    max_return: float | Unset = UNSET,
    min_win_rate: float | Unset = UNSET,
    max_win_rate: float | Unset = UNSET,
    min_profit_factor: float | Unset = UNSET,
    max_profit_factor: float | Unset = UNSET,
    min_volume: float | Unset = UNSET,
    max_volume: float | Unset = UNSET,
    min_funding: float | Unset = UNSET,
    max_funding: float | Unset = UNSET,
    min_maker_share: float | Unset = UNSET,
    max_maker_share: float | Unset = UNSET,
    min_long_share: float | Unset = UNSET,
    max_long_share: float | Unset = UNSET,
    min_closed: float | Unset = UNSET,
    max_closed: float | Unset = UNSET,
    min_fills: float | Unset = UNSET,
    max_fills: float | Unset = UNSET,
    min_active_days: float | Unset = UNSET,
    max_active_days: float | Unset = UNSET,
    min_markets: float | Unset = UNSET,
    max_markets: float | Unset = UNSET,
    min_median_hold: float | Unset = UNSET,
    max_median_hold: float | Unset = UNSET,
    min_median_leverage: float | Unset = UNSET,
    max_median_leverage: float | Unset = UNSET,
    min_drawdown: float | Unset = UNSET,
    max_drawdown: float | Unset = UNSET,
    min_liquidations: float | Unset = UNSET,
    max_liquidations: float | Unset = UNSET,
    min_size_held: float | Unset = UNSET,
    max_size_held: float | Unset = UNSET,
    min_open_pnl: float | Unset = UNSET,
    max_open_pnl: float | Unset = UNSET,
    min_nearest_liquidation: float | Unset = UNSET,
    max_nearest_liquidation: float | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsBoardPage
    | None
):
    """Perps leaderboard

     Perps traders ranked on one figure of a period, with what each holds now. Net PnL is realized PnL
    plus funding minus fees. A rank on win rate, return, profit factor, hold or leverage needs
    `min_closed` closed positions. Money is a `{sol, usd}` pair in lamports and micro-dollars, or micro-
    dollars alone when its name ends in `_usd`.

    Args:
        period (GetPerpsTradersPeriod | Unset):  Default: GetPerpsTradersPeriod.VALUE_1.
        extra_periods (list[GetPerpsTradersExtraPeriodsItem] | Unset):
        venue (GetPerpsTradersVenue | Unset):
        unit (GetPerpsTradersUnit | Unset):  Default: GetPerpsTradersUnit.USD.
        scope (GetPerpsTradersScope | Unset):
        search (str | Unset):
        trader (list[str] | Unset):
        market (str | Unset):
        side (GetPerpsTradersSide | Unset):
        tag (list[GetPerpsTradersTagItem] | Unset):
        sort (GetPerpsTradersSort | Unset):  Default: GetPerpsTradersSort.NET_PNL.
        order (GetPerpsTradersOrder | Unset):
        min_net_pnl (float | Unset):
        max_net_pnl (float | Unset):
        min_return (float | Unset):
        max_return (float | Unset):
        min_win_rate (float | Unset):
        max_win_rate (float | Unset):
        min_profit_factor (float | Unset):
        max_profit_factor (float | Unset):
        min_volume (float | Unset):
        max_volume (float | Unset):
        min_funding (float | Unset):
        max_funding (float | Unset):
        min_maker_share (float | Unset):
        max_maker_share (float | Unset):
        min_long_share (float | Unset):
        max_long_share (float | Unset):
        min_closed (float | Unset):
        max_closed (float | Unset):
        min_fills (float | Unset):
        max_fills (float | Unset):
        min_active_days (float | Unset):
        max_active_days (float | Unset):
        min_markets (float | Unset):
        max_markets (float | Unset):
        min_median_hold (float | Unset):
        max_median_hold (float | Unset):
        min_median_leverage (float | Unset):
        max_median_leverage (float | Unset):
        min_drawdown (float | Unset):
        max_drawdown (float | Unset):
        min_liquidations (float | Unset):
        max_liquidations (float | Unset):
        min_size_held (float | Unset):
        max_size_held (float | Unset):
        min_open_pnl (float | Unset):
        max_open_pnl (float | Unset):
        min_nearest_liquidation (float | Unset):
        max_nearest_liquidation (float | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsBoardPage
    """

    return sync_detailed(
        client=client,
        period=period,
        extra_periods=extra_periods,
        venue=venue,
        unit=unit,
        scope=scope,
        search=search,
        trader=trader,
        market=market,
        side=side,
        tag=tag,
        sort=sort,
        order=order,
        min_net_pnl=min_net_pnl,
        max_net_pnl=max_net_pnl,
        min_return=min_return,
        max_return=max_return,
        min_win_rate=min_win_rate,
        max_win_rate=max_win_rate,
        min_profit_factor=min_profit_factor,
        max_profit_factor=max_profit_factor,
        min_volume=min_volume,
        max_volume=max_volume,
        min_funding=min_funding,
        max_funding=max_funding,
        min_maker_share=min_maker_share,
        max_maker_share=max_maker_share,
        min_long_share=min_long_share,
        max_long_share=max_long_share,
        min_closed=min_closed,
        max_closed=max_closed,
        min_fills=min_fills,
        max_fills=max_fills,
        min_active_days=min_active_days,
        max_active_days=max_active_days,
        min_markets=min_markets,
        max_markets=max_markets,
        min_median_hold=min_median_hold,
        max_median_hold=max_median_hold,
        min_median_leverage=min_median_leverage,
        max_median_leverage=max_median_leverage,
        min_drawdown=min_drawdown,
        max_drawdown=max_drawdown,
        min_liquidations=min_liquidations,
        max_liquidations=max_liquidations,
        min_size_held=min_size_held,
        max_size_held=max_size_held,
        min_open_pnl=min_open_pnl,
        max_open_pnl=max_open_pnl,
        min_nearest_liquidation=min_nearest_liquidation,
        max_nearest_liquidation=max_nearest_liquidation,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    period: GetPerpsTradersPeriod | Unset = GetPerpsTradersPeriod.VALUE_1,
    extra_periods: list[GetPerpsTradersExtraPeriodsItem] | Unset = UNSET,
    venue: GetPerpsTradersVenue | Unset = UNSET,
    unit: GetPerpsTradersUnit | Unset = GetPerpsTradersUnit.USD,
    scope: GetPerpsTradersScope | Unset = UNSET,
    search: str | Unset = UNSET,
    trader: list[str] | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsTradersSide | Unset = UNSET,
    tag: list[GetPerpsTradersTagItem] | Unset = UNSET,
    sort: GetPerpsTradersSort | Unset = GetPerpsTradersSort.NET_PNL,
    order: GetPerpsTradersOrder | Unset = UNSET,
    min_net_pnl: float | Unset = UNSET,
    max_net_pnl: float | Unset = UNSET,
    min_return: float | Unset = UNSET,
    max_return: float | Unset = UNSET,
    min_win_rate: float | Unset = UNSET,
    max_win_rate: float | Unset = UNSET,
    min_profit_factor: float | Unset = UNSET,
    max_profit_factor: float | Unset = UNSET,
    min_volume: float | Unset = UNSET,
    max_volume: float | Unset = UNSET,
    min_funding: float | Unset = UNSET,
    max_funding: float | Unset = UNSET,
    min_maker_share: float | Unset = UNSET,
    max_maker_share: float | Unset = UNSET,
    min_long_share: float | Unset = UNSET,
    max_long_share: float | Unset = UNSET,
    min_closed: float | Unset = UNSET,
    max_closed: float | Unset = UNSET,
    min_fills: float | Unset = UNSET,
    max_fills: float | Unset = UNSET,
    min_active_days: float | Unset = UNSET,
    max_active_days: float | Unset = UNSET,
    min_markets: float | Unset = UNSET,
    max_markets: float | Unset = UNSET,
    min_median_hold: float | Unset = UNSET,
    max_median_hold: float | Unset = UNSET,
    min_median_leverage: float | Unset = UNSET,
    max_median_leverage: float | Unset = UNSET,
    min_drawdown: float | Unset = UNSET,
    max_drawdown: float | Unset = UNSET,
    min_liquidations: float | Unset = UNSET,
    max_liquidations: float | Unset = UNSET,
    min_size_held: float | Unset = UNSET,
    max_size_held: float | Unset = UNSET,
    min_open_pnl: float | Unset = UNSET,
    max_open_pnl: float | Unset = UNSET,
    min_nearest_liquidation: float | Unset = UNSET,
    max_nearest_liquidation: float | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsBoardPage
]:
    """Perps leaderboard

     Perps traders ranked on one figure of a period, with what each holds now. Net PnL is realized PnL
    plus funding minus fees. A rank on win rate, return, profit factor, hold or leverage needs
    `min_closed` closed positions. Money is a `{sol, usd}` pair in lamports and micro-dollars, or micro-
    dollars alone when its name ends in `_usd`.

    Args:
        period (GetPerpsTradersPeriod | Unset):  Default: GetPerpsTradersPeriod.VALUE_1.
        extra_periods (list[GetPerpsTradersExtraPeriodsItem] | Unset):
        venue (GetPerpsTradersVenue | Unset):
        unit (GetPerpsTradersUnit | Unset):  Default: GetPerpsTradersUnit.USD.
        scope (GetPerpsTradersScope | Unset):
        search (str | Unset):
        trader (list[str] | Unset):
        market (str | Unset):
        side (GetPerpsTradersSide | Unset):
        tag (list[GetPerpsTradersTagItem] | Unset):
        sort (GetPerpsTradersSort | Unset):  Default: GetPerpsTradersSort.NET_PNL.
        order (GetPerpsTradersOrder | Unset):
        min_net_pnl (float | Unset):
        max_net_pnl (float | Unset):
        min_return (float | Unset):
        max_return (float | Unset):
        min_win_rate (float | Unset):
        max_win_rate (float | Unset):
        min_profit_factor (float | Unset):
        max_profit_factor (float | Unset):
        min_volume (float | Unset):
        max_volume (float | Unset):
        min_funding (float | Unset):
        max_funding (float | Unset):
        min_maker_share (float | Unset):
        max_maker_share (float | Unset):
        min_long_share (float | Unset):
        max_long_share (float | Unset):
        min_closed (float | Unset):
        max_closed (float | Unset):
        min_fills (float | Unset):
        max_fills (float | Unset):
        min_active_days (float | Unset):
        max_active_days (float | Unset):
        min_markets (float | Unset):
        max_markets (float | Unset):
        min_median_hold (float | Unset):
        max_median_hold (float | Unset):
        min_median_leverage (float | Unset):
        max_median_leverage (float | Unset):
        min_drawdown (float | Unset):
        max_drawdown (float | Unset):
        min_liquidations (float | Unset):
        max_liquidations (float | Unset):
        min_size_held (float | Unset):
        max_size_held (float | Unset):
        min_open_pnl (float | Unset):
        max_open_pnl (float | Unset):
        min_nearest_liquidation (float | Unset):
        max_nearest_liquidation (float | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsBoardPage]
    """

    kwargs = _get_kwargs(
        period=period,
        extra_periods=extra_periods,
        venue=venue,
        unit=unit,
        scope=scope,
        search=search,
        trader=trader,
        market=market,
        side=side,
        tag=tag,
        sort=sort,
        order=order,
        min_net_pnl=min_net_pnl,
        max_net_pnl=max_net_pnl,
        min_return=min_return,
        max_return=max_return,
        min_win_rate=min_win_rate,
        max_win_rate=max_win_rate,
        min_profit_factor=min_profit_factor,
        max_profit_factor=max_profit_factor,
        min_volume=min_volume,
        max_volume=max_volume,
        min_funding=min_funding,
        max_funding=max_funding,
        min_maker_share=min_maker_share,
        max_maker_share=max_maker_share,
        min_long_share=min_long_share,
        max_long_share=max_long_share,
        min_closed=min_closed,
        max_closed=max_closed,
        min_fills=min_fills,
        max_fills=max_fills,
        min_active_days=min_active_days,
        max_active_days=max_active_days,
        min_markets=min_markets,
        max_markets=max_markets,
        min_median_hold=min_median_hold,
        max_median_hold=max_median_hold,
        min_median_leverage=min_median_leverage,
        max_median_leverage=max_median_leverage,
        min_drawdown=min_drawdown,
        max_drawdown=max_drawdown,
        min_liquidations=min_liquidations,
        max_liquidations=max_liquidations,
        min_size_held=min_size_held,
        max_size_held=max_size_held,
        min_open_pnl=min_open_pnl,
        max_open_pnl=max_open_pnl,
        min_nearest_liquidation=min_nearest_liquidation,
        max_nearest_liquidation=max_nearest_liquidation,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    period: GetPerpsTradersPeriod | Unset = GetPerpsTradersPeriod.VALUE_1,
    extra_periods: list[GetPerpsTradersExtraPeriodsItem] | Unset = UNSET,
    venue: GetPerpsTradersVenue | Unset = UNSET,
    unit: GetPerpsTradersUnit | Unset = GetPerpsTradersUnit.USD,
    scope: GetPerpsTradersScope | Unset = UNSET,
    search: str | Unset = UNSET,
    trader: list[str] | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsTradersSide | Unset = UNSET,
    tag: list[GetPerpsTradersTagItem] | Unset = UNSET,
    sort: GetPerpsTradersSort | Unset = GetPerpsTradersSort.NET_PNL,
    order: GetPerpsTradersOrder | Unset = UNSET,
    min_net_pnl: float | Unset = UNSET,
    max_net_pnl: float | Unset = UNSET,
    min_return: float | Unset = UNSET,
    max_return: float | Unset = UNSET,
    min_win_rate: float | Unset = UNSET,
    max_win_rate: float | Unset = UNSET,
    min_profit_factor: float | Unset = UNSET,
    max_profit_factor: float | Unset = UNSET,
    min_volume: float | Unset = UNSET,
    max_volume: float | Unset = UNSET,
    min_funding: float | Unset = UNSET,
    max_funding: float | Unset = UNSET,
    min_maker_share: float | Unset = UNSET,
    max_maker_share: float | Unset = UNSET,
    min_long_share: float | Unset = UNSET,
    max_long_share: float | Unset = UNSET,
    min_closed: float | Unset = UNSET,
    max_closed: float | Unset = UNSET,
    min_fills: float | Unset = UNSET,
    max_fills: float | Unset = UNSET,
    min_active_days: float | Unset = UNSET,
    max_active_days: float | Unset = UNSET,
    min_markets: float | Unset = UNSET,
    max_markets: float | Unset = UNSET,
    min_median_hold: float | Unset = UNSET,
    max_median_hold: float | Unset = UNSET,
    min_median_leverage: float | Unset = UNSET,
    max_median_leverage: float | Unset = UNSET,
    min_drawdown: float | Unset = UNSET,
    max_drawdown: float | Unset = UNSET,
    min_liquidations: float | Unset = UNSET,
    max_liquidations: float | Unset = UNSET,
    min_size_held: float | Unset = UNSET,
    max_size_held: float | Unset = UNSET,
    min_open_pnl: float | Unset = UNSET,
    max_open_pnl: float | Unset = UNSET,
    min_nearest_liquidation: float | Unset = UNSET,
    max_nearest_liquidation: float | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsBoardPage
    | None
):
    """Perps leaderboard

     Perps traders ranked on one figure of a period, with what each holds now. Net PnL is realized PnL
    plus funding minus fees. A rank on win rate, return, profit factor, hold or leverage needs
    `min_closed` closed positions. Money is a `{sol, usd}` pair in lamports and micro-dollars, or micro-
    dollars alone when its name ends in `_usd`.

    Args:
        period (GetPerpsTradersPeriod | Unset):  Default: GetPerpsTradersPeriod.VALUE_1.
        extra_periods (list[GetPerpsTradersExtraPeriodsItem] | Unset):
        venue (GetPerpsTradersVenue | Unset):
        unit (GetPerpsTradersUnit | Unset):  Default: GetPerpsTradersUnit.USD.
        scope (GetPerpsTradersScope | Unset):
        search (str | Unset):
        trader (list[str] | Unset):
        market (str | Unset):
        side (GetPerpsTradersSide | Unset):
        tag (list[GetPerpsTradersTagItem] | Unset):
        sort (GetPerpsTradersSort | Unset):  Default: GetPerpsTradersSort.NET_PNL.
        order (GetPerpsTradersOrder | Unset):
        min_net_pnl (float | Unset):
        max_net_pnl (float | Unset):
        min_return (float | Unset):
        max_return (float | Unset):
        min_win_rate (float | Unset):
        max_win_rate (float | Unset):
        min_profit_factor (float | Unset):
        max_profit_factor (float | Unset):
        min_volume (float | Unset):
        max_volume (float | Unset):
        min_funding (float | Unset):
        max_funding (float | Unset):
        min_maker_share (float | Unset):
        max_maker_share (float | Unset):
        min_long_share (float | Unset):
        max_long_share (float | Unset):
        min_closed (float | Unset):
        max_closed (float | Unset):
        min_fills (float | Unset):
        max_fills (float | Unset):
        min_active_days (float | Unset):
        max_active_days (float | Unset):
        min_markets (float | Unset):
        max_markets (float | Unset):
        min_median_hold (float | Unset):
        max_median_hold (float | Unset):
        min_median_leverage (float | Unset):
        max_median_leverage (float | Unset):
        min_drawdown (float | Unset):
        max_drawdown (float | Unset):
        min_liquidations (float | Unset):
        max_liquidations (float | Unset):
        min_size_held (float | Unset):
        max_size_held (float | Unset):
        min_open_pnl (float | Unset):
        max_open_pnl (float | Unset):
        min_nearest_liquidation (float | Unset):
        max_nearest_liquidation (float | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsBoardPage
    """

    return (
        await asyncio_detailed(
            client=client,
            period=period,
            extra_periods=extra_periods,
            venue=venue,
            unit=unit,
            scope=scope,
            search=search,
            trader=trader,
            market=market,
            side=side,
            tag=tag,
            sort=sort,
            order=order,
            min_net_pnl=min_net_pnl,
            max_net_pnl=max_net_pnl,
            min_return=min_return,
            max_return=max_return,
            min_win_rate=min_win_rate,
            max_win_rate=max_win_rate,
            min_profit_factor=min_profit_factor,
            max_profit_factor=max_profit_factor,
            min_volume=min_volume,
            max_volume=max_volume,
            min_funding=min_funding,
            max_funding=max_funding,
            min_maker_share=min_maker_share,
            max_maker_share=max_maker_share,
            min_long_share=min_long_share,
            max_long_share=max_long_share,
            min_closed=min_closed,
            max_closed=max_closed,
            min_fills=min_fills,
            max_fills=max_fills,
            min_active_days=min_active_days,
            max_active_days=max_active_days,
            min_markets=min_markets,
            max_markets=max_markets,
            min_median_hold=min_median_hold,
            max_median_hold=max_median_hold,
            min_median_leverage=min_median_leverage,
            max_median_leverage=max_median_leverage,
            min_drawdown=min_drawdown,
            max_drawdown=max_drawdown,
            min_liquidations=min_liquidations,
            max_liquidations=max_liquidations,
            min_size_held=min_size_held,
            max_size_held=max_size_held,
            min_open_pnl=min_open_pnl,
            max_open_pnl=max_open_pnl,
            min_nearest_liquidation=min_nearest_liquidation,
            max_nearest_liquidation=max_nearest_liquidation,
            limit=limit,
            offset=offset,
        )
    ).parsed
