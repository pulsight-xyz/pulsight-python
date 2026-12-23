from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_legs_export_by_day_facts_by_dataset_dataset import (
    GetLegsExportByDayFactsByDatasetDataset,
)
from ...types import Response


def _get_kwargs(
    day: str,
    dataset: GetLegsExportByDayFactsByDatasetDataset,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/legs/export/{day}/facts/{dataset}".format(
            day=quote(str(day), safe=""),
            dataset=quote(str(dataset), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | None:
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    day: str,
    dataset: GetLegsExportByDayFactsByDatasetDataset,
    *,
    client: AuthenticatedClient,
) -> Response[Any]:
    """Download one token facts file of a day

     Downloads one token facts file of a UTC day, as Parquet, for the tokens traded that day. The
    catalog's `facts` lists the files, and new ones can be added. The columns of each are described at
    https://pulsight.xyz/docs/legs-export. A request refused before the download starts (400, 403, 429)
    is not charged, and a file Pulsight fails to deliver is refunded.

    Args:
        day (str):
        dataset (GetLegsExportByDayFactsByDatasetDataset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        day=day,
        dataset=dataset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    day: str,
    dataset: GetLegsExportByDayFactsByDatasetDataset,
    *,
    client: AuthenticatedClient,
) -> Response[Any]:
    """Download one token facts file of a day

     Downloads one token facts file of a UTC day, as Parquet, for the tokens traded that day. The
    catalog's `facts` lists the files, and new ones can be added. The columns of each are described at
    https://pulsight.xyz/docs/legs-export. A request refused before the download starts (400, 403, 429)
    is not charged, and a file Pulsight fails to deliver is refunded.

    Args:
        day (str):
        dataset (GetLegsExportByDayFactsByDatasetDataset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        day=day,
        dataset=dataset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
