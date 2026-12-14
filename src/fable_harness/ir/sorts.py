"""Multi-sorted port algebra (PortSort, PortDecl) and exact GroundVal representations."""

from __future__ import annotations

from typing import Annotated, Literal, Union

from pydantic import Field, model_validator

from fable_harness.ir.base import StrictModel, ensure_clean_identifier, ensure_unique_keys
from fable_harness.ir.errors import EmptyDomainError, FragmentViolationError


class BoolSort(StrictModel):
    """Two-element Boolean domain."""

    kind: Literal["bool"]


class EnumSort(StrictModel):
    """Finite labelled enumeration domain with unique symbol names."""

    kind: Literal["enum"]
    symbols: Annotated[list[str], Field(min_length=1)]

    @model_validator(mode="after")
    def _unique_symbols(self) -> EnumSort:
        ensure_unique_keys(self.symbols, label="EnumSort symbol")
        return self


class IntRangeSort(StrictModel):
    """Bounded integer interval [lo, hi] with lo <= hi."""

    kind: Literal["int_range"]
    lo: int
    hi: int

    @model_validator(mode="after")
    def _nonempty_range(self) -> IntRangeSort:
        if self.lo > self.hi:
            raise EmptyDomainError(
                f"Empty IntRangeSort [{self.lo}, {self.hi}]: require lo <= hi.",
                details={"lo": self.lo, "hi": self.hi},
            )
        return self


class FiniteSetSort(StrictModel):
    """Powerset of {0, ..., universe_size - 1} represented as BitVec(N)."""

    kind: Literal["finite_set"]
    universe_size: Annotated[int, Field(ge=1, le=64)]


class IntSort(StrictModel):
    """Unbounded or half-bounded integer domain."""

    kind: Literal["int"]
    lower_bound: int | None
    upper_bound: int | None

    @model_validator(mode="after")
    def _consistent_bounds(self) -> IntSort:
        if self.lower_bound is not None and self.upper_bound is not None:
            if self.lower_bound > self.upper_bound:
                raise EmptyDomainError(
                    f"Empty IntSort bounds [{self.lower_bound}, {self.upper_bound}]: "
                    "require lower_bound <= upper_bound.",
                    details={
                        "lower_bound": self.lower_bound,
                        "upper_bound": self.upper_bound,
                    },
                )
        return self


class RealSort(StrictModel):
    """Real arithmetic domain (all reals, nonnegative, or strictly positive)."""

    kind: Literal["real"]
    nonnegative: bool
    strictly_positive: bool


class SymbolicParamSort(StrictModel):
    """Bounded finite symbolic parameter domain [0, domain_card_bound - 1]."""

    kind: Literal["symbolic_param"]
    param_name: Annotated[str, Field(min_length=1)]
    domain_card_bound: Annotated[int, Field(ge=2, le=64)]


ScalarSortUnion = Union[
    BoolSort,
    EnumSort,
    IntRangeSort,
    FiniteSetSort,
    IntSort,
    RealSort,
    SymbolicParamSort,
]


class ScalarPortSort(StrictModel):
    """Non-recursive wrapper blocking nested TupleSort schema cycles."""

    sort: ScalarSortUnion


class TupleSort(StrictModel):
    """Finite Cartesian product of scalar port sorts."""

    kind: Literal["tuple"]
    field_sorts: Annotated[list[ScalarPortSort], Field(min_length=1)]


PortSort = Union[
    BoolSort,
    EnumSort,
    IntRangeSort,
    FiniteSetSort,
    IntSort,
    RealSort,
    SymbolicParamSort,
    TupleSort,
]


class PortDecl(StrictModel):
    """Declared port identifier paired with a closed 7-sort PortSort."""

    port_id: Annotated[str, Field(min_length=1)]
    sort: PortSort

    @model_validator(mode="after")
    def _clean_port_id(self) -> PortDecl:
        ensure_clean_identifier(self.port_id, label="port_id")
        return self


class GroundBool(StrictModel):
    """Exact ground Boolean value."""

    kind: Literal["bool"]
    value: bool


class GroundEnum(StrictModel):
    """Ground enumeration symbol value."""

    kind: Literal["enum"]
    value: str


class GroundInt(StrictModel):
    """Exact ground integer value."""

    kind: Literal["int"]
    value: int


class GroundReal(StrictModel):
    """Exact rational representation num / den (den >= 1) avoiding float drift."""

    kind: Literal["real"]
    num: int
    den: Annotated[int, Field(ge=1)]


class GroundBitSet(StrictModel):
    """Finite set literal specified by 0-based universe element indices."""

    kind: Literal["finite_set"]
    elements: list[int]

    @model_validator(mode="after")
    def _nonnegative_elements(self) -> GroundBitSet:
        for el in self.elements:
            if el < 0:
                raise FragmentViolationError(
                    f"GroundBitSet element {el} must be >= 0.",
                    details={"element": el, "elements": list(self.elements)},
                )
        return self


ScalarGroundVal = Union[
    GroundBool,
    GroundEnum,
    GroundInt,
    GroundReal,
    GroundBitSet,
]


class GroundTuple(StrictModel):
    """Non-recursive ground tuple over scalar ground values."""

    kind: Literal["tuple"]
    items: list[ScalarGroundVal]


GroundVal = Union[
    GroundBool,
    GroundEnum,
    GroundInt,
    GroundReal,
    GroundBitSet,
    GroundTuple,
]


def validate_ground_val_against_sort(
    val: GroundVal,
    sort: PortSort | ScalarPortSort,
    port_id: str = "",
) -> None:
    """Validate that a GroundVal matches the declared PortSort and domain constraints."""
    target_sort: PortSort = sort.sort if isinstance(sort, ScalarPortSort) else sort
    loc = f" for port {port_id!r}" if port_id else ""

    if isinstance(target_sort, BoolSort):
        if not isinstance(val, GroundBool):
            raise FragmentViolationError(
                f"Expected GroundBool{loc}, got {type(val).__name__}.",
                port_id=port_id or None,
                details={"expected_sort": "bool", "actual_kind": val.kind},
            )
        return

    if isinstance(target_sort, EnumSort):
        if not isinstance(val, GroundEnum):
            raise FragmentViolationError(
                f"Expected GroundEnum{loc}, got {type(val).__name__}.",
                port_id=port_id or None,
                details={"expected_sort": "enum", "actual_kind": val.kind},
            )
        if val.value not in target_sort.symbols:
            raise FragmentViolationError(
                f"Enum value {val.value!r}{loc} is not in declared symbols {target_sort.symbols}.",
                port_id=port_id or None,
                details={"value": val.value, "symbols": list(target_sort.symbols)},
            )
        return

    if isinstance(target_sort, IntRangeSort):
        if not isinstance(val, GroundInt):
            raise FragmentViolationError(
                f"Expected GroundInt{loc}, got {type(val).__name__}.",
                port_id=port_id or None,
                details={"expected_sort": "int_range", "actual_kind": val.kind},
            )
        if val.value < target_sort.lo or val.value > target_sort.hi:
            raise FragmentViolationError(
                f"Int value {val.value}{loc} outside IntRangeSort [{target_sort.lo}, {target_sort.hi}].",
                port_id=port_id or None,
                details={"value": val.value, "lo": target_sort.lo, "hi": target_sort.hi},
            )
        return

    if isinstance(target_sort, SymbolicParamSort):
        if not isinstance(val, GroundInt):
            raise FragmentViolationError(
                f"Expected GroundInt{loc}, got {type(val).__name__}.",
                port_id=port_id or None,
                details={"expected_sort": "symbolic_param", "actual_kind": val.kind},
            )
        if val.value < 0 or val.value >= target_sort.domain_card_bound:
            raise FragmentViolationError(
                f"Int value {val.value}{loc} outside SymbolicParamSort [0, {target_sort.domain_card_bound - 1}].",
                port_id=port_id or None,
                details={
                    "value": val.value,
                    "domain_card_bound": target_sort.domain_card_bound,
                },
            )
        return

    if isinstance(target_sort, FiniteSetSort):
        if not isinstance(val, GroundBitSet):
            raise FragmentViolationError(
                f"Expected GroundBitSet{loc}, got {type(val).__name__}.",
                port_id=port_id or None,
                details={"expected_sort": "finite_set", "actual_kind": val.kind},
            )
        for el in val.elements:
            if el < 0 or el >= target_sort.universe_size:
                raise FragmentViolationError(
                    f"BitSet element {el}{loc} out of range [0, {target_sort.universe_size - 1}].",
                    port_id=port_id or None,
                    details={"element": el, "universe_size": target_sort.universe_size},
                )
        return

    if isinstance(target_sort, IntSort):
        if not isinstance(val, GroundInt):
            raise FragmentViolationError(
                f"Expected GroundInt{loc}, got {type(val).__name__}.",
                port_id=port_id or None,
                details={"expected_sort": "int", "actual_kind": val.kind},
            )
        if target_sort.lower_bound is not None and val.value < target_sort.lower_bound:
            raise FragmentViolationError(
                f"Int value {val.value}{loc} below lower_bound {target_sort.lower_bound}.",
                port_id=port_id or None,
                details={"value": val.value, "lower_bound": target_sort.lower_bound},
            )
        if target_sort.upper_bound is not None and val.value > target_sort.upper_bound:
            raise FragmentViolationError(
                f"Int value {val.value}{loc} above upper_bound {target_sort.upper_bound}.",
                port_id=port_id or None,
                details={"value": val.value, "upper_bound": target_sort.upper_bound},
            )
        return

    if isinstance(target_sort, RealSort):
        if not isinstance(val, GroundReal):
            raise FragmentViolationError(
                f"Expected GroundReal{loc}, got {type(val).__name__}.",
                port_id=port_id or None,
                details={"expected_sort": "real", "actual_kind": val.kind},
            )
        if target_sort.strictly_positive and val.num <= 0:
            raise FragmentViolationError(
                f"Rational value {val.num}/{val.den}{loc} must be strictly positive (> 0).",
                port_id=port_id or None,
                details={"num": val.num, "den": val.den},
            )
        if target_sort.nonnegative and val.num < 0:
            raise FragmentViolationError(
                f"Rational value {val.num}/{val.den}{loc} must be nonnegative (>= 0).",
                port_id=port_id or None,
                details={"num": val.num, "den": val.den},
            )
        return

    if isinstance(target_sort, TupleSort):
        if not isinstance(val, GroundTuple):
            raise FragmentViolationError(
                f"Expected GroundTuple{loc}, got {type(val).__name__}.",
                port_id=port_id or None,
                details={"expected_sort": "tuple", "actual_kind": val.kind},
            )
        if len(val.items) != len(target_sort.field_sorts):
            raise FragmentViolationError(
                f"Tuple arity mismatch{loc}: expected {len(target_sort.field_sorts)} fields, "
                f"got {len(val.items)}.",
                port_id=port_id or None,
                details={
                    "expected_arity": len(target_sort.field_sorts),
                    "actual_arity": len(val.items),
                },
            )
        for idx, (item, fs) in enumerate(zip(val.items, target_sort.field_sorts)):
            sub_port = f"{port_id}__f{idx}" if port_id else f"field_{idx}"
            validate_ground_val_against_sort(item, fs.sort, port_id=sub_port)
        return

    raise FragmentViolationError(
        f"Unsupported PortSort{loc}: {target_sort!r}.",
        port_id=port_id or None,
    )


__all__ = [
    "BoolSort",
    "EnumSort",
    "IntRangeSort",
    "FiniteSetSort",
    "IntSort",
    "RealSort",
    "SymbolicParamSort",
    "ScalarSortUnion",
    "ScalarPortSort",
    "TupleSort",
    "PortSort",
    "PortDecl",
    "GroundBool",
    "GroundEnum",
    "GroundInt",
    "GroundReal",
    "GroundBitSet",
    "ScalarGroundVal",
    "GroundTuple",
    "GroundVal",
    "validate_ground_val_against_sort",
]
