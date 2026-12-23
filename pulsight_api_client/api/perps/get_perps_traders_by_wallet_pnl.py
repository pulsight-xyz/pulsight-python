from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_traders_by_wallet_pnl_period import (
    GetPerpsTradersByWalletPnlPeriod,
)
from ...models.get_perps_traders_by_wallet_pnl_venue import (
    GetPerpsTradersByWalletPnlVenue,
)
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_pnl_series import (
    PulsightInternalCoreDomainPerpsPnlSeries,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    wallet: str,
    *,
    period: GetPerpsTradersByWalletPnlPeriod
    | Unset = GetPerpsTradersByWalletPnlPeriod.VALUE_1,
    venue: GetPerpsTradersByWalletPnlVenue | Unset = UNSET,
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

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/traders/{wallet}/pnl".format(
            wallet=quote(str(wallet), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPnlSeries
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsPnlSeries.from_dict(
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
    | PulsightInternalCoreDomainPerpsPnlSeries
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
    period: GetPerpsTradersByWalletPnlPeriod
    | Unset = GetPerpsTradersByWalletPnlPeriod.VALUE_1,
    venue: GetPerpsTradersByWalletPnlVenue | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPnlSeries
]:
    """Perps PnL of a wallet over time

     The net PnL of a wallet: `points` has one per hour of the period with a result, or per day with
    `period=all`. `days` has every UTC day with a result since the first trade. Each point is the result
    of its own step, not a running total.

    Args:
        wallet (str):
        period (GetPerpsTradersByWalletPnlPeriod | Unset):  Default:
            GetPerpsTradersByWalletPnlPeriod.VALUE_1.
        venue (GetPerpsTradersByWalletPnlVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPnlSeries]
    """

    kwargs = _get_kwargs(
        wallet=wallet,
        period=period,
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
    period: GetPerpsTradersByWalletPnlPeriod
    | Unset = GetPerpsTradersByWalletPnlPeriod.VALUE_1,
    venue: GetPerpsTradersByWalletPnlVenue | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPnlSeries
    | None
):
    """Perps PnL of a wallet over time

     The net PnL of a wallet: `points` has one per hour of the period with a result, or per day with
    `period=all`. `days` has every UTC day with a result since the first trade. Each point is the result
    of its own step, not a running total.

    Args:
        wallet (str):
        period (GetPerpsTradersByWalletPnlPeriod | Unset):  Default:
            GetPerpsTradersByWalletPnlPeriod.VALUE_1.
        venue (GetPerpsTradersByWalletPnlVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPnlSeries
    """

    return sync_detailed(
        wallet=wallet,
        client=client,
        period=period,
        venue=venue,
    ).parsed


async def asyncio_detailed(
    wallet: str,
    *,
    client: AuthenticatedClient,
    period: GetPerpsTradersByWalletPnlPeriod
    | Unset = GetPerpsTradersByWalletPnlPeriod.VALUE_1,
    venue: GetPerpsTradersByWalletPnlVenue | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPnlSeries
]:
    """Perps PnL of a wallet over time

     The net PnL of a wallet: `points` has one per hour of the period with a result, or per day with
    `period=all`. `days` has every UTC day with a result since the first trade. Each point is the result
    of its own step, not a running total.

    Args:
        wallet (str):
        period (GetPerpsTradersByWalletPnlPeriod | Unset):  Default:
            GetPerpsTradersByWalletPnlPeriod.VALUE_1.
        venue (GetPerpsTradersByWalletPnlVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPnlSeries]
    """

    kwargs = _get_kwargs(
        wallet=wallet,
        period=period,
        venue=venue,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    wallet: str,
    *,
    client: AuthenticatedClient,
    period: GetPerpsTradersByWalletPnlPeriod
    | Unset = GetPerpsTradersByWalletPnlPeriod.VALUE_1,
    venue: GetPerpsTradersByWalletPnlVenue | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPnlSeries
    | None
):
    """Perps PnL of a wallet over time

     The net PnL of a wallet: `points` has one per hour of the period with a result, or per day with
    `period=all`. `days` has every UTC day with a result since the first trade. Each point is the result
    of its own step, not a running total.

    Args:
        wallet (str):
        period (GetPerpsTradersByWalletPnlPeriod | Unset):  Default:
            GetPerpsTradersByWalletPnlPeriod.VALUE_1.
        venue (GetPerpsTradersByWalletPnlVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPnlSeries
    """

    return (
        await asyncio_detailed(
            wallet=wallet,
            client=client,
            period=period,
            venue=venue,
        )
    ).parsed
