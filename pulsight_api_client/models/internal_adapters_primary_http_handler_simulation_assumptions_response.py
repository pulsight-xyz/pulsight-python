from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.internal_adapters_primary_http_handler_simulation_assumptions_response_perp_simulation_assumptions_by_venue import (
        InternalAdaptersPrimaryHttpHandlerSimulationAssumptionsResponsePerpSimulationAssumptionsByVenue,
    )


T = TypeVar(
    "T", bound="InternalAdaptersPrimaryHttpHandlerSimulationAssumptionsResponse"
)


@_attrs_define
class InternalAdaptersPrimaryHttpHandlerSimulationAssumptionsResponse:
    """
    Attributes:
        perp_simulation_assumptions (list[str] | Unset): The same for a backtest on the perpetual markets of Phoenix, as
            in its
            `perp_summary.simulation_assumptions`.
        perp_simulation_assumptions_by_venue
            (InternalAdaptersPrimaryHttpHandlerSimulationAssumptionsResponsePerpSimulationAssumptionsByVenue | Unset): The
            same for each venue of perpetual markets, such as `jupiter`.
        simulation_assumptions (list[str] | Unset): What a backtest leaves out, in plain sentences. It is the same list
            as in each run's
            `summary.simulation_assumptions`.
    """

    perp_simulation_assumptions: list[str] | Unset = UNSET
    perp_simulation_assumptions_by_venue: (
        InternalAdaptersPrimaryHttpHandlerSimulationAssumptionsResponsePerpSimulationAssumptionsByVenue
        | Unset
    ) = UNSET
    simulation_assumptions: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        perp_simulation_assumptions: list[str] | Unset = UNSET
        if not isinstance(self.perp_simulation_assumptions, Unset):
            perp_simulation_assumptions = self.perp_simulation_assumptions

        perp_simulation_assumptions_by_venue: dict[str, Any] | Unset = UNSET
        if not isinstance(self.perp_simulation_assumptions_by_venue, Unset):
            perp_simulation_assumptions_by_venue = (
                self.perp_simulation_assumptions_by_venue.to_dict()
            )

        simulation_assumptions: list[str] | Unset = UNSET
        if not isinstance(self.simulation_assumptions, Unset):
            simulation_assumptions = self.simulation_assumptions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if perp_simulation_assumptions is not UNSET:
            field_dict["perp_simulation_assumptions"] = perp_simulation_assumptions
        if perp_simulation_assumptions_by_venue is not UNSET:
            field_dict["perp_simulation_assumptions_by_venue"] = (
                perp_simulation_assumptions_by_venue
            )
        if simulation_assumptions is not UNSET:
            field_dict["simulation_assumptions"] = simulation_assumptions

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.internal_adapters_primary_http_handler_simulation_assumptions_response_perp_simulation_assumptions_by_venue import (
            InternalAdaptersPrimaryHttpHandlerSimulationAssumptionsResponsePerpSimulationAssumptionsByVenue,
        )

        d = dict(src_dict)
        perp_simulation_assumptions = cast(
            list[str], d.pop("perp_simulation_assumptions", UNSET)
        )

        _perp_simulation_assumptions_by_venue = d.pop(
            "perp_simulation_assumptions_by_venue", UNSET
        )
        perp_simulation_assumptions_by_venue: (
            InternalAdaptersPrimaryHttpHandlerSimulationAssumptionsResponsePerpSimulationAssumptionsByVenue
            | Unset
        )
        if isinstance(_perp_simulation_assumptions_by_venue, Unset):
            perp_simulation_assumptions_by_venue = UNSET
        else:
            perp_simulation_assumptions_by_venue = InternalAdaptersPrimaryHttpHandlerSimulationAssumptionsResponsePerpSimulationAssumptionsByVenue.from_dict(
                _perp_simulation_assumptions_by_venue
            )

        simulation_assumptions = cast(list[str], d.pop("simulation_assumptions", UNSET))

        internal_adapters_primary_http_handler_simulation_assumptions_response = cls(
            perp_simulation_assumptions=perp_simulation_assumptions,
            perp_simulation_assumptions_by_venue=perp_simulation_assumptions_by_venue,
            simulation_assumptions=simulation_assumptions,
        )

        internal_adapters_primary_http_handler_simulation_assumptions_response.additional_properties = d
        return internal_adapters_primary_http_handler_simulation_assumptions_response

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
