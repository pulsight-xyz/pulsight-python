from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_ports_input_token_filter_create_request_scope import (
    PulsightInternalCorePortsInputTokenFilterCreateRequestScope,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCorePortsInputTokenFilterCreateRequest")


@_attrs_define
class PulsightInternalCorePortsInputTokenFilterCreateRequest:
    """
    Attributes:
        filters (list[int] | Unset):
        is_default (bool | Unset):
        name (str | Unset):
        scope (PulsightInternalCorePortsInputTokenFilterCreateRequestScope | Unset): Where the preset is used: the
            listing, when absent, or one of its three columns.
    """

    filters: list[int] | Unset = UNSET
    is_default: bool | Unset = UNSET
    name: str | Unset = UNSET
    scope: PulsightInternalCorePortsInputTokenFilterCreateRequestScope | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        filters: list[int] | Unset = UNSET
        if not isinstance(self.filters, Unset):
            filters = self.filters

        is_default = self.is_default

        name = self.name

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if filters is not UNSET:
            field_dict["filters"] = filters
        if is_default is not UNSET:
            field_dict["is_default"] = is_default
        if name is not UNSET:
            field_dict["name"] = name
        if scope is not UNSET:
            field_dict["scope"] = scope

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        filters = cast(list[int], d.pop("filters", UNSET))

        is_default = d.pop("is_default", UNSET)

        name = d.pop("name", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: PulsightInternalCorePortsInputTokenFilterCreateRequestScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = PulsightInternalCorePortsInputTokenFilterCreateRequestScope(_scope)

        pulsight_internal_core_ports_input_token_filter_create_request = cls(
            filters=filters,
            is_default=is_default,
            name=name,
            scope=scope,
        )

        pulsight_internal_core_ports_input_token_filter_create_request.additional_properties = d
        return pulsight_internal_core_ports_input_token_filter_create_request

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
