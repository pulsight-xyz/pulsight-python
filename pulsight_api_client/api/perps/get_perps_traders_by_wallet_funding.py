from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_traders_by_wallet_funding_side import (
    GetPerpsTradersByWalletFundingSide,
)
from ...models.get_perps_traders_by_wallet_funding_venue import (
    GetPerpsTradersByWalletFundingVenue,
)
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_funding_page import (
    PulsightInternalCoreDomainPerpsFundingPage,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    wallet: str,
    *,
    venue: GetPerpsTradersByWalletFundingVenue | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsTradersByWalletFundingSide | Unset = UNSET,
    before: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_venue: str | Unset = UNSET
    if not isinstance(venue, Unset):
        json_venue = venue.value

    params["venue"] = json_venue

    params["market"] = market

    json_side: str | Unset = UNSET
    if not isinstance(side, Unset):
        json_side = side.value

    params["side"] = json_side

    params["before"] = before

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/traders/{wallet}/funding".format(
            wallet=quote(str(wallet), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFundingPage
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsFundingPage.from_dict(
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
    | PulsightInternalCoreDomainPerpsFundingPage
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
    venue: GetPerpsTradersByWalletFundingVenue | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsTradersByWalletFundingSide | Unset = UNSET,
    before: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFundingPage
]:
    """Funding payments of a wallet

     The funding a wallet received or paid over the last 90 days, newest first, a negative amount being
    paid. Jupiter has no funding. Page by passing `next_before` as `before` until it is null.

    Args:
        wallet (str):
        venue (GetPerpsTradersByWalletFundingVenue | Unset):
        market (str | Unset):
        side (GetPerpsTradersByWalletFundingSide | Unset):
        before (int | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFundingPage]
    """

    kwargs = _get_kwargs(
        wallet=wallet,
        venue=venue,
        market=market,
        side=side,
        before=before,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    wallet: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsTradersByWalletFundingVenue | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsTradersByWalletFundingSide | Unset = UNSET,
    before: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFundingPage
    | None
):
    """Funding payments of a wallet

     The funding a wallet received or paid over the last 90 days, newest first, a negative amount being
    paid. Jupiter has no funding. Page by passing `next_before` as `before` until it is null.

    Args:
        wallet (str):
        venue (GetPerpsTradersByWalletFundingVenue | Unset):
        market (str | Unset):
        side (GetPerpsTradersByWalletFundingSide | Unset):
        before (int | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFundingPage
    """

    return sync_detailed(
        wallet=wallet,
        client=client,
        venue=venue,
        market=market,
        side=side,
        before=before,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    wallet: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsTradersByWalletFundingVenue | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsTradersByWalletFundingSide | Unset = UNSET,
    before: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFundingPage
]:
    """Funding payments of a wallet

     The funding a wallet received or paid over the last 90 days, newest first, a negative amount being
    paid. Jupiter has no funding. Page by passing `next_before` as `before` until it is null.

    Args:
        wallet (str):
        venue (GetPerpsTradersByWalletFundingVenue | Unset):
        market (str | Unset):
        side (GetPerpsTradersByWalletFundingSide | Unset):
        before (int | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFundingPage]
    """

    kwargs = _get_kwargs(
        wallet=wallet,
        venue=venue,
        market=market,
        side=side,
        before=before,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    wallet: str,
    *,
    client: AuthenticatedClient,
    venue: GetPerpsTradersByWalletFundingVenue | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsTradersByWalletFundingSide | Unset = UNSET,
    before: int | Unset = UNSET,
    limit: int | Unset = 50,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFundingPage
    | None
):
    """Funding payments of a wallet

     The funding a wallet received or paid over the last 90 days, newest first, a negative amount being
    paid. Jupiter has no funding. Page by passing `next_before` as `before` until it is null.

    Args:
        wallet (str):
        venue (GetPerpsTradersByWalletFundingVenue | Unset):
        market (str | Unset):
        side (GetPerpsTradersByWalletFundingSide | Unset):
        before (int | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFundingPage
    """

    return (
        await asyncio_detailed(
            wallet=wallet,
            client=client,
            venue=venue,
            market=market,
            side=side,
            before=before,
            limit=limit,
        )
    ).parsed
