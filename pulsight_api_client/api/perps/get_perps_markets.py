from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_markets_venue import GetPerpsMarketsVenue
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_markets_page import (
    PulsightInternalCoreDomainPerpsMarketsPage,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    venue: GetPerpsMarketsVenue | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_venue: str | Unset = UNSET
    if not isinstance(venue, Unset):
        json_venue = venue.value

    params["venue"] = json_venue

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/markets",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketsPage
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsMarketsPage.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_400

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
    | PulsightInternalCoreDomainPerpsMarketsPage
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
    venue: GetPerpsMarketsVenue | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketsPage
]:
    """Perps markets

     Every perpetual market of Phoenix, Jupiter and GMTrade, the most traded of the day first. A market
    several venues list is one row under one symbol, with their totals added up. The price is the mark
    of the venue with an order book, else of the one that trades it most.

    Args:
        venue (GetPerpsMarketsVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketsPage]
    """

    kwargs = _get_kwargs(
        venue=venue,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsVenue | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketsPage
    | None
):
    """Perps markets

     Every perpetual market of Phoenix, Jupiter and GMTrade, the most traded of the day first. A market
    several venues list is one row under one symbol, with their totals added up. The price is the mark
    of the venue with an order book, else of the one that trades it most.

    Args:
        venue (GetPerpsMarketsVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketsPage
    """

    return sync_detailed(
        client=client,
        venue=venue,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsVenue | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketsPage
]:
    """Perps markets

     Every perpetual market of Phoenix, Jupiter and GMTrade, the most traded of the day first. A market
    several venues list is one row under one symbol, with their totals added up. The price is the mark
    of the venue with an order book, else of the one that trades it most.

    Args:
        venue (GetPerpsMarketsVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketsPage]
    """

    kwargs = _get_kwargs(
        venue=venue,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsVenue | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsMarketsPage
    | None
):
    """Perps markets

     Every perpetual market of Phoenix, Jupiter and GMTrade, the most traded of the day first. A market
    several venues list is one row under one symbol, with their totals added up. The price is the mark
    of the venue with an order book, else of the one that trades it most.

    Args:
        venue (GetPerpsMarketsVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsMarketsPage
    """

    return (
        await asyncio_detailed(
            client=client,
            venue=venue,
        )
    ).parsed
