from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_trader_page import (
    PulsightInternalCoreDomainPerpsTraderPage,
)
from ...types import Response


def _get_kwargs(
    wallet: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/traders/{wallet}".format(
            wallet=quote(str(wallet), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTraderPage
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsTraderPage.from_dict(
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
    | PulsightInternalCoreDomainPerpsTraderPage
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
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTraderPage
]:
    """Perps figures of a wallet

     The figures of a wallet over 1, 7 and 30 days and since its first trade, with what it holds now.
    There is one entry per venue, and one with an empty `venue` for all of them together. A wallet that
    never traded a perpetual answers `traded: false`.

    Args:
        wallet (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTraderPage]
    """

    kwargs = _get_kwargs(
        wallet=wallet,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    wallet: str,
    *,
    client: AuthenticatedClient,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTraderPage
    | None
):
    """Perps figures of a wallet

     The figures of a wallet over 1, 7 and 30 days and since its first trade, with what it holds now.
    There is one entry per venue, and one with an empty `venue` for all of them together. A wallet that
    never traded a perpetual answers `traded: false`.

    Args:
        wallet (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTraderPage
    """

    return sync_detailed(
        wallet=wallet,
        client=client,
    ).parsed


async def asyncio_detailed(
    wallet: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTraderPage
]:
    """Perps figures of a wallet

     The figures of a wallet over 1, 7 and 30 days and since its first trade, with what it holds now.
    There is one entry per venue, and one with an empty `venue` for all of them together. A wallet that
    never traded a perpetual answers `traded: false`.

    Args:
        wallet (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTraderPage]
    """

    kwargs = _get_kwargs(
        wallet=wallet,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    wallet: str,
    *,
    client: AuthenticatedClient,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsTraderPage
    | None
):
    """Perps figures of a wallet

     The figures of a wallet over 1, 7 and 30 days and since its first trade, with what it holds now.
    There is one entry per venue, and one with an empty `venue` for all of them together. A wallet that
    never traded a perpetual answers `traded: false`.

    Args:
        wallet (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsTraderPage
    """

    return (
        await asyncio_detailed(
            wallet=wallet,
            client=client,
        )
    ).parsed
