from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_markets_by_symbol_funding_venue import (
    GetPerpsMarketsBySymbolFundingVenue,
)
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_funding_history import (
    PulsightInternalCoreDomainPerpsFundingHistory,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    symbol: str,
    *,
    venue: GetPerpsMarketsBySymbolFundingVenue | Unset = UNSET,
    hours: int | Unset = 168,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_venue: str | Unset = UNSET
    if not isinstance(venue, Unset):
        json_venue = venue.value

    params["venue"] = json_venue

    params["hours"] = hours

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/markets/{symbol}/funding".format(
            symbol=quote(str(symbol), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFundingHistory
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsFundingHistory.from_dict(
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
    | PulsightInternalCoreDomainPerpsFundingHistory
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
    venue: GetPerpsMarketsBySymbolFundingVenue | Unset = UNSET,
    hours: int | Unset = 168,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFundingHistory
]:
    """Funding of a perps market by hour

     What holding a position of a market cost each hour, venue by venue, the last hour first. Funding
    passes between longs and shorts, positive when the longs pay. Borrowing is what each side pays the
    pool. Both are shares of the position's value.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolFundingVenue | Unset):
        hours (int | Unset):  Default: 168.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFundingHistory]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        venue=venue,
        hours=hours,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolFundingVenue | Unset = UNSET,
    hours: int | Unset = 168,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFundingHistory
    | None
):
    """Funding of a perps market by hour

     What holding a position of a market cost each hour, venue by venue, the last hour first. Funding
    passes between longs and shorts, positive when the longs pay. Borrowing is what each side pays the
    pool. Both are shares of the position's value.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolFundingVenue | Unset):
        hours (int | Unset):  Default: 168.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFundingHistory
    """

    return sync_detailed(
        symbol=symbol,
        client=client,
        venue=venue,
        hours=hours,
    ).parsed


async def asyncio_detailed(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolFundingVenue | Unset = UNSET,
    hours: int | Unset = 168,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFundingHistory
]:
    """Funding of a perps market by hour

     What holding a position of a market cost each hour, venue by venue, the last hour first. Funding
    passes between longs and shorts, positive when the longs pay. Borrowing is what each side pays the
    pool. Both are shares of the position's value.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolFundingVenue | Unset):
        hours (int | Unset):  Default: 168.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFundingHistory]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        venue=venue,
        hours=hours,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    symbol: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsMarketsBySymbolFundingVenue | Unset = UNSET,
    hours: int | Unset = 168,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFundingHistory
    | None
):
    """Funding of a perps market by hour

     What holding a position of a market cost each hour, venue by venue, the last hour first. Funding
    passes between longs and shorts, positive when the longs pay. Borrowing is what each side pays the
    pool. Both are shares of the position's value.

    Args:
        symbol (str):
        venue (GetPerpsMarketsBySymbolFundingVenue | Unset):
        hours (int | Unset):  Default: 168.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFundingHistory
    """

    return (
        await asyncio_detailed(
            symbol=symbol,
            client=client,
            venue=venue,
            hours=hours,
        )
    ).parsed
