from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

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
    from ..models.pulsight_internal_core_domain_perps_pnl_day import (
        PulsightInternalCoreDomainPerpsPnlDay,
    )
    from ..models.pulsight_internal_core_domain_perps_pnl_point import (
        PulsightInternalCoreDomainPerpsPnlPoint,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsPnlSeries")


@_attrs_define
class PulsightInternalCoreDomainPerpsPnlSeries:
    """
    Attributes:
        days (list[PulsightInternalCoreDomainPerpsPnlDay] | Unset):
        period (PulsightInternalCoreDomainPerpsPeriod | Unset):
        points (list[PulsightInternalCoreDomainPerpsPnlPoint] | Unset):
        step (str | Unset): `hour` or `day`.
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    days: list[PulsightInternalCoreDomainPerpsPnlDay] | Unset = UNSET
    period: PulsightInternalCoreDomainPerpsPeriod | Unset = UNSET
    points: list[PulsightInternalCoreDomainPerpsPnlPoint] | Unset = UNSET
    step: str | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        days: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.days, Unset):
            days = []
            for days_item_data in self.days:
                days_item = days_item_data.to_dict()
                days.append(days_item)

        period: str | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.value

        points: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.points, Unset):
            points = []
            for points_item_data in self.points:
                points_item = points_item_data.to_dict()
                points.append(points_item)

        step = self.step

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if days is not UNSET:
            field_dict["days"] = days
        if period is not UNSET:
            field_dict["period"] = period
        if points is not UNSET:
            field_dict["points"] = points
        if step is not UNSET:
            field_dict["step"] = step
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_pnl_day import (
            PulsightInternalCoreDomainPerpsPnlDay,
        )
        from ..models.pulsight_internal_core_domain_perps_pnl_point import (
            PulsightInternalCoreDomainPerpsPnlPoint,
        )

        d = dict(src_dict)
        _days = d.pop("days", UNSET)
        days: list[PulsightInternalCoreDomainPerpsPnlDay] | Unset = UNSET
        if _days is not UNSET:
            days = []
            for days_item_data in _days:
                days_item = PulsightInternalCoreDomainPerpsPnlDay.from_dict(
                    days_item_data
                )

                days.append(days_item)

        _period = d.pop("period", UNSET)
        period: PulsightInternalCoreDomainPerpsPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = PulsightInternalCoreDomainPerpsPeriod(_period)

        _points = d.pop("points", UNSET)
        points: list[PulsightInternalCoreDomainPerpsPnlPoint] | Unset = UNSET
        if _points is not UNSET:
            points = []
            for points_item_data in _points:
                points_item = PulsightInternalCoreDomainPerpsPnlPoint.from_dict(
                    points_item_data
                )

                points.append(points_item)

        step = d.pop("step", UNSET)

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_pnl_series = cls(
            days=days,
            period=period,
            points=points,
            step=step,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_pnl_series.additional_properties = d
        return pulsight_internal_core_domain_perps_pnl_series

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
