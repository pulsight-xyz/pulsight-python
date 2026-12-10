from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorPriceSparklineGrid")


@_attrs_define
class PulsightInternalCoreDomainAggregatorPriceSparklineGrid:
    """
    Attributes:
        as_of (str | Unset): AsOf is when the closes were read: a trade after it is not in them.
        last_bucket (str | Unset): LastBucket is the start of the newest bucket, the one holding AsOf.
        step_secs (int | Unset): StepSecs is the width of one bucket in seconds, the narrowest of 1, 5,
            15, 30, 60, 300 and 900 whose 96 buckets cover the mint's age.
    """

    as_of: str | Unset = UNSET
    last_bucket: str | Unset = UNSET
    step_secs: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        as_of = self.as_of

        last_bucket = self.last_bucket

        step_secs = self.step_secs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if as_of is not UNSET:
            field_dict["as_of"] = as_of
        if last_bucket is not UNSET:
            field_dict["last_bucket"] = last_bucket
        if step_secs is not UNSET:
            field_dict["step_secs"] = step_secs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        as_of = d.pop("as_of", UNSET)

        last_bucket = d.pop("last_bucket", UNSET)

        step_secs = d.pop("step_secs", UNSET)

        pulsight_internal_core_domain_aggregator_price_sparkline_grid = cls(
            as_of=as_of,
            last_bucket=last_bucket,
            step_secs=step_secs,
        )

        pulsight_internal_core_domain_aggregator_price_sparkline_grid.additional_properties = d
        return pulsight_internal_core_domain_aggregator_price_sparkline_grid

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
