from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="PulsightInternalCoreDomainAggregatorProgramBoardRow")


@_attrs_define
class PulsightInternalCoreDomainAggregatorProgramBoardRow:
    """
    Attributes:
        arb_txs (int | Unset):
        category (str | Unset): The program's category. "other" when Pulsight knows the program but has no category for
            it,
            "unknown" when it does not know the program.
        censored (bool | Unset):
        failed_txs (int | Unset):
        first_seen_ms (int | Unset):
        last_seen_ms (int | Unset):
        logo_uri (str | Unset): The program's logo. Empty when it has none.
        name (str | Unset): The program's name. Empty when it has none.
        non_swap_rate (float | Unset):
        program_id (str | Unset):
        rank (int | Unset):
        revenue_lamports (int | Unset): The program's revenue, in lamports: the net profit of an arbitrage program,
            which can be
            negative, or the fees of a DEX. 0 for every other category, where it is not measured.
        spam_rate (float | Unset):
        spark (list[int] | Unset): The program's volume per day over the last 7 days, in lamports, oldest first.
        success_rate (float | Unset):
        txs (int | Unset): The number of transactions that succeeded, with the arbitrage attempts that made no trade.
        unique_users (int | Unset):
        volume_lamports (int | Unset): The volume the program traded, in lamports. Trades without a SOL price are left
            out.
    """

    arb_txs: int | Unset = UNSET
    category: str | Unset = UNSET
    censored: bool | Unset = UNSET
    failed_txs: int | Unset = UNSET
    first_seen_ms: int | Unset = UNSET
    last_seen_ms: int | Unset = UNSET
    logo_uri: str | Unset = UNSET
    name: str | Unset = UNSET
    non_swap_rate: float | Unset = UNSET
    program_id: str | Unset = UNSET
    rank: int | Unset = UNSET
    revenue_lamports: int | Unset = UNSET
    spam_rate: float | Unset = UNSET
    spark: list[int] | Unset = UNSET
    success_rate: float | Unset = UNSET
    txs: int | Unset = UNSET
    unique_users: int | Unset = UNSET
    volume_lamports: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        arb_txs = self.arb_txs

        category = self.category

        censored = self.censored

        failed_txs = self.failed_txs

        first_seen_ms = self.first_seen_ms

        last_seen_ms = self.last_seen_ms

        logo_uri = self.logo_uri

        name = self.name

        non_swap_rate = self.non_swap_rate

        program_id = self.program_id

        rank = self.rank

        revenue_lamports = self.revenue_lamports

        spam_rate = self.spam_rate

        spark: list[int] | Unset = UNSET
        if not isinstance(self.spark, Unset):
            spark = self.spark

        success_rate = self.success_rate

        txs = self.txs

        unique_users = self.unique_users

        volume_lamports = self.volume_lamports

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if arb_txs is not UNSET:
            field_dict["arb_txs"] = arb_txs
        if category is not UNSET:
            field_dict["category"] = category
        if censored is not UNSET:
            field_dict["censored"] = censored
        if failed_txs is not UNSET:
            field_dict["failed_txs"] = failed_txs
        if first_seen_ms is not UNSET:
            field_dict["first_seen_ms"] = first_seen_ms
        if last_seen_ms is not UNSET:
            field_dict["last_seen_ms"] = last_seen_ms
        if logo_uri is not UNSET:
            field_dict["logo_uri"] = logo_uri
        if name is not UNSET:
            field_dict["name"] = name
        if non_swap_rate is not UNSET:
            field_dict["non_swap_rate"] = non_swap_rate
        if program_id is not UNSET:
            field_dict["program_id"] = program_id
        if rank is not UNSET:
            field_dict["rank"] = rank
        if revenue_lamports is not UNSET:
            field_dict["revenue_lamports"] = revenue_lamports
        if spam_rate is not UNSET:
            field_dict["spam_rate"] = spam_rate
        if spark is not UNSET:
            field_dict["spark"] = spark
        if success_rate is not UNSET:
            field_dict["success_rate"] = success_rate
        if txs is not UNSET:
            field_dict["txs"] = txs
        if unique_users is not UNSET:
            field_dict["unique_users"] = unique_users
        if volume_lamports is not UNSET:
            field_dict["volume_lamports"] = volume_lamports

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        arb_txs = d.pop("arb_txs", UNSET)

        category = d.pop("category", UNSET)

        censored = d.pop("censored", UNSET)

        failed_txs = d.pop("failed_txs", UNSET)

        first_seen_ms = d.pop("first_seen_ms", UNSET)

        last_seen_ms = d.pop("last_seen_ms", UNSET)

        logo_uri = d.pop("logo_uri", UNSET)

        name = d.pop("name", UNSET)

        non_swap_rate = d.pop("non_swap_rate", UNSET)

        program_id = d.pop("program_id", UNSET)

        rank = d.pop("rank", UNSET)

        revenue_lamports = d.pop("revenue_lamports", UNSET)

        spam_rate = d.pop("spam_rate", UNSET)

        spark = cast(list[int], d.pop("spark", UNSET))

        success_rate = d.pop("success_rate", UNSET)

        txs = d.pop("txs", UNSET)

        unique_users = d.pop("unique_users", UNSET)

        volume_lamports = d.pop("volume_lamports", UNSET)

        pulsight_internal_core_domain_aggregator_program_board_row = cls(
            arb_txs=arb_txs,
            category=category,
            censored=censored,
            failed_txs=failed_txs,
            first_seen_ms=first_seen_ms,
            last_seen_ms=last_seen_ms,
            logo_uri=logo_uri,
            name=name,
            non_swap_rate=non_swap_rate,
            program_id=program_id,
            rank=rank,
            revenue_lamports=revenue_lamports,
            spam_rate=spam_rate,
            spark=spark,
            success_rate=success_rate,
            txs=txs,
            unique_users=unique_users,
            volume_lamports=volume_lamports,
        )

        pulsight_internal_core_domain_aggregator_program_board_row.additional_properties = d
        return pulsight_internal_core_domain_aggregator_program_board_row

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
