from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_markets_by_symbol_venue import GetPerpsMarketsBySymbolVenue
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_market_detail import (
    PulsightInternalCoreDomainPerpsMarketDetail,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    symbol: str,
    *,
    venue: GetPerpsMarketsBySymbolVenue | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_venue: str | Unset = UNSET
    if not isinstance(venue, Unset):
        json_venue = venue.value

    params["venue"] = json_venue

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/markets/{symbol}".format(
            symbol=quote(str(symbol), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketDetail
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsMarketDetail.from_dict(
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
    | PulsightInternalCoreDomainPerpsMarketDetail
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
    venue: GetPerpsMarketsBySymbolVenue | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketDetail
]:
    """One perps market

     One perpetual market with the state of each venue that lists it: mark and index price, open
    interest, side, hourly rates, largest leverage. What traded on it is given over 5 minutes, 1, 4 and
    24 hours.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketDetail]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        venue=venue,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolVenue | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketDetail
    | None
):
    """One perps market

     One perpetual market with the state of each venue that lists it: mark and index price, open
    interest, side, hourly rates, largest leverage. What traded on it is given over 5 minutes, 1, 4 and
    24 hours.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketDetail
    """

    return sync_detailed(
        symbol=symbol,
        client=client,
        venue=venue,
    ).parsed


async def asyncio_detailed(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolVenue | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketDetail
]:
    """One perps market

     One perpetual market with the state of each venue that lists it: mark and index price, open
    interest, side, hourly rates, largest leverage. What traded on it is given over 5 minutes, 1, 4 and
    24 hours.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketDetail]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        venue=venue,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolVenue | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketDetail
    | None
):
    """One perps market

     One perpetual market with the state of each venue that lists it: mark and index price, open
    interest, side, hourly rates, largest leverage. What traded on it is given over 5 minutes, 1, 4 and
    24 hours.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketDetail
    """

    return (
        await asyncio_detailed(
            symbol=symbol,
            client=client,
            venue=venue,
        )
    ).parsed
