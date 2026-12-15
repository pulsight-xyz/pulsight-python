from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_mints_by_pubkey_identities_by_category_category import (
    GetMintsByPubkeyIdentitiesByCategoryCategory,
)
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_aggregator_mint_trader_row import (
    PulsightInternalCoreDomainAggregatorMintTraderRow,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    pubkey: str,
    category: GetMintsByPubkeyIdentitiesByCategoryCategory,
    *,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["sort"] = sort

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/mints/{pubkey}/identities/{category}".format(
            pubkey=quote(str(pubkey), safe=""),
            category=quote(str(category), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreDomainAggregatorMintTraderRow]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = (
                PulsightInternalCoreDomainAggregatorMintTraderRow.from_dict(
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
    | list[PulsightInternalCoreDomainAggregatorMintTraderRow]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pubkey: str,
    category: GetMintsByPubkeyIdentitiesByCategoryCategory,
    *,
    client: AuthenticatedClient,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreDomainAggregatorMintTraderRow]
]:
    """List Mint Identity Traders

     The wallets labelled in one identity category (pumpfun, fomo or kol) that hold a position on the
    mint — the SAME set `/identities` counts, at most 1000 — in the top-traders row shape: on-chain
    balance and % of circulating supply, and the position's PnL and first buy. sort ∈
    {balance,holding_pnl,pnl,volume,swaps,recent} (default pnl). Paged via offset. Login required
    (reveals wallet addresses).

    Args:
        pubkey (str):
        category (GetMintsByPubkeyIdentitiesByCategoryCategory):
        sort (str | Unset):
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreDomainAggregatorMintTraderRow]]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        category=category,
        sort=sort,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pubkey: str,
    category: GetMintsByPubkeyIdentitiesByCategoryCategory,
    *,
    client: AuthenticatedClient,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreDomainAggregatorMintTraderRow]
    | None
):
    """List Mint Identity Traders

     The wallets labelled in one identity category (pumpfun, fomo or kol) that hold a position on the
    mint — the SAME set `/identities` counts, at most 1000 — in the top-traders row shape: on-chain
    balance and % of circulating supply, and the position's PnL and first buy. sort ∈
    {balance,holding_pnl,pnl,volume,swaps,recent} (default pnl). Paged via offset. Login required
    (reveals wallet addresses).

    Args:
        pubkey (str):
        category (GetMintsByPubkeyIdentitiesByCategoryCategory):
        sort (str | Unset):
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreDomainAggregatorMintTraderRow]
    """

    return sync_detailed(
        pubkey=pubkey,
        category=category,
        client=client,
        sort=sort,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    pubkey: str,
    category: GetMintsByPubkeyIdentitiesByCategoryCategory,
    *,
    client: AuthenticatedClient,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreDomainAggregatorMintTraderRow]
]:
    """List Mint Identity Traders

     The wallets labelled in one identity category (pumpfun, fomo or kol) that hold a position on the
    mint — the SAME set `/identities` counts, at most 1000 — in the top-traders row shape: on-chain
    balance and % of circulating supply, and the position's PnL and first buy. sort ∈
    {balance,holding_pnl,pnl,volume,swaps,recent} (default pnl). Paged via offset. Login required
    (reveals wallet addresses).

    Args:
        pubkey (str):
        category (GetMintsByPubkeyIdentitiesByCategoryCategory):
        sort (str | Unset):
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreDomainAggregatorMintTraderRow]]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        category=category,
        sort=sort,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pubkey: str,
    category: GetMintsByPubkeyIdentitiesByCategoryCategory,
    *,
    client: AuthenticatedClient,
    sort: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreDomainAggregatorMintTraderRow]
    | None
):
    """List Mint Identity Traders

     The wallets labelled in one identity category (pumpfun, fomo or kol) that hold a position on the
    mint — the SAME set `/identities` counts, at most 1000 — in the top-traders row shape: on-chain
    balance and % of circulating supply, and the position's PnL and first buy. sort ∈
    {balance,holding_pnl,pnl,volume,swaps,recent} (default pnl). Paged via offset. Login required
    (reveals wallet addresses).

    Args:
        pubkey (str):
        category (GetMintsByPubkeyIdentitiesByCategoryCategory):
        sort (str | Unset):
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreDomainAggregatorMintTraderRow]
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            category=category,
            client=client,
            sort=sort,
            limit=limit,
            offset=offset,
        )
    ).parsed
