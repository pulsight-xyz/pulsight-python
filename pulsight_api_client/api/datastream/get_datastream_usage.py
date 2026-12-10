from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_ports_input_datastream_usage import (
    PulsightInternalCorePortsInputDatastreamUsage,
)
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/datastream/usage",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCorePortsInputDatastreamUsage
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCorePortsInputDatastreamUsage.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 401:
        response_401 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_401

    if response.status_code == 403:
        response_403 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_403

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
    | PulsightInternalCorePortsInputDatastreamUsage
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
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCorePortsInputDatastreamUsage
]:
    """Get Datastream usage

     The calling account's Datastream usage in the current UTC month: each room class's bytes, weighted
    bytes and multiplier in force now, their weighted total, the month's debited and shadow credits, the
    plan's monthly data cap and what is left of it, the metering mode, and the streams open now against
    the plan's cap. Read with a session or an api token carrying the stream:read scope, for the caller's
    own account only. Costs no credits.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCorePortsInputDatastreamUsage]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCorePortsInputDatastreamUsage
    | None
):
    """Get Datastream usage

     The calling account's Datastream usage in the current UTC month: each room class's bytes, weighted
    bytes and multiplier in force now, their weighted total, the month's debited and shadow credits, the
    plan's monthly data cap and what is left of it, the metering mode, and the streams open now against
    the plan's cap. Read with a session or an api token carrying the stream:read scope, for the caller's
    own account only. Costs no credits.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCorePortsInputDatastreamUsage
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCorePortsInputDatastreamUsage
]:
    """Get Datastream usage

     The calling account's Datastream usage in the current UTC month: each room class's bytes, weighted
    bytes and multiplier in force now, their weighted total, the month's debited and shadow credits, the
    plan's monthly data cap and what is left of it, the metering mode, and the streams open now against
    the plan's cap. Read with a session or an api token carrying the stream:read scope, for the caller's
    own account only. Costs no credits.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCorePortsInputDatastreamUsage]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCorePortsInputDatastreamUsage
    | None
):
    """Get Datastream usage

     The calling account's Datastream usage in the current UTC month: each room class's bytes, weighted
    bytes and multiplier in force now, their weighted total, the month's debited and shadow credits, the
    plan's monthly data cap and what is left of it, the metering mode, and the streams open now against
    the plan's cap. Read with a session or an api token carrying the stream:read scope, for the caller's
    own account only. Costs no credits.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCorePortsInputDatastreamUsage
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
