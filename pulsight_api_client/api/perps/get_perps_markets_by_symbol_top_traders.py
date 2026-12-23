from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_markets_by_symbol_top_traders_period import (
    GetPerpsMarketsBySymbolTopTradersPeriod,
)
from ...models.get_perps_markets_by_symbol_top_traders_unit import (
    GetPerpsMarketsBySymbolTopTradersUnit,
)
from ...models.get_perps_markets_by_symbol_top_traders_venue import (
    GetPerpsMarketsBySymbolTopTradersVenue,
)
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_market_traders import (
    PulsightInternalCoreDomainPerpsMarketTraders,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    symbol: str,
    *,
    period: GetPerpsMarketsBySymbolTopTradersPeriod
    | Unset = GetPerpsMarketsBySymbolTopTradersPeriod.VALUE_1,
    venue: GetPerpsMarketsBySymbolTopTradersVenue | Unset = UNSET,
    unit: GetPerpsMarketsBySymbolTopTradersUnit
    | Unset = GetPerpsMarketsBySymbolTopTradersUnit.USD,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    json_venue: str | Unset = UNSET
    if not isinstance(venue, Unset):
        json_venue = venue.value

    params["venue"] = json_venue

    json_unit: str | Unset = UNSET
    if not isinstance(unit, Unset):
        json_unit = unit.value

    params["unit"] = json_unit

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/markets/{symbol}/top-traders".format(
            symbol=quote(str(symbol), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketTraders
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsMarketTraders.from_dict(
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
    | PulsightInternalCoreDomainPerpsMarketTraders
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
    period: GetPerpsMarketsBySymbolTopTradersPeriod
    | Unset = GetPerpsMarketsBySymbolTopTradersPeriod.VALUE_1,
    venue: GetPerpsMarketsBySymbolTopTradersVenue | Unset = UNSET,
    unit: GetPerpsMarketsBySymbolTopTradersUnit
    | Unset = GetPerpsMarketsBySymbolTopTradersUnit.USD,
    limit: int | Unset = 50,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketTraders
]:
    """Top traders of a perps market

     The traders of a market ranked on their net PnL there over a period, each with what it holds on it
    now.

    Args:
        symbol (str):
        period (GetPerpsMarketsBySymbolTopTradersPeriod | Unset):  Default:
            GetPerpsMarketsBySymbolTopTradersPeriod.VALUE_1.
        venue (GetPerpsMarketsBySymbolTopTradersVenue | Unset):
        unit (GetPerpsMarketsBySymbolTopTradersUnit | Unset):  Default:
            GetPerpsMarketsBySymbolTopTradersUnit.USD.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketTraders]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        period=period,
        venue=venue,
        unit=unit,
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
    period: GetPerpsMarketsBySymbolTopTradersPeriod
    | Unset = GetPerpsMarketsBySymbolTopTradersPeriod.VALUE_1,
    venue: GetPerpsMarketsBySymbolTopTradersVenue | Unset = UNSET,
    unit: GetPerpsMarketsBySymbolTopTradersUnit
    | Unset = GetPerpsMarketsBySymbolTopTradersUnit.USD,
    limit: int | Unset = 50,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketTraders
    | None
):
    """Top traders of a perps market

     The traders of a market ranked on their net PnL there over a period, each with what it holds on it
    now.

    Args:
        symbol (str):
        period (GetPerpsMarketsBySymbolTopTradersPeriod | Unset):  Default:
            GetPerpsMarketsBySymbolTopTradersPeriod.VALUE_1.
        venue (GetPerpsMarketsBySymbolTopTradersVenue | Unset):
        unit (GetPerpsMarketsBySymbolTopTradersUnit | Unset):  Default:
            GetPerpsMarketsBySymbolTopTradersUnit.USD.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketTraders
    """

    return sync_detailed(
        symbol=symbol,
        client=client,
        period=period,
        venue=venue,
        unit=unit,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    symbol: str,
    *,
    client: AuthenticatedClient,
    period: GetPerpsMarketsBySymbolTopTradersPeriod
    | Unset = GetPerpsMarketsBySymbolTopTradersPeriod.VALUE_1,
    venue: GetPerpsMarketsBySymbolTopTradersVenue | Unset = UNSET,
    unit: GetPerpsMarketsBySymbolTopTradersUnit
    | Unset = GetPerpsMarketsBySymbolTopTradersUnit.USD,
    limit: int | Unset = 50,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketTraders
]:
    """Top traders of a perps market

     The traders of a market ranked on their net PnL there over a period, each with what it holds on it
    now.

    Args:
        symbol (str):
        period (GetPerpsMarketsBySymbolTopTradersPeriod | Unset):  Default:
            GetPerpsMarketsBySymbolTopTradersPeriod.VALUE_1.
        venue (GetPerpsMarketsBySymbolTopTradersVenue | Unset):
        unit (GetPerpsMarketsBySymbolTopTradersUnit | Unset):  Default:
            GetPerpsMarketsBySymbolTopTradersUnit.USD.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketTraders]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        period=period,
        venue=venue,
        unit=unit,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    symbol: str,
    *,
    client: AuthenticatedClient,
    period: GetPerpsMarketsBySymbolTopTradersPeriod
    | Unset = GetPerpsMarketsBySymbolTopTradersPeriod.VALUE_1,
    venue: GetPerpsMarketsBySymbolTopTradersVenue | Unset = UNSET,
    unit: GetPerpsMarketsBySymbolTopTradersUnit
    | Unset = GetPerpsMarketsBySymbolTopTradersUnit.USD,
    limit: int | Unset = 50,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketTraders
    | None
):
    """Top traders of a perps market

     The traders of a market ranked on their net PnL there over a period, each with what it holds on it
    now.

    Args:
        symbol (str):
        period (GetPerpsMarketsBySymbolTopTradersPeriod | Unset):  Default:
            GetPerpsMarketsBySymbolTopTradersPeriod.VALUE_1.
        venue (GetPerpsMarketsBySymbolTopTradersVenue | Unset):
        unit (GetPerpsMarketsBySymbolTopTradersUnit | Unset):  Default:
            GetPerpsMarketsBySymbolTopTradersUnit.USD.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketTraders
    """

    return (
        await asyncio_detailed(
            symbol=symbol,
            client=client,
            period=period,
            venue=venue,
            unit=unit,
            limit=limit,
        )
    ).parsed
