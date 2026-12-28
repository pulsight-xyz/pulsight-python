from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_traded_markets_period import GetPerpsTradedMarketsPeriod
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_traded_markets import (
    PulsightInternalCoreDomainPerpsTradedMarkets,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    trader: list[str],
    period: GetPerpsTradedMarketsPeriod | Unset = GetPerpsTradedMarketsPeriod.VALUE_1,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_trader = trader

    params["trader"] = json_trader

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/traded-markets",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTradedMarkets
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsTradedMarkets.from_dict(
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
    | PulsightInternalCoreDomainPerpsTradedMarkets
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
    trader: list[str],
    period: GetPerpsTradedMarketsPeriod | Unset = GetPerpsTradedMarketsPeriod.VALUE_1,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTradedMarkets
]:
    """Perps markets of a list of wallets

     Every market a list of wallets traded over a period, or holds a position on now. There is one entry
    per market and venue, the largest volume first. Figures add the wallets up, and `traders` names
    them.

    Args:
        trader (list[str]):
        period (GetPerpsTradedMarketsPeriod | Unset):  Default:
            GetPerpsTradedMarketsPeriod.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTradedMarkets]
    """

    kwargs = _get_kwargs(
        trader=trader,
        period=period,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    trader: list[str],
    period: GetPerpsTradedMarketsPeriod | Unset = GetPerpsTradedMarketsPeriod.VALUE_1,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTradedMarkets
    | None
):
    """Perps markets of a list of wallets

     Every market a list of wallets traded over a period, or holds a position on now. There is one entry
    per market and venue, the largest volume first. Figures add the wallets up, and `traders` names
    them.

    Args:
        trader (list[str]):
        period (GetPerpsTradedMarketsPeriod | Unset):  Default:
            GetPerpsTradedMarketsPeriod.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTradedMarkets
    """

    return sync_detailed(
        client=client,
        trader=trader,
        period=period,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    trader: list[str],
    period: GetPerpsTradedMarketsPeriod | Unset = GetPerpsTradedMarketsPeriod.VALUE_1,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTradedMarkets
]:
    """Perps markets of a list of wallets

     Every market a list of wallets traded over a period, or holds a position on now. There is one entry
    per market and venue, the largest volume first. Figures add the wallets up, and `traders` names
    them.

    Args:
        trader (list[str]):
        period (GetPerpsTradedMarketsPeriod | Unset):  Default:
            GetPerpsTradedMarketsPeriod.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTradedMarkets]
    """

    kwargs = _get_kwargs(
        trader=trader,
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    trader: list[str],
    period: GetPerpsTradedMarketsPeriod | Unset = GetPerpsTradedMarketsPeriod.VALUE_1,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTradedMarkets
    | None
):
    """Perps markets of a list of wallets

     Every market a list of wallets traded over a period, or holds a position on now. There is one entry
    per market and venue, the largest volume first. Figures add the wallets up, and `traders` names
    them.

    Args:
        trader (list[str]):
        period (GetPerpsTradedMarketsPeriod | Unset):  Default:
            GetPerpsTradedMarketsPeriod.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTradedMarkets
    """

    return (
        await asyncio_detailed(
            client=client,
            trader=trader,
            period=period,
        )
    ).parsed
