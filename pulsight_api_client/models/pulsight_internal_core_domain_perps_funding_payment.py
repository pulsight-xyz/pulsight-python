from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pulsight_internal_core_domain_perps_side import (
    PulsightInternalCoreDomainPerpsSide,
)
from ..models.pulsight_internal_core_domain_perps_venue import (
    PulsightInternalCoreDomainPerpsVenue,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pulsight_internal_core_domain_perps_money import (
        PulsightInternalCoreDomainPerpsMoney,
    )


T = TypeVar("T", bound="PulsightInternalCoreDomainPerpsFundingPayment")


@_attrs_define
class PulsightInternalCoreDomainPerpsFundingPayment:
    """
    Attributes:
        amount (PulsightInternalCoreDomainPerpsMoney | Unset):
        at (str | Unset):
        id (str | Unset):
        market (str | Unset):
        side (PulsightInternalCoreDomainPerpsSide | Unset):
        signature (str | Unset): Empty when the transaction is not on record.
        size (float | None | Unset): Null when the position it was paid on is not known.
        venue (PulsightInternalCoreDomainPerpsVenue | Unset):
    """

    amount: PulsightInternalCoreDomainPerpsMoney | Unset = UNSET
    at: str | Unset = UNSET
    id: str | Unset = UNSET
    market: str | Unset = UNSET
    side: PulsightInternalCoreDomainPerpsSide | Unset = UNSET
    signature: str | Unset = UNSET
    size: float | None | Unset = UNSET
    venue: PulsightInternalCoreDomainPerpsVenue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        at = self.at

        id = self.id

        market = self.market

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.value

        signature = self.signature

        size: float | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        venue: str | Unset = UNSET
        if not isinstance(self.venue, Unset):
            venue = self.venue.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if at is not UNSET:
            field_dict["at"] = at
        if id is not UNSET:
            field_dict["id"] = id
        if market is not UNSET:
            field_dict["market"] = market
        if side is not UNSET:
            field_dict["side"] = side
        if signature is not UNSET:
            field_dict["signature"] = signature
        if size is not UNSET:
            field_dict["size"] = size
        if venue is not UNSET:
            field_dict["venue"] = venue

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pulsight_internal_core_domain_perps_money import (
            PulsightInternalCoreDomainPerpsMoney,
        )

        d = dict(src_dict)
        _amount = d.pop("amount", UNSET)
        amount: PulsightInternalCoreDomainPerpsMoney | Unset
        if isinstance(_amount, Unset):
            amount = UNSET
        else:
            amount = PulsightInternalCoreDomainPerpsMoney.from_dict(_amount)

        at = d.pop("at", UNSET)

        id = d.pop("id", UNSET)

        market = d.pop("market", UNSET)

        _side = d.pop("side", UNSET)
        side: PulsightInternalCoreDomainPerpsSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = PulsightInternalCoreDomainPerpsSide(_side)

        signature = d.pop("signature", UNSET)

        def _parse_size(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        _venue = d.pop("venue", UNSET)
        venue: PulsightInternalCoreDomainPerpsVenue | Unset
        if isinstance(_venue, Unset):
            venue = UNSET
        else:
            venue = PulsightInternalCoreDomainPerpsVenue(_venue)

        pulsight_internal_core_domain_perps_funding_payment = cls(
            amount=amount,
            at=at,
            id=id,
            market=market,
            side=side,
            signature=signature,
            size=size,
            venue=venue,
        )

        pulsight_internal_core_domain_perps_funding_payment.additional_properties = d
        return pulsight_internal_core_domain_perps_funding_payment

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
