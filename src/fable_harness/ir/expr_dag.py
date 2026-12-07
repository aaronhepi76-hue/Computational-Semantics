"""Non-recursive flat SSA expression DAG (ExprDAG) with topological acyclicity validation."""

from __future__ import annotations

from collections.abc import Iterable
from typing import Annotated, Literal, Union

from pydantic import Field, model_validator

from fable_harness.ir.base import StrictModel
from fable_harness.ir.errors import CFSIRError, TopologicalCycleError
from fable_harness.ir.sorts import GroundVal

UnOpKind = Literal["not", "neg", "bv_not"]

BinOpKind = Literal[
    "and",
    "or",
    "implies",
    "xor",
    "iff",
    "eq",
    "neq",
    "lt",
    "le",
    "gt",
    "ge",
    "add",
    "sub",
    "mul",
    "mod",
    "bv_and",
    "bv_or",
    "bv_diff",
    "in_set",
]


class ExprVar(StrictModel):
    """Port reference or bound finite_forall index variable."""

    kind: Literal["var"]
    port_id: str

    @model_validator(mode="after")
    def _nonempty_port_id(self) -> ExprVar:
        if not self.port_id.strip():
            raise CFSIRError(
                "ExprVar port_id must be non-empty.",
                port_id=self.port_id,
                details={"port_id": self.port_id},
            )
        return self


class ExprConst(StrictModel):
    """Typed ground literal constant."""

    kind: Literal["const"]
    val: GroundVal


class ExprUnOp(StrictModel):
    """Unary expression node referencing an earlier node index."""

    kind: Literal["unop"]
    op: UnOpKind
    arg: Annotated[int, Field(ge=0)]


class ExprBinOp(StrictModel):
    """Binary expression node referencing earlier left/right node indices."""

    kind: Literal["binop"]
    op: BinOpKind
    left: Annotated[int, Field(ge=0)]
    right: Annotated[int, Field(ge=0)]


class ExprIte(StrictModel):
    """If-then-else node referencing earlier condition and branch indices."""

    kind: Literal["ite"]
    cond: Annotated[int, Field(ge=0)]
    then_idx: Annotated[int, Field(ge=0)]
    else_idx: Annotated[int, Field(ge=0)]


class ExprTupleProj(StrictModel):
    """Field projection over a flattened TupleSort expression."""

    kind: Literal["tuple_proj"]
    tuple_idx: Annotated[int, Field(ge=0)]
    field_index: Annotated[int, Field(ge=0)]


BodyExprNode = Union[
    ExprVar,
    ExprConst,
    ExprUnOp,
    ExprBinOp,
    ExprIte,
    ExprTupleProj,
]


def _validate_node_children(node: BodyExprNode, idx: int, scope_label: str) -> None:
    if isinstance(node, ExprUnOp):
        if node.arg >= idx:
            raise TopologicalCycleError(
                f"{scope_label}: cycle/forward reference at node {idx} (arg={node.arg} >= {idx}).",
                node_idx=idx,
                details={"child_idx": node.arg, "field": "arg"},
            )
    elif isinstance(node, ExprBinOp):
        if node.left >= idx or node.right >= idx:
            raise TopologicalCycleError(
                f"{scope_label}: cycle/forward reference at node {idx} "
                f"(left={node.left}, right={node.right} must be < {idx}).",
                node_idx=idx,
                details={"left": node.left, "right": node.right},
            )
    elif isinstance(node, ExprIte):
        if node.cond >= idx or node.then_idx >= idx or node.else_idx >= idx:
            raise TopologicalCycleError(
                f"{scope_label}: cycle/forward reference at node {idx} "
                f"(cond={node.cond}, then_idx={node.then_idx}, else_idx={node.else_idx} must be < {idx}).",
                node_idx=idx,
                details={
                    "cond": node.cond,
                    "then_idx": node.then_idx,
                    "else_idx": node.else_idx,
                },
            )
    elif isinstance(node, ExprTupleProj):
        if node.tuple_idx >= idx:
            raise TopologicalCycleError(
                f"{scope_label}: cycle/forward reference at node {idx} "
                f"(tuple_idx={node.tuple_idx} >= {idx}).",
                node_idx=idx,
                details={"tuple_idx": node.tuple_idx},
            )


class ExprFiniteForAll(StrictModel):
    """Statically bounded universal quantifier unrolled over [lo, hi] (1 <= hi - lo + 1 <= 64)."""

    kind: Literal["finite_forall"]
    bound_var: str
    lo: int
    hi: int
    body_nodes: list[BodyExprNode]
    body_root: Annotated[int, Field(ge=0)]

    @model_validator(mode="after")
    def _validate_bounded_body(self) -> ExprFiniteForAll:
        if not self.bound_var.strip():
            raise CFSIRError(
                "ExprFiniteForAll bound_var must be non-empty.",
                port_id=self.bound_var,
                details={"bound_var": self.bound_var},
            )
        span = self.hi - self.lo + 1
        if self.hi < self.lo or span > 64:
            raise TopologicalCycleError(
                f"ExprFiniteForAll range [{self.lo}, {self.hi}] must have 1 <= hi - lo + 1 <= 64 "
                f"(got {span}).",
                details={"lo": self.lo, "hi": self.hi, "span": span},
            )
        if self.body_root >= len(self.body_nodes):
            raise TopologicalCycleError(
                f"ExprFiniteForAll body_root={self.body_root} out of bounds for "
                f"{len(self.body_nodes)} body_nodes.",
                node_idx=self.body_root,
                details={"body_root": self.body_root, "num_body_nodes": len(self.body_nodes)},
            )
        for bi, bn in enumerate(self.body_nodes):
            _validate_node_children(bn, bi, f"ExprFiniteForAll({self.bound_var!r}) body")
        return self


FlatExprNode = Union[
    ExprVar,
    ExprConst,
    ExprUnOp,
    ExprBinOp,
    ExprIte,
    ExprTupleProj,
    ExprFiniteForAll,
]


def _collect_free_vars(nodes: Iterable[FlatExprNode | BodyExprNode], bound: frozenset[str]) -> set[str]:
    free: set[str] = set()
    for node in nodes:
        if isinstance(node, ExprVar):
            if node.port_id not in bound:
                free.add(node.port_id)
        elif isinstance(node, ExprFiniteForAll):
            free.update(_collect_free_vars(node.body_nodes, bound | {node.bound_var}))
    return free


class ExprDAG(StrictModel):
    """Topologically sorted flat SSA expression DAG without schema $ref cycles."""

    nodes: Annotated[list[FlatExprNode], Field(min_length=1)]
    root_idx: Annotated[int, Field(ge=0)]

    @model_validator(mode="after")
    def _acyclic_topological(self) -> ExprDAG:
        n = len(self.nodes)
        if self.root_idx >= n:
            raise TopologicalCycleError(
                f"ExprDAG root_idx={self.root_idx} out of bounds for {n} nodes.",
                node_idx=self.root_idx,
                details={"root_idx": self.root_idx, "num_nodes": n},
            )
        for i, node in enumerate(self.nodes):
            if not isinstance(node, ExprFiniteForAll):
                _validate_node_children(node, i, "ExprDAG")
        return self

    def free_vars(self) -> set[str]:
        """Return all free port identifiers referenced outside enclosing finite_forall bindings."""
        return _collect_free_vars(self.nodes, frozenset())

    def bound_vars(self) -> set[str]:
        """Return all bound variable names introduced by ExprFiniteForAll nodes."""
        return {node.bound_var for node in self.nodes if isinstance(node, ExprFiniteForAll)}


__all__ = [
    "UnOpKind",
    "BinOpKind",
    "ExprVar",
    "ExprConst",
    "ExprUnOp",
    "ExprBinOp",
    "ExprIte",
    "ExprTupleProj",
    "BodyExprNode",
    "ExprFiniteForAll",
    "FlatExprNode",
    "ExprDAG",
]
