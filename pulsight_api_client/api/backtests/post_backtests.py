from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.internal_adapters_primary_http_handler_backtest_submit_error_response import (
    InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse,
)
from ...models.pulsight_internal_core_usecases_backtest_backtest_record import (
    PulsightInternalCoreUsecasesBacktestBacktestRecord,
)
from ...models.pulsight_internal_core_usecases_backtest_backtest_request import (
    PulsightInternalCoreUsecasesBacktestBacktestRequest,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PulsightInternalCoreUsecasesBacktestBacktestRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/backtests",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse
    | PulsightInternalCoreUsecasesBacktestBacktestRecord
    | None
):
    if response.status_code == 202:
        response_202 = PulsightInternalCoreUsecasesBacktestBacktestRecord.from_dict(
            response.json()
        )

        return response_202

    if response.status_code == 400:
        response_400 = (
            InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse.from_dict(
                response.json()
            )
        )

        return response_400

    if response.status_code == 402:
        response_402 = (
            InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse.from_dict(
                response.json()
            )
        )

        return response_402

    if response.status_code == 404:
        response_404 = (
            InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse.from_dict(
                response.json()
            )
        )

        return response_404

    if response.status_code == 429:
        response_429 = (
            InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse.from_dict(
                response.json()
            )
        )

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse
    | PulsightInternalCoreUsecasesBacktestBacktestRecord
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
    body: PulsightInternalCoreUsecasesBacktestBacktestRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse
    | PulsightInternalCoreUsecasesBacktestBacktestRecord
]:
    """Submit Backtest

    Args:
        idempotency_key (str | Unset):
        body (PulsightInternalCoreUsecasesBacktestBacktestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse | PulsightInternalCoreUsecasesBacktestBacktestRecord]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PulsightInternalCoreUsecasesBacktestBacktestRequest,
    idempotency_key: str | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse
    | PulsightInternalCoreUsecasesBacktestBacktestRecord
    | None
):
    """Submit Backtest

    Args:
        idempotency_key (str | Unset):
        body (PulsightInternalCoreUsecasesBacktestBacktestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse | PulsightInternalCoreUsecasesBacktestBacktestRecord
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PulsightInternalCoreUsecasesBacktestBacktestRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse
    | PulsightInternalCoreUsecasesBacktestBacktestRecord
]:
    """Submit Backtest

    Args:
        idempotency_key (str | Unset):
        body (PulsightInternalCoreUsecasesBacktestBacktestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse | PulsightInternalCoreUsecasesBacktestBacktestRecord]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PulsightInternalCoreUsecasesBacktestBacktestRequest,
    idempotency_key: str | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse
    | PulsightInternalCoreUsecasesBacktestBacktestRecord
    | None
):
    """Submit Backtest

    Args:
        idempotency_key (str | Unset):
        body (PulsightInternalCoreUsecasesBacktestBacktestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse | PulsightInternalCoreUsecasesBacktestBacktestRecord
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
