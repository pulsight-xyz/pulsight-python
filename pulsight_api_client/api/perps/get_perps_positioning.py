from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_positioning_period import GetPerpsPositioningPeriod
from ...models.get_perps_positioning_venue import GetPerpsPositioningVenue
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_positioning import (
    PulsightInternalCoreDomainPerpsPositioning,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    period: GetPerpsPositioningPeriod | Unset = GetPerpsPositioningPeriod.VALUE_1,
    venue: GetPerpsPositioningVenue | Unset = UNSET,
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
        "url": "/api/perps/positioning",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPositioning
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsPositioning.from_dict(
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
    | PulsightInternalCoreDomainPerpsPositioning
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
    period: GetPerpsPositioningPeriod | Unset = GetPerpsPositioningPeriod.VALUE_1,
    venue: GetPerpsPositioningVenue | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPositioning
]:
    """What the top 100 perps traders hold

     What the 100 traders with the best net PnL of a period hold now, market by market, beside everyone's
    side. On Phoenix, where every long faces a short, everyone means the traders who do not quote the
    market. On the other venues it is the venue's open interest.

    Args:
        period (GetPerpsPositioningPeriod | Unset):  Default: GetPerpsPositioningPeriod.VALUE_1.
        venue (GetPerpsPositioningVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPositioning]
    """

    kwargs = _get_kwargs(
        period=period,
        venue=venue,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    period: GetPerpsPositioningPeriod | Unset = GetPerpsPositioningPeriod.VALUE_1,
    venue: GetPerpsPositioningVenue | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPositioning
    | None
):
    """What the top 100 perps traders hold

     What the 100 traders with the best net PnL of a period hold now, market by market, beside everyone's
    side. On Phoenix, where every long faces a short, everyone means the traders who do not quote the
    market. On the other venues it is the venue's open interest.

    Args:
        period (GetPerpsPositioningPeriod | Unset):  Default: GetPerpsPositioningPeriod.VALUE_1.
        venue (GetPerpsPositioningVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPositioning
    """

    return sync_detailed(
        client=client,
        period=period,
        venue=venue,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    period: GetPerpsPositioningPeriod | Unset = GetPerpsPositioningPeriod.VALUE_1,
    venue: GetPerpsPositioningVenue | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPositioning
]:
    """What the top 100 perps traders hold

     What the 100 traders with the best net PnL of a period hold now, market by market, beside everyone's
    side. On Phoenix, where every long faces a short, everyone means the traders who do not quote the
    market. On the other venues it is the venue's open interest.

    Args:
        period (GetPerpsPositioningPeriod | Unset):  Default: GetPerpsPositioningPeriod.VALUE_1.
        venue (GetPerpsPositioningVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPositioning]
    """

    kwargs = _get_kwargs(
        period=period,
        venue=venue,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    period: GetPerpsPositioningPeriod | Unset = GetPerpsPositioningPeriod.VALUE_1,
    venue: GetPerpsPositioningVenue | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsPositioning
    | None
):
    """What the top 100 perps traders hold

     What the 100 traders with the best net PnL of a period hold now, market by market, beside everyone's
    side. On Phoenix, where every long faces a short, everyone means the traders who do not quote the
    market. On the other venues it is the venue's open interest.

    Args:
        period (GetPerpsPositioningPeriod | Unset):  Default: GetPerpsPositioningPeriod.VALUE_1.
        venue (GetPerpsPositioningVenue | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsPositioning
    """

    return (
        await asyncio_detailed(
            client=client,
            period=period,
            venue=venue,
        )
    ).parsed
