from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_period import (
    PulsightInternalCoreDomainPerpsPeriod,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_extreme import (
        PulsightInternalCoreDomainPerpsExtreme,
    )
    from ..models.pulsight_internal_core_domain_perps_market_result import (
        PulsightInternalCoreDomainPerpsMarketResult,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsTraderMarkets")


@_attrs_define
class PulsightInternalCoreDomainPerpsTraderMarkets:
    """
    Attributes:
        best (None | PulsightInternalCoreDomainPerpsExtreme | Unset): The position closed over the period with the
            highest net result in dollars, and in
            `worst` the lowest. Null when none was closed.
        best_sol (None | PulsightInternalCoreDomainPerpsExtreme | Unset): The same two, counted in SOL.
        items (list[PulsightInternalCoreDomainPerpsMarketResult] | Unset):
        period (PulsightInternalCoreDomainPerpsPeriod | Unset):
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
        worst (None | PulsightInternalCoreDomainPerpsExtreme | Unset):
        worst_sol (None | PulsightInternalCoreDomainPerpsExtreme | Unset):
    """

    best: None | PulsightInternalCoreDomainPerpsExtreme | Unset = UNSET
    best_sol: None | PulsightInternalCoreDomainPerpsExtreme | Unset = UNSET
    items: list[PulsightInternalCoreDomainPerpsMarketResult] | Unset = UNSET
    period: PulsightInternalCoreDomainPerpsPeriod | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    worst: None | PulsightInternalCoreDomainPerpsExtreme | Unset = UNSET
    worst_sol: None | PulsightInternalCoreDomainPerpsExtreme | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.pulsight_internal_core_domain_perps_extreme import (
            PulsightInternalCoreDomainPerpsExtreme,
        )

        best: dict[str, Any] | None | Unset
        if isinstance(self.best, Unset):
            best = UNSET
        elif isinstance(self.best, PulsightInternalCoreDomainPerpsExtreme):
            best = self.best.to_dict()
        else:
            best = self.best

        best_sol: dict[str, Any] | None | Unset
        if isinstance(self.best_sol, Unset):
            best_sol = UNSET
        elif isinstance(self.best_sol, PulsightInternalCoreDomainPerpsExtreme):
            best_sol = self.best_sol.to_dict()
        else:
            best_sol = self.best_sol

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.value

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        worst: dict[str, Any] | None | Unset
        if isinstance(self.worst, Unset):
            worst = UNSET
        elif isinstance(self.worst, PulsightInternalCoreDomainPerpsExtreme):
            worst = self.worst.to_dict()
        else:
            worst = self.worst

        worst_sol: dict[str, Any] | None | Unset
        if isinstance(self.worst_sol, Unset):
            worst_sol = UNSET
        elif isinstance(self.worst_sol, PulsightInternalCoreDomainPerpsExtreme):
            worst_sol = self.worst_sol.to_dict()
        else:
            worst_sol = self.worst_sol

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if best is not UNSET:
            field_dict["best"] = best
        if best_sol is not UNSET:
            field_dict["best_sol"] = best_sol
        if items is not UNSET:
            field_dict["items"] = items
        if period is not UNSET:
            field_dict["period"] = period
        if venue is not UNSET:
            field_dict["venue"] = venue
        if worst is not UNSET:
            field_dict["worst"] = worst
        if worst_sol is not UNSET:
            field_dict["worst_sol"] = worst_sol

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_extreme import (
            PulsightInternalCoreDomainPerpsExtreme,
        )
        from ..models.pulsight_internal_core_domain_perps_market_result import (
            PulsightInternalCoreDomainPerpsMarketResult,
        )

        d = dict(src_dict)

        def _parse_best(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsExtreme | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                best_type_1 = PulsightInternalCoreDomainPerpsExtreme.from_dict(data)

                return best_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PulsightInternalCoreDomainPerpsExtreme | Unset, data)

        best = _parse_best(d.pop("best", UNSET))

        def _parse_best_sol(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsExtreme | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                best_sol_type_1 = PulsightInternalCoreDomainPerpsExtreme.from_dict(data)

                return best_sol_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PulsightInternalCoreDomainPerpsExtreme | Unset, data)

        best_sol = _parse_best_sol(d.pop("best_sol", UNSET))

        _items = d.pop("items", UNSET)
        items: list[PulsightInternalCoreDomainPerpsMarketResult] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = PulsightInternalCoreDomainPerpsMarketResult.from_dict(
                    items_item_data
                )

                items.append(items_item)

        _period = d.pop("period", UNSET)
        period: PulsightInternalCoreDomainPerpsPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = PulsightInternalCoreDomainPerpsPeriod(_period)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        def _parse_worst(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsExtreme | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                worst_type_1 = PulsightInternalCoreDomainPerpsExtreme.from_dict(data)

                return worst_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PulsightInternalCoreDomainPerpsExtreme | Unset, data)

        worst = _parse_worst(d.pop("worst", UNSET))

        def _parse_worst_sol(
            data: object,
        ) -> None | PulsightInternalCoreDomainPerpsExtreme | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                worst_sol_type_1 = PulsightInternalCoreDomainPerpsExtreme.from_dict(
                    data
                )

                return worst_sol_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PulsightInternalCoreDomainPerpsExtreme | Unset, data)

        worst_sol = _parse_worst_sol(d.pop("worst_sol", UNSET))

        pulsight_internal_core_domain_perps_trader_markets = cls(
            best=best,
            best_sol=best_sol,
            items=items,
            period=period,
            venue=venue,
            worst=worst,
            worst_sol=worst_sol,
        )

        pulsight_internal_core_domain_perps_trader_markets.additional_properties = d
        return pulsight_internal_core_domain_perps_trader_markets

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
