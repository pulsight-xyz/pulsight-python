from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_aggregator_mint_selection_traders import (
    PulsightInternalCoreDomainAggregatorMintSelectionTraders,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    pubkey: str,
    *,
    ranges: str,
    pool: list[str] | Unset = UNSET,
    side: str | Unset = UNSET,
    min_volume: float | Unset = UNSET,
    sort: str | Unset = UNSET,
    order: str | Unset = UNSET,
    unit: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ranges"] = ranges

    json_pool: list[str] | Unset = UNSET
    if not isinstance(pool, Unset):
        json_pool = pool

    params["pool"] = json_pool

    params["side"] = side

    params["min_volume"] = min_volume

    params["sort"] = sort

    params["order"] = order

    params["unit"] = unit

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/mints/{pubkey}/selection-traders".format(
            pubkey=quote(str(pubkey), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainAggregatorMintSelectionTraders
    | None
):
    if response.status_code == 200:
        response_200 = (
            PulsightInternalCoreDomainAggregatorMintSelectionTraders.from_dict(
                response.json()
            )
        )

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

    if response.status_code == 422:
        response_422 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_422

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
    | PulsightInternalCoreDomainAggregatorMintSelectionTraders
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pubkey: str,
    *,
    client: AuthenticatedClient,
    ranges: str,
    pool: list[str] | Unset = UNSET,
    side: str | Unset = UNSET,
    min_volume: float | Unset = UNSET,
    sort: str | Unset = UNSET,
    order: str | Unset = UNSET,
    unit: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainAggregatorMintSelectionTraders
]:
    """List Mint Selection Traders

     Wallets that bought or sold the mint inside the given time ranges (chart candles), read off the
    ledger's `trades` rows: each wallet's buys, sells, values and realized PnL inside the selection
    beside its whole position on the mint (the top-traders row) and its token PnL (realized plus holding
    PnL when known), with the selection's totals over every wallet whatever the side filter. ranges =
    comma-separated `from-to` unix seconds, end exclusive, at most 200, within the last 89 days. sort ∈
    {volume,bought,sold,net,swaps,realized,pnl,first} (default volume), order ∈ {asc,desc} (default
    desc, asc for first); money sorts and min_volume are in `unit`. A pnl-sorted page ranks the
    selection's 2000 largest wallets by volume and says so in `ranked_within`. A selection over
    3,000,000 trades is refused with 422. Paged by offset, 100 rows a page, 500 deep. Login required
    (reveals wallet addresses).

    Args:
        pubkey (str):
        ranges (str):
        pool (list[str] | Unset):
        side (str | Unset):
        min_volume (float | Unset):
        sort (str | Unset):
        order (str | Unset):
        unit (str | Unset):
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainAggregatorMintSelectionTraders]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        ranges=ranges,
        pool=pool,
        side=side,
        min_volume=min_volume,
        sort=sort,
        order=order,
        unit=unit,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pubkey: str,
    *,
    client: AuthenticatedClient,
    ranges: str,
    pool: list[str] | Unset = UNSET,
    side: str | Unset = UNSET,
    min_volume: float | Unset = UNSET,
    sort: str | Unset = UNSET,
    order: str | Unset = UNSET,
    unit: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainAggregatorMintSelectionTraders
    | None
):
    """List Mint Selection Traders

     Wallets that bought or sold the mint inside the given time ranges (chart candles), read off the
    ledger's `trades` rows: each wallet's buys, sells, values and realized PnL inside the selection
    beside its whole position on the mint (the top-traders row) and its token PnL (realized plus holding
    PnL when known), with the selection's totals over every wallet whatever the side filter. ranges =
    comma-separated `from-to` unix seconds, end exclusive, at most 200, within the last 89 days. sort ∈
    {volume,bought,sold,net,swaps,realized,pnl,first} (default volume), order ∈ {asc,desc} (default
    desc, asc for first); money sorts and min_volume are in `unit`. A pnl-sorted page ranks the
    selection's 2000 largest wallets by volume and says so in `ranked_within`. A selection over
    3,000,000 trades is refused with 422. Paged by offset, 100 rows a page, 500 deep. Login required
    (reveals wallet addresses).

    Args:
        pubkey (str):
        ranges (str):
        pool (list[str] | Unset):
        side (str | Unset):
        min_volume (float | Unset):
        sort (str | Unset):
        order (str | Unset):
        unit (str | Unset):
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainAggregatorMintSelectionTraders
    """

    return sync_detailed(
        pubkey=pubkey,
        client=client,
        ranges=ranges,
        pool=pool,
        side=side,
        min_volume=min_volume,
        sort=sort,
        order=order,
        unit=unit,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    pubkey: str,
    *,
    client: AuthenticatedClient,
    ranges: str,
    pool: list[str] | Unset = UNSET,
    side: str | Unset = UNSET,
    min_volume: float | Unset = UNSET,
    sort: str | Unset = UNSET,
    order: str | Unset = UNSET,
    unit: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainAggregatorMintSelectionTraders
]:
    """List Mint Selection Traders

     Wallets that bought or sold the mint inside the given time ranges (chart candles), read off the
    ledger's `trades` rows: each wallet's buys, sells, values and realized PnL inside the selection
    beside its whole position on the mint (the top-traders row) and its token PnL (realized plus holding
    PnL when known), with the selection's totals over every wallet whatever the side filter. ranges =
    comma-separated `from-to` unix seconds, end exclusive, at most 200, within the last 89 days. sort ∈
    {volume,bought,sold,net,swaps,realized,pnl,first} (default volume), order ∈ {asc,desc} (default
    desc, asc for first); money sorts and min_volume are in `unit`. A pnl-sorted page ranks the
    selection's 2000 largest wallets by volume and says so in `ranked_within`. A selection over
    3,000,000 trades is refused with 422. Paged by offset, 100 rows a page, 500 deep. Login required
    (reveals wallet addresses).

    Args:
        pubkey (str):
        ranges (str):
        pool (list[str] | Unset):
        side (str | Unset):
        min_volume (float | Unset):
        sort (str | Unset):
        order (str | Unset):
        unit (str | Unset):
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainAggregatorMintSelectionTraders]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        ranges=ranges,
        pool=pool,
        side=side,
        min_volume=min_volume,
        sort=sort,
        order=order,
        unit=unit,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pubkey: str,
    *,
    client: AuthenticatedClient,
    ranges: str,
    pool: list[str] | Unset = UNSET,
    side: str | Unset = UNSET,
    min_volume: float | Unset = UNSET,
    sort: str | Unset = UNSET,
    order: str | Unset = UNSET,
    unit: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainAggregatorMintSelectionTraders
    | None
):
    """List Mint Selection Traders

     Wallets that bought or sold the mint inside the given time ranges (chart candles), read off the
    ledger's `trades` rows: each wallet's buys, sells, values and realized PnL inside the selection
    beside its whole position on the mint (the top-traders row) and its token PnL (realized plus holding
    PnL when known), with the selection's totals over every wallet whatever the side filter. ranges =
    comma-separated `from-to` unix seconds, end exclusive, at most 200, within the last 89 days. sort ∈
    {volume,bought,sold,net,swaps,realized,pnl,first} (default volume), order ∈ {asc,desc} (default
    desc, asc for first); money sorts and min_volume are in `unit`. A pnl-sorted page ranks the
    selection's 2000 largest wallets by volume and says so in `ranked_within`. A selection over
    3,000,000 trades is refused with 422. Paged by offset, 100 rows a page, 500 deep. Login required
    (reveals wallet addresses).

    Args:
        pubkey (str):
        ranges (str):
        pool (list[str] | Unset):
        side (str | Unset):
        min_volume (float | Unset):
        sort (str | Unset):
        order (str | Unset):
        unit (str | Unset):
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainAggregatorMintSelectionTraders
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            client=client,
            ranges=ranges,
            pool=pool,
            side=side,
            min_volume=min_volume,
            sort=sort,
            order=order,
            unit=unit,
            limit=limit,
            offset=offset,
        )
    ).parsed
