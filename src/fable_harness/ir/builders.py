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
    _coerce_knob_values,
    _parse_relation_spec_item,
    _require_bool,
    coerce_ground_val_for_sort,
    is_bare_identifier,
    parse_expr,
    parse_sort,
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


def ext_rel(rows: Iterable[Sequence[GroundVal | bool | int | str]]) -> ExtRel:
    return ExtRel(
        kind="ext_rel",
        rows=[[_coerce_ground_val(cell) for cell in row] for row in rows],
    )


def sym_finite_rel(
    expr: ExprDAG | str,
    *,
    port_sorts: Mapping[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]
    | Sequence[PortDecl]
    | None = None,
) -> SymFiniteRel:
    dag = parse_expr(expr, port_sorts=port_sorts) if isinstance(expr, str) else expr
    return SymFiniteRel(kind="sym_finite_rel", expr=dag)


def infer_smt_fragment(
    expr: ExprDAG,
    port_sorts: Mapping[str, PortSort] | Sequence[PortDecl] | None = None,
) -> SMTFragment:
    """Infer the tightest supported SMTFragment (QF_BV / QF_NRA / QF_LRA / QF_LIA) for an ExprDAG."""
    if port_sorts is None:
        sort_map: dict[str, PortSort] = {}
    elif isinstance(port_sorts, Mapping):
        sort_map = dict(port_sorts)
    else:
        sort_map = {pd.port_id: pd.sort for pd in port_sorts}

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

    free_ports = expr.free_vars()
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

    _walk(expr.nodes, frozenset())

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
    port_sorts: Mapping[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]
    | Sequence[PortDecl]
    | None = None,
) -> SMTRel:
    norm_sorts: Mapping[str, PortSort] | Sequence[PortDecl] | None
    if isinstance(port_sorts, Mapping):
        norm_sorts = {pid: parse_sort(ps) for pid, ps in port_sorts.items()}
    else:
        norm_sorts = port_sorts
    dag = parse_expr(expr, port_sorts=norm_sorts) if isinstance(expr, str) else expr
    frag = infer_smt_fragment(dag, port_sorts=norm_sorts) if fragment is None else fragment
    return SMTRel(kind="smt_rel", fragment=frag, expr=dag)


def rel_entry(
    comp_id: str,
    spec: RelationSpec,
    *,
    edit_id: str = "id",
    boundary_id: str = "b0",
) -> RelationEntry:
    return RelationEntry(
        comp_id=comp_id,
        edit_id=edit_id,
        boundary_id=boundary_id,
        spec=spec,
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
    value_map: Sequence[
        tuple[Sequence[GroundVal | bool | int | str], GroundVal | bool | int | str]
    ]
    | None = None,
    port_sorts: Mapping[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]
    | Sequence[PortDecl]
    | None = None,
) -> PortMapEntry:
    coerced_vmap = (
        None
        if value_map is None
        else [
            ([_coerce_ground_val(sv) for sv in svs], _coerce_ground_val(tv))
            for svs, tv in value_map
        ]
    )
    eff_expr = parse_expr(expr_map, port_sorts=port_sorts) if isinstance(expr_map, str) else expr_map
    if source_ports is None:
        if eff_expr is not None:
            srcs = sorted(eff_expr.free_vars()) or [target_port]
        else:
            srcs = [target_port]
    else:
        srcs = list(source_ports)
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


def port_set_edit_decl(
    edit_id: str,
    comp_id: str,
    port_id: str,
    target_values: Sequence[GroundVal | bool | int | str],
    boundaries: Sequence[str] = ("b0",),
    *,
    smt_fragment: SMTFragment | None = None,
) -> tuple[EditDecl, list[RelationEntry]]:
    tvals = [_coerce_ground_val(v) for v in target_values]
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
    if smt_fragment is None:
        spec: RelationSpec = ExtRel(kind="ext_rel", rows=[[gv] for gv in tvals])
    else:
        b = ExprBuilder()
        v_node = b.var(port_id)
        eq_nodes = [b.eq(v_node, b.const(gv)) for gv in tvals]
        b.or_(*eq_nodes)
        spec = SMTRel(kind="smt_rel", fragment=smt_fragment, expr=b.build())
    rels = [
        RelationEntry(comp_id=comp_id, edit_id=edit_id, boundary_id=bnd, spec=spec)
        for bnd in boundaries
    ]
    return ed, rels


def make_port_set_knob(
    comp_id: str,
    port_id: str,
    edit_id: str,
    target_values: Sequence[GroundVal | bool | int | str],
    boundaries: Sequence[str] = ("b0",),
    *,
    baseline_values: Sequence[GroundVal | bool | int | str] | None = None,
    identity_edit: str = "id",
    smt_fragment: SMTFragment | None = None,
) -> tuple[CompDecl, EditDecl, list[RelationEntry]]:
    """Build a dedicated 1-port pure-cylinder knob component, EditPortSetTag edit, and baseline/edit relations.

    Place this component in ``active_gamma`` (anchored to its target twin) when ``edit_id`` drives
    contrast variation in ``C``, or in ``assembly_background`` when another active edit varies the outcome.
    """
    comp = CompDecl(comp_id=comp_id, footprint=[port_id])
    if baseline_values is None:
        base_spec: RelationSpec = FullRel(kind="full_rel")
    else:
        bvals = [_coerce_ground_val(v) for v in baseline_values]
        if smt_fragment is None:
            base_spec = ExtRel(kind="ext_rel", rows=[[gv] for gv in bvals])
        else:
            b = ExprBuilder()
            v_node = b.var(port_id)
            eq_nodes = [b.eq(v_node, b.const(gv)) for gv in bvals]
            b.or_(*eq_nodes)
            base_spec = SMTRel(kind="smt_rel", fragment=smt_fragment, expr=b.build())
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
        smt_fragment=smt_fragment,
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
    query: QueryAST | Sequence[str],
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
) -> QuestionIR:
    """High-level builder for QuestionIR with auto-completed baseline pair and inferred respect."""
    if isinstance(target_org, OrganizationIR):
        eff_handle = org_handle or target_org.org_id
        b0 = baseline_boundary or target_org.boundaries[0]
        id_edit = target_org.identity_edit
    else:
        eff_handle = org_handle or target_org
        b0 = baseline_boundary or "b0"
        id_edit = "id"

    if isinstance(query, (QProd, QId, QObs, QRule, QPurposeAR, QConsistent, QAttribute)):
        q_ast: QueryAST = query
    elif isinstance(query, Sequence) and not isinstance(query, (str, bytes)):
        q_ast = QProd(kind="production", target_ports=list(query), partition_map=None)
    else:
        raise CFSIRError(
            "make_question requires a QueryAST object or a non-empty sequence of target port IDs.",
        )

    excl_list: list[ScopeExclusion] = []
    seen_excl: set[str] = set()
    for item in scope_exclusions or ():
        if isinstance(item, ScopeExclusion):
            se = item
        elif isinstance(item, str):
            se = scope_exclusion(item)
        else:
            se = scope_exclusion(item[0], item[1])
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


def make_qid(
    obs_ports: str | Sequence[str],
    feature: str | ExprDAG,
    *,
    obs_value: Sequence[GroundVal | bool | int | float | str] | None = None,
    mode: Literal["fibre", "feature_set", "identified_bool"] = "identified_bool",
    port_sorts: Mapping[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]
    | Sequence[PortDecl]
    | OrganizationIR
    | None = None,
) -> QId:
    """Build a QId identification query accepting formula strings for feature_expr."""
    obs_list = [obs_ports] if isinstance(obs_ports, str) else list(obs_ports)
    eff_sorts = port_sorts.ports if isinstance(port_sorts, OrganizationIR) else port_sorts
    feat_dag = parse_expr(feature, port_sorts=eff_sorts) if isinstance(feature, str) else feature
    coerced_obs: list[GroundVal] | None = None
    if obs_value is not None:
        if len(obs_value) != len(obs_list):
            raise CFSIRError(
                f"obs_value length ({len(obs_value)}) does not match obs_ports length ({len(obs_list)})."
            )
        if isinstance(eff_sorts, Mapping):
            sort_map = {pid: parse_sort(ps) for pid, ps in eff_sorts.items()}
        elif eff_sorts is not None:
            sort_map = {pd.port_id: pd.sort for pd in eff_sorts}
        else:
            sort_map = {}
        coerced_obs = [
            coerce_ground_val_for_sort(val, sort_map[pid], port_id=pid)
            if pid in sort_map
            else _coerce_ground_val(val)  # type: ignore[arg-type]
            for pid, val in zip(obs_list, obs_value)
        ]
    return QId(
        kind="identification",
        obs_ports=obs_list,
        feature_expr=feat_dag,
        obs_value=coerced_obs,
        mode=mode,
    )


def make_qobs(
    start_pred: str | ExprDAG,
    goal_pred: str | ExprDAG,
    step_comp: str,
    *,
    invariant_expr: str | ExprDAG | None = None,
    port_sorts: Mapping[str, PortSort | ScalarPortSort | str | Mapping[str, Any]]
    | Sequence[PortDecl]
    | OrganizationIR
    | None = None,
) -> QObs:
    """Build a QObs obstruction query accepting formula strings for predicates and invariants."""
    eff_sorts = port_sorts.ports if isinstance(port_sorts, OrganizationIR) else port_sorts
    s_dag = parse_expr(start_pred, port_sorts=eff_sorts) if isinstance(start_pred, str) else start_pred
    g_dag = parse_expr(goal_pred, port_sorts=eff_sorts) if isinstance(goal_pred, str) else goal_pred
    inv_dag = (
        None
        if invariant_expr is None
        else (
            parse_expr(invariant_expr, port_sorts=eff_sorts)
            if isinstance(invariant_expr, str)
            else invariant_expr
        )
    )
    return QObs(
        kind="obstruction",
        start_pred=s_dag,
        goal_pred=g_dag,
        step_comp=step_comp,
        invariant_expr=inv_dag,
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
    pi: Sequence[PortMapEntry | str | tuple[str, str]]
    | Mapping[str, PortMapEntry | ExprDAG | str]
    | None = None,
) -> TransportIR:
    """High-level builder for TransportIR auto-mapping shared edits, boundaries, anchors, and ports."""
    src_id = src_org.org_id if isinstance(src_org, OrganizationIR) else src_org
    dst_id = dst_org.org_id if isinstance(dst_org, OrganizationIR) else dst_org
    both_orgs = isinstance(src_org, OrganizationIR) and isinstance(dst_org, OrganizationIR)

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
            e if isinstance(e, EditMapEntry) else EditMapEntry(src_edit=e[0], dst_edit=e[1])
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
            e if isinstance(e, BoundaryMapEntry) else BoundaryMapEntry(src_boundary=e[0], dst_boundary=e[1])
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
            else AnchorMapEntry(
                model_comp=e[0],
                target_comps=[e[1]] if isinstance(e[1], str) else list(e[1]),
            )
            for e in lam
        ]

    if pi is None:
        if both_orgs:
            assert isinstance(src_org, OrganizationIR) and isinstance(dst_org, OrganizationIR)
            src_port_ids = {p.port_id for p in src_org.ports}
            pi_entries = [
                port_map(p.port_id) for p in dst_org.ports if p.port_id in src_port_ids
            ]
        else:
            pi_entries = []
    elif isinstance(pi, Mapping):
        pi_entries = []
        src_port_ids = (
            {p.port_id for p in src_org.ports} if isinstance(src_org, OrganizationIR) else set()
        )
        src_sorts = src_org.ports if isinstance(src_org, OrganizationIR) else None
        for target_p, val in pi.items():
            if isinstance(val, PortMapEntry):
                pi_entries.append(val)
            elif isinstance(val, str):
                s_val = val.strip()
                if s_val in src_port_ids or is_bare_identifier(s_val):
                    pi_entries.append(port_map(target_p, [s_val]))
                else:
                    dag = parse_expr(s_val, port_sorts=src_sorts)
                    pi_entries.append(
                        port_map(target_p, sorted(dag.free_vars()) or [target_p], expr_map=dag)
                    )
            elif isinstance(val, ExprDAG):
                pi_entries.append(
                    port_map(target_p, sorted(val.free_vars()) or [target_p], expr_map=val)
                )
            else:
                raise CFSIRError(
                    f"Unsupported pi mapping value for target_port {target_p!r}.",
                    port_id=target_p,
                )
    else:
        pi_entries = []
        src_port_ids = (
            {p.port_id for p in src_org.ports} if isinstance(src_org, OrganizationIR) else set()
        )
        src_sorts = src_org.ports if isinstance(src_org, OrganizationIR) else None
        for item in pi:
            if isinstance(item, PortMapEntry):
                pi_entries.append(item)
            elif isinstance(item, str):
                pi_entries.append(port_map(item))
            else:
                target_p, rhs = item[0], item[1]
                s_rhs = rhs.strip()
                if s_rhs in src_port_ids or is_bare_identifier(s_rhs):
                    pi_entries.append(port_map(target_p, [s_rhs]))
                else:
                    dag = parse_expr(s_rhs, port_sorts=src_sorts)
                    pi_entries.append(
                        port_map(target_p, sorted(dag.free_vars()) or [target_p], expr_map=dag)
                    )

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
    transport: TransportIR,
    question: QuestionIR | str,
    active_gamma: Sequence[str] | None = None,
    *,
    candidate_id: str = "cand_default",
    question_handle: str | None = None,
    queried_e_ports: Sequence[str] | None = None,
    subnetwork_background: Sequence[str] | None = None,
    assembly_background: Sequence[str] | None = None,
    boundary_ans_ports_e: Sequence[str] = (),
    author_boundary_tag: Literal["inside_beta", "outside_beta"] = "inside_beta",
    cfs_semantics_mode: SemanticsMode | None = None,
) -> CandidateAccountIR:
    """High-level builder for CandidateAccountIR auto-partitioning gamma and backgrounds."""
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
            for pm in transport.pi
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
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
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

    if subnetwork_background is None and assembly_background is None:
        eff_gamma, sub_bg, asm_bg = partition_candidate_background(
            model_org, transport, seed_gamma, q_e_ports
        )
        if isinstance(question, QuestionIR):
            tau_map = {em.src_edit: em.dst_edit for em in transport.tau}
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
        transport=transport,
        active_gamma=eff_gamma,
        subnetwork_background=sub_bg,
        assembly_background=asm_bg,
        boundary_ans_ports_e=list(boundary_ans_ports_e),
        author_boundary_tag=author_boundary_tag,
        cfs_semantics_mode=eff_mode,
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
    edits: Sequence[EditDecl | str | Mapping[str, Any]] = (),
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

    for raw_ed in edits:
        if isinstance(raw_ed, EditDecl):
            edit_list.append(raw_ed)
        elif isinstance(raw_ed, str):
            edit_list.append(
                identity_edit_decl(raw_ed) if raw_ed == identity_edit else noop_edit_decl(raw_ed)
            )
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
                edit_list.append(rel_replace_edit_decl(eid, list(raw_ed["repl"])))
            elif ekind == "comp_delete":
                dels = list(raw_ed.get("deleted_comp_ids") or raw_ed["repl"])
                edit_list.append(comp_delete_edit_decl(eid, dels))
            elif ekind == "reporting_edit":
                edit_list.append(
                    reporting_edit_decl(
                        eid,
                        list(raw_ed.get("repl") or [raw_ed["reporting_comp_id"]]),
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
    "default_indices",
    "scope_exclusion",
    "algebraic_reparam",
    "make_qid",
    "make_qobs",
    "make_question",
    "make_transport",
    "make_candidate_account",
    "make_organization",
    "build_glossary_bijection_transport",
]
