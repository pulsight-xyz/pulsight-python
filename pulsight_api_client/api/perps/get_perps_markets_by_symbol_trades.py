from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_markets_by_symbol_trades_scope import (
    GetPerpsMarketsBySymbolTradesScope,
)
from ...models.get_perps_markets_by_symbol_trades_side import (
    GetPerpsMarketsBySymbolTradesSide,
)
from ...models.get_perps_markets_by_symbol_trades_venue import (
    GetPerpsMarketsBySymbolTradesVenue,
)
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_trade_page import (
    PulsightInternalCoreDomainPerpsTradePage,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    symbol: str,
    *,
    venue: GetPerpsMarketsBySymbolTradesVenue | Unset = UNSET,
    side: GetPerpsMarketsBySymbolTradesSide | Unset = UNSET,
    trader: str | Unset = UNSET,
    min_usd: float | Unset = UNSET,
    scope: GetPerpsMarketsBySymbolTradesScope
    | Unset = GetPerpsMarketsBySymbolTradesScope.ALL,
    tracked_only: bool | Unset = UNSET,
    before: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_venue: str | Unset = UNSET
    if not isinstance(venue, Unset):
        json_venue = venue.value

    params["venue"] = json_venue

    json_side: str | Unset = UNSET
    if not isinstance(side, Unset):
        json_side = side.value

    params["side"] = json_side

    params["trader"] = trader

    params["min_usd"] = min_usd

    json_scope: str | Unset = UNSET
    if not isinstance(scope, Unset):
        json_scope = scope.value

    params["scope"] = json_scope

    params["tracked_only"] = tracked_only

    params["before"] = before

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/markets/{symbol}/trades".format(
            symbol=quote(str(symbol), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTradePage
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsTradePage.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_401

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
    | PulsightInternalCoreDomainPerpsTradePage
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolTradesVenue | Unset = UNSET,
    side: GetPerpsMarketsBySymbolTradesSide | Unset = UNSET,
    trader: str | Unset = UNSET,
    min_usd: float | Unset = UNSET,
    scope: GetPerpsMarketsBySymbolTradesScope
    | Unset = GetPerpsMarketsBySymbolTradesScope.ALL,
    tracked_only: bool | Unset = UNSET,
    before: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTradePage
]:
    """Trades of a perps market

     The trades of a market over the last 90 days, newest first. A row is all a transaction did to its
    trader's position. The makers on the other side are listed only when `trader` or `tracked_only`
    names them: the list is then all these wallets did. Page by passing `next_before` as `before` until
    it is null.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolTradesVenue | Unset):
        side (GetPerpsMarketsBySymbolTradesSide | Unset):
        trader (str | Unset):
        min_usd (float | Unset):
        scope (GetPerpsMarketsBySymbolTradesScope | Unset):  Default:
            GetPerpsMarketsBySymbolTradesScope.ALL.
        tracked_only (bool | Unset):
        before (int | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTradePage]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        venue=venue,
        side=side,
        trader=trader,
        min_usd=min_usd,
        scope=scope,
        tracked_only=tracked_only,
        before=before,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolTradesVenue | Unset = UNSET,
    side: GetPerpsMarketsBySymbolTradesSide | Unset = UNSET,
    trader: str | Unset = UNSET,
    min_usd: float | Unset = UNSET,
    scope: GetPerpsMarketsBySymbolTradesScope
    | Unset = GetPerpsMarketsBySymbolTradesScope.ALL,
    tracked_only: bool | Unset = UNSET,
    before: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTradePage
    | None
):
    """Trades of a perps market

     The trades of a market over the last 90 days, newest first. A row is all a transaction did to its
    trader's position. The makers on the other side are listed only when `trader` or `tracked_only`
    names them: the list is then all these wallets did. Page by passing `next_before` as `before` until
    it is null.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolTradesVenue | Unset):
        side (GetPerpsMarketsBySymbolTradesSide | Unset):
        trader (str | Unset):
        min_usd (float | Unset):
        scope (GetPerpsMarketsBySymbolTradesScope | Unset):  Default:
            GetPerpsMarketsBySymbolTradesScope.ALL.
        tracked_only (bool | Unset):
        before (int | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTradePage
    """

    return sync_detailed(
        symbol=symbol,
        client=client,
        venue=venue,
        side=side,
        trader=trader,
        min_usd=min_usd,
        scope=scope,
        tracked_only=tracked_only,
        before=before,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolTradesVenue | Unset = UNSET,
    side: GetPerpsMarketsBySymbolTradesSide | Unset = UNSET,
    trader: str | Unset = UNSET,
    min_usd: float | Unset = UNSET,
    scope: GetPerpsMarketsBySymbolTradesScope
    | Unset = GetPerpsMarketsBySymbolTradesScope.ALL,
    tracked_only: bool | Unset = UNSET,
    before: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTradePage
]:
    """Trades of a perps market

     The trades of a market over the last 90 days, newest first. A row is all a transaction did to its
    trader's position. The makers on the other side are listed only when `trader` or `tracked_only`
    names them: the list is then all these wallets did. Page by passing `next_before` as `before` until
    it is null.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolTradesVenue | Unset):
        side (GetPerpsMarketsBySymbolTradesSide | Unset):
        trader (str | Unset):
        min_usd (float | Unset):
        scope (GetPerpsMarketsBySymbolTradesScope | Unset):  Default:
            GetPerpsMarketsBySymbolTradesScope.ALL.
        tracked_only (bool | Unset):
        before (int | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTradePage]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        venue=venue,
        side=side,
        trader=trader,
        min_usd=min_usd,
        scope=scope,
        tracked_only=tracked_only,
        before=before,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolTradesVenue | Unset = UNSET,
    side: GetPerpsMarketsBySymbolTradesSide | Unset = UNSET,
    trader: str | Unset = UNSET,
    min_usd: float | Unset = UNSET,
    scope: GetPerpsMarketsBySymbolTradesScope
    | Unset = GetPerpsMarketsBySymbolTradesScope.ALL,
    tracked_only: bool | Unset = UNSET,
    before: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTradePage
    | None
):
    """Trades of a perps market

     The trades of a market over the last 90 days, newest first. A row is all a transaction did to its
    trader's position. The makers on the other side are listed only when `trader` or `tracked_only`
    names them: the list is then all these wallets did. Page by passing `next_before` as `before` until
    it is null.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolTradesVenue | Unset):
        side (GetPerpsMarketsBySymbolTradesSide | Unset):
        trader (str | Unset):
        min_usd (float | Unset):
        scope (GetPerpsMarketsBySymbolTradesScope | Unset):  Default:
            GetPerpsMarketsBySymbolTradesScope.ALL.
        tracked_only (bool | Unset):
        before (int | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTradePage
    """

    return (
        await asyncio_detailed(
            symbol=symbol,
            client=client,
            venue=venue,
            side=side,
            trader=trader,
            min_usd=min_usd,
            scope=scope,
            tracked_only=tracked_only,
            before=before,
            limit=limit,
        )
    ).parsed
