from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_mints_by_pubkey_markets_order import GetMintsByPubkeyMarketsOrder
from ...models.get_mints_by_pubkey_markets_sort import GetMintsByPubkeyMarketsSort
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_aggregator_mint_market import (
    PulsightInternalCoreDomainAggregatorMintMarket,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    pubkey: str,
    *,
    window: str | Unset = UNSET,
    include_idle: bool | Unset = UNSET,
    sort: GetMintsByPubkeyMarketsSort | Unset = UNSET,
    order: GetMintsByPubkeyMarketsOrder | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    q: str | Unset = UNSET,
    pool: list[str] | Unset = UNSET,
    min_tax: float | Unset = UNSET,
    max_tax: float | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["window"] = window

    params["include_idle"] = include_idle

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort.value

    params["sort"] = json_sort

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order.value

    params["order"] = json_order

    params["limit"] = limit

    params["offset"] = offset

    params["q"] = q

    json_pool: list[str] | Unset = UNSET
    if not isinstance(pool, Unset):
        json_pool = pool

    params["pool"] = json_pool

    params["min_tax"] = min_tax

    params["max_tax"] = max_tax

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/mints/{pubkey}/markets".format(
            pubkey=quote(str(pubkey), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreDomainAggregatorMintMarket]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = (
                PulsightInternalCoreDomainAggregatorMintMarket.from_dict(
                    response_200_item_data
                )
            )

            response_200.append(response_200_item)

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
    | list[PulsightInternalCoreDomainAggregatorMintMarket]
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
    window: str | Unset = UNSET,
    include_idle: bool | Unset = UNSET,
    sort: GetMintsByPubkeyMarketsSort | Unset = UNSET,
    order: GetMintsByPubkeyMarketsOrder | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    q: str | Unset = UNSET,
    pool: list[str] | Unset = UNSET,
    min_tax: float | Unset = UNSET,
    max_tax: float | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreDomainAggregatorMintMarket]
]:
    """List Mint Markets

     Returns per-(pool, dex) rollup with SOL-volume share (0..1) for a single mint over the requested
    window. `window=all` lists every market the mint ever traded on — use it to resolve markets for
    tokens with no recent activity. At most one pool carries `is_default: true` (window-independent):
    the mint's default market, the same pool an unpinned `/api/ohlcv` chart resolves to, whose address
    `X-Default-Pool` carries whether or not it is on the page. A window shorter than `all` lists only
    the markets that traded in it unless `include_idle` is set. Every row carries the `tax` a trade of
    the mint pays on that pool (its swap fee plus the mint's transfer fee). `q`, `pool` and
    `min_tax`/`max_tax` filter every market of the window before `sort` ranks them and `limit`/`offset`
    page them; `X-Total-Count` is the number of markets the filters keep, and `sol_volume_share` stays a
    share of every market's volume. Without `limit` the response holds every market the filters keep.

    Args:
        pubkey (str):
        window (str | Unset):
        include_idle (bool | Unset):
        sort (GetMintsByPubkeyMarketsSort | Unset):
        order (GetMintsByPubkeyMarketsOrder | Unset):
        limit (int | Unset):
        offset (int | Unset):
        q (str | Unset):
        pool (list[str] | Unset):
        min_tax (float | Unset):
        max_tax (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreDomainAggregatorMintMarket]]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        window=window,
        include_idle=include_idle,
        sort=sort,
        order=order,
        limit=limit,
        offset=offset,
        q=q,
        pool=pool,
        min_tax=min_tax,
        max_tax=max_tax,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pubkey: str,
    *,
    client: AuthenticatedClient,
    window: str | Unset = UNSET,
    include_idle: bool | Unset = UNSET,
    sort: GetMintsByPubkeyMarketsSort | Unset = UNSET,
    order: GetMintsByPubkeyMarketsOrder | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    q: str | Unset = UNSET,
    pool: list[str] | Unset = UNSET,
    min_tax: float | Unset = UNSET,
    max_tax: float | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreDomainAggregatorMintMarket]
    | None
):
    """List Mint Markets

     Returns per-(pool, dex) rollup with SOL-volume share (0..1) for a single mint over the requested
    window. `window=all` lists every market the mint ever traded on — use it to resolve markets for
    tokens with no recent activity. At most one pool carries `is_default: true` (window-independent):
    the mint's default market, the same pool an unpinned `/api/ohlcv` chart resolves to, whose address
    `X-Default-Pool` carries whether or not it is on the page. A window shorter than `all` lists only
    the markets that traded in it unless `include_idle` is set. Every row carries the `tax` a trade of
    the mint pays on that pool (its swap fee plus the mint's transfer fee). `q`, `pool` and
    `min_tax`/`max_tax` filter every market of the window before `sort` ranks them and `limit`/`offset`
    page them; `X-Total-Count` is the number of markets the filters keep, and `sol_volume_share` stays a
    share of every market's volume. Without `limit` the response holds every market the filters keep.

    Args:
        pubkey (str):
        window (str | Unset):
        include_idle (bool | Unset):
        sort (GetMintsByPubkeyMarketsSort | Unset):
        order (GetMintsByPubkeyMarketsOrder | Unset):
        limit (int | Unset):
        offset (int | Unset):
        q (str | Unset):
        pool (list[str] | Unset):
        min_tax (float | Unset):
        max_tax (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreDomainAggregatorMintMarket]
    """

    return sync_detailed(
        pubkey=pubkey,
        client=client,
        window=window,
        include_idle=include_idle,
        sort=sort,
        order=order,
        limit=limit,
        offset=offset,
        q=q,
        pool=pool,
        min_tax=min_tax,
        max_tax=max_tax,
    ).parsed


async def asyncio_detailed(
    pubkey: str,
    *,
    client: AuthenticatedClient,
    window: str | Unset = UNSET,
    include_idle: bool | Unset = UNSET,
    sort: GetMintsByPubkeyMarketsSort | Unset = UNSET,
    order: GetMintsByPubkeyMarketsOrder | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    q: str | Unset = UNSET,
    pool: list[str] | Unset = UNSET,
    min_tax: float | Unset = UNSET,
    max_tax: float | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreDomainAggregatorMintMarket]
]:
    """List Mint Markets

     Returns per-(pool, dex) rollup with SOL-volume share (0..1) for a single mint over the requested
    window. `window=all` lists every market the mint ever traded on — use it to resolve markets for
    tokens with no recent activity. At most one pool carries `is_default: true` (window-independent):
    the mint's default market, the same pool an unpinned `/api/ohlcv` chart resolves to, whose address
    `X-Default-Pool` carries whether or not it is on the page. A window shorter than `all` lists only
    the markets that traded in it unless `include_idle` is set. Every row carries the `tax` a trade of
    the mint pays on that pool (its swap fee plus the mint's transfer fee). `q`, `pool` and
    `min_tax`/`max_tax` filter every market of the window before `sort` ranks them and `limit`/`offset`
    page them; `X-Total-Count` is the number of markets the filters keep, and `sol_volume_share` stays a
    share of every market's volume. Without `limit` the response holds every market the filters keep.

    Args:
        pubkey (str):
        window (str | Unset):
        include_idle (bool | Unset):
        sort (GetMintsByPubkeyMarketsSort | Unset):
        order (GetMintsByPubkeyMarketsOrder | Unset):
        limit (int | Unset):
        offset (int | Unset):
        q (str | Unset):
        pool (list[str] | Unset):
        min_tax (float | Unset):
        max_tax (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreDomainAggregatorMintMarket]]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        window=window,
        include_idle=include_idle,
        sort=sort,
        order=order,
        limit=limit,
        offset=offset,
        q=q,
        pool=pool,
        min_tax=min_tax,
        max_tax=max_tax,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pubkey: str,
    *,
    client: AuthenticatedClient,
    window: str | Unset = UNSET,
    include_idle: bool | Unset = UNSET,
    sort: GetMintsByPubkeyMarketsSort | Unset = UNSET,
    order: GetMintsByPubkeyMarketsOrder | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
    q: str | Unset = UNSET,
    pool: list[str] | Unset = UNSET,
    min_tax: float | Unset = UNSET,
    max_tax: float | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreDomainAggregatorMintMarket]
    | None
):
    """List Mint Markets

     Returns per-(pool, dex) rollup with SOL-volume share (0..1) for a single mint over the requested
    window. `window=all` lists every market the mint ever traded on — use it to resolve markets for
    tokens with no recent activity. At most one pool carries `is_default: true` (window-independent):
    the mint's default market, the same pool an unpinned `/api/ohlcv` chart resolves to, whose address
    `X-Default-Pool` carries whether or not it is on the page. A window shorter than `all` lists only
    the markets that traded in it unless `include_idle` is set. Every row carries the `tax` a trade of
    the mint pays on that pool (its swap fee plus the mint's transfer fee). `q`, `pool` and
    `min_tax`/`max_tax` filter every market of the window before `sort` ranks them and `limit`/`offset`
    page them; `X-Total-Count` is the number of markets the filters keep, and `sol_volume_share` stays a
    share of every market's volume. Without `limit` the response holds every market the filters keep.

    Args:
        pubkey (str):
        window (str | Unset):
        include_idle (bool | Unset):
        sort (GetMintsByPubkeyMarketsSort | Unset):
        order (GetMintsByPubkeyMarketsOrder | Unset):
        limit (int | Unset):
        offset (int | Unset):
        q (str | Unset):
        pool (list[str] | Unset):
        min_tax (float | Unset):
        max_tax (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreDomainAggregatorMintMarket]
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            client=client,
            window=window,
            include_idle=include_idle,
            sort=sort,
            order=order,
            limit=limit,
            offset=offset,
            q=q,
            pool=pool,
            min_tax=min_tax,
            max_tax=max_tax,
        )
    ).parsed
