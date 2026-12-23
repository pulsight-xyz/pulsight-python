from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_perps_markets_by_symbol_candles_interval import (
    GetPerpsMarketsBySymbolCandlesInterval,
)
from ...models.get_perps_markets_by_symbol_candles_price import (
    GetPerpsMarketsBySymbolCandlesPrice,
)
from ...models.get_perps_markets_by_symbol_candles_price_venue import (
    GetPerpsMarketsBySymbolCandlesPriceVenue,
)
from ...models.get_perps_markets_by_symbol_candles_venue import (
    GetPerpsMarketsBySymbolCandlesVenue,
)
from ...models.internal_adapters_primary_http_handler_error_response import (
    InternalAdaptersPrimaryHttpHandlerErrorResponse,
)
from ...models.pulsight_internal_core_domain_perps_candle_page import (
    PulsightInternalCoreDomainPerpsCandlePage,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    symbol: str,
    *,
    interval: GetPerpsMarketsBySymbolCandlesInterval
    | Unset = GetPerpsMarketsBySymbolCandlesInterval.VALUE_6,
    venue: GetPerpsMarketsBySymbolCandlesVenue | Unset = UNSET,
    price: GetPerpsMarketsBySymbolCandlesPrice
    | Unset = GetPerpsMarketsBySymbolCandlesPrice.MARK,
    price_venue: GetPerpsMarketsBySymbolCandlesPriceVenue | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_interval: str | Unset = UNSET
    if not isinstance(interval, Unset):
        json_interval = interval.value

    params["interval"] = json_interval

    json_venue: str | Unset = UNSET
    if not isinstance(venue, Unset):
        json_venue = venue.value

    params["venue"] = json_venue

    json_price: str | Unset = UNSET
    if not isinstance(price, Unset):
        json_price = price.value

    params["price"] = json_price

    json_price_venue: str | Unset = UNSET
    if not isinstance(price_venue, Unset):
        json_price_venue = price_venue.value

    params["price_venue"] = json_price_venue

    params["from"] = from_

    params["to"] = to

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/perps/markets/{symbol}/candles".format(
            symbol=quote(str(symbol), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsCandlePage
    | None
):
    if response.status_code == 200:
        response_200 = PulsightInternalCoreDomainPerpsCandlePage.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_400

    if response.status_code == 404:
        response_404 = InternalAdaptersPrimaryHttpHandlerErrorResponse.from_dict(
            response.json()
        )

        return response_404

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
    | PulsightInternalCoreDomainPerpsCandlePage
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    symbol: str,
    *,
    client: AuthenticatedClient,
    interval: GetPerpsMarketsBySymbolCandlesInterval
    | Unset = GetPerpsMarketsBySymbolCandlesInterval.VALUE_6,
    venue: GetPerpsMarketsBySymbolCandlesVenue | Unset = UNSET,
    price: GetPerpsMarketsBySymbolCandlesPrice
    | Unset = GetPerpsMarketsBySymbolCandlesPrice.MARK,
    price_venue: GetPerpsMarketsBySymbolCandlesPriceVenue | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsCandlePage
]:
    """Candles of a perps market

     Candles of a market, oldest first. The price is one venue's, named in `price_venue`: pass it back to
    keep a chart on that venue. The other figures add up every venue asked for. A `mark` or `index`
    candle opens at the last price before it, a `trade` candle at its first trade. An interval in which
    nothing happened has no candle. To page back, pass the oldest `time` as `to` until `at_start` is
    true.

    Args:
        symbol (str):
        interval (GetPerpsMarketsBySymbolCandlesInterval | Unset):  Default:
            GetPerpsMarketsBySymbolCandlesInterval.VALUE_6.
        venue (GetPerpsMarketsBySymbolCandlesVenue | Unset):
        price (GetPerpsMarketsBySymbolCandlesPrice | Unset):  Default:
            GetPerpsMarketsBySymbolCandlesPrice.MARK.
        price_venue (GetPerpsMarketsBySymbolCandlesPriceVenue | Unset):
        from_ (int | Unset):
        to (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsCandlePage]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        interval=interval,
        venue=venue,
        price=price,
        price_venue=price_venue,
        from_=from_,
        to=to,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    symbol: str,
    *,
    client: AuthenticatedClient,
    interval: GetPerpsMarketsBySymbolCandlesInterval
    | Unset = GetPerpsMarketsBySymbolCandlesInterval.VALUE_6,
    venue: GetPerpsMarketsBySymbolCandlesVenue | Unset = UNSET,
    price: GetPerpsMarketsBySymbolCandlesPrice
    | Unset = GetPerpsMarketsBySymbolCandlesPrice.MARK,
    price_venue: GetPerpsMarketsBySymbolCandlesPriceVenue | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsCandlePage
    | None
):
    """Candles of a perps market

     Candles of a market, oldest first. The price is one venue's, named in `price_venue`: pass it back to
    keep a chart on that venue. The other figures add up every venue asked for. A `mark` or `index`
    candle opens at the last price before it, a `trade` candle at its first trade. An interval in which
    nothing happened has no candle. To page back, pass the oldest `time` as `to` until `at_start` is
    true.

    Args:
        symbol (str):
        interval (GetPerpsMarketsBySymbolCandlesInterval | Unset):  Default:
            GetPerpsMarketsBySymbolCandlesInterval.VALUE_6.
        venue (GetPerpsMarketsBySymbolCandlesVenue | Unset):
        price (GetPerpsMarketsBySymbolCandlesPrice | Unset):  Default:
            GetPerpsMarketsBySymbolCandlesPrice.MARK.
        price_venue (GetPerpsMarketsBySymbolCandlesPriceVenue | Unset):
        from_ (int | Unset):
        to (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsCandlePage
    """

    return sync_detailed(
        symbol=symbol,
        client=client,
        interval=interval,
        venue=venue,
        price=price,
        price_venue=price_venue,
        from_=from_,
        to=to,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    symbol: str,
    *,
    client: AuthenticatedClient,
    interval: GetPerpsMarketsBySymbolCandlesInterval
    | Unset = GetPerpsMarketsBySymbolCandlesInterval.VALUE_6,
    venue: GetPerpsMarketsBySymbolCandlesVenue | Unset = UNSET,
    price: GetPerpsMarketsBySymbolCandlesPrice
    | Unset = GetPerpsMarketsBySymbolCandlesPrice.MARK,
    price_venue: GetPerpsMarketsBySymbolCandlesPriceVenue | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsCandlePage
]:
    """Candles of a perps market

     Candles of a market, oldest first. The price is one venue's, named in `price_venue`: pass it back to
    keep a chart on that venue. The other figures add up every venue asked for. A `mark` or `index`
    candle opens at the last price before it, a `trade` candle at its first trade. An interval in which
    nothing happened has no candle. To page back, pass the oldest `time` as `to` until `at_start` is
    true.

    Args:
        symbol (str):
        interval (GetPerpsMarketsBySymbolCandlesInterval | Unset):  Default:
            GetPerpsMarketsBySymbolCandlesInterval.VALUE_6.
        venue (GetPerpsMarketsBySymbolCandlesVenue | Unset):
        price (GetPerpsMarketsBySymbolCandlesPrice | Unset):  Default:
            GetPerpsMarketsBySymbolCandlesPrice.MARK.
        price_venue (GetPerpsMarketsBySymbolCandlesPriceVenue | Unset):
        from_ (int | Unset):
        to (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsCandlePage]
    """

    kwargs = _get_kwargs(
        symbol=symbol,
        interval=interval,
        venue=venue,
        price=price,
        price_venue=price_venue,
        from_=from_,
        to=to,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    symbol: str,
    *,
    client: AuthenticatedClient,
    interval: GetPerpsMarketsBySymbolCandlesInterval
    | Unset = GetPerpsMarketsBySymbolCandlesInterval.VALUE_6,
    venue: GetPerpsMarketsBySymbolCandlesVenue | Unset = UNSET,
    price: GetPerpsMarketsBySymbolCandlesPrice
    | Unset = GetPerpsMarketsBySymbolCandlesPrice.MARK,
    price_venue: GetPerpsMarketsBySymbolCandlesPriceVenue | Unset = UNSET,
    from_: int | Unset = UNSET,
    to: int | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> (
    InternalAdaptersPrimaryHttpHandlerErrorResponse
    | PulsightInternalCoreDomainPerpsCandlePage
    | None
):
    """Candles of a perps market

     Candles of a market, oldest first. The price is one venue's, named in `price_venue`: pass it back to
    keep a chart on that venue. The other figures add up every venue asked for. A `mark` or `index`
    candle opens at the last price before it, a `trade` candle at its first trade. An interval in which
    nothing happened has no candle. To page back, pass the oldest `time` as `to` until `at_start` is
    true.

    Args:
        symbol (str):
        interval (GetPerpsMarketsBySymbolCandlesInterval | Unset):  Default:
            GetPerpsMarketsBySymbolCandlesInterval.VALUE_6.
        venue (GetPerpsMarketsBySymbolCandlesVenue | Unset):
        price (GetPerpsMarketsBySymbolCandlesPrice | Unset):  Default:
            GetPerpsMarketsBySymbolCandlesPrice.MARK.
        price_venue (GetPerpsMarketsBySymbolCandlesPriceVenue | Unset):
        from_ (int | Unset):
        to (int | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InternalAdaptersPrimaryHttpHandlerErrorResponse | PulsightInternalCoreDomainPerpsCandlePage
    """

    return (
        await asyncio_detailed(
            symbol=symbol,
            client=client,
            interval=interval,
            venue=venue,
            price=price,
            price_venue=price_venue,
            from_=from_,
            to=to,
            limit=limit,
        )
    ).parsed
