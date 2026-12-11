from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse")


@_attrs_define
class InternalAdaptersPrimaryHttpHandlerBacktestSubmitErrorResponse:
    """
    Attributes:
        code (str | Unset): Code is CREDIT_EXHAUSTED on a 402 and BACKTEST_LIMIT on a 429.
        cost (int | Unset): Cost is the credits the submission holds, on a 402: the run's price over
            its scope's token slots.
        error (str | Unset):
        limit (int | Unset): Limit is the plan's number of runs pending or running at once, on a 429.
    """

    code: str | Unset = UNSET
    cost: int | Unset = UNSET
    error: str | Unset = UNSET
    limit: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        cost = self.cost

        error = self.error

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if code is not UNSET:
            field_dict["code"] = code
        if cost is not UNSET:
            field_dict["cost"] = cost
        if error is not UNSET:
            field_dict["error"] = error
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        cost = d.pop("cost", UNSET)

        error = d.pop("error", UNSET)

        limit = d.pop("limit", UNSET)

        internal_adapters_primary_http_handler_backtest_submit_error_response = cls(
            code=code,
            cost=cost,
            error=error,
            limit=limit,
        )

        internal_adapters_primary_http_handler_backtest_submit_error_response.additional_properties = d
        return internal_adapters_primary_http_handler_backtest_submit_error_response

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
