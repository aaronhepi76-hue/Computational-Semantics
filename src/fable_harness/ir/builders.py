"""Pure-Python convenience builders for GroundVal and ExprDAG ASTs."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence

from fable_harness.ir.errors import CFSIRError, TopologicalCycleError
from fable_harness.ir.expr_dag import (
    BinOpKind,
    BodyExprNode,
    ExprBinOp,
    ExprConst,
    ExprDAG,
    ExprFiniteForAll,
    ExprIte,
    ExprTupleProj,
    ExprUnOp,
    ExprVar,
    FlatExprNode,
    UnOpKind,
)
from fable_harness.ir.organization import (
    EditCompositeTag,
    EditPortSetTag,
    FullRel,
    OrganizationIR,
)
from fable_harness.ir.sorts import (
    GroundBitSet,
    GroundBool,
    GroundEnum,
    GroundInt,
    GroundReal,
    GroundTuple,
    GroundVal,
    ScalarGroundVal,
)
from fable_harness.ir.transport import TransportIR


def bool_val(value: bool) -> GroundBool:
    return GroundBool(kind="bool", value=value)


def int_val(value: int) -> GroundInt:
    return GroundInt(kind="int", value=value)


def real_val(num: int, den: int = 1) -> GroundReal:
    return GroundReal(kind="real", num=num, den=den)


def enum_val(value: str) -> GroundEnum:
    return GroundEnum(kind="enum", value=value)


def bitset_val(*elements: int) -> GroundBitSet:
    return GroundBitSet(kind="finite_set", elements=list(elements))


def tuple_val(*items: ScalarGroundVal) -> GroundTuple:
    return GroundTuple(kind="tuple", items=list(items))


def _coerce_ground_val(val: GroundVal | bool | int | str) -> GroundVal:
    if isinstance(val, (GroundBool, GroundEnum, GroundInt, GroundReal, GroundBitSet, GroundTuple)):
        return val
    if isinstance(val, bool):
        return GroundBool(kind="bool", value=val)
    if isinstance(val, int):
        return GroundInt(kind="int", value=val)
    if isinstance(val, str):
        return GroundEnum(kind="enum", value=val)
    raise TypeError(f"Unsupported constant value type: {type(val).__name__}")


class ExprBuilder:
    """Imperative zero-eval builder producing topologically sorted ExprDAGs."""

    def __init__(self) -> None:
        self.nodes: list[FlatExprNode] = []

    def _add(self, node: FlatExprNode) -> int:
        idx = len(self.nodes)
        self.nodes.append(node)
        return idx

    def var(self, port_id: str) -> int:
        return self._add(ExprVar(kind="var", port_id=port_id))

    def const(self, val: GroundVal | bool | int | str) -> int:
        return self._add(ExprConst(kind="const", val=_coerce_ground_val(val)))

    def bool_const(self, value: bool) -> int:
        return self.const(bool_val(value))

    def int_const(self, value: int) -> int:
        return self.const(int_val(value))

    def real_const(self, num: int, den: int = 1) -> int:
        return self.const(real_val(num, den))

    def enum_const(self, value: str) -> int:
        return self.const(enum_val(value))

    def bitset_const(self, elements: Iterable[int]) -> int:
        return self.const(GroundBitSet(kind="finite_set", elements=list(elements)))

    def unop(self, op: UnOpKind, arg: int) -> int:
        return self._add(ExprUnOp(kind="unop", op=op, arg=arg))

    def not_(self, arg: int) -> int:
        return self.unop("not", arg)

    def neg(self, arg: int) -> int:
        return self.unop("neg", arg)

    def bv_not(self, arg: int) -> int:
        return self.unop("bv_not", arg)

    def binop(self, op: BinOpKind, left: int, right: int) -> int:
        return self._add(ExprBinOp(kind="binop", op=op, left=left, right=right))

    def and_(self, *args: int) -> int:
        if not args:
            return self.bool_const(True)
        cur = args[0]
        for nxt in args[1:]:
            cur = self.binop("and", cur, nxt)
        return cur

    def or_(self, *args: int) -> int:
        if not args:
            return self.bool_const(False)
        cur = args[0]
        for nxt in args[1:]:
            cur = self.binop("or", cur, nxt)
        return cur

    def implies(self, left: int, right: int) -> int:
        return self.binop("implies", left, right)

    def xor(self, left: int, right: int) -> int:
        return self.binop("xor", left, right)

    def iff(self, left: int, right: int) -> int:
        return self.binop("iff", left, right)

    def eq(self, left: int, right: int) -> int:
        return self.binop("eq", left, right)

    def neq(self, left: int, right: int) -> int:
        return self.binop("neq", left, right)

    def lt(self, left: int, right: int) -> int:
        return self.binop("lt", left, right)

    def le(self, left: int, right: int) -> int:
        return self.binop("le", left, right)

    def gt(self, left: int, right: int) -> int:
        return self.binop("gt", left, right)

    def ge(self, left: int, right: int) -> int:
        return self.binop("ge", left, right)

    def add(self, left: int, right: int) -> int:
        return self.binop("add", left, right)

    def sub(self, left: int, right: int) -> int:
        return self.binop("sub", left, right)

    def mul(self, left: int, right: int) -> int:
        return self.binop("mul", left, right)

    def mod(self, left: int, right: int) -> int:
        return self.binop("mod", left, right)

    def bv_and(self, left: int, right: int) -> int:
        return self.binop("bv_and", left, right)

    def bv_or(self, left: int, right: int) -> int:
        return self.binop("bv_or", left, right)

    def bv_diff(self, left: int, right: int) -> int:
        return self.binop("bv_diff", left, right)

    def in_set(self, elem: int, bitset: int) -> int:
        return self.binop("in_set", elem, bitset)

    def ite(self, cond: int, then_idx: int, else_idx: int) -> int:
        return self._add(ExprIte(kind="ite", cond=cond, then_idx=then_idx, else_idx=else_idx))

    def tuple_proj(self, tuple_idx: int, field_index: int) -> int:
        return self._add(ExprTupleProj(kind="tuple_proj", tuple_idx=tuple_idx, field_index=field_index))

    def finite_forall(
        self,
        bound_var: str,
        lo: int,
        hi: int,
        body: Callable[[ExprBuilder], int] | tuple[list[BodyExprNode], int],
    ) -> int:
        if callable(body):
            sub = ExprBuilder()
            body_root = body(sub)
            body_nodes: list[BodyExprNode] = []
            for bn in sub.nodes:
                if isinstance(bn, ExprFiniteForAll):
                    raise TopologicalCycleError(
                        "Nested ExprFiniteForAll is forbidden inside finite_forall body_nodes."
                    )
                body_nodes.append(bn)
        else:
            body_nodes, body_root = body
        return self._add(
            ExprFiniteForAll(
                kind="finite_forall",
                bound_var=bound_var,
                lo=lo,
                hi=hi,
                body_nodes=body_nodes,
                body_root=body_root,
            )
        )

    def build(self, root_idx: int | None = None) -> ExprDAG:
        idx = (len(self.nodes) - 1) if root_idx is None else root_idx
        return ExprDAG(nodes=self.nodes, root_idx=idx)


def eq_const_dag(port_id: str, val: GroundVal | bool | int | str) -> ExprDAG:
    """Build an ExprDAG asserting port_id == val."""
    b = ExprBuilder()
    b.eq(b.var(port_id), b.const(val))
    return b.build()


def eq_real_dag(port_id: str, num: int, den: int = 1) -> ExprDAG:
    """Build an ExprDAG asserting port_id == GroundReal(num, den)."""
    return eq_const_dag(port_id, real_val(num, den))


def eq_two_consts_dag(
    port_a: str,
    val_a: GroundVal | bool | int | str,
    port_b: str,
    val_b: GroundVal | bool | int | str,
) -> ExprDAG:
    """Build an ExprDAG asserting (port_a == val_a) and (port_b == val_b)."""
    b = ExprBuilder()
    c1 = b.eq(b.var(port_a), b.const(val_a))
    c2 = b.eq(b.var(port_b), b.const(val_b))
    b.and_(c1, c2)
    return b.build()


def eq_var_dag(left_port: str, right_port: str) -> ExprDAG:
    """Build an ExprDAG asserting left_port == right_port."""
    b = ExprBuilder()
    b.eq(b.var(left_port), b.var(right_port))
    return b.build()


def partition_candidate_background(
    model_org: OrganizationIR,
    transport: TransportIR,
    active_gamma: Sequence[str],
    queried_e_ports: Sequence[str],
) -> tuple[list[str], list[str], list[str]]:
    """Classify components into (effective_gamma, subnetwork_background, assembly_background)."""
    comp_map = {c.comp_id: c for c in model_org.components}
    for g in active_gamma:
        if g not in comp_map:
            raise CFSIRError(
                f"active_gamma component {g!r} not declared in model organization {model_org.org_id!r}.",
                comp_id=g,
            )

    port_set_comps: set[str] = set()
    for ed in model_org.edits:
        if isinstance(ed.edit_tag, EditPortSetTag):
            port_set_comps.add(ed.edit_tag.assigned_comp_id)
        elif isinstance(ed.edit_tag, EditCompositeTag):
            for st in ed.edit_tag.sub_tags:
                if isinstance(st, EditPortSetTag):
                    port_set_comps.add(st.assigned_comp_id)

    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    non_full_comps = {
        rel.comp_id for rel in model_org.relations if not isinstance(rel.spec, FullRel)
    }
    queried_set = set(queried_e_ports)

    effective_gamma = list(dict.fromkeys(active_gamma))
    gamma_set = set(effective_gamma)
    for comp in model_org.components:
        cid = comp.comp_id
        if cid in gamma_set or cid in port_set_comps:
            continue
        if (set(comp.footprint) & queried_set) and bool(lam_map.get(cid)):
            effective_gamma.append(cid)
            gamma_set.add(cid)

    sub_bg: list[str] = []
    asm_bg: list[str] = []
    gamma_ports = {p for g in effective_gamma for p in comp_map[g].footprint}
    for comp in model_org.components:
        cid = comp.comp_id
        if cid in gamma_set:
            continue
        fp_set = set(comp.footprint)
        if cid in port_set_comps:
            asm_bg.append(cid)
            continue
        if fp_set & queried_set:
            asm_bg.append(cid)
            continue
        touching_g = [g for g in effective_gamma if fp_set & set(comp_map[g].footprint)]
        if not touching_g:
            asm_bg.append(cid)
            continue
        c_anc = set(lam_map.get(cid, []))
        anchors_covered = (
            cid not in non_full_comps
            or (bool(c_anc) and all(c_anc <= set(lam_map.get(g, [])) for g in touching_g))
        )
        if fp_set <= gamma_ports and anchors_covered:
            sub_bg.append(cid)
        else:
            asm_bg.append(cid)

    return effective_gamma, sub_bg, asm_bg


__all__ = [
    "bool_val",
    "int_val",
    "real_val",
    "enum_val",
    "bitset_val",
    "tuple_val",
    "ExprBuilder",
    "eq_const_dag",
    "eq_real_dag",
    "eq_two_consts_dag",
    "eq_var_dag",
    "partition_candidate_background",
]
