from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_markets_by_symbol_positions_order import (
    GetPerpsMarketsBySymbolPositionsOrder,
)
from ...models.get_perps_markets_by_symbol_positions_scope import (
    GetPerpsMarketsBySymbolPositionsScope,
)
from ...models.get_perps_markets_by_symbol_positions_side import (
    GetPerpsMarketsBySymbolPositionsSide,
)
from ...models.get_perps_markets_by_symbol_positions_sort import (
    GetPerpsMarketsBySymbolPositionsSort,
)
from ...models.get_perps_markets_by_symbol_positions_venue import (
    GetPerpsMarketsBySymbolPositionsVenue,
)
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_position_page import (
    PulsightInternalCoreDomainPerpsPositionPage,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    symbol: str,
    *,
    venue: GetPerpsMarketsBySymbolPositionsVenue | Unset = UNSET,
    side: GetPerpsMarketsBySymbolPositionsSide | Unset = UNSET,
    trader: str | Unset = UNSET,
    scope: GetPerpsMarketsBySymbolPositionsScope
    | Unset = GetPerpsMarketsBySymbolPositionsScope.ALL,
    tracked_only: bool | Unset = UNSET,
    sort: GetPerpsMarketsBySymbolPositionsSort
    | Unset = GetPerpsMarketsBySymbolPositionsSort.SIZE,
    order: GetPerpsMarketsBySymbolPositionsOrder | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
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

    json_scope: str | Unset = UNSET
    if not isinstance(scope, Unset):
        json_scope = scope.value

    params["scope"] = json_scope

    params["tracked_only"] = tracked_only

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort.value

    params["sort"] = json_sort

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order.value

    params["order"] = json_order

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/markets/{symbol}/positions".format(
            symbol=quote(str(symbol), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPositionPage
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsPositionPage.from_dict(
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
    | PulsightInternalCoreDomainPerpsPositionPage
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
    venue: GetPerpsMarketsBySymbolPositionsVenue | Unset = UNSET,
    side: GetPerpsMarketsBySymbolPositionsSide | Unset = UNSET,
    trader: str | Unset = UNSET,
    scope: GetPerpsMarketsBySymbolPositionsScope
    | Unset = GetPerpsMarketsBySymbolPositionsScope.ALL,
    tracked_only: bool | Unset = UNSET,
    sort: GetPerpsMarketsBySymbolPositionsSort
    | Unset = GetPerpsMarketsBySymbolPositionsSort.SIZE,
    order: GetPerpsMarketsBySymbolPositionsOrder | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPositionPage
]:
    """Open positions of a perps market

     The positions open now on a market, valued at its last mark, with how they split between longs and
    shorts. Market makers are left out, unless `trader` or `tracked_only` names their wallets.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolPositionsVenue | Unset):
        side (GetPerpsMarketsBySymbolPositionsSide | Unset):
        trader (str | Unset):
        scope (GetPerpsMarketsBySymbolPositionsScope | Unset):  Default:
            GetPerpsMarketsBySymbolPositionsScope.ALL.
        tracked_only (bool | Unset):
        sort (GetPerpsMarketsBySymbolPositionsSort | Unset):  Default:
            GetPerpsMarketsBySymbolPositionsSort.SIZE.
        order (GetPerpsMarketsBySymbolPositionsOrder | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPositionPage]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        venue=venue,
        side=side,
        trader=trader,
        scope=scope,
        tracked_only=tracked_only,
        sort=sort,
        order=order,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolPositionsVenue | Unset = UNSET,
    side: GetPerpsMarketsBySymbolPositionsSide | Unset = UNSET,
    trader: str | Unset = UNSET,
    scope: GetPerpsMarketsBySymbolPositionsScope
    | Unset = GetPerpsMarketsBySymbolPositionsScope.ALL,
    tracked_only: bool | Unset = UNSET,
    sort: GetPerpsMarketsBySymbolPositionsSort
    | Unset = GetPerpsMarketsBySymbolPositionsSort.SIZE,
    order: GetPerpsMarketsBySymbolPositionsOrder | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPositionPage
    | None
):
    """Open positions of a perps market

     The positions open now on a market, valued at its last mark, with how they split between longs and
    shorts. Market makers are left out, unless `trader` or `tracked_only` names their wallets.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolPositionsVenue | Unset):
        side (GetPerpsMarketsBySymbolPositionsSide | Unset):
        trader (str | Unset):
        scope (GetPerpsMarketsBySymbolPositionsScope | Unset):  Default:
            GetPerpsMarketsBySymbolPositionsScope.ALL.
        tracked_only (bool | Unset):
        sort (GetPerpsMarketsBySymbolPositionsSort | Unset):  Default:
            GetPerpsMarketsBySymbolPositionsSort.SIZE.
        order (GetPerpsMarketsBySymbolPositionsOrder | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPositionPage
    """

    return sync_detailed(
        symbol=symbol,
        client=client,
        venue=venue,
        side=side,
        trader=trader,
        scope=scope,
        tracked_only=tracked_only,
        sort=sort,
        order=order,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolPositionsVenue | Unset = UNSET,
    side: GetPerpsMarketsBySymbolPositionsSide | Unset = UNSET,
    trader: str | Unset = UNSET,
    scope: GetPerpsMarketsBySymbolPositionsScope
    | Unset = GetPerpsMarketsBySymbolPositionsScope.ALL,
    tracked_only: bool | Unset = UNSET,
    sort: GetPerpsMarketsBySymbolPositionsSort
    | Unset = GetPerpsMarketsBySymbolPositionsSort.SIZE,
    order: GetPerpsMarketsBySymbolPositionsOrder | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPositionPage
]:
    """Open positions of a perps market

     The positions open now on a market, valued at its last mark, with how they split between longs and
    shorts. Market makers are left out, unless `trader` or `tracked_only` names their wallets.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolPositionsVenue | Unset):
        side (GetPerpsMarketsBySymbolPositionsSide | Unset):
        trader (str | Unset):
        scope (GetPerpsMarketsBySymbolPositionsScope | Unset):  Default:
            GetPerpsMarketsBySymbolPositionsScope.ALL.
        tracked_only (bool | Unset):
        sort (GetPerpsMarketsBySymbolPositionsSort | Unset):  Default:
            GetPerpsMarketsBySymbolPositionsSort.SIZE.
        order (GetPerpsMarketsBySymbolPositionsOrder | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPositionPage]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        venue=venue,
        side=side,
        trader=trader,
        scope=scope,
        tracked_only=tracked_only,
        sort=sort,
        order=order,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolPositionsVenue | Unset = UNSET,
    side: GetPerpsMarketsBySymbolPositionsSide | Unset = UNSET,
    trader: str | Unset = UNSET,
    scope: GetPerpsMarketsBySymbolPositionsScope
    | Unset = GetPerpsMarketsBySymbolPositionsScope.ALL,
    tracked_only: bool | Unset = UNSET,
    sort: GetPerpsMarketsBySymbolPositionsSort
    | Unset = GetPerpsMarketsBySymbolPositionsSort.SIZE,
    order: GetPerpsMarketsBySymbolPositionsOrder | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPositionPage
    | None
):
    """Open positions of a perps market

     The positions open now on a market, valued at its last mark, with how they split between longs and
    shorts. Market makers are left out, unless `trader` or `tracked_only` names their wallets.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolPositionsVenue | Unset):
        side (GetPerpsMarketsBySymbolPositionsSide | Unset):
        trader (str | Unset):
        scope (GetPerpsMarketsBySymbolPositionsScope | Unset):  Default:
            GetPerpsMarketsBySymbolPositionsScope.ALL.
        tracked_only (bool | Unset):
        sort (GetPerpsMarketsBySymbolPositionsSort | Unset):  Default:
            GetPerpsMarketsBySymbolPositionsSort.SIZE.
        order (GetPerpsMarketsBySymbolPositionsOrder | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPositionPage
    """

    return (
        await asyncio_detailed(
            symbol=symbol,
            client=client,
            venue=venue,
            side=side,
            trader=trader,
            scope=scope,
            tracked_only=tracked_only,
            sort=sort,
            order=order,
            limit=limit,
            offset=offset,
        )
    ).parsed
