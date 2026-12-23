from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_traders_by_wallet_positions_venue import (
    GetPerpsTradersByWalletPositionsVenue,
)
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_trader_positions import (
    PulsightInternalCoreDomainPerpsTraderPositions,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    wallet: str,
    *,
    venue: GetPerpsTradersByWalletPositionsVenue | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_venue: str | Unset = UNSET
    if not isinstance(venue, Unset):
        json_venue = venue.value

    params["venue"] = json_venue

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/traders/{wallet}/positions".format(
            wallet=quote(str(wallet), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTraderPositions
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsTraderPositions.from_dict(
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
    | PulsightInternalCoreDomainPerpsTraderPositions
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    wallet: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsTradersByWalletPositionsVenue | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTraderPositions
]:
    """Open perps positions of a wallet

     Every position a wallet has open now, the largest first, valued at its market's last mark. Each
    comes with its liquidation price and the nearest stop and take-profit waiting on it.

    Args:
        wallet (str):
        venue (GetPerpsTradersByWalletPositionsVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTraderPositions]
    """

    kwargs = _get_kwargs(
        wallet=wallet,
        venue=venue,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    wallet: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsTradersByWalletPositionsVenue | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTraderPositions
    | None
):
    """Open perps positions of a wallet

     Every position a wallet has open now, the largest first, valued at its market's last mark. Each
    comes with its liquidation price and the nearest stop and take-profit waiting on it.

    Args:
        wallet (str):
        venue (GetPerpsTradersByWalletPositionsVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTraderPositions
    """

    return sync_detailed(
        wallet=wallet,
        client=client,
        venue=venue,
    ).parsed


async def asyncio_detailed(
    wallet: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsTradersByWalletPositionsVenue | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTraderPositions
]:
    """Open perps positions of a wallet

     Every position a wallet has open now, the largest first, valued at its market's last mark. Each
    comes with its liquidation price and the nearest stop and take-profit waiting on it.

    Args:
        wallet (str):
        venue (GetPerpsTradersByWalletPositionsVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTraderPositions]
    """

    kwargs = _get_kwargs(
        wallet=wallet,
        venue=venue,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    wallet: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsTradersByWalletPositionsVenue | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTraderPositions
    | None
):
    """Open perps positions of a wallet

     Every position a wallet has open now, the largest first, valued at its market's last mark. Each
    comes with its liquidation price and the nearest stop and take-profit waiting on it.

    Args:
        wallet (str):
        venue (GetPerpsTradersByWalletPositionsVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTraderPositions
    """

    return (
        await asyncio_detailed(
            wallet=wallet,
            client=client,
            venue=venue,
        )
    ).parsed
