from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_ports_input_stream_multipliers import (
        PulsightInternalCorePortsInputStreamMultipliers,
    )


T = TypeVar("T", bound="PulsightInternalCorePortsInputPlanLimitsRead")


@_attrs_define
class PulsightInternalCorePortsInputPlanLimitsRead:
    """
    Attributes:
        can_use_tag_event_filters (bool | Unset):
        can_view_full_data (bool | Unset):
        max_concurrent_backtests (int | Unset): MaxConcurrentBacktests caps the account's backtest runs pending or
            running at once, 0 meaning unlimited. It carries the per-tier
            `tier_plan_limits` override, not the compiled-in default.
        max_filters (int | Unset):
        max_strategies (int | Unset): MaxStrategies is the strategy cap, 0 meaning UNLIMITED (see
            subscription.PlanLimits.MaxStrategies). It carries the per-tier
            `tier_plan_limits` override, not the compiled-in default.
        max_webhooks (int | Unset):
        mcp_access (bool | Unset):
        stream_connections (int | Unset): StreamConnections caps the account's concurrent Datastream streams; 0 means
            the plan has no stream.
        stream_credits_per_mb (int | Unset): StreamCreditsPerMB is the credits a megabyte (10^6 bytes) of weighted
            stream data costs.
        stream_firehose (bool | Unset): StreamFirehose opens the firehose rooms.
        stream_monthly_mb_cap (int | Unset): StreamMonthlyMBCap caps the unweighted megabytes streamed per UTC month; 0
            means no cap.
        stream_multipliers (PulsightInternalCorePortsInputStreamMultipliers | Unset):
        stream_rooms (int | Unset): StreamRooms caps the rooms one stream may hold.
    """

    can_use_tag_event_filters: bool | Unset = UNSET
    can_view_full_data: bool | Unset = UNSET
    max_concurrent_backtests: int | Unset = UNSET
    max_filters: int | Unset = UNSET
    max_strategies: int | Unset = UNSET
    max_webhooks: int | Unset = UNSET
    mcp_access: bool | Unset = UNSET
    stream_connections: int | Unset = UNSET
    stream_credits_per_mb: int | Unset = UNSET
    stream_firehose: bool | Unset = UNSET
    stream_monthly_mb_cap: int | Unset = UNSET
    stream_multipliers: PulsightInternalCorePortsInputStreamMultipliers | Unset = UNSET
    stream_rooms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_use_tag_event_filters = self.can_use_tag_event_filters

        can_view_full_data = self.can_view_full_data

        max_concurrent_backtests = self.max_concurrent_backtests

        max_filters = self.max_filters

        max_strategies = self.max_strategies

        max_webhooks = self.max_webhooks

        mcp_access = self.mcp_access

        stream_connections = self.stream_connections

        stream_credits_per_mb = self.stream_credits_per_mb

        stream_firehose = self.stream_firehose

        stream_monthly_mb_cap = self.stream_monthly_mb_cap

        stream_multipliers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stream_multipliers, Unset):
            stream_multipliers = self.stream_multipliers.to_dict()

        stream_rooms = self.stream_rooms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if can_use_tag_event_filters is not UNSET:
            field_dict["can_use_tag_event_filters"] = can_use_tag_event_filters
        if can_view_full_data is not UNSET:
            field_dict["can_view_full_data"] = can_view_full_data
        if max_concurrent_backtests is not UNSET:
            field_dict["max_concurrent_backtests"] = max_concurrent_backtests
        if max_filters is not UNSET:
            field_dict["max_filters"] = max_filters
        if max_strategies is not UNSET:
            field_dict["max_strategies"] = max_strategies
        if max_webhooks is not UNSET:
            field_dict["max_webhooks"] = max_webhooks
        if mcp_access is not UNSET:
            field_dict["mcp_access"] = mcp_access
        if stream_connections is not UNSET:
            field_dict["stream_connections"] = stream_connections
        if stream_credits_per_mb is not UNSET:
            field_dict["stream_credits_per_mb"] = stream_credits_per_mb
        if stream_firehose is not UNSET:
            field_dict["stream_firehose"] = stream_firehose
        if stream_monthly_mb_cap is not UNSET:
            field_dict["stream_monthly_mb_cap"] = stream_monthly_mb_cap
        if stream_multipliers is not UNSET:
            field_dict["stream_multipliers"] = stream_multipliers
        if stream_rooms is not UNSET:
            field_dict["stream_rooms"] = stream_rooms

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_ports_input_stream_multipliers import (
            PulsightInternalCorePortsInputStreamMultipliers,
        )

        d = dict(src_dict)
        can_use_tag_event_filters = d.pop("can_use_tag_event_filters", UNSET)

        can_view_full_data = d.pop("can_view_full_data", UNSET)

        max_concurrent_backtests = d.pop("max_concurrent_backtests", UNSET)

        max_filters = d.pop("max_filters", UNSET)

        max_strategies = d.pop("max_strategies", UNSET)

        max_webhooks = d.pop("max_webhooks", UNSET)

        mcp_access = d.pop("mcp_access", UNSET)

        stream_connections = d.pop("stream_connections", UNSET)

        stream_credits_per_mb = d.pop("stream_credits_per_mb", UNSET)

        stream_firehose = d.pop("stream_firehose", UNSET)

        stream_monthly_mb_cap = d.pop("stream_monthly_mb_cap", UNSET)

        _stream_multipliers = d.pop("stream_multipliers", UNSET)
        stream_multipliers: PulsightInternalCorePortsInputStreamMultipliers | Unset
        if isinstance(_stream_multipliers, Unset):
            stream_multipliers = UNSET
        else:
            stream_multipliers = (
                PulsightInternalCorePortsInputStreamMultipliers.from_dict(
                    _stream_multipliers
                )
            )

        stream_rooms = d.pop("stream_rooms", UNSET)

        pulsight_internal_core_ports_input_plan_limits_read = cls(
            can_use_tag_event_filters=can_use_tag_event_filters,
            can_view_full_data=can_view_full_data,
            max_concurrent_backtests=max_concurrent_backtests,
            max_filters=max_filters,
            max_strategies=max_strategies,
            max_webhooks=max_webhooks,
            mcp_access=mcp_access,
            stream_connections=stream_connections,
            stream_credits_per_mb=stream_credits_per_mb,
            stream_firehose=stream_firehose,
            stream_monthly_mb_cap=stream_monthly_mb_cap,
            stream_multipliers=stream_multipliers,
            stream_rooms=stream_rooms,
        )

        pulsight_internal_core_ports_input_plan_limits_read.additional_properties = d
        return pulsight_internal_core_ports_input_plan_limits_read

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
