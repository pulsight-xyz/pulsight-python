from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_class import (
    PulsightInternalCoreDomainPerpsClass,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_side_share import (
        PulsightInternalCoreDomainPerpsSideShare,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsMarketPositioning")


@_attrs_define
class PulsightInternalCoreDomainPerpsMarketPositioning:
    """
    Attributes:
        class_ (PulsightInternalCoreDomainPerpsClass | Unset):
        everyone (PulsightInternalCoreDomainPerpsSideShare | Unset):
        market (str | Unset):
        name (str | Unset):
        top (PulsightInternalCoreDomainPerpsSideShare | Unset):
        traders (int | Unset): How many of the best traders hold it.
    """

    class_: PulsightInternalCoreDomainPerpsClass | Unset = UNSET
    everyone: PulsightInternalCoreDomainPerpsSideShare | Unset = UNSET
    market: str | Unset = UNSET
    name: str | Unset = UNSET
    top: PulsightInternalCoreDomainPerpsSideShare | Unset = UNSET
    traders: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        class_: str | Unset = UNSET
        if not isinstance(self.class_, Unset):
            class_ = self.class_.value

        everyone: dict[str, Any] | Unset = UNSET
        if not isinstance(self.everyone, Unset):
            everyone = self.everyone.to_dict()

        market = self.market

        name = self.name

        top: dict[str, Any] | Unset = UNSET
        if not isinstance(self.top, Unset):
            top = self.top.to_dict()

        traders = self.traders

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if class_ is not UNSET:
            field_dict["class"] = class_
        if everyone is not UNSET:
            field_dict["everyone"] = everyone
        if market is not UNSET:
            field_dict["market"] = market
        if name is not UNSET:
            field_dict["name"] = name
        if top is not UNSET:
            field_dict["top"] = top
        if traders is not UNSET:
            field_dict["traders"] = traders

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_side_share import (
            PulsightInternalCoreDomainPerpsSideShare,
        )

        d = dict(src_dict)
        _class_ = d.pop("class", UNSET)
        class_: PulsightInternalCoreDomainPerpsClass | Unset
        if isinstance(_class_, Unset):
            class_ = UNSET
        else:
            class_ = PulsightInternalCoreDomainPerpsClass(_class_)

        _everyone = d.pop("everyone", UNSET)
        everyone: PulsightInternalCoreDomainPerpsSideShare | Unset
        if isinstance(_everyone, Unset):
            everyone = UNSET
        else:
            everyone = PulsightInternalCoreDomainPerpsSideShare.from_dict(_everyone)

        market = d.pop("market", UNSET)

        name = d.pop("name", UNSET)

        _top = d.pop("top", UNSET)
        top: PulsightInternalCoreDomainPerpsSideShare | Unset
        if isinstance(_top, Unset):
            top = UNSET
        else:
            top = PulsightInternalCoreDomainPerpsSideShare.from_dict(_top)

        traders = d.pop("traders", UNSET)

        pulsight_internal_core_domain_perps_market_positioning = cls(
            class_=class_,
            everyone=everyone,
            market=market,
            name=name,
            top=top,
            traders=traders,
        )

        pulsight_internal_core_domain_perps_market_positioning.additional_properties = d
        return pulsight_internal_core_domain_perps_market_positioning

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
