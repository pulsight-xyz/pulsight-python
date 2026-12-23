from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_period import (
    PulsightInternalCoreDomainPerpsPeriod,
)
from ..models.pulsight_internal_core_domain_perps_tag import (
    PulsightInternalCoreDomainPerpsTag,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_figures import (
        PulsightInternalCoreDomainPerpsFigures,
    )
    from ..models.pulsight_internal_core_domain_perps_held import (
        PulsightInternalCoreDomainPerpsHeld,
    )
    from ..models.pulsight_internal_core_domain_perps_held_position import (
        PulsightInternalCoreDomainPerpsHeldPosition,
    )
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )
    from ..models.pulsight_internal_core_domain_perps_quotes import (
        PulsightInternalCoreDomainPerpsQuotes,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsBoardRow")


@_attrs_define
class PulsightInternalCoreDomainPerpsBoardRow:
    """
    Attributes:
        active_days (int | Unset): How many days had a trade.
        best (None | PulsightInternalCoreDomainPerpsMoney | Unset):
        cancels (int | Unset):
        closed (int | Unset):
        daily_net (list[PulsightInternalCoreDomainPerpsMoney] | Unset): The net PnL of each of the last seven UTC days,
            today last.
        drawdown (PulsightInternalCoreDomainPerpsMoney | Unset):
        drawdown_share (float | None | Unset):
        expiries (int | Unset):
        extra_periods (list[PulsightInternalCoreDomainPerpsFigures] | Unset): The same figures over the other periods
            asked for, the shortest first. A period
            without a trade is left out.
        fees (PulsightInternalCoreDomainPerpsMoney | Unset):
        fills (int | Unset):
        funding (PulsightInternalCoreDomainPerpsMoney | Unset):
        held (PulsightInternalCoreDomainPerpsHeld | Unset):
        label (str | Unset):
        label_type (str | Unset):
        largest_position_usd (int | Unset):
        last_active_at (None | str | Unset):
        liquidated_usd (int | Unset):
        liquidation_result (PulsightInternalCoreDomainPerpsMoney | Unset):
        liquidations (int | Unset):
        long_net (PulsightInternalCoreDomainPerpsMoney | Unset):
        long_volume_usd (int | Unset):
        loss (PulsightInternalCoreDomainPerpsMoney | Unset):
        maker_volume_usd (int | Unset):
        margin_usd (int | Unset): The most margin each account held while its positions were open, added up.
        markets (int | Unset):
        median_hold_seconds (float | None | Unset): How long the median closed position was held.
        median_leverage (float | None | Unset): The median of the highest leverage of each closed position.
        net (PulsightInternalCoreDomainPerpsMoney | Unset):
        opened (int | Unset):
        orders (int | Unset):
        peak_leverage (float | None | Unset):
        period (PulsightInternalCoreDomainPerpsPeriod | Unset):
        positions (list[PulsightInternalCoreDomainPerpsHeldPosition] | Unset): Up to four positions open now, the
            largest first. Those on the market and the side asked
            for come before the others.
        profit (PulsightInternalCoreDomainPerpsMoney | Unset):
        profit_factor (float | None | Unset):
        profit_factor_sol (float | None | Unset):
        quotes (None | PulsightInternalCoreDomainPerpsQuotes | Unset): How a market maker quotes. Null for everyone
            else.
        rank (int | Unset):
        realized (PulsightInternalCoreDomainPerpsMoney | Unset):
        return_ (float | None | Unset): `net` over `margin_usd`, in dollars. Null when the margin of an account is not
            known.
        short_net (PulsightInternalCoreDomainPerpsMoney | Unset):
        short_volume_usd (int | Unset):
        stops (int | Unset):
        tags (list[PulsightInternalCoreDomainPerpsTag] | Unset):
        take_profits (int | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        volume (PulsightInternalCoreDomainPerpsMoney | Unset):
        wallet_address (str | Unset):
        win_rate (float | None | Unset):
        win_rate_sol (float | None | Unset):
        won (int | Unset): Closed positions with a result above zero in dollars.
        won_sol (int | Unset): The same count, judged in SOL.
        worst (None | PulsightInternalCoreDomainPerpsMoney | Unset):
    """

    active_days: int | Unset = UNSET
    best: None | PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    cancels: int | Unset = UNSET
    closed: int | Unset = UNSET
    daily_net: list[PulsightInternalCoreDomainPerpsMoney] | Unset = UNSET
    drawdown: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    drawdown_share: float | None | Unset = UNSET
    expiries: int | Unset = UNSET
    extra_periods: list[PulsightInternalCoreDomainPerpsFigures] | Unset = UNSET
    fees: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    fills: int | Unset = UNSET
    funding: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    held: PulsightInternalCoreDomainPerpsHeld | Unset = UNSET
    label: str | Unset = UNSET
    label_type: str | Unset = UNSET
    largest_position_usd: int | Unset = UNSET
    last_active_at: None | str | Unset = UNSET
    liquidated_usd: int | Unset = UNSET
    liquidation_result: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    liquidations: int | Unset = UNSET
    long_net: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    long_volume_usd: int | Unset = UNSET
    loss: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    maker_volume_usd: int | Unset = UNSET
    margin_usd: int | Unset = UNSET
    markets: int | Unset = UNSET
    median_hold_seconds: float | None | Unset = UNSET
    median_leverage: float | None | Unset = UNSET
    net: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    opened: int | Unset = UNSET
    orders: int | Unset = UNSET
    peak_leverage: float | None | Unset = UNSET
    period: PulsightInternalCoreDomainPerpsPeriod | Unset = UNSET
    positions: list[PulsightInternalCoreDomainPerpsHeldPosition] | Unset = UNSET
    profit: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    profit_factor: float | None | Unset = UNSET
    profit_factor_sol: float | None | Unset = UNSET
    quotes: None | PulsightInternalCoreDomainPerpsQuotes | Unset = UNSET
    rank: int | Unset = UNSET
    realized: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    return_: float | None | Unset = UNSET
    short_net: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    short_volume_usd: int | Unset = UNSET
    stops: int | Unset = UNSET
    tags: list[PulsightInternalCoreDomainPerpsTag] | Unset = UNSET
    take_profits: int | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    volume: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    wallet_address: str | Unset = UNSET
    win_rate: float | None | Unset = UNSET
    win_rate_sol: float | None | Unset = UNSET
    won: int | Unset = UNSET
    won_sol: int | Unset = UNSET
    worst: None | PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )
        from ..models.pulsight_internal_core_domain_perps_quotes import (
            PulsightInternalCoreDomainPerpsQuotes,
        )

        active_days = self.active_days

        best: dict[str, Any] | None | Unset
        if isinstance(self.best, Unset):
            best = UNSET
        elif isinstance(self.best, PulsightInternalCoreDomainPerpsMoney):
            best = self.best.to_dict()
        else:
            best = self.best

        cancels = self.cancels

        closed = self.closed

        daily_net: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.daily_net, Unset):
            daily_net = []
            for daily_net_item_data in self.daily_net:
                daily_net_item = daily_net_item_data.to_dict()
                daily_net.append(daily_net_item)

        drawdown: dict[str, Any] | Unset = UNSET
        if not isinstance(self.drawdown, Unset):
            drawdown = self.drawdown.to_dict()

        drawdown_share: float | None | Unset
        if isinstance(self.drawdown_share, Unset):
            drawdown_share = UNSET
        else:
            drawdown_share = self.drawdown_share

        expiries = self.expiries

        extra_periods: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.extra_periods, Unset):
            extra_periods = []
            for extra_periods_item_data in self.extra_periods:
                extra_periods_item = extra_periods_item_data.to_dict()
                extra_periods.append(extra_periods_item)

        fees: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fees, Unset):
            fees = self.fees.to_dict()

        fills = self.fills

        funding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.funding, Unset):
            funding = self.funding.to_dict()

        held: dict[str, Any] | Unset = UNSET
        if not isinstance(self.held, Unset):
            held = self.held.to_dict()

        label = self.label

        label_type = self.label_type

        largest_position_usd = self.largest_position_usd

        last_active_at: None | str | Unset
        if isinstance(self.last_active_at, Unset):
            last_active_at = UNSET
        else:
            last_active_at = self.last_active_at

        liquidated_usd = self.liquidated_usd

        liquidation_result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.liquidation_result, Unset):
            liquidation_result = self.liquidation_result.to_dict()

        liquidations = self.liquidations

        long_net: dict[str, Any] | Unset = UNSET
        if not isinstance(self.long_net, Unset):
            long_net = self.long_net.to_dict()

        long_volume_usd = self.long_volume_usd

        loss: dict[str, Any] | Unset = UNSET
        if not isinstance(self.loss, Unset):
            loss = self.loss.to_dict()

        maker_volume_usd = self.maker_volume_usd

        margin_usd = self.margin_usd

        markets = self.markets

        median_hold_seconds: float | None | Unset
        if isinstance(self.median_hold_seconds, Unset):
            median_hold_seconds = UNSET
        else:
            median_hold_seconds = self.median_hold_seconds

        median_leverage: float | None | Unset
        if isinstance(self.median_leverage, Unset):
            median_leverage = UNSET
        else:
            median_leverage = self.median_leverage

        net: dict[str, Any] | Unset = UNSET
        if not isinstance(self.net, Unset):
            net = self.net.to_dict()

        opened = self.opened

        orders = self.orders

        peak_leverage: float | None | Unset
        if isinstance(self.peak_leverage, Unset):
            peak_leverage = UNSET
        else:
            peak_leverage = self.peak_leverage

        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.value

        positions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.positions, Unset):
            positions = []
            for positions_item_data in self.positions:
                positions_item = positions_item_data.to_dict()
                positions.append(positions_item)

        profit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.profit, Unset):
            profit = self.profit.to_dict()

        profit_factor: float | None | Unset
        if isinstance(self.profit_factor, Unset):
            profit_factor = UNSET
        else:
            profit_factor = self.profit_factor

        profit_factor_sol: float | None | Unset
        if isinstance(self.profit_factor_sol, Unset):
            profit_factor_sol = UNSET
        else:
            profit_factor_sol = self.profit_factor_sol

        quotes: dict[str, Any] | None | Unset
        if isinstance(self.quotes, Unset):
            quotes = UNSET
        elif isinstance(self.quotes, PulsightInternalCoreDomainPerpsQuotes):
            quotes = self.quotes.to_dict()
        else:
            quotes = self.quotes

        rank = self.rank

        realized: dict[str, Any] | Unset = UNSET
        if not isinstance(self.realized, Unset):
            realized = self.realized.to_dict()

        return_: float | None | Unset
        if isinstance(self.return_, Unset):
            return_ = UNSET
        else:
            return_ = self.return_

        short_net: dict[str, Any] | Unset = UNSET
        if not isinstance(self.short_net, Unset):
            short_net = self.short_net.to_dict()

        short_volume_usd = self.short_volume_usd

        stops = self.stops

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = []
            for tags_item_data in self.tags:
                tags_item = tags_item_data.value
                tags.append(tags_item)

        take_profits = self.take_profits

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        volume: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume, Unset):
            volume = self.volume.to_dict()

        wallet_address = self.wallet_address

        win_rate: float | None | Unset
        if isinstance(self.win_rate, Unset):
            win_rate = UNSET
        else:
            win_rate = self.win_rate

        win_rate_sol: float | None | Unset
        if isinstance(self.win_rate_sol, Unset):
            win_rate_sol = UNSET
        else:
            win_rate_sol = self.win_rate_sol

        won = self.won

        won_sol = self.won_sol

        worst: dict[str, Any] | None | Unset
        if isinstance(self.worst, Unset):
            worst = UNSET
        elif isinstance(self.worst, PulsightInternalCoreDomainPerpsMoney):
            worst = self.worst.to_dict()
        else:
            worst = self.worst

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active_days is not UNSET:
            field_dict["active_days"] = active_days
        if best is not UNSET:
            field_dict["best"] = best
        if cancels is not UNSET:
            field_dict["cancels"] = cancels
        if closed is not UNSET:
            field_dict["closed"] = closed
        if daily_net is not UNSET:
            field_dict["daily_net"] = daily_net
        if drawdown is not UNSET:
            field_dict["drawdown"] = drawdown
        if drawdown_share is not UNSET:
            field_dict["drawdown_share"] = drawdown_share
        if expiries is not UNSET:
            field_dict["expiries"] = expiries
        if extra_periods is not UNSET:
            field_dict["extra_periods"] = extra_periods
        if fees is not UNSET:
            field_dict["fees"] = fees
        if fills is not UNSET:
            field_dict["fills"] = fills
        if funding is not UNSET:
            field_dict["funding"] = funding
        if held is not UNSET:
            field_dict["held"] = held
        if label is not UNSET:
            field_dict["label"] = label
        if label_type is not UNSET:
            field_dict["label_type"] = label_type
        if largest_position_usd is not UNSET:
            field_dict["largest_position_usd"] = largest_position_usd
        if last_active_at is not UNSET:
            field_dict["last_active_at"] = last_active_at
        if liquidated_usd is not UNSET:
            field_dict["liquidated_usd"] = liquidated_usd
        if liquidation_result is not UNSET:
            field_dict["liquidation_result"] = liquidation_result
        if liquidations is not UNSET:
            field_dict["liquidations"] = liquidations
        if long_net is not UNSET:
            field_dict["long_net"] = long_net
        if long_volume_usd is not UNSET:
            field_dict["long_volume_usd"] = long_volume_usd
        if loss is not UNSET:
            field_dict["loss"] = loss
        if maker_volume_usd is not UNSET:
            field_dict["maker_volume_usd"] = maker_volume_usd
        if margin_usd is not UNSET:
            field_dict["margin_usd"] = margin_usd
        if markets is not UNSET:
            field_dict["markets"] = markets
        if median_hold_seconds is not UNSET:
            field_dict["median_hold_seconds"] = median_hold_seconds
        if median_leverage is not UNSET:
            field_dict["median_leverage"] = median_leverage
        if net is not UNSET:
            field_dict["net"] = net
        if opened is not UNSET:
            field_dict["opened"] = opened
        if orders is not UNSET:
            field_dict["orders"] = orders
        if peak_leverage is not UNSET:
            field_dict["peak_leverage"] = peak_leverage
        if period is not UNSET:
            field_dict["period"] = period
        if positions is not UNSET:
            field_dict["positions"] = positions
        if profit is not UNSET:
            field_dict["profit"] = profit
        if profit_factor is not UNSET:
            field_dict["profit_factor"] = profit_factor
        if profit_factor_sol is not UNSET:
            field_dict["profit_factor_sol"] = profit_factor_sol
        if quotes is not UNSET:
            field_dict["quotes"] = quotes
        if rank is not UNSET:
            field_dict["rank"] = rank
        if realized is not UNSET:
            field_dict["realized"] = realized
        if return_ is not UNSET:
            field_dict["return"] = return_
        if short_net is not UNSET:
            field_dict["short_net"] = short_net
        if short_volume_usd is not UNSET:
            field_dict["short_volume_usd"] = short_volume_usd
        if stops is not UNSET:
            field_dict["stops"] = stops
        if tags is not UNSET:
            field_dict["tags"] = tags
        if take_profits is not UNSET:
            field_dict["take_profits"] = take_profits
        if venue is not UNSET:
            field_dict["venue"] = venue
        if volume is not UNSET:
            field_dict["volume"] = volume
        if wallet_address is not UNSET:
            field_dict["wallet_address"] = wallet_address
        if win_rate is not UNSET:
            field_dict["win_rate"] = win_rate
        if win_rate_sol is not UNSET:
            field_dict["win_rate_sol"] = win_rate_sol
        if won is not UNSET:
            field_dict["won"] = won
        if won_sol is not UNSET:
            field_dict["won_sol"] = won_sol
        if worst is not UNSET:
            field_dict["worst"] = worst

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_figures import (
            PulsightInternalCoreDomainPerpsFigures,
        )
        from ..models.pulsight_internal_core_domain_perps_held import (
            PulsightInternalCoreDomainPerpsHeld,
        )
        from ..models.pulsight_internal_core_domain_perps_held_position import (
            PulsightInternalCoreDomainPerpsHeldPosition,
        )
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )
        from ..models.pulsight_internal_core_domain_perps_quotes import (
            PulsightInternalCoreDomainPerpsQuotes,
        )

        d = dict(src_dict)
        active_days = d.pop("active_days", UNSET)

        def _parse_best(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsMoney | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                best_type_1 = PulsightInternalCoreDomainPerpsMoney.from_dict(data)

                return best_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PulsightInternalCoreDomainPerpsMoney | Unset, data)

        best = _parse_best(d.pop("best", UNSET))

        cancels = d.pop("cancels", UNSET)

        closed = d.pop("closed", UNSET)

        _daily_net = d.pop("daily_net", UNSET)
        daily_net: list[PulsightInternalCoreDomainPerpsMoney] | Unset = UNSET
        if _daily_net is not UNSET:
            daily_net = []
            for daily_net_item_data in _daily_net:
                daily_net_item = PulsightInternalCoreDomainPerpsMoney.from_dict(
                    daily_net_item_data
                )

                daily_net.append(daily_net_item)

        _drawdown = d.pop("drawdown", UNSET)
        drawdown: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_drawdown, Unset):
            drawdown = UNSET
        else:
            drawdown = PulsightInternalCoreDomainPerpsMoney.from_dict(_drawdown)

        def _parse_drawdown_share(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        drawdown_share = _parse_drawdown_share(d.pop("drawdown_share", UNSET))

        expiries = d.pop("expiries", UNSET)

        _extra_periods = d.pop("extra_periods", UNSET)
        extra_periods: list[PulsightInternalCoreDomainPerpsFigures] | Unset = UNSET
        if _extra_periods is not UNSET:
            extra_periods = []
            for extra_periods_item_data in _extra_periods:
                extra_periods_item = PulsightInternalCoreDomainPerpsFigures.from_dict(
                    extra_periods_item_data
                )

                extra_periods.append(extra_periods_item)

        _fees = d.pop("fees", UNSET)
        fees: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_fees, Unset):
            fees = UNSET
        else:
            fees = PulsightInternalCoreDomainPerpsMoney.from_dict(_fees)

        fills = d.pop("fills", UNSET)

        _funding = d.pop("funding", UNSET)
        funding: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_funding, Unset):
            funding = UNSET
        else:
            funding = PulsightInternalCoreDomainPerpsMoney.from_dict(_funding)

        _held = d.pop("held", UNSET)
        held: PulsightInternalCoreDomainPerpsHeld | Unset
        if isinstance(_held, Unset):
            held = UNSET
        else:
            held = PulsightInternalCoreDomainPerpsHeld.from_dict(_held)

        label = d.pop("label", UNSET)

        label_type = d.pop("label_type", UNSET)

        largest_position_usd = d.pop("largest_position_usd", UNSET)

        def _parse_last_active_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_active_at = _parse_last_active_at(d.pop("last_active_at", UNSET))

        liquidated_usd = d.pop("liquidated_usd", UNSET)

        _liquidation_result = d.pop("liquidation_result", UNSET)
        liquidation_result: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_liquidation_result, Unset):
            liquidation_result = UNSET
        else:
            liquidation_result = PulsightInternalCoreDomainPerpsMoney.from_dict(
                _liquidation_result
            )

        liquidations = d.pop("liquidations", UNSET)

        _long_net = d.pop("long_net", UNSET)
        long_net: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_long_net, Unset):
            long_net = UNSET
        else:
            long_net = PulsightInternalCoreDomainPerpsMoney.from_dict(_long_net)

        long_volume_usd = d.pop("long_volume_usd", UNSET)

        _loss = d.pop("loss", UNSET)
        loss: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_loss, Unset):
            loss = UNSET
        else:
            loss = PulsightInternalCoreDomainPerpsMoney.from_dict(_loss)

        maker_volume_usd = d.pop("maker_volume_usd", UNSET)

        margin_usd = d.pop("margin_usd", UNSET)

        markets = d.pop("markets", UNSET)

        def _parse_median_hold_seconds(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        median_hold_seconds = _parse_median_hold_seconds(
            d.pop("median_hold_seconds", UNSET)
        )

        def _parse_median_leverage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        median_leverage = _parse_median_leverage(d.pop("median_leverage", UNSET))

        _net = d.pop("net", UNSET)
        net: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_net, Unset):
            net = UNSET
        else:
            net = PulsightInternalCoreDomainPerpsMoney.from_dict(_net)

        opened = d.pop("opened", UNSET)

        orders = d.pop("orders", UNSET)

        def _parse_peak_leverage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        peak_leverage = _parse_peak_leverage(d.pop("peak_leverage", UNSET))

        _period = d.pop("period", UNSET)
        period: PulsightInternalCoreDomainPerpsPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = PulsightInternalCoreDomainPerpsPeriod(_period)

        _positions = d.pop("positions", UNSET)
        positions: list[PulsightInternalCoreDomainPerpsHeldPosition] | Unset = UNSET
        if _positions is not UNSET:
            positions = []
            for positions_item_data in _positions:
                positions_item = PulsightInternalCoreDomainPerpsHeldPosition.from_dict(
                    positions_item_data
                )

                positions.append(positions_item)

        _profit = d.pop("profit", UNSET)
        profit: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_profit, Unset):
            profit = UNSET
        else:
            profit = PulsightInternalCoreDomainPerpsMoney.from_dict(_profit)

        def _parse_profit_factor(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        profit_factor = _parse_profit_factor(d.pop("profit_factor", UNSET))

        def _parse_profit_factor_sol(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        profit_factor_sol = _parse_profit_factor_sol(d.pop("profit_factor_sol", UNSET))

        def _parse_quotes(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsQuotes | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                quotes_type_1 = PulsightInternalCoreDomainPerpsQuotes.from_dict(data)

                return quotes_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PulsightInternalCoreDomainPerpsQuotes | Unset, data)

        quotes = _parse_quotes(d.pop("quotes", UNSET))

        rank = d.pop("rank", UNSET)

        _realized = d.pop("realized", UNSET)
        realized: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_realized, Unset):
            realized = UNSET
        else:
            realized = PulsightInternalCoreDomainPerpsMoney.from_dict(_realized)

        def _parse_return_(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        return_ = _parse_return_(d.pop("return", UNSET))

        _short_net = d.pop("short_net", UNSET)
        short_net: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_short_net, Unset):
            short_net = UNSET
        else:
            short_net = PulsightInternalCoreDomainPerpsMoney.from_dict(_short_net)

        short_volume_usd = d.pop("short_volume_usd", UNSET)

        stops = d.pop("stops", UNSET)

        _tags = d.pop("tags", UNSET)
        tags: list[PulsightInternalCoreDomainPerpsTag] | Unset = UNSET
        if _tags is not UNSET:
            tags = []
            for tags_item_data in _tags:
                tags_item = PulsightInternalCoreDomainPerpsTag(tags_item_data)

                tags.append(tags_item)

        take_profits = d.pop("take_profits", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        _volume = d.pop("volume", UNSET)
        volume: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_volume, Unset):
            volume = UNSET
        else:
            volume = PulsightInternalCoreDomainPerpsMoney.from_dict(_volume)

        wallet_address = d.pop("wallet_address", UNSET)

        def _parse_win_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        win_rate = _parse_win_rate(d.pop("win_rate", UNSET))

        def _parse_win_rate_sol(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        win_rate_sol = _parse_win_rate_sol(d.pop("win_rate_sol", UNSET))

        won = d.pop("won", UNSET)

        won_sol = d.pop("won_sol", UNSET)

        def _parse_worst(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsMoney | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                worst_type_1 = PulsightInternalCoreDomainPerpsMoney.from_dict(data)

                return worst_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PulsightInternalCoreDomainPerpsMoney | Unset, data)

        worst = _parse_worst(d.pop("worst", UNSET))

        pulsight_internal_core_domain_perps_board_row = cls(
            active_days=active_days,
            best=best,
            cancels=cancels,
            closed=closed,
            daily_net=daily_net,
            drawdown=drawdown,
            drawdown_share=drawdown_share,
            expiries=expiries,
            extra_periods=extra_periods,
            fees=fees,
            fills=fills,
            funding=funding,
            held=held,
            label=label,
            label_type=label_type,
            largest_position_usd=largest_position_usd,
            last_active_at=last_active_at,
            liquidated_usd=liquidated_usd,
            liquidation_result=liquidation_result,
            liquidations=liquidations,
            long_net=long_net,
            long_volume_usd=long_volume_usd,
            loss=loss,
            maker_volume_usd=maker_volume_usd,
            margin_usd=margin_usd,
            markets=markets,
            median_hold_seconds=median_hold_seconds,
            median_leverage=median_leverage,
            net=net,
            opened=opened,
            orders=orders,
            peak_leverage=peak_leverage,
            period=period,
            positions=positions,
            profit=profit,
            profit_factor=profit_factor,
            profit_factor_sol=profit_factor_sol,
            quotes=quotes,
            rank=rank,
            realized=realized,
            return_=return_,
            short_net=short_net,
            short_volume_usd=short_volume_usd,
            stops=stops,
            tags=tags,
            take_profits=take_profits,
            venue=venue,
            volume=volume,
            wallet_address=wallet_address,
            win_rate=win_rate,
            win_rate_sol=win_rate_sol,
            won=won,
            won_sol=won_sol,
            worst=worst,
        )

        pulsight_internal_core_domain_perps_board_row.additional_properties = d
        return pulsight_internal_core_domain_perps_board_row

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
