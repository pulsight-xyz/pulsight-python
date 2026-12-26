from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_usecases_backtest_perp_alert import (
        PulsightInternalCoreUsecasesBacktestPerpAlert,
    )
    from ..models.pulsight_internal_core_usecases_backtest_perp_decline import (
        PulsightInternalCoreUsecasesBacktestPerpDecline,
    )
    from ..models.pulsight_internal_core_usecases_backtest_perp_order import (
        PulsightInternalCoreUsecasesBacktestPerpOrder,
    )


T = TypeVar("T", bound="PulsightInternalCoreUsecasesBacktestPerpRows")


@_attrs_define
class PulsightInternalCoreUsecasesBacktestPerpRows:
    """
    Attributes:
        alerts (list[PulsightInternalCoreUsecasesBacktestPerpAlert] | Unset):
        declines (list[PulsightInternalCoreUsecasesBacktestPerpDecline] | Unset):
        orders (list[PulsightInternalCoreUsecasesBacktestPerpOrder] | Unset):
        truncated (bool | Unset): True when the run did more than these lists keep: 20,000 orders, 5,000 refusals and
            1,000
            alerts at most, the oldest ones.
    """

    alerts: list[PulsightInternalCoreUsecasesBacktestPerpAlert] | Unset = UNSET
    declines: list[PulsightInternalCoreUsecasesBacktestPerpDecline] | Unset = UNSET
    orders: list[PulsightInternalCoreUsecasesBacktestPerpOrder] | Unset = UNSET
    truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alerts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.alerts, Unset):
            alerts = []
            for alerts_item_data in self.alerts:
                alerts_item = alerts_item_data.to_dict()
                alerts.append(alerts_item)

        declines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.declines, Unset):
            declines = []
            for declines_item_data in self.declines:
                declines_item = declines_item_data.to_dict()
                declines.append(declines_item)

        orders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.orders, Unset):
            orders = []
            for orders_item_data in self.orders:
                orders_item = orders_item_data.to_dict()
                orders.append(orders_item)

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alerts is not UNSET:
            field_dict["alerts"] = alerts
        if declines is not UNSET:
            field_dict["declines"] = declines
        if orders is not UNSET:
            field_dict["orders"] = orders
        if truncated is not UNSET:
            field_dict["truncated"] = truncated

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_usecases_backtest_perp_alert import (
            PulsightInternalCoreUsecasesBacktestPerpAlert,
        )
        from ..models.pulsight_internal_core_usecases_backtest_perp_decline import (
            PulsightInternalCoreUsecasesBacktestPerpDecline,
        )
        from ..models.pulsight_internal_core_usecases_backtest_perp_order import (
            PulsightInternalCoreUsecasesBacktestPerpOrder,
        )

        d = dict(src_dict)
        _alerts = d.pop("alerts", UNSET)
        alerts: list[PulsightInternalCoreUsecasesBacktestPerpAlert] | Unset = UNSET
        if _alerts is not UNSET:
            alerts = []
            for alerts_item_data in _alerts:
                alerts_item = PulsightInternalCoreUsecasesBacktestPerpAlert.from_dict(
                    alerts_item_data
                )

                alerts.append(alerts_item)

        _declines = d.pop("declines", UNSET)
        declines: list[PulsightInternalCoreUsecasesBacktestPerpDecline] | Unset = UNSET
        if _declines is not UNSET:
            declines = []
            for declines_item_data in _declines:
                declines_item = (
                    PulsightInternalCoreUsecasesBacktestPerpDecline.from_dict(
                        declines_item_data
                    )
                )

                declines.append(declines_item)

        _orders = d.pop("orders", UNSET)
        orders: list[PulsightInternalCoreUsecasesBacktestPerpOrder] | Unset = UNSET
        if _orders is not UNSET:
            orders = []
            for orders_item_data in _orders:
                orders_item = PulsightInternalCoreUsecasesBacktestPerpOrder.from_dict(
                    orders_item_data
                )

                orders.append(orders_item)

        truncated = d.pop("truncated", UNSET)

        pulsight_internal_core_usecases_backtest_perp_rows = cls(
            alerts=alerts,
            declines=declines,
            orders=orders,
            truncated=truncated,
        )

        pulsight_internal_core_usecases_backtest_perp_rows.additional_properties = d
        return pulsight_internal_core_usecases_backtest_perp_rows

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
