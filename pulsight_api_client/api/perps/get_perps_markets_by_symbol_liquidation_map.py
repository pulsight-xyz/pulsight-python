from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_markets_by_symbol_liquidation_map_group import (
    GetPerpsMarketsBySymbolLiquidationMapGroup,
)
from ...models.get_perps_markets_by_symbol_liquidation_map_period import (
    GetPerpsMarketsBySymbolLiquidationMapPeriod,
)
from ...models.get_perps_markets_by_symbol_liquidation_map_venue import (
    GetPerpsMarketsBySymbolLiquidationMapVenue,
)
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_liquidation_map import (
    PulsightInternalCoreDomainPerpsLiquidationMap,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    symbol: str,
    *,
    venue: GetPerpsMarketsBySymbolLiquidationMapVenue | Unset = UNSET,
    group: GetPerpsMarketsBySymbolLiquidationMapGroup
    | Unset = GetPerpsMarketsBySymbolLiquidationMapGroup.ALL,
    period: GetPerpsMarketsBySymbolLiquidationMapPeriod
    | Unset = GetPerpsMarketsBySymbolLiquidationMapPeriod.VALUE_1,
    tracked_only: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_venue: str | Unset = UNSET
    if not isinstance(venue, Unset):
        json_venue = venue.value

    params["venue"] = json_venue

    json_group: str | Unset = UNSET
    if not isinstance(group, Unset):
        json_group = group.value

    params["group"] = json_group

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    params["tracked_only"] = tracked_only

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/markets/{symbol}/liquidation-map".format(
            symbol=quote(str(symbol), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsLiquidationMap
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsLiquidationMap.from_dict(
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
    | PulsightInternalCoreDomainPerpsLiquidationMap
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
    venue: GetPerpsMarketsBySymbolLiquidationMapVenue | Unset = UNSET,
    group: GetPerpsMarketsBySymbolLiquidationMapGroup
    | Unset = GetPerpsMarketsBySymbolLiquidationMapGroup.ALL,
    period: GetPerpsMarketsBySymbolLiquidationMapPeriod
    | Unset = GetPerpsMarketsBySymbolLiquidationMapPeriod.VALUE_1,
    tracked_only: bool | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsLiquidationMap
]:
    """Liquidation map of a perps market

     The value of the open positions a market would close by force at each distance from its mark, every
    other market held still. `moves` gives what a move of 2, 5, 10 and 20 percent each way would close.
    Market makers are left out of everyone's positions. `without_price_usd` is the part with no
    liquidation price.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolLiquidationMapVenue | Unset):
        group (GetPerpsMarketsBySymbolLiquidationMapGroup | Unset):  Default:
            GetPerpsMarketsBySymbolLiquidationMapGroup.ALL.
        period (GetPerpsMarketsBySymbolLiquidationMapPeriod | Unset):  Default:
            GetPerpsMarketsBySymbolLiquidationMapPeriod.VALUE_1.
        tracked_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsLiquidationMap]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        venue=venue,
        group=group,
        period=period,
        tracked_only=tracked_only,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolLiquidationMapVenue | Unset = UNSET,
    group: GetPerpsMarketsBySymbolLiquidationMapGroup
    | Unset = GetPerpsMarketsBySymbolLiquidationMapGroup.ALL,
    period: GetPerpsMarketsBySymbolLiquidationMapPeriod
    | Unset = GetPerpsMarketsBySymbolLiquidationMapPeriod.VALUE_1,
    tracked_only: bool | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsLiquidationMap
    | None
):
    """Liquidation map of a perps market

     The value of the open positions a market would close by force at each distance from its mark, every
    other market held still. `moves` gives what a move of 2, 5, 10 and 20 percent each way would close.
    Market makers are left out of everyone's positions. `without_price_usd` is the part with no
    liquidation price.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolLiquidationMapVenue | Unset):
        group (GetPerpsMarketsBySymbolLiquidationMapGroup | Unset):  Default:
            GetPerpsMarketsBySymbolLiquidationMapGroup.ALL.
        period (GetPerpsMarketsBySymbolLiquidationMapPeriod | Unset):  Default:
            GetPerpsMarketsBySymbolLiquidationMapPeriod.VALUE_1.
        tracked_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsLiquidationMap
    """

    return sync_detailed(
        symbol=symbol,
        client=client,
        venue=venue,
        group=group,
        period=period,
        tracked_only=tracked_only,
    ).parsed


async def asyncio_detailed(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolLiquidationMapVenue | Unset = UNSET,
    group: GetPerpsMarketsBySymbolLiquidationMapGroup
    | Unset = GetPerpsMarketsBySymbolLiquidationMapGroup.ALL,
    period: GetPerpsMarketsBySymbolLiquidationMapPeriod
    | Unset = GetPerpsMarketsBySymbolLiquidationMapPeriod.VALUE_1,
    tracked_only: bool | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsLiquidationMap
]:
    """Liquidation map of a perps market

     The value of the open positions a market would close by force at each distance from its mark, every
    other market held still. `moves` gives what a move of 2, 5, 10 and 20 percent each way would close.
    Market makers are left out of everyone's positions. `without_price_usd` is the part with no
    liquidation price.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolLiquidationMapVenue | Unset):
        group (GetPerpsMarketsBySymbolLiquidationMapGroup | Unset):  Default:
            GetPerpsMarketsBySymbolLiquidationMapGroup.ALL.
        period (GetPerpsMarketsBySymbolLiquidationMapPeriod | Unset):  Default:
            GetPerpsMarketsBySymbolLiquidationMapPeriod.VALUE_1.
        tracked_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsLiquidationMap]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        venue=venue,
        group=group,
        period=period,
        tracked_only=tracked_only,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolLiquidationMapVenue | Unset = UNSET,
    group: GetPerpsMarketsBySymbolLiquidationMapGroup
    | Unset = GetPerpsMarketsBySymbolLiquidationMapGroup.ALL,
    period: GetPerpsMarketsBySymbolLiquidationMapPeriod
    | Unset = GetPerpsMarketsBySymbolLiquidationMapPeriod.VALUE_1,
    tracked_only: bool | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsLiquidationMap
    | None
):
    """Liquidation map of a perps market

     The value of the open positions a market would close by force at each distance from its mark, every
    other market held still. `moves` gives what a move of 2, 5, 10 and 20 percent each way would close.
    Market makers are left out of everyone's positions. `without_price_usd` is the part with no
    liquidation price.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolLiquidationMapVenue | Unset):
        group (GetPerpsMarketsBySymbolLiquidationMapGroup | Unset):  Default:
            GetPerpsMarketsBySymbolLiquidationMapGroup.ALL.
        period (GetPerpsMarketsBySymbolLiquidationMapPeriod | Unset):  Default:
            GetPerpsMarketsBySymbolLiquidationMapPeriod.VALUE_1.
        tracked_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsLiquidationMap
    """

    return (
        await asyncio_detailed(
            symbol=symbol,
            client=client,
            venue=venue,
            group=group,
            period=period,
            tracked_only=tracked_only,
        )
    ).parsed
