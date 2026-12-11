from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_tokenview_filter import (
    PulsightInternalCoreDomainTokenviewFilter,
)
from ...models.pulsight_internal_core_ports_input_token_filter_create_request import (
    PulsightInternalCorePortsInputTokenFilterCreateRequest,
)
from ...types import Response


def _get_kwargs(
    *,
    body: PulsightInternalCorePortsInputTokenFilterCreateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/token-filters/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainTokenviewFilter
    | None
):
    if response.status_code == 201:
        response_201 = PulsightInternalCoreDomainTokenviewFilter.from_dict(
            response.json()
        )

        return response_201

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
    | PulsightInternalCoreDomainTokenviewFilter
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
    body: PulsightInternalCorePortsInputTokenFilterCreateRequest,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainTokenviewFilter
]:
    """Create Token Filter

     Creates a new Tokens-board filter preset for the authenticated user, on one surface: the listing or
    one pulse column. The plan's saved-filter cap and the single default are per surface.

    Args:
        body (PulsightInternalCorePortsInputTokenFilterCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainTokenviewFilter]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PulsightInternalCorePortsInputTokenFilterCreateRequest,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainTokenviewFilter
    | None
):
    """Create Token Filter

     Creates a new Tokens-board filter preset for the authenticated user, on one surface: the listing or
    one pulse column. The plan's saved-filter cap and the single default are per surface.

    Args:
        body (PulsightInternalCorePortsInputTokenFilterCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainTokenviewFilter
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PulsightInternalCorePortsInputTokenFilterCreateRequest,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainTokenviewFilter
]:
    """Create Token Filter

     Creates a new Tokens-board filter preset for the authenticated user, on one surface: the listing or
    one pulse column. The plan's saved-filter cap and the single default are per surface.

    Args:
        body (PulsightInternalCorePortsInputTokenFilterCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainTokenviewFilter]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PulsightInternalCorePortsInputTokenFilterCreateRequest,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainTokenviewFilter
    | None
):
    """Create Token Filter

     Creates a new Tokens-board filter preset for the authenticated user, on one surface: the listing or
    one pulse column. The plan's saved-filter cap and the single default are per surface.

    Args:
        body (PulsightInternalCorePortsInputTokenFilterCreateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainTokenviewFilter
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
