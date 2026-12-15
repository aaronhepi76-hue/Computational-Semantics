"""Pure-Python convenience builders for GroundVal and ExprDAG ASTs."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping, Sequence
from typing import Any, Literal

from fable_harness.ir.base import SemanticsMode
from fable_harness.ir.errors import CFSIRError, FootprintViolationError, TopologicalCycleError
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
from fable_harness.ir.formula_parser import (
    _as_str_list,
    _coerce_knob_values,
    _parse_relation_spec_item,
    _require_bool,
    coerce_ground_val_for_sort,
    is_bare_identifier,
    parse_expr,
    parse_query,
    parse_sort,
    resolve_port_sort_map,
    validate_question_against_org,
    wrap_expr_rel_spec,
)
from fable_harness.ir.organization import (
    AlgebraicReparamDecl,
    CompDecl,
    ComposeEntry,
    EditCompDeleteTag,
    EditCompositeTag,
    EditDecl,
    EditIdentityTag,
    EditNoOpTag,
    EditPortSetTag,
    EditRelationReplaceTag,
    EditReportingTag,
    ExtRel,
    FullRel,
    OrganizationIR,
    RelationEntry,
    RelationSpec,
    SMTFragment,
    SMTRel,
    SymFiniteRel,
    UnstatedRel,
)
from fable_harness.ir.primitives import DeclaredIndices
from fable_harness.ir.question import (
    QAttribute,
    QConsistent,
    QId,
    QObs,
    QProd,
    QPurposeAR,
    QRule,
    QueryAST,
    QuestionIR,
    RespectKind,
    ScopeExclusion,
)
from fable_harness.ir.sorts import (
    BoolSort,
    EnumSort,
    FiniteSetSort,
    GroundBitSet,
    GroundBool,
    GroundEnum,
    GroundInt,
    GroundReal,
    GroundTuple,
    GroundVal,
    IntRangeSort,
    IntSort,
    PortDecl,
    PortSort,
    RealSort,
    ScalarGroundVal,
    ScalarPortSort,
    ScalarSortUnion,
    SymbolicParamSort,
    TupleSort,
)
from fable_harness.ir.transport import (
    AnchorMapEntry,
    BoundaryMapEntry,
    CandidateAccountIR,
    EditMapEntry,
    PortMapEntry,
    TransportIR,
)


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


def bool_sort() -> BoolSort:
    return BoolSort(kind="bool")


def enum_sort(symbols: Sequence[str]) -> EnumSort:
    return EnumSort(kind="enum", symbols=list(symbols))


def int_range_sort(lo: int, hi: int) -> IntRangeSort:
    return IntRangeSort(kind="int_range", lo=lo, hi=hi)


def finite_set_sort(universe_size: int) -> FiniteSetSort:
    return FiniteSetSort(kind="finite_set", universe_size=universe_size)


def int_sort(
    lower_bound: int | None = None,
    upper_bound: int | None = None,
) -> IntSort:
    return IntSort(kind="int", lower_bound=lower_bound, upper_bound=upper_bound)


def real_sort(
    *,
    nonnegative: bool = False,
    strictly_positive: bool = False,
) -> RealSort:
    return RealSort(
        kind="real",
        nonnegative=nonnegative,
        strictly_positive=strictly_positive,
    )


def symbolic_param_sort(param_name: str, domain_card_bound: int) -> SymbolicParamSort:
    return SymbolicParamSort(
        kind="symbolic_param",
        param_name=param_name,
        domain_card_bound=domain_card_bound,
    )


def tuple_sort(
    field_sorts: Sequence[ScalarSortUnion | ScalarPortSort | str | Mapping[str, Any]],
) -> TupleSort:
    wrapped: list[ScalarPortSort] = []
    for fs in field_sorts:
        if isinstance(fs, ScalarPortSort):
            wrapped.append(fs)
        elif isinstance(fs, (str, Mapping)):
            parsed = parse_sort(fs)
            if isinstance(parsed, TupleSort):
                raise CFSIRError("TupleSort field sorts must be scalar sorts, not nested tuples.")
            wrapped.append(ScalarPortSort(sort=parsed))
        else:
            wrapped.append(ScalarPortSort(sort=fs))
    return TupleSort(kind="tuple", field_sorts=wrapped)


def port_decl(port_id: str, sort: PortSort | ScalarPortSort | str | Mapping[str, Any]) -> PortDecl:
    return PortDecl(port_id=port_id, sort=parse_sort(sort))


def comp_decl(comp_id: str, footprint: Sequence[str]) -> CompDecl:
    return CompDecl(comp_id=comp_id, footprint=list(footprint))


def full_rel() -> FullRel:
    return FullRel(kind="full_rel")


def unstated_rel(reason: str = "pending formalisation") -> UnstatedRel:
    return UnstatedRel(kind="unstated_rel", reason=reason)


PortSortsInput = (
    Mapping[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]
    | Sequence[PortDecl | tuple[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]]
    | OrganizationIR
    | None
)


def ext_rel(
    rows: Iterable[Sequence[Any]],
    *,
    footprint: Sequence[str] | None = None,
    port_sorts: PortSortsInput
    | Sequence[PortSort | ScalarPortSort | str | Mapping[str, Any]] = None,
) -> ExtRel:
    row_list = [list(row) for row in rows]
    if port_sorts is None:
        return ExtRel(
            kind="ext_rel",
            rows=[[_coerce_ground_val(cell) for cell in row] for row in row_list],
        )

    col_sorts: list[tuple[str | None, PortSort]] = []
    if footprint is not None:
        smap = resolve_port_sort_map(port_sorts)
        for pid in footprint:
            if pid not in smap:
                raise FootprintViolationError(
                    f"ext_rel footprint port {pid!r} is not declared in port_sorts.",
                    port_id=pid,
                )
            col_sorts.append((pid, smap[pid]))
    elif isinstance(port_sorts, OrganizationIR):
        col_sorts = [(p.port_id, p.sort) for p in port_sorts.ports]
    elif isinstance(port_sorts, Mapping):
        col_sorts = [(str(pid), parse_sort(ps)) for pid, ps in port_sorts.items()]
    elif isinstance(port_sorts, Sequence) and not isinstance(
        port_sorts, (str, bytes, bytearray)
    ):
        for el in port_sorts:
            if isinstance(el, PortDecl):
                col_sorts.append((el.port_id, el.sort))
            elif (
                isinstance(el, tuple)
                and len(el) == 2
                and isinstance(el[0], str)
            ):
                col_sorts.append((el[0], parse_sort(el[1])))
            else:
                col_sorts.append((None, parse_sort(el)))
    else:
        raise CFSIRError(
            f"Unsupported port_sorts container type {type(port_sorts).__name__} in ext_rel."
        )

    coerced_rows: list[list[GroundVal]] = []
    for r_idx, row in enumerate(row_list):
        if len(row) != len(col_sorts):
            raise CFSIRError(
                f"ext_rel row {r_idx} has arity {len(row)}, expected {len(col_sorts)}."
            )
        coerced_rows.append(
            [
                coerce_ground_val_for_sort(cell, psort, port_id=pid)
                for cell, (pid, psort) in zip(row, col_sorts)
            ]
        )
    return ExtRel(kind="ext_rel", rows=coerced_rows)


def sym_finite_rel(
    expr: ExprDAG | str,
    *,
    port_sorts: PortSortsInput = None,
) -> SymFiniteRel:
    sort_map = resolve_port_sort_map(port_sorts)
    dag = parse_expr(expr, port_sorts=sort_map or None) if isinstance(expr, str) else expr
    return SymFiniteRel(kind="sym_finite_rel", expr=dag)


def infer_smt_fragment(
    expr: ExprDAG | str,
    port_sorts: PortSortsInput = None,
) -> SMTFragment:
    """Infer the tightest supported SMTFragment (QF_BV / QF_NRA / QF_LRA / QF_LIA) for an ExprDAG or formula."""
    sort_map = resolve_port_sort_map(port_sorts)
    dag = parse_expr(expr, port_sorts=sort_map or None) if isinstance(expr, str) else expr

    has_bv = False
    has_real = False
    has_nonlinear = False

    def _scan_port_sort(ps: PortSort) -> None:
        nonlocal has_bv, has_real
        if isinstance(ps, TupleSort):
            for fs in ps.field_sorts:
                _scan_port_sort(fs.sort)
        elif isinstance(ps, FiniteSetSort):
            has_bv = True
        elif isinstance(ps, RealSort):
            has_real = True

    def _scan_const_val(gv: GroundVal) -> None:
        nonlocal has_bv, has_real
        if isinstance(gv, GroundTuple):
            for item in gv.items:
                _scan_const_val(item)
        elif isinstance(gv, GroundBitSet):
            has_bv = True
        elif isinstance(gv, GroundReal):
            has_real = True

    free_ports = dag.free_vars()
    ports_to_check = free_ports if free_ports else sort_map.keys()
    for pid in ports_to_check:
        if pid in sort_map:
            _scan_port_sort(sort_map[pid])

    def _walk(nodes: Sequence[FlatExprNode | BodyExprNode], bound_vars: frozenset[str]) -> list[int]:
        nonlocal has_bv, has_nonlinear
        degs: list[int] = []
        for node in nodes:
            if isinstance(node, ExprVar):
                if node.port_id not in bound_vars and node.port_id in sort_map:
                    _scan_port_sort(sort_map[node.port_id])
                degs.append(0 if node.port_id in bound_vars else 1)
            elif isinstance(node, ExprConst):
                _scan_const_val(node.val)
                degs.append(0)
            elif isinstance(node, ExprUnOp):
                a_deg = degs[node.arg] if node.arg < len(degs) else 0
                if node.op == "bv_not":
                    has_bv = True
                    degs.append(0)
                elif node.op == "neg":
                    degs.append(a_deg)
                else:
                    degs.append(0)
            elif isinstance(node, ExprBinOp):
                l_deg = degs[node.left] if node.left < len(degs) else 0
                r_deg = degs[node.right] if node.right < len(degs) else 0
                if node.op in ("bv_and", "bv_or", "bv_diff", "in_set"):
                    has_bv = True
                    degs.append(0)
                elif node.op in ("add", "sub"):
                    degs.append(max(l_deg, r_deg))
                elif node.op == "mul":
                    d = l_deg + r_deg
                    if d >= 2:
                        has_nonlinear = True
                    degs.append(d)
                else:
                    degs.append(0)
            elif isinstance(node, ExprIte):
                t_deg = degs[node.then_idx] if node.then_idx < len(degs) else 0
                e_deg = degs[node.else_idx] if node.else_idx < len(degs) else 0
                degs.append(max(t_deg, e_deg))
            elif isinstance(node, ExprTupleProj):
                tup_deg = degs[node.tuple_idx] if node.tuple_idx < len(degs) else 0
                degs.append(tup_deg)
            elif isinstance(node, ExprFiniteForAll):
                _walk(node.body_nodes, bound_vars | {node.bound_var})
                degs.append(0)
            else:
                degs.append(0)
        return degs

    _walk(dag.nodes, frozenset())

    if has_bv:
        return "QF_BV"
    if has_nonlinear:
        return "QF_NRA"
    if has_real:
        return "QF_LRA"
    return "QF_LIA"


def smt_rel(
    expr: ExprDAG | str,
    fragment: SMTFragment | None = None,
    *,
    port_sorts: PortSortsInput = None,
) -> SMTRel:
    sort_map = resolve_port_sort_map(port_sorts)
    dag = parse_expr(expr, port_sorts=sort_map or None) if isinstance(expr, str) else expr
    frag = infer_smt_fragment(dag, port_sorts=sort_map) if fragment is None else fragment
    return SMTRel(kind="smt_rel", fragment=frag, expr=dag)


def rel_entry(
    comp_id: str,
    spec: RelationSpec | ExprDAG | str | Mapping[str, Any],
    *,
    edit_id: str = "id",
    boundary_id: str = "b0",
    port_sorts: PortSortsInput = None,
) -> RelationEntry:
    if isinstance(spec, (ExtRel, SymFiniteRel, SMTRel, FullRel, UnstatedRel)):
        eff_spec: RelationSpec = spec
    else:
        sort_map = resolve_port_sort_map(port_sorts)
        parsed = _parse_relation_spec_item(spec, sort_map)
        eff_spec = wrap_expr_rel_spec(parsed, sort_map) if isinstance(parsed, ExprDAG) else parsed
    return RelationEntry(
        comp_id=comp_id,
        edit_id=edit_id,
        boundary_id=boundary_id,
        spec=eff_spec,
    )


def identity_edit_decl(edit_id: str = "id") -> EditDecl:
    return EditDecl(edit_id=edit_id, repl=[], edit_tag=EditIdentityTag(kind="identity"))


def noop_edit_decl(edit_id: str) -> EditDecl:
    return EditDecl(edit_id=edit_id, repl=[], edit_tag=EditNoOpTag(kind="no_op"))


def rel_replace_edit_decl(edit_id: str, repl: Sequence[str]) -> EditDecl:
    return EditDecl(
        edit_id=edit_id,
        repl=list(repl),
        edit_tag=EditRelationReplaceTag(kind="rel_replace"),
    )


def comp_delete_edit_decl(edit_id: str, deleted_comp_ids: Sequence[str]) -> EditDecl:
    del_list = list(deleted_comp_ids)
    return EditDecl(
        edit_id=edit_id,
        repl=del_list,
        edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=del_list),
    )


def reporting_edit_decl(
    edit_id: str,
    repl: Sequence[str],
    *,
    reported_port_id: str,
    source_port_id: str,
    reporting_comp_id: str | None = None,
) -> EditDecl:
    repl_list = list(repl)
    rep_cid = reporting_comp_id
    if rep_cid is None:
        if len(repl_list) == 1:
            rep_cid = repl_list[0]
        else:
            raise CFSIRError(
                "reporting_edit_decl requires explicit reporting_comp_id when len(repl) != 1.",
                edit_id=edit_id,
            )
    return EditDecl(
        edit_id=edit_id,
        repl=repl_list,
        edit_tag=EditReportingTag(
            kind="reporting_edit",
            reported_port_id=reported_port_id,
            source_port_id=source_port_id,
            reporting_comp_id=rep_cid,
        ),
    )


def port_map(
    target_port: str,
    source_ports: Sequence[str] | None = None,
    *,
    expr_map: ExprDAG | str | None = None,
    value_map: Sequence[tuple[Sequence[Any], Any]] | Mapping[Any, Any] | None = None,
    port_sorts: PortSortsInput = None,
    target_sort: PortSort | ScalarPortSort | str | Mapping[str, Any] | OrganizationIR | None = None,
) -> PortMapEntry:
    src_smap = resolve_port_sort_map(port_sorts)
    eff_expr = (
        parse_expr(expr_map, port_sorts=src_smap or None)
        if isinstance(expr_map, str)
        else expr_map
    )
    if source_ports is None:
        if eff_expr is not None:
            srcs = sorted(eff_expr.free_vars()) or [target_port]
        else:
            srcs = [target_port]
    else:
        srcs = _as_str_list(source_ports, field_name="source_ports")

    if isinstance(target_sort, OrganizationIR):
        tgt_smap = {p.port_id: p.sort for p in target_sort.ports}
        tgt_psort: PortSort | None = tgt_smap.get(target_port)
    elif target_sort is not None:
        tgt_psort = parse_sort(target_sort)
    else:
        tgt_psort = src_smap.get(target_port)

    def _coerce_src_cell(sp: str, sv: Any) -> GroundVal:
        if sp in src_smap:
            return coerce_ground_val_for_sort(sv, src_smap[sp], port_id=sp)
        return _coerce_ground_val(sv)

    def _coerce_tgt_cell(tv: Any) -> GroundVal:
        if tgt_psort is not None:
            return coerce_ground_val_for_sort(tv, tgt_psort, port_id=target_port)
        return _coerce_ground_val(tv)

    coerced_vmap: list[tuple[list[GroundVal], GroundVal]] | None = None
    if value_map is not None:
        if isinstance(value_map, Mapping):
            coerced_vmap = []
            for k_raw, tv in value_map.items():
                if len(srcs) == 1:
                    ps0 = src_smap.get(srcs[0])
                    if (
                        isinstance(k_raw, tuple)
                        and isinstance(ps0, TupleSort)
                        and len(k_raw) == len(ps0.field_sorts)
                    ):
                        svs_seq: list[Any] = [k_raw]
                    elif isinstance(k_raw, Sequence) and not isinstance(
                        k_raw, (str, bytes, bytearray)
                    ):
                        if len(k_raw) != 1:
                            raise CFSIRError(
                                f"port_map value_map key {k_raw!r} has {len(k_raw)} source value(s), "
                                f"expected 1 for source_ports {srcs}."
                            )
                        svs_seq = list(k_raw)
                    else:
                        svs_seq = [k_raw]
                else:
                    if (
                        not isinstance(k_raw, Sequence)
                        or isinstance(k_raw, (str, bytes, bytearray))
                        or len(k_raw) != len(srcs)
                    ):
                        raise CFSIRError(
                            f"port_map value_map key {k_raw!r} must have {len(srcs)} source value(s) "
                            f"matching source_ports {srcs}."
                        )
                    svs_seq = list(k_raw)
                coerced_vmap.append(
                    (
                        [_coerce_src_cell(sp, sv) for sp, sv in zip(srcs, svs_seq)],
                        _coerce_tgt_cell(tv),
                    )
                )
        else:
            coerced_vmap = []
            for idx, (svs, tv) in enumerate(value_map):
                sv_list = list(svs)
                if len(sv_list) != len(srcs):
                    raise CFSIRError(
                        f"port_map value_map entry {idx} has {len(sv_list)} source values, "
                        f"expected {len(srcs)} for source_ports {srcs}."
                    )
                coerced_vmap.append(
                    (
                        [_coerce_src_cell(sp, sv) for sp, sv in zip(srcs, sv_list)],
                        _coerce_tgt_cell(tv),
                    )
                )

    if eff_expr is None and coerced_vmap is None:
        if len(srcs) != 1:
            raise CFSIRError(
                f"port_map for {target_port!r} requires expr_map or value_map when source_ports has arity {len(srcs)} != 1.",
                port_id=target_port,
            )
        b = ExprBuilder()
        b.var(srcs[0])
        eff_expr = b.build()
    return PortMapEntry(
        target_port=target_port,
        source_ports=srcs,
        value_map=coerced_vmap,
        expr_map=eff_expr,
    )


def _resolve_knob_port_sort(
    port_id: str,
    port_sort: PortSort | ScalarPortSort | str | Mapping[str, Any] | None,
    port_sorts: PortSortsInput,
) -> PortSort | None:
    if port_sort is not None:
        return parse_sort(port_sort)
    if port_sorts is not None:
        return resolve_port_sort_map(port_sorts).get(port_id)
    return None


def _coerce_untyped_or_sorted_vals(
    raw: Any,
    psort: PortSort | None,
    port_id: str,
) -> list[GroundVal]:
    if psort is not None:
        return _coerce_knob_values(raw, psort, port_id)
    if isinstance(raw, Sequence) and not isinstance(raw, (str, bytes, bytearray)):
        return [_coerce_ground_val(v) for v in raw]
    return [_coerce_ground_val(raw)]


def port_set_edit_decl(
    edit_id: str,
    comp_id: str,
    port_id: str,
    target_values: Sequence[Any] | Any,
    boundaries: Sequence[str] = ("b0",),
    *,
    smt_fragment: SMTFragment | None = None,
    port_sort: PortSort | ScalarPortSort | str | Mapping[str, Any] | None = None,
    port_sorts: PortSortsInput = None,
) -> tuple[EditDecl, list[RelationEntry]]:
    psort = _resolve_knob_port_sort(port_id, port_sort, port_sorts)
    eff_frag = (
        ("QF_LRA" if isinstance(psort, RealSort) else None)
        if smt_fragment is None
        else smt_fragment
    )
    tvals = _coerce_untyped_or_sorted_vals(target_values, psort, port_id)
    ed = EditDecl(
        edit_id=edit_id,
        repl=[comp_id],
        edit_tag=EditPortSetTag(
            kind="port_set",
            port_id=port_id,
            assigned_comp_id=comp_id,
            target_values=tvals,
        ),
    )
    if eff_frag is None:
        spec: RelationSpec = ExtRel(kind="ext_rel", rows=[[gv] for gv in tvals])
    else:
        b = ExprBuilder()
        v_node = b.var(port_id)
        eq_nodes = [b.eq(v_node, b.const(gv)) for gv in tvals]
        b.or_(*eq_nodes)
        spec = SMTRel(kind="smt_rel", fragment=eff_frag, expr=b.build())
    rels = [
        RelationEntry(comp_id=comp_id, edit_id=edit_id, boundary_id=bnd, spec=spec)
        for bnd in boundaries
    ]
    return ed, rels


def make_port_set_knob(
    comp_id: str,
    port_id: str,
    edit_id: str,
    target_values: Sequence[Any] | Any,
    boundaries: Sequence[str] = ("b0",),
    *,
    baseline_values: Sequence[Any] | Any | None = None,
    identity_edit: str = "id",
    smt_fragment: SMTFragment | None = None,
    port_sort: PortSort | ScalarPortSort | str | Mapping[str, Any] | None = None,
    port_sorts: PortSortsInput = None,
) -> tuple[CompDecl, EditDecl, list[RelationEntry]]:
    """Build a dedicated 1-port pure-cylinder knob component, EditPortSetTag edit, and baseline/edit relations.

    Place this component in ``active_gamma`` (anchored to its target twin) when ``edit_id`` drives
    contrast variation in ``C``, or in ``assembly_background`` when another active edit varies the outcome.
    """
    psort = _resolve_knob_port_sort(port_id, port_sort, port_sorts)
    eff_frag = (
        ("QF_LRA" if isinstance(psort, RealSort) else None)
        if smt_fragment is None
        else smt_fragment
    )
    comp = CompDecl(comp_id=comp_id, footprint=[port_id])
    if baseline_values is None:
        base_spec: RelationSpec = FullRel(kind="full_rel")
    else:
        bvals = _coerce_untyped_or_sorted_vals(baseline_values, psort, port_id)
        if eff_frag is None:
            base_spec = ExtRel(kind="ext_rel", rows=[[gv] for gv in bvals])
        else:
            b = ExprBuilder()
            v_node = b.var(port_id)
            eq_nodes = [b.eq(v_node, b.const(gv)) for gv in bvals]
            b.or_(*eq_nodes)
            base_spec = SMTRel(kind="smt_rel", fragment=eff_frag, expr=b.build())
    base_rels = [
        RelationEntry(
            comp_id=comp_id,
            edit_id=identity_edit,
            boundary_id=bnd,
            spec=base_spec,
        )
        for bnd in boundaries
    ]
    ed, edit_rels = port_set_edit_decl(
        edit_id,
        comp_id,
        port_id,
        target_values,
        boundaries=boundaries,
        smt_fragment=eff_frag,
        port_sort=psort,
    )
    return comp, ed, base_rels + edit_rels


def default_indices(
    *,
    grain_l: str = "l_default",
    boundary_beta: str = "b0",
    continuity_omega: str = "Omega_default",
    contract_id: str = "C_default",
    standard_or_metric: str | None = None,
) -> DeclaredIndices:
    """Return a default DeclaredIndices record for rapid QuestionIR and account checks."""
    return DeclaredIndices(
        grain_l=grain_l,
        boundary_beta=boundary_beta,
        continuity_omega=continuity_omega,
        contract_id=contract_id,
        standard_or_metric=standard_or_metric,
    )


def scope_exclusion(
    edit_id: str,
    rationale: str = "Outside contract scope for this question.",
    *,
    reason_kind: Literal[
        "physical_scope",
        "formal_scope",
        "normal_condition",
        "omission_role_limit",
        "fairness_criterion",
    ] = "formal_scope",
) -> ScopeExclusion:
    """Build a ScopeExclusion declaring why an admitted edit lies outside contract C."""
    return ScopeExclusion(edit_id=edit_id, reason_kind=reason_kind, rationale=rationale)


def algebraic_reparam(
    orig_expr_desc: str,
    auxiliary_port_id: str,
    *,
    monotonic_domain_guard: str = "domain > 0",
    isomorphism_rationale: str = "Strictly monotone bijection on stated domain.",
) -> AlgebraicReparamDecl:
    """Build an AlgebraicReparamDecl documenting an order-isomorphic algebraic reparameterization."""
    return AlgebraicReparamDecl(
        orig_expr_desc=orig_expr_desc,
        auxiliary_port_id=auxiliary_port_id,
        monotonic_domain_guard=monotonic_domain_guard,
        isomorphism_rationale=isomorphism_rationale,
    )


def _extract_queried_target_ports(query: QueryAST) -> list[str]:
    if isinstance(query, QProd):
        return list(dict.fromkeys(query.target_ports))
    if isinstance(query, QId):
        return sorted(set(query.obs_ports) | query.feature_expr.free_vars())
    if isinstance(query, QObs):
        inv_vars = query.invariant_expr.free_vars() if query.invariant_expr is not None else set()
        return sorted(query.start_pred.free_vars() | query.goal_pred.free_vars() | inv_vars)
    if isinstance(query, QRule):
        return list(dict.fromkeys([*query.state_ports, *query.status_ports]))
    if isinstance(query, QPurposeAR):
        return list(
            dict.fromkeys(
                [
                    *query.effect_ports,
                    query.action_port,
                    query.context_port,
                    *sorted(query.goal_pred.free_vars()),
                ]
            )
        )
    if isinstance(query, QAttribute):
        return list(dict.fromkeys(query.outcome_ports))
    return []


def make_question(
    question_id: str,
    target_org: OrganizationIR | str,
    query: QueryAST | str | Sequence[str] | Mapping[str, Any],
    contract_pairs: Sequence[tuple[str, str] | str] | None = None,
    *,
    org_handle: str | None = None,
    baseline_boundary: str | None = None,
    scope_exclusions: Sequence[ScopeExclusion | tuple[str, str] | str] | None = None,
    auto_exclude_other_edits: bool = False,
    auto_exclusion_rationale: str = "Excluded from target contrast set C by pre-failure formal scope.",
    obligations_O: Sequence[str] = (),
    contract_provenance: Literal["declared", "selected", "constructed", "induced"] = "declared",
    inferred_respect: RespectKind | None = None,
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
    port_sorts: PortSortsInput = None,
) -> QuestionIR:
    """High-level builder for QuestionIR with query shorthand parsing, baseline completion, and validation."""
    if isinstance(target_org, OrganizationIR):
        eff_handle = org_handle or target_org.org_id
        b0 = baseline_boundary or target_org.boundaries[0]
        id_edit = target_org.identity_edit
        eff_sorts: PortSortsInput = target_org
    else:
        eff_handle = org_handle or target_org
        b0 = baseline_boundary or "b0"
        id_edit = "id"
        eff_sorts = port_sorts

    q_ast: QueryAST = parse_query(query, port_sorts=eff_sorts)

    excl_list: list[ScopeExclusion] = []
    seen_excl: set[str] = set()
    for item in scope_exclusions or ():
        if isinstance(item, ScopeExclusion):
            se = item
        elif isinstance(item, str):
            se = scope_exclusion(item)
        elif (
            isinstance(item, Sequence)
            and not isinstance(item, (bytes, bytearray, Mapping))
            and len(item) == 2
            and isinstance(item[0], str)
            and isinstance(item[1], str)
        ):
            se = scope_exclusion(item[0], item[1])
        else:
            raise CFSIRError(
                f"scope_exclusions entry must be ScopeExclusion, edit_id str, or (edit_id, rationale) pair, got {item!r}."
            )
        if se.edit_id not in seen_excl:
            seen_excl.add(se.edit_id)
            excl_list.append(se)

    if contract_pairs is None:
        if isinstance(target_org, OrganizationIR):
            pairs = [
                (ed.edit_id, b0) for ed in target_org.edits if ed.edit_id not in seen_excl
            ]
        else:
            pairs = [(id_edit, b0)]
    else:
        if isinstance(contract_pairs, (str, bytes, bytearray, Mapping)):
            raise CFSIRError(
                "contract_pairs must be a sequence of edit_id strings or (edit_id, boundary_id) pairs"
            )
        raw_pairs: list[tuple[str, str]] = []
        for item in contract_pairs:
            if isinstance(item, str):
                raw_pairs.append((item, b0))
            elif (
                not isinstance(item, (bytes, bytearray, Mapping))
                and hasattr(item, "__len__")
                and hasattr(item, "__getitem__")
            ):
                if len(item) != 2 or not isinstance(item[0], str) or not isinstance(item[1], str):
                    raise CFSIRError(
                        f"contract_pairs entry must be a 2-element (edit_id, boundary_id) pair, got {item!r}"
                    )
                raw_pairs.append((item[0], item[1]))
            else:
                raise CFSIRError(
                    f"contract_pairs entry must be edit_id str or (edit_id, boundary_id) pair, got {item!r}"
                )
        pairs = list(dict.fromkeys(raw_pairs))
        if (id_edit, b0) not in pairs:
            pairs = [(id_edit, b0), *pairs]

    _require_bool(auto_exclude_other_edits, field_name="auto_exclude_other_edits")
    if auto_exclude_other_edits and isinstance(target_org, OrganizationIR):
        c_edit_ids = {a for a, _ in pairs}
        for ed in target_org.edits:
            if ed.edit_id not in c_edit_ids and ed.edit_id not in seen_excl:
                seen_excl.add(ed.edit_id)
                excl_list.append(scope_exclusion(ed.edit_id, auto_exclusion_rationale))

    eff_respect: RespectKind = q_ast.kind if inferred_respect is None else inferred_respect
    q_ir = QuestionIR(
        question_id=question_id,
        org_handle=eff_handle,
        baseline_boundary=b0,
        contract_pairs=pairs,
        scope_exclusions=excl_list,
        query=q_ast,
        obligations_O=list(obligations_O),
        contract_provenance=contract_provenance,
        inferred_respect=eff_respect,
        cfs_semantics_mode=cfs_semantics_mode,
    )
    if isinstance(target_org, OrganizationIR):
        validate_question_against_org(q_ir, target_org)
    return q_ir


def make_qprod(
    target_ports: str | Sequence[str],
    *,
    partition_map: Sequence[tuple[Sequence[Any], str]] | Mapping[Any, str] | None = None,
    port_sorts: PortSortsInput = None,
) -> QProd:
    """Build a QProd production query accepting string/sequence target_ports and partition_map shorthand."""
    q_ast = parse_query(
        {
            "kind": "production",
            "target_ports": _as_str_list(target_ports, field_name="target_ports"),
            "partition_map": partition_map,
        },
        port_sorts=port_sorts,
    )
    assert isinstance(q_ast, QProd)
    return q_ast


def make_qid(
    obs_ports: str | Sequence[str],
    feature: str | ExprDAG,
    *,
    obs_value: Sequence[Any] | None = None,
    mode: Literal["fibre", "feature_set", "identified_bool"] = "identified_bool",
    port_sorts: PortSortsInput = None,
) -> QId:
    """Build a QId identification query accepting formula strings for feature_expr."""
    q_ast = parse_query(
        {
            "kind": "identification",
            "obs_ports": _as_str_list(obs_ports, field_name="obs_ports"),
            "feature": feature,
            "obs_values": obs_value,
            "mode": mode,
        },
        port_sorts=port_sorts,
    )
    assert isinstance(q_ast, QId)
    return q_ast


def make_qobs(
    start_pred: str | ExprDAG,
    goal_pred: str | ExprDAG,
    step_comp: str,
    *,
    invariant_expr: str | ExprDAG | None = None,
    port_sorts: PortSortsInput = None,
) -> QObs:
    """Build a QObs obstruction query accepting formula strings for predicates and invariants."""
    q_ast = parse_query(
        {
            "kind": "obstruction",
            "start_pred": start_pred,
            "goal_pred": goal_pred,
            "step_comp": step_comp,
            "invariant_expr": invariant_expr,
        },
        port_sorts=port_sorts,
    )
    assert isinstance(q_ast, QObs)
    return q_ast


def make_qrule(
    state_ports: str | Sequence[str],
    status_ports: str | Sequence[str],
    rule_comp: str,
    *,
    query_state: Sequence[Any] | None = None,
    port_sorts: PortSortsInput = None,
) -> QRule:
    """Build a QRule rule-status query accepting str/sequence ports and sort-coerced query_state."""
    q_ast = parse_query(
        {
            "kind": "rule_status",
            "state_ports": _as_str_list(state_ports, field_name="state_ports"),
            "status_ports": _as_str_list(status_ports, field_name="status_ports"),
            "rule_comp": rule_comp,
            "query_state": query_state,
        },
        port_sorts=port_sorts,
    )
    assert isinstance(q_ast, QRule)
    return q_ast


def make_qpurpose_ar(
    effect_ports: str | Sequence[str],
    action_port: str,
    action_val: Any,
    context_port: str,
    context_val: Any,
    goal_pred: str | ExprDAG,
    *,
    port_sorts: PortSortsInput = None,
) -> QPurposeAR:
    """Build a QPurposeAR purpose-achievement query accepting formula strings and shorthand values."""
    q_ast = parse_query(
        {
            "kind": "purpose_achievement",
            "effect_ports": _as_str_list(effect_ports, field_name="effect_ports"),
            "action_port": action_port,
            "action_val": action_val,
            "context_port": context_port,
            "context_val": context_val,
            "goal_pred": goal_pred,
        },
        port_sorts=port_sorts,
    )
    assert isinstance(q_ast, QPurposeAR)
    return q_ast


def make_qconsistent(axiom_comps: str | Sequence[str]) -> QConsistent:
    """Build a QConsistent axiom-consistency query accepting str or sequence component IDs."""
    return QConsistent(
        kind="consistency",
        axiom_comps=_as_str_list(axiom_comps, field_name="axiom_comps"),
    )


def make_qattribute(
    candidate_comps: str | Sequence[str],
    outcome_ports: str | Sequence[str],
) -> QAttribute:
    """Build a QAttribute attribution query accepting str or sequence IDs."""
    return QAttribute(
        kind="attribution",
        candidate_comps=_as_str_list(candidate_comps, field_name="candidate_comps"),
        outcome_ports=_as_str_list(outcome_ports, field_name="outcome_ports"),
    )


def make_transport(
    src_org: OrganizationIR | str,
    dst_org: OrganizationIR | str,
    *,
    transport_id: str = "tr_default",
    tau: Mapping[str, str] | Sequence[EditMapEntry | tuple[str, str]] | None = None,
    sigma: Mapping[str, str] | Sequence[BoundaryMapEntry | tuple[str, str]] | None = None,
    lam: Mapping[str, Sequence[str] | str]
    | Sequence[AnchorMapEntry | tuple[str, Sequence[str] | str]]
    | None = None,
    pi: Sequence[PortMapEntry | Mapping[str, Any] | str | tuple[str, Any]]
    | Mapping[str, PortMapEntry | ExprDAG | Mapping[str, Any] | str]
    | None = None,
    glossary: Mapping[str, Any] | None = None,
    direction: Literal["obf_to_canon", "canon_to_obf"] = "obf_to_canon",
) -> TransportIR:
    """High-level builder for TransportIR auto-mapping shared edits, boundaries, anchors, and ports."""
    src_id = src_org.org_id if isinstance(src_org, OrganizationIR) else src_org
    dst_id = dst_org.org_id if isinstance(dst_org, OrganizationIR) else dst_org
    both_orgs = isinstance(src_org, OrganizationIR) and isinstance(dst_org, OrganizationIR)

    if glossary is not None:
        if not isinstance(glossary, Mapping):
            raise CFSIRError("make_transport glossary must be a mapping.")
        if any(x is not None for x in (tau, sigma, lam, pi)):
            raise CFSIRError(
                "make_transport cannot combine glossary= with explicit tau, sigma, lam, or pi."
            )
        if not both_orgs:
            raise CFSIRError(
                "make_transport(..., glossary=...) requires both src_org and dst_org to be OrganizationIR instances."
            )
        assert isinstance(src_org, OrganizationIR) and isinstance(dst_org, OrganizationIR)
        allowed_glossary_keys = {
            "port_glossary",
            "comp_glossary",
            "edit_glossary",
            "boundary_glossary",
            "transport_id",
            "direction",
        }
        extra_g_keys = sorted(set(glossary.keys()) - allowed_glossary_keys)
        if extra_g_keys:
            raise CFSIRError(f"Unknown glossary mapping key(s): {extra_g_keys}.")
        port_glossary = glossary.get("port_glossary")
        comp_glossary = glossary.get("comp_glossary")
        if not isinstance(port_glossary, Mapping) or not isinstance(comp_glossary, Mapping):
            raise CFSIRError(
                "make_transport glossary requires mapping values for 'port_glossary' and 'comp_glossary'."
            )
        eff_dir = glossary.get("direction", direction)
        if eff_dir not in ("obf_to_canon", "canon_to_obf"):
            raise CFSIRError(
                f"Unsupported glossary direction {eff_dir!r}; expected 'obf_to_canon' or 'canon_to_obf'."
            )
        edit_glossary = glossary.get("edit_glossary")
        boundary_glossary = glossary.get("boundary_glossary")
        if edit_glossary is not None and not isinstance(edit_glossary, Mapping):
            raise CFSIRError("make_transport glossary['edit_glossary'] must be a mapping.")
        if boundary_glossary is not None and not isinstance(boundary_glossary, Mapping):
            raise CFSIRError("make_transport glossary['boundary_glossary'] must be a mapping.")
        raw_tr_id = glossary.get("transport_id")
        eff_tr_id = (
            str(raw_tr_id)
            if raw_tr_id is not None
            else (transport_id if transport_id != "tr_default" else None)
        )
        org_canon, org_obf = (src_org, dst_org) if eff_dir == "obf_to_canon" else (dst_org, src_org)
        return build_glossary_bijection_transport(
            org_canon,
            org_obf,
            port_glossary=port_glossary,
            comp_glossary=comp_glossary,
            edit_glossary=edit_glossary,
            boundary_glossary=boundary_glossary,
            transport_id=eff_tr_id,
            direction=eff_dir,
        )

    if tau is None:
        if both_orgs:
            assert isinstance(src_org, OrganizationIR) and isinstance(dst_org, OrganizationIR)
            dst_edit_ids = {ed.edit_id for ed in dst_org.edits}
            tau_entries = [EditMapEntry(src_edit=src_org.identity_edit, dst_edit=dst_org.identity_edit)]
            seen_tau = {src_org.identity_edit}
            for ed in src_org.edits:
                if ed.edit_id not in seen_tau and ed.edit_id in dst_edit_ids:
                    seen_tau.add(ed.edit_id)
                    tau_entries.append(EditMapEntry(src_edit=ed.edit_id, dst_edit=ed.edit_id))
        else:
            tau_entries = [EditMapEntry(src_edit="id", dst_edit="id")]
    elif isinstance(tau, Mapping):
        tau_entries = [EditMapEntry(src_edit=k, dst_edit=v) for k, v in tau.items()]
        if both_orgs:
            assert isinstance(src_org, OrganizationIR) and isinstance(dst_org, OrganizationIR)
            if src_org.identity_edit not in {e.src_edit for e in tau_entries}:
                tau_entries.insert(
                    0,
                    EditMapEntry(src_edit=src_org.identity_edit, dst_edit=dst_org.identity_edit),
                )
    else:
        tau_entries = [
            e
            if isinstance(e, EditMapEntry)
            else (
                EditMapEntry.model_validate(dict(e))
                if isinstance(e, Mapping)
                else EditMapEntry(src_edit=e[0], dst_edit=e[1])
            )
            for e in tau
        ]
        if both_orgs:
            assert isinstance(src_org, OrganizationIR) and isinstance(dst_org, OrganizationIR)
            if src_org.identity_edit not in {e.src_edit for e in tau_entries}:
                tau_entries.insert(
                    0,
                    EditMapEntry(src_edit=src_org.identity_edit, dst_edit=dst_org.identity_edit),
                )

    if sigma is None:
        if both_orgs:
            assert isinstance(src_org, OrganizationIR) and isinstance(dst_org, OrganizationIR)
            dst_bnds = set(dst_org.boundaries)
            sigma_entries = [
                BoundaryMapEntry(
                    src_boundary=src_org.boundaries[0],
                    dst_boundary=dst_org.boundaries[0],
                )
            ]
            seen_sig = {src_org.boundaries[0]}
            for b in src_org.boundaries:
                if b not in seen_sig and b in dst_bnds:
                    seen_sig.add(b)
                    sigma_entries.append(BoundaryMapEntry(src_boundary=b, dst_boundary=b))
        else:
            sigma_entries = [BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")]
    elif isinstance(sigma, Mapping):
        sigma_entries = [BoundaryMapEntry(src_boundary=k, dst_boundary=v) for k, v in sigma.items()]
    else:
        sigma_entries = [
            e
            if isinstance(e, BoundaryMapEntry)
            else (
                BoundaryMapEntry.model_validate(dict(e))
                if isinstance(e, Mapping)
                else BoundaryMapEntry(src_boundary=e[0], dst_boundary=e[1])
            )
            for e in sigma
        ]

    if lam is None:
        if both_orgs:
            assert isinstance(src_org, OrganizationIR) and isinstance(dst_org, OrganizationIR)
            src_comp_ids = {c.comp_id for c in src_org.components}
            lam_entries = [
                AnchorMapEntry(model_comp=c.comp_id, target_comps=[c.comp_id])
                for c in dst_org.components
                if c.comp_id in src_comp_ids
            ]
        else:
            lam_entries = []
    elif isinstance(lam, Mapping):
        lam_entries = [
            AnchorMapEntry(
                model_comp=k,
                target_comps=[v] if isinstance(v, str) else list(v),
            )
            for k, v in lam.items()
        ]
    else:
        lam_entries = [
            e
            if isinstance(e, AnchorMapEntry)
            else (
                AnchorMapEntry.model_validate(dict(e))
                if isinstance(e, Mapping)
                else AnchorMapEntry(
                    model_comp=e[0],
                    target_comps=[e[1]] if isinstance(e[1], str) else list(e[1]),
                )
            )
            for e in lam
        ]

    src_port_ids = {p.port_id for p in src_org.ports} if isinstance(src_org, OrganizationIR) else set()
    src_sorts = src_org.ports if isinstance(src_org, OrganizationIR) else None
    tgt_sort_org = dst_org if isinstance(dst_org, OrganizationIR) else None
    allowed_pm_keys = {"target_port", "source_ports", "value_map", "expr_map", "port_sorts", "target_sort"}

    def _build_pi_dict_entry(target_p: str | None, spec: Mapping[str, Any]) -> PortMapEntry:
        extra_pm = sorted(set(spec.keys()) - allowed_pm_keys)
        if extra_pm:
            raise CFSIRError(
                f"Unknown pi port_map spec key(s) {extra_pm} for target_port {target_p!r}.",
                port_id=target_p,
            )
        spec_tgt = spec.get("target_port")
        if spec_tgt is not None:
            if not isinstance(spec_tgt, str):
                raise CFSIRError(f"pi spec 'target_port' must be str, got {spec_tgt!r}.")
            if target_p is not None and spec_tgt != target_p:
                raise CFSIRError(
                    f"pi mapping key {target_p!r} disagrees with entry target_port {spec_tgt!r}.",
                    port_id=target_p,
                )
            eff_tgt = spec_tgt
        elif target_p is not None:
            eff_tgt = target_p
        else:
            raise CFSIRError("Sequence pi dict entry requires 'target_port'.")
        return port_map(
            eff_tgt,
            spec.get("source_ports"),
            expr_map=spec.get("expr_map"),
            value_map=spec.get("value_map"),
            port_sorts=spec.get("port_sorts", src_sorts),
            target_sort=spec.get("target_sort", tgt_sort_org),
        )

    def _build_pi_entry(target_p: str, val: Any) -> PortMapEntry:
        if isinstance(val, PortMapEntry):
            if val.target_port != target_p:
                raise CFSIRError(
                    f"pi mapping key {target_p!r} disagrees with PortMapEntry.target_port {val.target_port!r}.",
                    port_id=target_p,
                )
            return val
        if isinstance(val, str):
            s_val = val.strip()
            if s_val in src_port_ids or is_bare_identifier(s_val):
                return port_map(
                    target_p,
                    [s_val],
                    port_sorts=src_sorts,
                    target_sort=tgt_sort_org,
                )
            dag = parse_expr(s_val, port_sorts=src_sorts)
            return port_map(
                target_p,
                sorted(dag.free_vars()) or [target_p],
                expr_map=dag,
                port_sorts=src_sorts,
                target_sort=tgt_sort_org,
            )
        if isinstance(val, ExprDAG):
            return port_map(
                target_p,
                sorted(val.free_vars()) or [target_p],
                expr_map=val,
                port_sorts=src_sorts,
                target_sort=tgt_sort_org,
            )
        if isinstance(val, Mapping):
            return _build_pi_dict_entry(target_p, val)
        raise CFSIRError(
            f"Unsupported pi mapping value for target_port {target_p!r}.",
            port_id=target_p,
        )

    if pi is None:
        if both_orgs:
            assert isinstance(src_org, OrganizationIR) and isinstance(dst_org, OrganizationIR)
            pi_entries = [
                port_map(
                    p.port_id,
                    port_sorts=src_sorts,
                    target_sort=tgt_sort_org,
                )
                for p in dst_org.ports
                if p.port_id in src_port_ids
            ]
        else:
            pi_entries = []
    elif isinstance(pi, Mapping):
        pi_entries = [_build_pi_entry(str(target_p), val) for target_p, val in pi.items()]
    elif isinstance(pi, Sequence) and not isinstance(pi, (str, bytes, bytearray)):
        pi_entries = []
        for item in pi:
            if isinstance(item, PortMapEntry):
                pi_entries.append(item)
            elif isinstance(item, str):
                pi_entries.append(port_map(item, port_sorts=src_sorts, target_sort=tgt_sort_org))
            elif isinstance(item, Mapping):
                pi_entries.append(_build_pi_dict_entry(None, item))
            elif isinstance(item, Sequence) and not isinstance(item, (bytes, bytearray)) and len(item) == 2 and isinstance(item[0], str):
                pi_entries.append(_build_pi_entry(item[0], item[1]))
            else:
                raise CFSIRError(f"Unsupported sequence pi entry {item!r}.")
    else:
        raise CFSIRError(f"make_transport pi must be a mapping or sequence, got {type(pi).__name__}.")

    return TransportIR(
        transport_id=transport_id,
        src_org_id=src_id,
        dst_org_id=dst_id,
        tau=tau_entries,
        sigma=sigma_entries,
        lam=lam_entries,
        pi=pi_entries,
    )



def make_candidate_account(
    model_org: OrganizationIR,
    transport: TransportIR | Mapping[str, Any] | None,
    question: QuestionIR | str,
    active_gamma: Sequence[str] | None = None,
    *,
    target_org: OrganizationIR | None = None,
    candidate_id: str = "cand_default",
    question_handle: str | None = None,
    queried_e_ports: Sequence[str] | None = None,
    subnetwork_background: Sequence[str] | None = None,
    assembly_background: Sequence[str] | None = None,
    boundary_ans_ports_e: Sequence[str] = (),
    author_boundary_tag: Literal["inside_beta", "outside_beta"] = "inside_beta",
    cfs_semantics_mode: SemanticsMode | None = None,
    restatement_judgment: Mapping[str, Any] | None = None,
) -> CandidateAccountIR:
    """High-level builder for CandidateAccountIR auto-partitioning gamma and backgrounds."""
    if isinstance(transport, TransportIR):
        if target_org is not None and transport.src_org_id != target_org.org_id:
            raise CFSIRError(
                f"Transport src_org_id {transport.src_org_id!r} disagrees with target_org {target_org.org_id!r}."
            )
        eff_tr = transport
    elif transport is None:
        eff_tr = make_transport(target_org if target_org is not None else model_org, model_org)
    elif isinstance(transport, Mapping):
        allowed_tr_keys = {
            "transport_id",
            "src_org",
            "src_org_id",
            "dst_org",
            "dst_org_id",
            "tau",
            "sigma",
            "lam",
            "pi",
            "glossary",
            "port_glossary",
            "comp_glossary",
            "edit_glossary",
            "boundary_glossary",
            "direction",
        }
        extra_tr_keys = sorted(set(transport.keys()) - allowed_tr_keys)
        if extra_tr_keys:
            raise CFSIRError(f"Unknown transport mapping key(s): {extra_tr_keys}.")
        raw_src_org = transport.get("src_org")
        raw_src_id = transport.get("src_org_id")
        if raw_src_org is not None and not isinstance(raw_src_org, (OrganizationIR, str)):
            raise CFSIRError("transport['src_org'] must be OrganizationIR or str.")
        if raw_src_id is not None and not isinstance(raw_src_id, str):
            raise CFSIRError("transport['src_org_id'] must be str.")
        if raw_src_org is not None and raw_src_id is not None:
            s_id = raw_src_org.org_id if isinstance(raw_src_org, OrganizationIR) else raw_src_org
            if s_id != raw_src_id:
                raise CFSIRError(
                    f"transport['src_org'] ({s_id!r}) disagrees with transport['src_org_id'] ({raw_src_id!r})."
                )
        raw_dst_org = transport.get("dst_org")
        raw_dst_id = transport.get("dst_org_id")
        if raw_dst_org is not None:
            if not isinstance(raw_dst_org, (OrganizationIR, str)):
                raise CFSIRError("transport['dst_org'] must be OrganizationIR or str.")
            d_id = raw_dst_org.org_id if isinstance(raw_dst_org, OrganizationIR) else raw_dst_org
            if d_id != model_org.org_id:
                raise CFSIRError(
                    f"transport['dst_org'] ({d_id!r}) disagrees with model_org {model_org.org_id!r}."
                )
        if raw_dst_id is not None:
            if not isinstance(raw_dst_id, str):
                raise CFSIRError("transport['dst_org_id'] must be str.")
            if raw_dst_id != model_org.org_id:
                raise CFSIRError(
                    f"transport['dst_org_id'] ({raw_dst_id!r}) disagrees with model_org {model_org.org_id!r}."
                )
        tr_src: OrganizationIR | str | None = target_org
        if tr_src is not None:
            for cand_s in (raw_src_org, raw_src_id):
                if cand_s is not None:
                    cand_sid = cand_s.org_id if isinstance(cand_s, OrganizationIR) else cand_s
                    if cand_sid != tr_src.org_id:
                        raise CFSIRError(
                            f"transport source {cand_sid!r} disagrees with target_org {tr_src.org_id!r}."
                        )
        else:
            tr_src = raw_src_org if raw_src_org is not None else raw_src_id
        has_nested_glossary = "glossary" in transport and transport["glossary"] is not None
        flat_glossary_keys = {"port_glossary", "comp_glossary", "edit_glossary", "boundary_glossary"}
        present_flat_glossary = flat_glossary_keys & set(transport.keys())
        if has_nested_glossary and present_flat_glossary:
            raise CFSIRError(
                f"Cannot combine 'glossary' with flat glossary key(s): {sorted(present_flat_glossary)}."
            )
        if has_nested_glossary:
            tr_glossary: Any = transport["glossary"]
        elif present_flat_glossary:
            tr_glossary = {k: transport[k] for k in present_flat_glossary}
        else:
            tr_glossary = None
        if tr_src is None:
            if tr_glossary is not None:
                raise CFSIRError(
                    "make_candidate_account(..., transport={'glossary': ...}) requires target_org or src_org as OrganizationIR."
                )
            tr_src = model_org
        tr_dir = transport.get("direction")
        if tr_dir is not None and tr_dir not in ("obf_to_canon", "canon_to_obf"):
            raise CFSIRError(
                f"Unsupported transport direction {tr_dir!r}; expected 'obf_to_canon' or 'canon_to_obf'."
            )
        tr_kwargs: dict[str, Any] = {
            "tau": transport.get("tau"),
            "sigma": transport.get("sigma"),
            "lam": transport.get("lam"),
            "pi": transport.get("pi"),
            "glossary": tr_glossary,
        }
        if transport.get("transport_id") is not None:
            tr_kwargs["transport_id"] = str(transport["transport_id"])
        if tr_dir is not None:
            tr_kwargs["direction"] = tr_dir
        eff_tr = make_transport(tr_src, model_org, **tr_kwargs)
    else:
        raise CFSIRError(
            f"make_candidate_account transport must be TransportIR, mapping, or None, got {type(transport).__name__}."
        )

    q_handle = question_handle or (
        question.question_id if isinstance(question, QuestionIR) else question
    )
    eff_mode: SemanticsMode = cfs_semantics_mode or (
        question.cfs_semantics_mode if isinstance(question, QuestionIR) else "strengthened_v1"
    )

    if queried_e_ports is not None:
        q_e_ports = list(dict.fromkeys(queried_e_ports))
    elif isinstance(question, QuestionIR):
        q_d_set = set(_extract_queried_target_ports(question.query))
        q_e_ports = [
            pm.target_port
            for pm in eff_tr.pi
            if (
                (set(pm.expr_map.free_vars()) if pm.expr_map is not None else set())
                | (
                    set(pm.source_ports)
                    if pm.expr_map is None or bool(pm.value_map)
                    else set()
                )
            )
            & q_d_set
        ]
    else:
        q_e_ports = []

    comp_map = {c.comp_id: c for c in model_org.components}
    lam_map = {am.model_comp: list(am.target_comps) for am in eff_tr.lam}
    non_full_base = {
        rel.comp_id
        for rel in model_org.relations
        if rel.edit_id == model_org.identity_edit and not isinstance(rel.spec, FullRel)
    }
    q_e_set = set(q_e_ports)

    if active_gamma is None:
        cand1 = [
            c.comp_id
            for c in model_org.components
            if bool(lam_map.get(c.comp_id))
            and c.comp_id in non_full_base
            and not (q_e_set and set(c.footprint) <= q_e_set)
        ]
        cand2 = [
            c.comp_id
            for c in model_org.components
            if bool(lam_map.get(c.comp_id)) and c.comp_id in non_full_base
        ]
        cand3 = [c.comp_id for c in model_org.components if bool(lam_map.get(c.comp_id))]
        seed_gamma = cand1 or cand2 or cand3 or [model_org.components[0].comp_id]
    else:
        seed_gamma = list(dict.fromkeys(active_gamma))
        if not seed_gamma:
            raise CFSIRError(
                "active_gamma was given empty; omit it to let the builder choose, "
                "or name at least one component"
            )

    if subnetwork_background is None and assembly_background is None:
        eff_gamma, sub_bg, asm_bg = partition_candidate_background(
            model_org, eff_tr, seed_gamma, q_e_ports
        )
        if isinstance(question, QuestionIR):
            tau_map = {em.src_edit: em.dst_edit for em in eff_tr.tau}
            edit_map = {ed.edit_id: ed for ed in model_org.edits}
            contrast_tas = [
                tau_map[a]
                for a, _ in question.contract_pairs
                if a in tau_map
                and tau_map[a] != model_org.identity_edit
                and tau_map[a] in edit_map
            ]
            if contrast_tas and not any(
                set(edit_map[ta].repl) & set(eff_gamma) for ta in contrast_tas
            ):
                eff_set = set(eff_gamma)
                promoted: list[str] = []
                for ta in contrast_tas:
                    for cid in edit_map[ta].repl:
                        if (
                            cid in comp_map
                            and cid not in eff_set
                            and cid in non_full_base
                            and bool(lam_map.get(cid))
                            and not (q_e_set and set(comp_map[cid].footprint) <= q_e_set)
                        ):
                            eff_gamma.append(cid)
                            eff_set.add(cid)
                            promoted.append(cid)
                if promoted:
                    promoted_set = set(promoted)
                    sub_bg = [c for c in sub_bg if c not in promoted_set]
                    asm_bg = [c for c in asm_bg if c not in promoted_set]
    else:
        eff_gamma = list(seed_gamma)
        sub_bg = list(subnetwork_background or [])
        asm_bg = list(assembly_background or [])

    return CandidateAccountIR(
        candidate_id=candidate_id,
        question_handle=q_handle,
        model_org=model_org,
        transport=eff_tr,
        active_gamma=eff_gamma,
        subnetwork_background=sub_bg,
        assembly_background=asm_bg,
        boundary_ans_ports_e=list(boundary_ans_ports_e),
        author_boundary_tag=author_boundary_tag,
        cfs_semantics_mode=eff_mode,
        restatement_judgment=[] if restatement_judgment is None else [dict(restatement_judgment)],
    )


def make_organization(
    org_id: str,
    ports: Mapping[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]
    | Sequence[PortDecl | tuple[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]],
    components: Mapping[str, Sequence[str]] | Sequence[CompDecl | tuple[str, Sequence[str]]] | None = None,
    relations: Mapping[str, RelationSpec | ExprDAG | str | Mapping[str, Any]]
    | Sequence[
        RelationEntry
        | tuple[str, RelationSpec | ExprDAG | str | Mapping[str, Any]]
        | tuple[str, str, RelationSpec | ExprDAG | str | Mapping[str, Any]]
        | tuple[str, str, str, RelationSpec | ExprDAG | str | Mapping[str, Any]]
    ] = (),
    *,
    boundaries: Sequence[str] = ("b0",),
    identity_edit: str = "id",
    edits: Sequence[EditDecl | str | Mapping[str, Any] | tuple[str, Sequence[str]]]
    | Mapping[str, Sequence[str] | Mapping[str, Any] | EditDecl] = (),
    knobs: Sequence[Mapping[str, Any] | Sequence[Any]] = (),
    compose_table: Sequence[ComposeEntry | tuple[str, str, str]] = (),
    auto_fill_baseline_full_rel: bool = True,
) -> OrganizationIR:
    """High-level 1-shot builder for OrganizationIR reducing boilerplate.

    Accepts dict or sequence declarations for ports (including sort shorthands),
    optional components (inferring footprints from symbolic relations when omitted),
    knobs, compact edits, and relations (including formula strings, ``'full_rel'``,
    ``'unstated'``, ``comp[@edit[@boundary]]`` keys, and bare ExprDAGs auto-wrapped via
    ``SymFiniteRel`` / ``SMTRel``), auto-inserts the identity edit when missing, and
    optionally fills missing baseline component relations with ``FullRel``.
    """
    if isinstance(ports, Mapping):
        port_list = [PortDecl(port_id=str(pid), sort=parse_sort(psort)) for pid, psort in ports.items()]
    else:
        port_list = [
            p if isinstance(p, PortDecl) else PortDecl(port_id=str(p[0]), sort=parse_sort(p[1]))
            for p in ports
        ]
    sort_map = {p.port_id: p.sort for p in port_list}
    port_order_idx = {p.port_id: idx for idx, p in enumerate(port_list)}

    bnd_list = list(boundaries)
    default_bnd = bnd_list[0] if bnd_list else "b0"

    edit_list: list[EditDecl] = []
    extra_rels: list[RelationEntry] = []
    knob_comps: dict[str, CompDecl] = {}
    knob_baselines: dict[tuple[str, str], tuple[int, bool, RelationEntry]] = {}

    def _record_knob_comp(comp_id: str, port_id: str) -> None:
        if comp_id not in knob_comps:
            knob_comps[comp_id] = CompDecl(comp_id=comp_id, footprint=[port_id])
        elif port_id not in knob_comps[comp_id].footprint:
            knob_comps[comp_id] = CompDecl(
                comp_id=comp_id,
                footprint=[*knob_comps[comp_id].footprint, port_id],
            )

    def _emit_knob_rels(rels: Sequence[RelationEntry], *, explicit_baseline: bool) -> None:
        for rel in rels:
            if rel.edit_id != identity_edit:
                extra_rels.append(rel)
                continue
            key = (rel.comp_id, rel.boundary_id)
            prev = knob_baselines.get(key)
            if prev is None:
                knob_baselines[key] = (len(extra_rels), explicit_baseline, rel)
                extra_rels.append(rel)
            else:
                prev_idx, prev_explicit, prev_rel = prev
                if not explicit_baseline:
                    continue
                if not prev_explicit:
                    extra_rels[prev_idx] = rel
                    knob_baselines[key] = (prev_idx, True, rel)
                elif rel.spec != prev_rel.spec:
                    raise CFSIRError(
                        f"Conflicting baseline values for knob component {rel.comp_id!r} at boundary {rel.boundary_id!r}.",
                        comp_id=rel.comp_id,
                    )

    if isinstance(edits, Mapping):
        edits_iter: list[Any] = []
        for raw_eid_k, raw_ed_v in edits.items():
            eid_s = str(raw_eid_k)
            if isinstance(raw_ed_v, EditDecl):
                if raw_ed_v.edit_id != eid_s:
                    raise CFSIRError(
                        f"Edit mapping key {eid_s!r} disagrees with EditDecl.edit_id {raw_ed_v.edit_id!r}.",
                        edit_id=eid_s,
                    )
                edits_iter.append(raw_ed_v)
            elif isinstance(raw_ed_v, Mapping):
                ed_map = dict(raw_ed_v)
                if "edit_id" in ed_map and str(ed_map["edit_id"]) != eid_s:
                    raise CFSIRError(
                        f"Edit mapping key {eid_s!r} disagrees with edit_id {ed_map['edit_id']!r}.",
                        edit_id=eid_s,
                    )
                if "edit_tag" not in ed_map and "edit_id" not in ed_map:
                    ed_map["edit_id"] = eid_s
                edits_iter.append(ed_map)
            elif isinstance(raw_ed_v, Sequence) and not isinstance(raw_ed_v, (str, bytes, bytearray)):
                if not all(isinstance(c, str) for c in raw_ed_v):
                    raise CFSIRError(
                        f"edits[{eid_s!r}] target component list must contain only strings, got {raw_ed_v!r}.",
                        edit_id=eid_s,
                    )
                edits_iter.append({"edit_id": eid_s, "kind": "rel_replace", "repl": list(raw_ed_v)})
            else:
                raise CFSIRError(f"Unsupported edit mapping value {raw_ed_v!r} for {eid_s!r}.", edit_id=eid_s)
    elif isinstance(edits, Sequence) and not isinstance(edits, (str, bytes, bytearray)):
        edits_iter = list(edits)
    else:
        raise CFSIRError(
            f"make_organization edits must be a sequence or mapping, got {type(edits).__name__}."
        )

    for raw_ed in edits_iter:
        if isinstance(raw_ed, EditDecl):
            edit_list.append(raw_ed)
        elif isinstance(raw_ed, str):
            edit_list.append(
                identity_edit_decl(raw_ed) if raw_ed == identity_edit else noop_edit_decl(raw_ed)
            )
        elif (
            isinstance(raw_ed, Sequence)
            and not isinstance(raw_ed, (str, bytes, bytearray, Mapping))
        ):
            if len(raw_ed) != 2 or not isinstance(raw_ed[0], str):
                raise CFSIRError(
                    f"Tuple edit shorthand must be (edit_id, repl_comps), got {raw_ed!r}."
                )
            repl_seq = raw_ed[1]
            if (
                not isinstance(repl_seq, Sequence)
                or isinstance(repl_seq, (str, bytes, bytearray))
                or not all(isinstance(c, str) for c in repl_seq)
            ):
                raise CFSIRError(
                    f"Tuple edit repl for {raw_ed[0]!r} must be a sequence of component ID strings, got {repl_seq!r}."
                )
            edit_list.append(rel_replace_edit_decl(raw_ed[0], list(repl_seq)))
        elif isinstance(raw_ed, Mapping):
            if "edit_tag" in raw_ed:
                edit_list.append(EditDecl.model_validate(dict(raw_ed)))
                continue
            eid = str(raw_ed["edit_id"])
            ekind = str(raw_ed.get("kind") or ("identity" if eid == identity_edit else "no_op"))
            if ekind == "identity":
                edit_list.append(identity_edit_decl(eid))
            elif ekind == "no_op":
                edit_list.append(noop_edit_decl(eid))
            elif ekind == "rel_replace":
                edit_list.append(rel_replace_edit_decl(eid, _as_str_list(raw_ed["repl"], field_name="repl")))
            elif ekind == "comp_delete":
                raw_dels = raw_ed.get("deleted_comp_ids") if "deleted_comp_ids" in raw_ed else raw_ed["repl"]
                dels = _as_str_list(raw_dels, field_name="deleted_comp_ids")
                edit_list.append(comp_delete_edit_decl(eid, dels))
            elif ekind == "reporting_edit":
                raw_repl = raw_ed.get("repl") or [raw_ed["reporting_comp_id"]]
                edit_list.append(
                    reporting_edit_decl(
                        eid,
                        _as_str_list(raw_repl, field_name="repl"),
                        reported_port_id=str(raw_ed["reported_port_id"]),
                        source_port_id=str(raw_ed["source_port_id"]),
                        reporting_comp_id=raw_ed.get("reporting_comp_id"),
                    )
                )
            elif ekind == "port_set":
                cid = str(raw_ed["comp_id"])
                pid = str(raw_ed["port_id"])
                if pid not in sort_map:
                    raise CFSIRError(f"port_set edit {eid!r} references unknown port {pid!r}.", port_id=pid)
                psort = sort_map[pid]
                raw_vals = raw_ed.get("values") if "values" in raw_ed else raw_ed["target_values"]
                tvals = _coerce_knob_values(raw_vals, psort, pid)
                ebnds = list(raw_ed.get("boundaries") or bnd_list)
                frag_ps: SMTFragment | None = "QF_LRA" if isinstance(psort, RealSort) else None
                ed_obj, ps_rels = port_set_edit_decl(
                    eid, cid, pid, tvals, boundaries=ebnds, smt_fragment=frag_ps
                )
                edit_list.append(ed_obj)
                extra_rels.extend(ps_rels)
            else:
                raise CFSIRError(f"Unsupported edit kind {ekind!r} in {eid!r}.")
        else:
            raise CFSIRError(f"Unsupported edit declaration {raw_ed!r}.")

    for raw_knob in knobs:
        if isinstance(raw_knob, Mapping):
            cid = str(raw_knob["comp_id"])
            pid = str(raw_knob["port_id"])
            if pid not in sort_map:
                raise CFSIRError(f"Knob {cid!r} references unknown port {pid!r}.", comp_id=cid, port_id=pid)
            psort = sort_map[pid]
            kbnds = list(raw_knob.get("boundaries") or bnd_list)
            frag_k: SMTFragment | None = "QF_LRA" if isinstance(psort, RealSort) else None
            bvals = (
                _coerce_knob_values(raw_knob["baseline"], psort, pid)
                if raw_knob.get("baseline") is not None
                else None
            )
            if "edits" in raw_knob and isinstance(raw_knob["edits"], Mapping):
                edit_items = list(raw_knob["edits"].items())
            elif "edit_id" in raw_knob:
                v_raw = raw_knob.get("values") if "values" in raw_knob else raw_knob.get("target_values")
                edit_items = [(str(raw_knob["edit_id"]), v_raw)]
            else:
                edit_items = []
            if edit_items:
                first_eid, first_vals_raw = edit_items[0]
                first_vals = _coerce_knob_values(first_vals_raw, psort, pid)
                _kcomp, first_ed, first_rels = make_port_set_knob(
                    cid,
                    pid,
                    str(first_eid),
                    first_vals,
                    boundaries=kbnds,
                    baseline_values=bvals,
                    identity_edit=identity_edit,
                    smt_fragment=frag_k,
                )
                _record_knob_comp(cid, pid)
                edit_list.append(first_ed)
                _emit_knob_rels(first_rels, explicit_baseline=bvals is not None)
                for extra_eid, extra_vals_raw in edit_items[1:]:
                    extra_vals = _coerce_knob_values(extra_vals_raw, psort, pid)
                    extra_ed, extra_krels = port_set_edit_decl(
                        str(extra_eid), cid, pid, extra_vals, boundaries=kbnds, smt_fragment=frag_k
                    )
                    edit_list.append(extra_ed)
                    _emit_knob_rels(extra_krels, explicit_baseline=False)
            else:
                _record_knob_comp(cid, pid)
                if bvals is not None:
                    base_spec = _parse_relation_spec_item({"rows": [[bv] for bv in bvals]}, sort_map)
                else:
                    base_spec = full_rel()
                _emit_knob_rels(
                    [
                        RelationEntry(comp_id=cid, edit_id=identity_edit, boundary_id=b, spec=base_spec)  # type: ignore[arg-type]
                        for b in kbnds
                    ],
                    explicit_baseline=bvals is not None,
                )
        elif isinstance(raw_knob, (list, tuple)) and len(raw_knob) in (4, 5):
            cid, pid, eid, tvals_raw = raw_knob[0], raw_knob[1], raw_knob[2], raw_knob[3]
            bvals_raw = raw_knob[4] if len(raw_knob) == 5 else None
            if str(pid) not in sort_map:
                raise CFSIRError(f"Knob {cid!r} references unknown port {pid!r}.", comp_id=str(cid), port_id=str(pid))
            psort = sort_map[str(pid)]
            frag_k = "QF_LRA" if isinstance(psort, RealSort) else None
            tvals = _coerce_knob_values(tvals_raw, psort, str(pid))
            bvals = _coerce_knob_values(bvals_raw, psort, str(pid)) if bvals_raw is not None else None
            _kcomp, ked, krels = make_port_set_knob(
                str(cid),
                str(pid),
                str(eid),
                tvals,
                boundaries=bnd_list,
                baseline_values=bvals,
                identity_edit=identity_edit,
                smt_fragment=frag_k,
            )
            _record_knob_comp(str(cid), str(pid))
            edit_list.append(ked)
            _emit_knob_rels(krels, explicit_baseline=bvals is not None)
        else:
            raise CFSIRError(f"Unsupported knob specification {raw_knob!r}.")

    if identity_edit not in {ed.edit_id for ed in edit_list}:
        edit_list.insert(0, identity_edit_decl(identity_edit))

    compose_list = [
        ce
        if isinstance(ce, ComposeEntry)
        else ComposeEntry(second_edit=ce[0], first_edit=ce[1], result_edit=ce[2])
        for ce in compose_table
    ]

    def _coerce_spec(spec: RelationSpec | ExprDAG | str | Mapping[str, Any]) -> RelationSpec:
        parsed = _parse_relation_spec_item(spec, sort_map)
        if isinstance(parsed, ExprDAG):
            return wrap_expr_rel_spec(parsed, sort_map)
        return parsed

    rel_list: list[RelationEntry] = list(extra_rels)
    if isinstance(relations, Mapping):
        for raw_key, spec in relations.items():
            parts = str(raw_key).split("@")
            if len(parts) == 1:
                cid, eid, bid = parts[0], identity_edit, default_bnd
            elif len(parts) == 2:
                cid, eid, bid = parts[0], parts[1], default_bnd
            elif len(parts) == 3:
                cid, eid, bid = parts[0], parts[1], parts[2]
            else:
                raise CFSIRError(
                    f"Invalid relation key {raw_key!r}; expected comp[@edit[@boundary]]."
                )
            rel_list.append(
                RelationEntry(
                    comp_id=cid,
                    edit_id=eid,
                    boundary_id=bid,
                    spec=_coerce_spec(spec),
                )
            )
    else:
        for item in relations:
            if isinstance(item, RelationEntry):
                rel_list.append(item)
            elif len(item) == 2:
                cid, spec = item
                rel_list.append(
                    RelationEntry(
                        comp_id=cid,
                        edit_id=identity_edit,
                        boundary_id=default_bnd,
                        spec=_coerce_spec(spec),
                    )
                )
            elif len(item) == 3:
                cid, eid, spec = item
                rel_list.append(
                    RelationEntry(
                        comp_id=cid,
                        edit_id=eid,
                        boundary_id=default_bnd,
                        spec=_coerce_spec(spec),
                    )
                )
            elif len(item) == 4:
                cid, eid, bid, spec = item
                rel_list.append(
                    RelationEntry(
                        comp_id=cid,
                        edit_id=eid,
                        boundary_id=bid,
                        spec=_coerce_spec(spec),
                    )
                )
            else:
                raise CFSIRError(
                    f"Unsupported relation tuple length {len(item)} in make_organization."
                )

    _require_bool(auto_fill_baseline_full_rel, field_name="auto_fill_baseline_full_rel")
    comp_dict: dict[str, CompDecl] = {}
    if components is not None:
        if isinstance(components, Mapping):
            for cid, fp in components.items():
                cid_str = str(cid)
                if cid_str in comp_dict:
                    raise CFSIRError(f"Duplicate component declaration {cid_str!r}")
                comp_dict[cid_str] = CompDecl(comp_id=cid_str, footprint=list(fp))
        else:
            for c in components:
                if isinstance(c, CompDecl):
                    if c.comp_id in comp_dict:
                        raise CFSIRError(f"Duplicate component declaration {c.comp_id!r}")
                    comp_dict[c.comp_id] = c
                else:
                    if (
                        isinstance(c, (str, bytes, bytearray, Mapping))
                        or not hasattr(c, "__len__")
                        or not hasattr(c, "__getitem__")
                        or len(c) != 2
                    ):
                        raise CFSIRError(
                            f"Component entry must be CompDecl or (comp_id, footprint) pair, got {c!r}"
                        )
                    cid_str = str(c[0])
                    if cid_str in comp_dict:
                        raise CFSIRError(f"Duplicate component declaration {cid_str!r}")
                    comp_dict[cid_str] = CompDecl(comp_id=cid_str, footprint=list(c[1]))

    for cid, kc in knob_comps.items():
        comp_dict.setdefault(cid, kc)

    rels_by_comp: dict[str, list[RelationEntry]] = {}
    for re_entry in rel_list:
        rels_by_comp.setdefault(re_entry.comp_id, []).append(re_entry)

    for cid, c_rels in rels_by_comp.items():
        if cid in comp_dict:
            continue
        used_vars: set[str] = set()
        for re_entry in c_rels:
            if isinstance(re_entry.spec, (SMTRel, SymFiniteRel)):
                used_vars.update(re_entry.spec.expr.free_vars())
        if not used_vars:
            raise CFSIRError(
                f"Cannot infer footprint for component {cid!r} without symbolic SMTRel/SymFiniteRel; "
                "declare its footprint in 'components'.",
                comp_id=cid,
            )
        ordered_fp = sorted(used_vars, key=lambda pid: (port_order_idx.get(pid, 10**9), pid))
        comp_dict[cid] = CompDecl(comp_id=cid, footprint=ordered_fp)

    if components is None and not comp_dict:
        raise CFSIRError("make_organization requires components, knobs, or symbolic relations.")
    comp_list = list(comp_dict.values())

    if auto_fill_baseline_full_rel:
        seen_rel = {(r.comp_id, r.edit_id, r.boundary_id) for r in rel_list}
        for comp in comp_list:
            for bnd in bnd_list:
                if (comp.comp_id, identity_edit, bnd) not in seen_rel:
                    rel_list.append(
                        RelationEntry(
                            comp_id=comp.comp_id,
                            edit_id=identity_edit,
                            boundary_id=bnd,
                            spec=FullRel(kind="full_rel"),
                        )
                    )

    return OrganizationIR(
        org_id=org_id,
        ports=port_list,
        components=comp_list,
        boundaries=bnd_list,
        identity_edit=identity_edit,
        edits=edit_list,
        compose_table=compose_list,
        relations=rel_list,
    )


def build_glossary_bijection_transport(
    org_canon: OrganizationIR,
    org_obf: OrganizationIR,
    *,
    port_glossary: Mapping[str, str],
    comp_glossary: Mapping[str, str],
    edit_glossary: Mapping[str, str] | None = None,
    boundary_glossary: Mapping[str, str] | None = None,
    transport_id: str | None = None,
    direction: Literal["obf_to_canon", "canon_to_obf"] = "obf_to_canon",
) -> TransportIR:
    """Build a contravariant/covariant CFS TransportIR from surface glossary bijections.

    Glossaries map canonical identifiers (keys) to obfuscated/dual identifiers (values).
    - direction='obf_to_canon' treats org_canon as target D (src_org_id) and org_obf as
      candidate model E (dst_org_id), checking org_obf as an account of org_canon.
    - direction='canon_to_obf' reverses roles so org_obf is target D and org_canon is model E.
    """
    if len(set(port_glossary.values())) != len(port_glossary):
        raise CFSIRError("port_glossary values must be unique (bijection required).")
    if len(set(comp_glossary.values())) != len(comp_glossary):
        raise CFSIRError("comp_glossary values must be unique (bijection required).")

    if edit_glossary is None:
        obf_edit_ids = {ed.edit_id for ed in org_obf.edits}
        eff_edit_glossary: dict[str, str] = {org_canon.identity_edit: org_obf.identity_edit}
        for ed in org_canon.edits:
            if ed.edit_id != org_canon.identity_edit and ed.edit_id in obf_edit_ids:
                eff_edit_glossary[ed.edit_id] = ed.edit_id
    else:
        eff_edit_glossary = dict(edit_glossary)
        if org_canon.identity_edit not in eff_edit_glossary:
            eff_edit_glossary[org_canon.identity_edit] = org_obf.identity_edit
    if len(set(eff_edit_glossary.values())) != len(eff_edit_glossary):
        raise CFSIRError("edit_glossary values must be unique (bijection required).")

    if boundary_glossary is None:
        obf_bnds = set(org_obf.boundaries)
        eff_boundary_glossary: dict[str, str] = {org_canon.boundaries[0]: org_obf.boundaries[0]}
        for b in org_canon.boundaries:
            if b not in eff_boundary_glossary and b in obf_bnds:
                eff_boundary_glossary[b] = b
    else:
        eff_boundary_glossary = dict(boundary_glossary)
    if len(set(eff_boundary_glossary.values())) != len(eff_boundary_glossary):
        raise CFSIRError("boundary_glossary values must be unique (bijection required).")

    if direction == "obf_to_canon":
        tr_id = transport_id or f"tr_glossary_{org_canon.org_id}_to_{org_obf.org_id}"
        tau = eff_edit_glossary
        sigma = eff_boundary_glossary
        lam = {obf_c: [can_c] for can_c, obf_c in comp_glossary.items()}
        pi = {obf_p: can_p for can_p, obf_p in port_glossary.items()}
        return make_transport(
            org_canon,
            org_obf,
            transport_id=tr_id,
            tau=tau,
            sigma=sigma,
            lam=lam,
            pi=pi,
        )
    if direction == "canon_to_obf":
        tr_id = transport_id or f"tr_glossary_{org_obf.org_id}_to_{org_canon.org_id}"
        tau = {obf_e: can_e for can_e, obf_e in eff_edit_glossary.items()}
        sigma = {obf_b: can_b for can_b, obf_b in eff_boundary_glossary.items()}
        lam = {can_c: [obf_c] for can_c, obf_c in comp_glossary.items()}
        pi = dict(port_glossary)
        return make_transport(
            org_obf,
            org_canon,
            transport_id=tr_id,
            tau=tau,
            sigma=sigma,
            lam=lam,
            pi=pi,
        )
    raise CFSIRError(
        f"Unsupported direction {direction!r}; expected 'obf_to_canon' or 'canon_to_obf'."
    )


__all__ = [
    "bool_val",
    "int_val",
    "real_val",
    "enum_val",
    "bitset_val",
    "tuple_val",
    "bool_sort",
    "enum_sort",
    "int_range_sort",
    "finite_set_sort",
    "int_sort",
    "real_sort",
    "symbolic_param_sort",
    "tuple_sort",
    "port_decl",
    "comp_decl",
    "full_rel",
    "unstated_rel",
    "ext_rel",
    "sym_finite_rel",
    "infer_smt_fragment",
    "smt_rel",
    "rel_entry",
    "identity_edit_decl",
    "noop_edit_decl",
    "rel_replace_edit_decl",
    "comp_delete_edit_decl",
    "reporting_edit_decl",
    "port_map",
    "port_set_edit_decl",
    "make_port_set_knob",
    "ExprBuilder",
    "eq_const_dag",
    "eq_real_dag",
    "eq_two_consts_dag",
    "eq_var_dag",
    "partition_candidate_background",
    "PortSortsInput",
    "default_indices",
    "scope_exclusion",
    "algebraic_reparam",
    "make_qprod",
    "make_qid",
    "make_qobs",
    "make_qrule",
    "make_qpurpose_ar",
    "make_qconsistent",
    "make_qattribute",
    "make_question",
    "make_transport",
    "make_candidate_account",
    "make_organization",
    "build_glossary_bijection_transport",
    "parse_query",
    "resolve_port_sort_map",
]
