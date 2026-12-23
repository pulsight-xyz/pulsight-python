from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_feed_action_item import GetPerpsFeedActionItem
from ...models.get_perps_feed_scope import GetPerpsFeedScope
from ...models.get_perps_feed_side import GetPerpsFeedSide
from ...models.get_perps_feed_venue import GetPerpsFeedVenue
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_feed import (
    PulsightInternalCoreDomainPerpsFeed,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    venue: GetPerpsFeedVenue | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsFeedSide | Unset = UNSET,
    action: list[GetPerpsFeedActionItem] | Unset = UNSET,
    min_usd: float | Unset = UNSET,
    scope: GetPerpsFeedScope | Unset = GetPerpsFeedScope.ALL,
    tracked_only: bool | Unset = UNSET,
    limit: int | Unset = 40,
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

    json_action: list[str] | Unset = UNSET
    if not isinstance(action, Unset):
        json_action = []
        for action_item_data in action:
            action_item = action_item_data.value
            json_action.append(action_item)

    params["action"] = json_action

    params["min_usd"] = min_usd

    json_scope: str | Unset = UNSET
    if not isinstance(scope, Unset):
        json_scope = scope.value

    params["scope"] = json_scope

    params["tracked_only"] = tracked_only

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/feed",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFeed
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsFeed.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 401:
        response_401 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_401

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
    | PulsightInternalCoreDomainPerpsFeed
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
    venue: GetPerpsFeedVenue | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsFeedSide | Unset = UNSET,
    action: list[GetPerpsFeedActionItem] | Unset = UNSET,
    min_usd: float | Unset = UNSET,
    scope: GetPerpsFeedScope | Unset = GetPerpsFeedScope.ALL,
    tracked_only: bool | Unset = UNSET,
    limit: int | Unset = 40,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFeed
]:
    """Last perps trades of every market

     The last trades of every market in three lists: positions opened or added to, closed or reduced, and
    liquidated. Each list is newest first, with its count and value over the last hour, both under the
    same filters. Market makers, and accounts with more than 1,000 orders or trades a day, are left out.

    Args:
        venue (GetPerpsFeedVenue | Unset):
        market (str | Unset):
        side (GetPerpsFeedSide | Unset):
        action (list[GetPerpsFeedActionItem] | Unset):
        min_usd (float | Unset):
        scope (GetPerpsFeedScope | Unset):  Default: GetPerpsFeedScope.ALL.
        tracked_only (bool | Unset):
        limit (int | Unset):  Default: 40.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFeed]
    """

    kwargs = _get_kwargs(
        venue=venue,
        market=market,
        side=side,
        action=action,
        min_usd=min_usd,
        scope=scope,
        tracked_only=tracked_only,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    venue: GetPerpsFeedVenue | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsFeedSide | Unset = UNSET,
    action: list[GetPerpsFeedActionItem] | Unset = UNSET,
    min_usd: float | Unset = UNSET,
    scope: GetPerpsFeedScope | Unset = GetPerpsFeedScope.ALL,
    tracked_only: bool | Unset = UNSET,
    limit: int | Unset = 40,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFeed
    | None
):
    """Last perps trades of every market

     The last trades of every market in three lists: positions opened or added to, closed or reduced, and
    liquidated. Each list is newest first, with its count and value over the last hour, both under the
    same filters. Market makers, and accounts with more than 1,000 orders or trades a day, are left out.

    Args:
        venue (GetPerpsFeedVenue | Unset):
        market (str | Unset):
        side (GetPerpsFeedSide | Unset):
        action (list[GetPerpsFeedActionItem] | Unset):
        min_usd (float | Unset):
        scope (GetPerpsFeedScope | Unset):  Default: GetPerpsFeedScope.ALL.
        tracked_only (bool | Unset):
        limit (int | Unset):  Default: 40.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFeed
    """

    return sync_detailed(
        client=client,
        venue=venue,
        market=market,
        side=side,
        action=action,
        min_usd=min_usd,
        scope=scope,
        tracked_only=tracked_only,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    venue: GetPerpsFeedVenue | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsFeedSide | Unset = UNSET,
    action: list[GetPerpsFeedActionItem] | Unset = UNSET,
    min_usd: float | Unset = UNSET,
    scope: GetPerpsFeedScope | Unset = GetPerpsFeedScope.ALL,
    tracked_only: bool | Unset = UNSET,
    limit: int | Unset = 40,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFeed
]:
    """Last perps trades of every market

     The last trades of every market in three lists: positions opened or added to, closed or reduced, and
    liquidated. Each list is newest first, with its count and value over the last hour, both under the
    same filters. Market makers, and accounts with more than 1,000 orders or trades a day, are left out.

    Args:
        venue (GetPerpsFeedVenue | Unset):
        market (str | Unset):
        side (GetPerpsFeedSide | Unset):
        action (list[GetPerpsFeedActionItem] | Unset):
        min_usd (float | Unset):
        scope (GetPerpsFeedScope | Unset):  Default: GetPerpsFeedScope.ALL.
        tracked_only (bool | Unset):
        limit (int | Unset):  Default: 40.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFeed]
    """

    kwargs = _get_kwargs(
        venue=venue,
        market=market,
        side=side,
        action=action,
        min_usd=min_usd,
        scope=scope,
        tracked_only=tracked_only,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    venue: GetPerpsFeedVenue | Unset = UNSET,
    market: str | Unset = UNSET,
    side: GetPerpsFeedSide | Unset = UNSET,
    action: list[GetPerpsFeedActionItem] | Unset = UNSET,
    min_usd: float | Unset = UNSET,
    scope: GetPerpsFeedScope | Unset = GetPerpsFeedScope.ALL,
    tracked_only: bool | Unset = UNSET,
    limit: int | Unset = 40,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsFeed
    | None
):
    """Last perps trades of every market

     The last trades of every market in three lists: positions opened or added to, closed or reduced, and
    liquidated. Each list is newest first, with its count and value over the last hour, both under the
    same filters. Market makers, and accounts with more than 1,000 orders or trades a day, are left out.

    Args:
        venue (GetPerpsFeedVenue | Unset):
        market (str | Unset):
        side (GetPerpsFeedSide | Unset):
        action (list[GetPerpsFeedActionItem] | Unset):
        min_usd (float | Unset):
        scope (GetPerpsFeedScope | Unset):  Default: GetPerpsFeedScope.ALL.
        tracked_only (bool | Unset):
        limit (int | Unset):  Default: 40.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsFeed
    """

    return (
        await asyncio_detailed(
            client=client,
            venue=venue,
            market=market,
            side=side,
            action=action,
            min_usd=min_usd,
            scope=scope,
            tracked_only=tracked_only,
            limit=limit,
        )
    ).parsed
