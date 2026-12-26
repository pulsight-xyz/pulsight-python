from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_backtests_overview_outcome import GetBacktestsOverviewOutcome
from ...models.get_backtests_overview_sort import GetBacktestsOverviewSort
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_usecases_backtest_run_overview import (
    PulsightInternalCoreUsecasesBacktestRunOverview,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    strategy_id: str | Unset = UNSET,
    name: str | Unset = UNSET,
    outcome: GetBacktestsOverviewOutcome | Unset = UNSET,
    sort: GetBacktestsOverviewSort | Unset = GetBacktestsOverviewSort.LATEST,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["strategy_id"] = strategy_id

    params["name"] = name

    json_outcome: str | Unset = UNSET
    if not isinstance(outcome, Unset):
        json_outcome = outcome.value

    params["outcome"] = json_outcome

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort.value

    params["sort"] = json_sort

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/backtests/overview",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreUsecasesBacktestRunOverview]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = (
                PulsightInternalCoreUsecasesBacktestRunOverview.from_dict(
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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreUsecasesBacktestRunOverview]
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
    strategy_id: str | Unset = UNSET,
    name: str | Unset = UNSET,
    outcome: GetBacktestsOverviewOutcome | Unset = UNSET,
    sort: GetBacktestsOverviewSort | Unset = GetBacktestsOverviewSort.LATEST,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreUsecasesBacktestRunOverview]
]:
    """List Every Backtest

     The backtests of your account in one line each: the period, the main figures and a small curve. The
    backtests of a deleted strategy are left out.

    Args:
        strategy_id (str | Unset):
        name (str | Unset):
        outcome (GetBacktestsOverviewOutcome | Unset):
        sort (GetBacktestsOverviewSort | Unset):  Default: GetBacktestsOverviewSort.LATEST.
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreUsecasesBacktestRunOverview]]
    """

    kwargs = _get_kwargs(
        strategy_id=strategy_id,
        name=name,
        outcome=outcome,
        sort=sort,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    strategy_id: str | Unset = UNSET,
    name: str | Unset = UNSET,
    outcome: GetBacktestsOverviewOutcome | Unset = UNSET,
    sort: GetBacktestsOverviewSort | Unset = GetBacktestsOverviewSort.LATEST,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreUsecasesBacktestRunOverview]
    | None
):
    """List Every Backtest

     The backtests of your account in one line each: the period, the main figures and a small curve. The
    backtests of a deleted strategy are left out.

    Args:
        strategy_id (str | Unset):
        name (str | Unset):
        outcome (GetBacktestsOverviewOutcome | Unset):
        sort (GetBacktestsOverviewSort | Unset):  Default: GetBacktestsOverviewSort.LATEST.
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreUsecasesBacktestRunOverview]
    """

    return sync_detailed(
        client=client,
        strategy_id=strategy_id,
        name=name,
        outcome=outcome,
        sort=sort,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    strategy_id: str | Unset = UNSET,
    name: str | Unset = UNSET,
    outcome: GetBacktestsOverviewOutcome | Unset = UNSET,
    sort: GetBacktestsOverviewSort | Unset = GetBacktestsOverviewSort.LATEST,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreUsecasesBacktestRunOverview]
]:
    """List Every Backtest

     The backtests of your account in one line each: the period, the main figures and a small curve. The
    backtests of a deleted strategy are left out.

    Args:
        strategy_id (str | Unset):
        name (str | Unset):
        outcome (GetBacktestsOverviewOutcome | Unset):
        sort (GetBacktestsOverviewSort | Unset):  Default: GetBacktestsOverviewSort.LATEST.
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreUsecasesBacktestRunOverview]]
    """

    kwargs = _get_kwargs(
        strategy_id=strategy_id,
        name=name,
        outcome=outcome,
        sort=sort,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    strategy_id: str | Unset = UNSET,
    name: str | Unset = UNSET,
    outcome: GetBacktestsOverviewOutcome | Unset = UNSET,
    sort: GetBacktestsOverviewSort | Unset = GetBacktestsOverviewSort.LATEST,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | list[PulsightInternalCoreUsecasesBacktestRunOverview]
    | None
):
    """List Every Backtest

     The backtests of your account in one line each: the period, the main figures and a small curve. The
    backtests of a deleted strategy are left out.

    Args:
        strategy_id (str | Unset):
        name (str | Unset):
        outcome (GetBacktestsOverviewOutcome | Unset):
        sort (GetBacktestsOverviewSort | Unset):  Default: GetBacktestsOverviewSort.LATEST.
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | list[PulsightInternalCoreUsecasesBacktestRunOverview]
    """

    return (
        await asyncio_detailed(
            client=client,
            strategy_id=strategy_id,
            name=name,
            outcome=outcome,
            sort=sort,
            limit=limit,
            offset=offset,
        )
    ).parsed
