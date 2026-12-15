"""Global fidelity (F2)+tau homomorphism, pullback (A)/QRange, unified NC++, and NonVacuous."""

from __future__ import annotations

import itertools
import json
import time
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass, replace
from typing import Any, Literal

import z3

from fable_harness.ir.base import SemanticsMode, ensure_unique_keys
from fable_harness.ir.builders import build_glossary_bijection_transport
from fable_harness.ir.errors import (
    CFSIRError,
    FootprintViolationError,
    FragmentViolationError,
)
from fable_harness.ir.expr_dag import (
    BodyExprNode,
    ExprConst,
    ExprDAG,
    ExprFiniteForAll,
    ExprVar,
    FlatExprNode,
)
from fable_harness.ir.formula_parser import (
    coerce_ground_val_for_sort,
    is_bare_identifier,
    parse_expr,
    parse_query,
)
from fable_harness.ir.organization import (
    CompDecl,
    EditCompDeleteTag,
    EditCompositeTag,
    EditDecl,
    EditNoOpTag,
    EditPortSetTag,
    EditRelationReplaceTag,
    EditReportingTag,
    ExtRel,
    FullRel,
    OrganizationIR,
    RelationEntry,
    RelationSpec,
    SMTRel,
    SymFiniteRel,
    UnstatedRel,
)
from fable_harness.ir.primitives import (
    DeclaredIndices,
    ScopeAndNormalLedger,
    ScopeLedgerEntry,
)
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
    ScalarSortUnion,
    SymbolicParamSort,
    TupleSort,
    validate_ground_val_against_sort,
)
from fable_harness.ir.transport import (
    AnchorMapEntry,
    CandidateAccountIR,
    PortMapEntry,
    TransportIR,
)
from fable_harness.ir.verdicts import (
    CounterexamplePayload,
    ExposureDefect,
    F1Counterexample,
    F2TauCounterexample,
    GivenDependency,
    NonCircularityDefect,
    NonVacuityDefect,
    PortValueBinding,
    QueryPushforwardCounterexample,
    TimeoutDiagnostic,
    VerdictEnvelope,
)
from fable_harness.kernel.algebra_checks import (
    check_boundary_baseline_closure,
    check_exposure_completeness,
    diagnose_background_placement,
    extract_minimal_unsat_core,
    resolve_axiom_bridge_comps,
    validate_static_and_algebra,
)
from fable_harness.kernel.f1_portfolio import (
    KernelResourceCaps,
    _expr_dag_is_nonlinear,
    _intersecting_subnetwork_bg,
    _validate_anchor_targets,
    _validate_e_comps,
    _validate_edit_boundary,
    _validate_pi_for_ports,
    compile_port_map_for_env,
    compile_port_map_with_defs,
    ensure_shared_context,
    verify_f1_portfolio,
)
from fable_harness.kernel.finite_eval import (
    can_use_finite_single_org,
    finite_proj_set,
    finite_sol_subnetwork,
    try_finite_eval_noncircular_answers,
    try_finite_f2_pairs,
    try_finite_query_fidelity,
)
from fable_harness.kernel.roles import infer_respect
from fable_harness.kernel.z3_compiler import (
    CompiledOrg,
    reports_approximate_values,
    _z3_and,
    _z3_or,
    canonical_ground_val_key,
)


@dataclass(frozen=True)
class QRangeEntry:
    """Single query evaluation entry inside QRange_C(t)."""

    query_id: str
    query: QueryAST
    factorizes: bool
    passes_a: bool
    verdict: VerdictEnvelope


@dataclass(frozen=True)
class QRangeResult:
    """Computed QRange_C(t) partition/query lattice summary."""

    qrange_ids: list[str]
    entries: dict[str, QRangeEntry]
    cfs_semantics_mode: SemanticsMode


@dataclass(frozen=True)
class IdentifiabilityReport:
    """Identifiability and observational ambiguity witnesses under Sol_D(edit, bnd)."""

    identified: bool | None
    obs_feasible: bool | None
    edit_id: str
    boundary_id: str
    obs_ports: list[str]
    target_ports: list[str]
    witness_pair: tuple[list[PortValueBinding], list[PortValueBinding]] | None
    status: Literal["identified", "ambiguous", "obs_infeasible", "unknown"]
    details_json: str


def _default_indices(contract_id: str = "kernel_contract") -> DeclaredIndices:
    return DeclaredIndices(
        grain_l="declared_default",
        boundary_beta="declared_default",
        continuity_omega="declared_default",
        contract_id=contract_id,
        standard_or_metric=None,
    )


def _resolve_semantics_mode(
    question: QuestionIR,
    cand: CandidateAccountIR | None,
    explicit_mode: SemanticsMode | None,
) -> SemanticsMode:
    if cand is not None and question.cfs_semantics_mode != cand.cfs_semantics_mode:
        raise CFSIRError(
            f"Semantics mode mismatch between QuestionIR {question.question_id!r} "
            f"({question.cfs_semantics_mode!r}) and CandidateAccountIR {cand.candidate_id!r} "
            f"({cand.cfs_semantics_mode!r}). Align both declarations to the same mode."
        )
    if explicit_mode is not None:
        return explicit_mode
    return cand.cfs_semantics_mode if cand is not None else question.cfs_semantics_mode


def _make_verdict(
    claim_name: str,
    status: Literal["certified", "conditional_certified", "refuted", "unsettled", "timeout"],
    indices: DeclaredIndices,
    cfs_semantics_mode: SemanticsMode,
    summary: str,
    counterexample: CounterexamplePayload | None,
    details: dict[str, Any],
    *,
    field_path: str = "candidate",
    unsettled_reasons: Sequence[str] = (),
) -> VerdictEnvelope:
    if "cfs_semantics_mode" not in details:
        details = {**details, "cfs_semantics_mode": cfs_semantics_mode}
    return VerdictEnvelope(
        claim_name=claim_name,
        status=status,
        indices=indices,
        cfs_semantics_mode=cfs_semantics_mode,
        given=[
            GivenDependency(
                source_kind="declared_input",
                field_path=field_path,
                summary=summary,
            )
        ],
        unsettled_reasons=list(unsettled_reasons),
        counterexample=counterexample,
        details_json=json.dumps(details, sort_keys=True, allow_nan=False),
    )


def _decode_bindings(
    co: CompiledOrg,
    model: z3.ModelRef,
    ports: Sequence[str],
    env: dict[str, list[z3.ExprRef]],
) -> list[PortValueBinding]:
    return [
        PortValueBinding(port_id=pid, value=co.decode_port_val(model, pid, env=env))
        for pid in sorted(dict.fromkeys(ports))
    ]


def _exprs_eq(ctx: z3.Context, lhs: Sequence[z3.ExprRef], rhs: Sequence[z3.ExprRef]) -> z3.BoolRef:
    return _z3_and(ctx, [lv == rv for lv, rv in zip(lhs, rhs)])


def _e_active_components(
    active_gamma: Sequence[str],
    subnetwork_background: Sequence[str] = (),
    assembly_background: Sequence[str] = (),
) -> list[str]:
    return list(dict.fromkeys([*active_gamma, *subnetwork_background, *assembly_background]))


def _e_subnetwork_ports(co_e: CompiledOrg, comps: Sequence[str]) -> list[str]:
    return sorted({w for k in comps for w in co_e.comps[k].footprint})


def _validate_e_comp_groups(
    co_e: CompiledOrg,
    active_gamma: Sequence[str],
    subnetwork_background: Sequence[str] = (),
    assembly_background: Sequence[str] = (),
) -> None:
    _validate_e_comps(co_e, active_gamma, "active_gamma")
    _validate_e_comps(co_e, subnetwork_background, "subnetwork_background")
    _validate_e_comps(co_e, assembly_background, "assembly_background")


def _validate_boundary_ans_ports(
    co_e: CompiledOrg,
    boundary_ans_ports_e: Sequence[str],
) -> None:
    for w in boundary_ans_ports_e:
        if w not in co_e.ports:
            raise CFSIRError(
                f"boundary_ans_ports_e references unknown port {w!r} in model organization {co_e.org.org_id!r}.",
                port_id=w,
            )


def _validate_transport_pairs(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    pairs_list: Sequence[tuple[str, str]],
    *,
    tau_map: dict[str, str] | None = None,
    sig_map: dict[str, str] | None = None,
    extra_pairs: Sequence[tuple[str, str]] = (),
) -> None:
    id_d = co_d.org.identity_edit
    id_e = co_e.org.identity_edit
    if id_d not in co_d.edits:
        raise CFSIRError(
            f"Unknown identity_edit {id_d!r} in organization {co_d.org.org_id!r}.",
            edit_id=id_d,
        )
    if id_e not in co_e.edits:
        raise CFSIRError(
            f"Unknown identity_edit {id_e!r} in model organization {co_e.org.org_id!r}.",
            edit_id=id_e,
        )
    tmap = tau_map if tau_map is not None else {m.src_edit: m.dst_edit for m in transport.tau}
    smap = sig_map if sig_map is not None else {m.src_boundary: m.dst_boundary for m in transport.sigma}
    for a, b in [*pairs_list, *extra_pairs]:
        if a not in tmap or b not in smap:
            raise CFSIRError(
                f"Transport {transport.transport_id!r} does not map contract pair ({a!r}, {b!r}).",
                edit_id=a,
                boundary_id=b,
            )
        _validate_edit_boundary(co_d, co_e, a, b, tmap[a], smap[b])


def _validate_pi_for_target_ports(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    target_ports: Sequence[str],
) -> None:
    pi_map = {pm.target_port: pm for pm in transport.pi}
    for w in target_ports:
        if w not in co_e.ports:
            raise CFSIRError(f"Unknown target port {w!r} in model organization.", port_id=w)
        pm = pi_map.get(w)
        if pm is None:
            raise CFSIRError(f"Port {w!r} is missing from transport.pi.", port_id=w)
        for sp in pm.source_ports:
            if sp not in co_d.ports:
                raise CFSIRError(
                    f"PortMapEntry {w!r} references unknown source port {sp!r}.",
                    port_id=sp,
                )
        target_sort = co_e.ports[w].sort
        if pm.expr_map is not None:
            target_tag = co_d._port_sort_to_tag(target_sort)
            raw_compiled = co_d.compile_expr(
                pm.expr_map,
                set(pm.source_ports),
                env=co_d.port_vars,
                require_bool=False,
                expected_sort_tag=target_tag,
            )
            raw_list = list(raw_compiled) if isinstance(target_sort, TupleSort) else [raw_compiled]
            field_sorts = co_e._port_field_sorts[w]
            if len(raw_list) != len(field_sorts):
                raise FragmentViolationError(
                    f"PortMapEntry {w!r} expr_map arity {len(raw_list)} != {len(field_sorts)}.",
                    port_id=w,
                )
            for fi, (ex, fs) in enumerate(zip(raw_list, field_sorts)):
                if isinstance(fs, RealSort) and z3.is_int(ex):
                    ex = z3.ToReal(ex)
                if isinstance(fs, RealSort) and not z3.is_real(ex):
                    raise FragmentViolationError(
                        f"PortMapEntry {w!r} field {fi} sort {ex.sort()} != Real.",
                        port_id=w,
                    )
        if pm.value_map is not None:
            seen_keys: dict[tuple[tuple[Any, ...], ...], tuple[Any, ...]] = {}
            for src_vals, dst_val in pm.value_map:
                if len(src_vals) != len(pm.source_ports):
                    raise CFSIRError(
                        f"PortMapEntry {w!r} value_map entry has {len(src_vals)} source values, "
                        f"expected {len(pm.source_ports)} for source_ports {pm.source_ports}.",
                        port_id=w,
                    )
                src_key = tuple(canonical_ground_val_key(gv) for gv in src_vals)
                dst_key = canonical_ground_val_key(dst_val)
                prev = seen_keys.get(src_key)
                if prev is not None and prev != dst_key:
                    raise CFSIRError(
                        f"PortMapEntry {w!r} value_map maps source tuple to conflicting outputs.",
                        port_id=w,
                    )
                if prev is not None:
                    continue
                seen_keys[src_key] = dst_key
                validate_ground_val_against_sort(dst_val, target_sort, port_id=w)
                for sp, gv in zip(pm.source_ports, src_vals):
                    validate_ground_val_against_sort(gv, co_d.ports[sp].sort, port_id=sp)


def _full_compose_map(co: CompiledOrg) -> dict[tuple[str, str], str]:
    comp_map = dict(co.compose_map)
    id_e = co.org.identity_edit
    for eid in co.edits:
        comp_map.setdefault((id_e, eid), eid)
        comp_map.setdefault((eid, id_e), eid)
    return comp_map


def _is_pure_lra_whole_system(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    e_comps: Sequence[str],
    v_e_sub: Sequence[str],
    pairs_list: Sequence[tuple[str, str]],
    tau_map: dict[str, str],
    sig_map: dict[str, str],
) -> bool:
    sorts_d = [fs for pid in co_d.port_order for fs in co_d._port_field_sorts[pid]]
    sorts_e = [fs for w in v_e_sub for fs in co_e._port_field_sorts[w]]
    if not (all(isinstance(s, RealSort) for s in sorts_d) and all(isinstance(s, RealSort) for s in sorts_e)):
        return False
    pi_map = {pm.target_port: pm for pm in transport.pi}
    for w in v_e_sub:
        pm = pi_map.get(w)
        if pm is not None and pm.expr_map is not None and _expr_dag_is_nonlinear(pm.expr_map):
            return False
    for a, b in pairs_list:
        ta, sb = tau_map[a], sig_map[b]
        for j in co_d.comps:
            spec = co_d.get_effective_rel_spec(j, a, b)
            if isinstance(spec, SMTRel) and (spec.fragment == "QF_NRA" or _expr_dag_is_nonlinear(spec.expr)):
                return False
        for k in e_comps:
            spec = co_e.get_effective_rel_spec(k, ta, sb)
            if isinstance(spec, SMTRel) and (spec.fragment == "QF_NRA" or _expr_dag_is_nonlinear(spec.expr)):
                return False
    return True


@reports_approximate_values
def check_f2_and_tau(
    co_d: CompiledOrg | OrganizationIR,
    co_e: CompiledOrg | OrganizationIR,
    transport: TransportIR,
    active_gamma: Sequence[str],
    contract_pairs: Sequence[tuple[str, str]],
    subnetwork_background: Sequence[str] = (),
    assembly_background: Sequence[str] = (),
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
    caps: KernelResourceCaps | None = None,
    indices: DeclaredIndices | None = None,
    claim_name: str = "check_f2_and_tau",
    *,
    _f1_certified_whole_target: bool = False,
) -> VerdictEnvelope:
    """Verify (F2) whole-target bidirectional fidelity and partial-monoid tau homomorphism."""
    active_caps = caps if caps is not None else KernelResourceCaps()
    active_indices = indices if indices is not None else _default_indices()
    co_d, co_e = ensure_shared_context(co_d, co_e)
    ctx = co_d.ctx

    _validate_e_comp_groups(co_e, active_gamma, subnetwork_background, assembly_background)
    _validate_anchor_targets(co_d, transport, active_gamma)
    e_comps_all = _e_active_components(active_gamma, subnetwork_background, assembly_background)
    pairs_list = list(dict.fromkeys(contract_pairs))
    tau_map = {m.src_edit: m.dst_edit for m in transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in transport.sigma}
    _validate_transport_pairs(
        co_d,
        co_e,
        transport,
        pairs_list,
        tau_map=tau_map,
        sig_map=sig_map,
    )

    summary = f"active_gamma={list(active_gamma)}, pairs={len(pairs_list)}"

    # 1. Identity preservation: tau(1_D) == 1_E.
    id_d = co_d.org.identity_edit
    id_e = co_e.org.identity_edit
    if tau_map.get(id_d) != id_e:
        cex = F2TauCounterexample(
            kind="f2_tau_counterexample",
            defect_kind="tau_identity",
            edit_id=id_d,
            boundary_id="",
            second_edit_id=None,
            witness_vals=[],
        )
        return _make_verdict(
            claim_name,
            "refuted",
            active_indices,
            cfs_semantics_mode,
            summary,
            cex,
            {"f2_passed": False, "tau_ok": False, "defect_kind": "tau_identity"},
        )

    # 2. Partial monoid homomorphism over A_C.
    a_c = {a for a, _ in pairs_list}
    d_comp_map = _full_compose_map(co_d)
    e_comp_map = _full_compose_map(co_e)
    for (a2, a1), comp_d in sorted(d_comp_map.items()):
        if a2 in a_c and a1 in a_c and comp_d in a_c:
            ta2 = tau_map.get(a2)
            ta1 = tau_map.get(a1)
            tcomp = tau_map.get(comp_d)
            if ta2 is None or ta1 is None or tcomp is None:
                cex = F2TauCounterexample(
                    kind="f2_tau_counterexample",
                    defect_kind="tau_homomorphism",
                    edit_id=a2,
                    boundary_id="",
                    second_edit_id=a1,
                    witness_vals=[],
                )
                return _make_verdict(
                    claim_name,
                    "refuted",
                    active_indices,
                    cfs_semantics_mode,
                    summary,
                    cex,
                    {"f2_passed": False, "tau_ok": False, "defect_kind": "tau_homomorphism"},
                )
            comp_e = e_comp_map.get((ta2, ta1))
            if comp_e != tcomp:
                cex = F2TauCounterexample(
                    kind="f2_tau_counterexample",
                    defect_kind="tau_homomorphism",
                    edit_id=a2,
                    boundary_id="",
                    second_edit_id=a1,
                    witness_vals=[],
                )
                return _make_verdict(
                    claim_name,
                    "refuted",
                    active_indices,
                    cfs_semantics_mode,
                    summary,
                    cex,
                    {
                        "f2_passed": False,
                        "tau_ok": False,
                        "defect_kind": "tau_homomorphism",
                        "expected_compose": tcomp,
                        "got_compose": comp_e,
                    },
                )

    # 3. Whole-target bidirectional equality pi[Sol_D(a, b)] == Sol_{E|Gamma}(tau(a), sigma(b)).
    v_e_sub = _e_subnetwork_ports(co_e, e_comps_all)
    if not v_e_sub:
        v_e_sub = list(co_e.port_order)
    _validate_pi_for_target_ports(co_d, co_e, transport, v_e_sub)

    f2_unsettled: set[str] = set()
    stated_pairs: list[tuple[str, str]] = []
    all_d_comps = list(co_d.comps.keys())
    for a, b in pairs_list:
        ta, sb = tau_map[a], sig_map[b]
        u_pair = co_d.unstated_triples_for(all_d_comps, [(a, b)]) + co_e.unstated_triples_for(
            e_comps_all, [(ta, sb)]
        )
        if u_pair:
            f2_unsettled.update(u_pair)
        else:
            stated_pairs.append((a, b))
    if f2_unsettled:
        _f1_certified_whole_target = False
    if f2_unsettled and not stated_pairs:
        sorted_f2_u = sorted(f2_unsettled)
        return _make_verdict(
            claim_name,
            "unsettled",
            active_indices,
            cfs_semantics_mode,
            summary,
            None,
            {
                "f2_passed": None,
                "tau_ok": True,
                "pairs_checked": 0,
                "unsettled_reasons": sorted_f2_u,
            },
            unsettled_reasons=sorted_f2_u,
        )

    if _f1_certified_whole_target:
        return _make_verdict(
            claim_name,
            "certified",
            active_indices,
            cfs_semantics_mode,
            summary,
            None,
            {"f2_passed": True, "tau_ok": True, "pairs_checked": len(pairs_list)},
        )

    res_fin_f2 = try_finite_f2_pairs(
        co_d, co_e, transport, e_comps_all, v_e_sub, stated_pairs, tau_map, sig_map, active_caps
    )
    if res_fin_f2 is not None:
        ok_f2_fin, cex_f2_fin, dkind_f2_fin = res_fin_f2
        if ok_f2_fin:
            if f2_unsettled:
                sorted_f2_u = sorted(f2_unsettled)
                return _make_verdict(
                    claim_name,
                    "unsettled",
                    active_indices,
                    cfs_semantics_mode,
                    summary,
                    None,
                    {
                        "f2_passed": None,
                        "tau_ok": True,
                        "pairs_checked": len(stated_pairs),
                        "unsettled_reasons": sorted_f2_u,
                    },
                    unsettled_reasons=sorted_f2_u,
                )
            return _make_verdict(
                claim_name,
                "certified",
                active_indices,
                cfs_semantics_mode,
                summary,
                None,
                {"f2_passed": True, "tau_ok": True, "pairs_checked": len(pairs_list)},
            )
        return _make_verdict(
            claim_name,
            "refuted",
            active_indices,
            cfs_semantics_mode,
            summary,
            cex_f2_fin,
            {"f2_passed": False, "tau_ok": True, "defect_kind": dkind_f2_fin},
        )

    z_env, z_vars, d_dom = co_d.make_fresh_port_env("__f2_z")
    y_env, _, e_dom = co_e.make_fresh_port_env("__f2_y", port_ids=v_e_sub)
    pi_exprs, pi_def = compile_port_map_for_env(
        co_d, co_e, transport, z_env, target_ports_e=v_e_sub
    )
    e_dom_on_pi = _z3_and(
        ctx, [co_e.domain_constraint_for_port(w, var_override=pi_exprs[w]) for w in v_e_sub]
    )
    pi_match = _z3_and(
        ctx, [pi_def] + [_exprs_eq(ctx, y_env[w], pi_exprs[w]) for w in v_e_sub]
    )

    is_lra = _is_pure_lra_whole_system(
        co_d, co_e, transport, e_comps_all, v_e_sub, stated_pairs, tau_map, sig_map
    )

    rel_d_cache: dict[tuple[str, str, str], z3.BoolRef] = {}
    rel_e_pi_cache: dict[tuple[str, str, str], z3.BoolRef] = {}
    rel_e_y_cache: dict[tuple[str, str, str], z3.BoolRef] = {}

    def _d_rel(j: str, a: str, b: str) -> z3.BoolRef:
        ed = co_d.edits[a]
        eff = a if (j in ed.repl and not isinstance(ed.edit_tag, EditNoOpTag)) else id_d
        key = (j, eff, b)
        if key not in rel_d_cache:
            rel_d_cache[key] = co_d.compile_component_rel(j, a, b, env=z_env)
        return rel_d_cache[key]

    def _e_rel_pi(k: str, ta: str, sb: str) -> z3.BoolRef:
        ed = co_e.edits[ta]
        eff = ta if (k in ed.repl and not isinstance(ed.edit_tag, EditNoOpTag)) else id_e
        key = (k, eff, sb)
        if key not in rel_e_pi_cache:
            rel_e_pi_cache[key] = co_e.compile_component_rel(k, ta, sb, env=pi_exprs)
        return rel_e_pi_cache[key]

    def _e_rel_y(k: str, ta: str, sb: str) -> z3.BoolRef:
        ed = co_e.edits[ta]
        eff = ta if (k in ed.repl and not isinstance(ed.edit_tag, EditNoOpTag)) else id_e
        key = (k, eff, sb)
        if key not in rel_e_y_cache:
            rel_e_y_cache[key] = co_e.compile_component_rel(k, ta, sb, env=y_env)
        return rel_e_y_cache[key]

    call_timeout = max(1, int(active_caps.per_call_timeout_ms))
    loop_cap_f2 = max(
        1,
        min(int(active_caps.per_loop_timeout_ms), int(active_caps.overall_timeout_ms))
        if active_caps.overall_timeout_ms is not None
        else int(active_caps.per_loop_timeout_ms),
    )
    t0_f2 = time.perf_counter()

    def _rem_f2_call_cap() -> tuple[int | None, bool, float]:
        elapsed_f2 = max(0.0, (time.perf_counter() - t0_f2) * 1000.0)
        rem_f2 = float(loop_cap_f2) - elapsed_f2
        if rem_f2 <= 0.0:
            return None, True, float(loop_cap_f2)
        eff_to = max(1, min(call_timeout, int(rem_f2)))
        throttled = rem_f2 < float(call_timeout)
        limit_f2 = float(loop_cap_f2) if throttled else float(min(call_timeout, loop_cap_f2))
        return eff_to, throttled, limit_f2

    pairs_to_check = list(stated_pairs)
    if (
        not is_lra
        and len(pairs_to_check) >= 2
        and call_timeout >= 100
        and loop_cap_f2 >= 100
        and not any(z3.is_real(v) for v in z_vars)
        and not any(z3.is_real(v) for w in v_e_sub for v in y_env[w])
    ):
        eff_fold_f, _, _ = _rem_f2_call_cap()
        if eff_fold_f is not None:
            p_f = [z3.Bool(f"__f2pf_{i}", ctx=ctx) for i in range(len(pairs_to_check))]
            sf_all = z3.Solver(ctx=ctx)
            sf_all.set("timeout", eff_fold_f)
            sf_all.add(z3.PbEq([(p, 1) for p in p_f], 1))
            sf_all.add(d_dom)
            for i, (a_i, b_i) in enumerate(pairs_to_check):
                ta_i, sb_i = tau_map[a_i], sig_map[b_i]
                sol_d_i = _z3_and(ctx, [_d_rel(j, a_i, b_i) for j in co_d.comps])
                sol_e_pi_i = _z3_and(
                    ctx, [pi_def, e_dom_on_pi] + [_e_rel_pi(k, ta_i, sb_i) for k in e_comps_all]
                )
                sf_all.add(z3.Implies(p_f[i], z3.And(sol_d_i, z3.Not(sol_e_pi_i))))
            res_ff = sf_all.check()
            if res_ff == z3.sat:
                m_ff = sf_all.model()
                fail_idx = next(
                    (i for i, p in enumerate(p_f) if z3.is_true(m_ff.eval(p, model_completion=True))),
                    0,
                )
                pairs_to_check = pairs_to_check[fail_idx:] + pairs_to_check[:fail_idx]
            elif res_ff == z3.unsat:
                eff_fold_b, _, _ = _rem_f2_call_cap()
                if eff_fold_b is not None:
                    p_b = [z3.Bool(f"__f2pb_{i}", ctx=ctx) for i in range(len(pairs_to_check))]
                    sb_all = z3.Solver(ctx=ctx)
                    sb_all.set("timeout", eff_fold_b)
                    sb_all.set("mbqi", True)
                    sb_all.add(z3.PbEq([(p, 1) for p in p_b], 1))
                    sb_all.add(e_dom)
                    ant_b: list[z3.BoolRef] = [d_dom]
                    for i, (a_i, b_i) in enumerate(pairs_to_check):
                        ta_i, sb_i = tau_map[a_i], sig_map[b_i]
                        sb_all.add(
                            z3.Implies(
                                p_b[i],
                                _z3_and(ctx, [_e_rel_y(k, ta_i, sb_i) for k in e_comps_all]),
                            )
                        )
                        ant_b.append(
                            z3.Implies(
                                p_b[i],
                                _z3_and(ctx, [_d_rel(j, a_i, b_i) for j in co_d.comps]),
                            )
                        )
                    if z_vars:
                        sb_all.add(z3.ForAll(z_vars, z3.Implies(_z3_and(ctx, ant_b), z3.Not(pi_match))))
                    else:
                        sb_all.add(z3.Not(_z3_and(ctx, ant_b + [pi_match])))
                    res_fb = sb_all.check()
                    if res_fb == z3.unsat:
                        if f2_unsettled:
                            sorted_f2_u = sorted(f2_unsettled)
                            return _make_verdict(
                                claim_name,
                                "unsettled",
                                active_indices,
                                cfs_semantics_mode,
                                summary,
                                None,
                                {
                                    "f2_passed": None,
                                    "tau_ok": True,
                                    "pairs_checked": len(stated_pairs),
                                    "unsettled_reasons": sorted_f2_u,
                                },
                                unsettled_reasons=sorted_f2_u,
                            )
                        return _make_verdict(
                            claim_name,
                            "certified",
                            active_indices,
                            cfs_semantics_mode,
                            summary,
                            None,
                            {"f2_passed": True, "tau_ok": True, "pairs_checked": len(pairs_list)},
                        )
                    if res_fb == z3.sat:
                        m_fb = sb_all.model()
                        fail_idx = next(
                            (i for i, p in enumerate(p_b) if z3.is_true(m_fb.eval(p, model_completion=True))),
                            0,
                        )
                        pairs_to_check = pairs_to_check[fail_idx:] + pairs_to_check[:fail_idx]

    for a, b in pairs_to_check:
        ta, sb = tau_map[a], sig_map[b]

        sol_d = _z3_and(ctx, [d_dom] + [_d_rel(j, a, b) for j in co_d.comps])
        sol_e_pi = _z3_and(ctx, [pi_def, e_dom_on_pi] + [_e_rel_pi(k, ta, sb) for k in e_comps_all])

        # Forward: exists z in Sol_D(a, b) such that pi(z) not in Sol_{E|Gamma}(tau(a), sigma(b)).
        eff_f, thr_f, lim_f = _rem_f2_call_cap()
        if eff_f is None:
            return _make_verdict(
                claim_name,
                "timeout",
                active_indices,
                cfs_semantics_mode,
                summary,
                TimeoutDiagnostic(
                    kind="timeout_diagnostic",
                    stage="f2_forward",
                    elapsed_ms=max(0.0, (time.perf_counter() - t0_f2) * 1000.0),
                    limit_ms=float(loop_cap_f2),
                    partial_subset_checked=[f"{a},{b}"],
                ),
                {"f2_passed": None, "tau_ok": True},
            )
        sf = z3.Solver(ctx=ctx)
        sf.set("timeout", eff_f)
        sf.add(sol_d)
        sf.add(z3.Not(sol_e_pi))
        res_f = sf.check()
        if res_f == z3.unknown:
            elapsed_f = max(0.0, (time.perf_counter() - t0_f2) * 1000.0)
            return _make_verdict(
                claim_name,
                "timeout",
                active_indices,
                cfs_semantics_mode,
                summary,
                TimeoutDiagnostic(
                    kind="timeout_diagnostic",
                    stage="f2_forward",
                    elapsed_ms=elapsed_f,
                    limit_ms=float(loop_cap_f2)
                    if (elapsed_f >= float(loop_cap_f2) or thr_f)
                    else lim_f,
                    partial_subset_checked=[f"{a},{b}"],
                ),
                {"f2_passed": None, "tau_ok": True},
            )
        if res_f == z3.sat:
            m_f = sf.model()
            wit_f = _decode_bindings(co_d, m_f, co_d.port_order, z_env)
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                cfs_semantics_mode,
                summary,
                F2TauCounterexample(
                    kind="f2_tau_counterexample",
                    defect_kind="f2_forward",
                    edit_id=a,
                    boundary_id=b,
                    second_edit_id=None,
                    witness_vals=wit_f,
                ),
                {"f2_passed": False, "tau_ok": True, "defect_kind": "f2_forward"},
            )

        # Backward: exists y in Sol_{E|Gamma}(tau(a), sigma(b)) with no z in Sol_D(a, b) mapping to y.
        sol_e_y = _z3_and(ctx, [e_dom] + [_e_rel_y(k, ta, sb) for k in e_comps_all])
        eff_b, thr_b, lim_b = _rem_f2_call_cap()
        if eff_b is None:
            return _make_verdict(
                claim_name,
                "timeout",
                active_indices,
                cfs_semantics_mode,
                summary,
                TimeoutDiagnostic(
                    kind="timeout_diagnostic",
                    stage="f2_backward",
                    elapsed_ms=max(0.0, (time.perf_counter() - t0_f2) * 1000.0),
                    limit_ms=float(loop_cap_f2),
                    partial_subset_checked=[f"{a},{b}"],
                ),
                {"f2_passed": None, "tau_ok": True},
            )

        if is_lra and z_vars:
            sb_sol = z3.Solver(ctx=ctx)
            sb_sol.set("timeout", eff_b)
            g = z3.Goal(ctx=ctx)
            g.add(z3.Exists(z_vars, _z3_and(ctx, [sol_d, pi_match])))
            try:
                qe_res = z3.TryFor(z3.Tactic("qe", ctx=ctx), eff_b)(g)
            except z3.Z3Exception:
                elapsed_qe = max(0.0, (time.perf_counter() - t0_f2) * 1000.0)
                return _make_verdict(
                    claim_name,
                    "timeout",
                    active_indices,
                    cfs_semantics_mode,
                    summary,
                    TimeoutDiagnostic(
                        kind="timeout_diagnostic",
                        stage="f2_backward_qe",
                        elapsed_ms=elapsed_qe,
                        limit_ms=float(loop_cap_f2)
                        if (elapsed_qe >= float(loop_cap_f2) or thr_b)
                        else lim_b,
                        partial_subset_checked=[f"{a},{b}"],
                    ),
                    {"f2_passed": None, "tau_ok": True},
                )
            proj_formula = (
                _z3_or(
                    ctx,
                    [_z3_and(ctx, list(sg)) if len(sg) > 0 else z3.BoolVal(True, ctx=ctx) for sg in qe_res],
                )
                if len(qe_res) > 0
                else z3.BoolVal(False, ctx=ctx)
            )
            sb_sol.add(sol_e_y)
            sb_sol.add(z3.Not(proj_formula))
            res_b = sb_sol.check()
        else:
            sb_sol = z3.Solver(ctx=ctx)
            sb_sol.set("timeout", eff_b)
            sb_sol.set("mbqi", True)
            sb_sol.add(sol_e_y)
            if z_vars:
                sb_sol.add(z3.ForAll(z_vars, z3.Implies(sol_d, z3.Not(pi_match))))
            else:
                sb_sol.add(z3.Not(_z3_and(ctx, [sol_d, pi_match])))
            res_b = sb_sol.check()
        if res_b == z3.unknown:
            elapsed_b = max(0.0, (time.perf_counter() - t0_f2) * 1000.0)
            return _make_verdict(
                claim_name,
                "timeout",
                active_indices,
                cfs_semantics_mode,
                summary,
                TimeoutDiagnostic(
                    kind="timeout_diagnostic",
                    stage="f2_backward",
                    elapsed_ms=elapsed_b,
                    limit_ms=float(loop_cap_f2)
                    if (elapsed_b >= float(loop_cap_f2) or thr_b)
                    else lim_b,
                    partial_subset_checked=[f"{a},{b}"],
                ),
                {"f2_passed": None, "tau_ok": True},
            )
        if res_b == z3.sat:
            m_b = sb_sol.model()
            wit_b = _decode_bindings(co_e, m_b, v_e_sub, y_env)
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                cfs_semantics_mode,
                summary,
                F2TauCounterexample(
                    kind="f2_tau_counterexample",
                    defect_kind="f2_backward",
                    edit_id=a,
                    boundary_id=b,
                    second_edit_id=None,
                    witness_vals=wit_b,
                ),
                {"f2_passed": False, "tau_ok": True, "defect_kind": "f2_backward"},
            )

    if f2_unsettled:
        sorted_f2_u = sorted(f2_unsettled)
        return _make_verdict(
            claim_name,
            "unsettled",
            active_indices,
            cfs_semantics_mode,
            summary,
            None,
            {
                "f2_passed": None,
                "tau_ok": True,
                "pairs_checked": len(stated_pairs),
                "unsettled_reasons": sorted_f2_u,
            },
            unsettled_reasons=sorted_f2_u,
        )

    return _make_verdict(
        claim_name,
        "certified",
        active_indices,
        cfs_semantics_mode,
        summary,
        None,
        {"f2_passed": True, "tau_ok": True, "pairs_checked": len(pairs_list)},
    )


def _queried_d_ports(co_d: CompiledOrg, query: QueryAST) -> list[str]:
    d_ports_set = set(co_d.ports.keys())
    if isinstance(query, QProd):
        tports = list(dict.fromkeys(query.target_ports))
        for pid in tports:
            if pid not in d_ports_set:
                raise FootprintViolationError(
                    f"QProd target_port {pid!r} is not declared in organization {co_d.org.org_id!r}.",
                    port_id=pid,
                )
        if query.partition_map is not None:
            for vals_list, _ in query.partition_map:
                if len(vals_list) != len(tports):
                    raise CFSIRError(
                        f"QProd partition_map entry expects {len(tports)} values, got {len(vals_list)}."
                    )
                for pid, gv in zip(tports, vals_list):
                    validate_ground_val_against_sort(gv, co_d.ports[pid].sort, port_id=pid)
        return tports
    if isinstance(query, QId):
        for pid in query.obs_ports:
            if pid not in d_ports_set:
                raise FootprintViolationError(
                    f"QId obs_port {pid!r} is not declared in organization {co_d.org.org_id!r}.",
                    port_id=pid,
                )
        feat_vars = query.feature_expr.free_vars()
        extra_fv = sorted(feat_vars - d_ports_set)
        if extra_fv:
            raise FootprintViolationError(
                f"QId feature_expr references unknown ports {extra_fv} not in {co_d.org.org_id!r}.",
                port_id=extra_fv[0],
            )
        if query.obs_value is not None:
            if len(query.obs_value) != len(query.obs_ports):
                raise CFSIRError(
                    f"QId obs_value length {len(query.obs_value)} != obs_ports {len(query.obs_ports)}."
                )
            for pid, gv in zip(query.obs_ports, query.obs_value):
                validate_ground_val_against_sort(gv, co_d.ports[pid].sort, port_id=pid)
        return sorted(set(query.obs_ports) | feat_vars)
    if isinstance(query, QObs):
        if query.step_comp not in co_d.comps:
            raise CFSIRError(
                f"QObs step_comp {query.step_comp!r} is not declared in organization {co_d.org.org_id!r}.",
                comp_id=query.step_comp,
            )
        extra_sp = sorted(query.start_pred.free_vars() - d_ports_set)
        if extra_sp:
            raise FootprintViolationError(
                f"QObs start_pred references unknown ports {extra_sp}.",
                port_id=extra_sp[0],
            )
        extra_gp = sorted(query.goal_pred.free_vars() - d_ports_set)
        if extra_gp:
            raise FootprintViolationError(
                f"QObs goal_pred references unknown ports {extra_gp}.",
                port_id=extra_gp[0],
            )
        if query.invariant_expr is not None:
            extra_ip = sorted(query.invariant_expr.free_vars() - d_ports_set)
            if extra_ip:
                raise FootprintViolationError(
                    f"QObs invariant_expr references unknown ports {extra_ip}.",
                    port_id=extra_ip[0],
                )
        ports = (
            query.start_pred.free_vars()
            | query.goal_pred.free_vars()
            | set(co_d.comps[query.step_comp].footprint)
        )
        if query.invariant_expr is not None:
            ports |= query.invariant_expr.free_vars()
        return sorted(ports)
    if isinstance(query, QRule):
        if query.rule_comp not in co_d.comps:
            raise CFSIRError(
                f"QRule rule_comp {query.rule_comp!r} is not declared in organization {co_d.org.org_id!r}.",
                comp_id=query.rule_comp,
            )
        for pid in (*query.state_ports, *query.status_ports):
            if pid not in d_ports_set:
                raise FootprintViolationError(
                    f"QRule port {pid!r} is not declared in organization {co_d.org.org_id!r}.",
                    port_id=pid,
                )
        if query.query_state is not None:
            if len(query.query_state) != len(query.state_ports):
                raise CFSIRError(
                    f"QRule query_state length {len(query.query_state)} != state_ports {len(query.state_ports)}."
                )
            for pid, gv in zip(query.state_ports, query.query_state):
                validate_ground_val_against_sort(gv, co_d.ports[pid].sort, port_id=pid)
        return sorted(
            set(query.state_ports)
            | set(query.status_ports)
            | set(co_d.comps[query.rule_comp].footprint)
        )
    if isinstance(query, QPurposeAR):
        for pid in (*query.effect_ports, query.action_port, query.context_port):
            if pid not in d_ports_set:
                raise FootprintViolationError(
                    f"QPurposeAR port {pid!r} is not declared in organization {co_d.org.org_id!r}.",
                    port_id=pid,
                )
        validate_ground_val_against_sort(
            query.action_val, co_d.ports[query.action_port].sort, port_id=query.action_port
        )
        validate_ground_val_against_sort(
            query.context_val, co_d.ports[query.context_port].sort, port_id=query.context_port
        )
        allowed_ar = set(query.effect_ports) | {query.context_port}
        extra_ar = sorted(query.goal_pred.free_vars() - allowed_ar)
        if extra_ar:
            raise FootprintViolationError(
                f"QPurposeAR goal_pred references ports {extra_ar} outside "
                f"effect_ports | {{context_port}} = {sorted(allowed_ar)}.",
                port_id=extra_ar[0],
            )
        return sorted(
            set(query.effect_ports)
            | {query.action_port, query.context_port}
            | query.goal_pred.free_vars()
        )
    if isinstance(query, QConsistent):
        for cid in query.axiom_comps:
            if cid not in co_d.comps:
                raise CFSIRError(
                    f"QConsistent axiom component {cid!r} is not declared in organization {co_d.org.org_id!r}.",
                    comp_id=cid,
                )
        d_bridges = resolve_axiom_bridge_comps(co_d, query.axiom_comps)
        return sorted(
            {p for cid in [*query.axiom_comps, *d_bridges] for p in co_d.comps[cid].footprint}
        )
    if isinstance(query, QAttribute):
        for cid in query.candidate_comps:
            if cid not in co_d.comps:
                raise CFSIRError(
                    f"QAttribute candidate component {cid!r} is not declared in organization {co_d.org.org_id!r}.",
                    comp_id=cid,
                )
        oports = list(dict.fromkeys(query.outcome_ports))
        for pid in oports:
            if pid not in d_ports_set:
                raise FootprintViolationError(
                    f"QAttribute outcome_port {pid!r} is not declared in organization {co_d.org.org_id!r}.",
                    port_id=pid,
                )
        return oports
    raise CFSIRError(f"Unsupported QueryAST variant {type(query).__name__}.")


def _sort_has_at_least_two(sort: PortSort) -> bool:
    if isinstance(sort, BoolSort):
        return True
    if isinstance(sort, EnumSort):
        return len(sort.symbols) >= 2
    if isinstance(sort, IntRangeSort):
        return sort.hi > sort.lo
    if isinstance(sort, SymbolicParamSort):
        return sort.domain_card_bound >= 2
    if isinstance(sort, FiniteSetSort):
        return sort.universe_size >= 1
    if isinstance(sort, IntSort):
        return sort.lower_bound is None or sort.upper_bound is None or sort.upper_bound > sort.lower_bound
    if isinstance(sort, RealSort):
        return True
    if isinstance(sort, TupleSort):
        return any(_sort_has_at_least_two(fs.sort) for fs in sort.field_sorts)
    return False


def _value_map_sensitive_to_q(pm: PortMapEntry, q_d_set: set[str]) -> bool:
    if not pm.value_map:
        return False
    if len(set(pm.source_ports)) < len(pm.source_ports):
        return False
    non_q_indices = [i for i, sp in enumerate(pm.source_ports) if sp not in q_d_set]
    q_indices = [i for i, sp in enumerate(pm.source_ports) if sp in q_d_set]
    if not q_indices:
        return False
    seen_src: dict[tuple[tuple[Any, ...], ...], tuple[Any, ...]] = {}
    by_non_q: dict[
        tuple[tuple[Any, ...], ...], dict[tuple[tuple[Any, ...], ...], tuple[Any, ...]]
    ] = {}
    for src_vals, dst_val in pm.value_map:
        if len(src_vals) != len(pm.source_ports):
            return False
        src_key = tuple(canonical_ground_val_key(sv) for sv in src_vals)
        dst_key = canonical_ground_val_key(dst_val)
        prev_src = seen_src.get(src_key)
        if prev_src is not None and prev_src != dst_key:
            return False
        seen_src[src_key] = dst_key
        non_q_key = tuple(src_key[i] for i in non_q_indices)
        q_key = tuple(src_key[i] for i in q_indices)
        q_map = by_non_q.setdefault(non_q_key, {})
        q_map[q_key] = dst_key
    return any(len(set(q_map.values())) >= 2 for q_map in by_non_q.values())


def _find_queried_e_ports(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    e_comps_all: Sequence[str],
    queried_d_ports: Sequence[str],
    timeout_ms: int,
    *,
    scan_ports: Sequence[str] | None = None,
) -> list[str] | None:
    """Identify E-ports in V_{E|Gamma} semantically dependent on V_{Q, D}; None on timeout.

    With scan_ports given, exactly those ports are scanned in place of the component ports.
    """
    ctx = co_d.ctx
    if scan_ports is not None:
        v_e_sub = list(scan_ports)
    else:
        v_e_sub = _e_subnetwork_ports(co_e, e_comps_all)
        if not v_e_sub:
            v_e_sub = list(co_e.port_order)
    _validate_pi_for_target_ports(co_d, co_e, transport, v_e_sub)

    q_d_set = set(queried_d_ports)
    non_q_d = [p for p in co_d.port_order if p not in q_d_set]
    pi_map = {pm.target_port: pm for pm in transport.pi}
    fast_sensitive: list[str] = []
    need_z3: list[str] = []
    eff_src_map: dict[str, set[str]] = {}
    for w in v_e_sub:
        pm = pi_map[w]
        eff_src = set(pm.expr_map.free_vars()) if pm.expr_map is not None else set()
        if pm.expr_map is None or bool(pm.value_map):
            eff_src |= set(pm.source_ports)
        eff_src_map[w] = eff_src
        if not (eff_src & q_d_set):
            continue
        if (
            pm.value_map is None
            and pm.expr_map is not None
            and len(pm.expr_map.nodes) == 1
            and pm.expr_map.root_idx == 0
            and isinstance(pm.expr_map.nodes[0], ExprVar)
            and pm.expr_map.nodes[0].port_id in q_d_set
            and _sort_has_at_least_two(co_d.ports[pm.expr_map.nodes[0].port_id].sort)
        ):
            fast_sensitive.append(w)
            continue
        if pm.value_map is not None and _value_map_sensitive_to_q(pm, q_d_set):
            fast_sensitive.append(w)
            continue
        need_z3.append(w)

    if not need_z3:
        return fast_sensitive

    fast_sensitive_set = set(fast_sensitive)
    z1_env, _, dom1 = co_d.make_fresh_port_env("__qe_z1")
    z2_env, _, dom2 = co_d.make_fresh_port_env("__qe_z2")
    pi1, pi_def1_map = compile_port_map_with_defs(
        co_d, co_e, transport, z1_env, target_ports_e=need_z3
    )
    pi2, pi_def2_map = compile_port_map_with_defs(
        co_d, co_e, transport, z2_env, target_ports_e=need_z3
    )

    fix_non_q = _z3_and(
        ctx, [_exprs_eq(ctx, z1_env[p], z2_env[p]) for p in non_q_d]
    )
    call_to = max(1, int(timeout_ms))
    sensitive: list[str] = []
    syntactic: list[str] = []
    for w in v_e_sub:
        if w in fast_sensitive_set:
            sensitive.append(w)
            syntactic.append(w)
            continue
        if not (eff_src_map[w] & q_d_set):
            continue
        syntactic.append(w)
        d1 = pi_def1_map[w]
        d2 = pi_def2_map[w]
        s = z3.Solver(ctx=ctx)
        s.set("timeout", call_to)
        s.add(dom1, dom2, fix_non_q)
        s.add(z3.Or(d1 != d2, z3.And(d1, d2, z3.Not(_exprs_eq(ctx, pi1[w], pi2[w])))))
        res = s.check()
        if res == z3.unknown:
            return None
        if res == z3.sat:
            sensitive.append(w)

    if sensitive:
        return sensitive
    if syntactic:
        return syntactic
    fallback = [w for w in v_e_sub if set(pi_map[w].source_ports) & q_d_set]
    return fallback


def _compile_query_psi(
    co_d: CompiledOrg,
    query: QueryAST,
    env: dict[str, list[z3.ExprRef]],
) -> tuple[list[z3.ExprRef], z3.BoolRef, dict[int, str]]:
    """Build observable vector (psi_exprs), filter predicate, and optional label names."""
    ctx = co_d.ctx
    if isinstance(query, QProd):
        tports = list(dict.fromkeys(query.target_ports))
        if query.partition_map is None:
            obs = [v for pid in tports for v in env[pid]]
            return obs, z3.BoolVal(True, ctx=ctx), {}
        # Encode partition_map (list[tuple[list[GroundVal], str]]) into an integer code.
        label_to_id: dict[str, int] = {}
        id_to_label: dict[int, str] = {}
        entries_cond: list[tuple[z3.BoolRef, int]] = []
        for vals_list, lbl in query.partition_map:
            if len(vals_list) != len(tports):
                raise CFSIRError(
                    f"QProd partition_map entry expects {len(tports)} values, got {len(vals_list)}."
                )
            if lbl not in label_to_id:
                code = len(label_to_id)
                label_to_id[lbl] = code
                id_to_label[code] = lbl
            cond = _z3_and(
                ctx,
                [co_d.eq_port_val(env[pid], gv, pid) for pid, gv in zip(tports, vals_list)],
            )
            entries_cond.append((cond, label_to_id[lbl]))

        # Partition expression evaluates to integer code (-1 if unmapped).
        cur_expr: z3.ExprRef = z3.IntVal(-1, ctx=ctx)
        for cond, code in reversed(entries_cond):
            cur_expr = z3.If(cond, z3.IntVal(code, ctx=ctx), cur_expr)
        in_part = _z3_or(ctx, [c for c, _ in entries_cond]) if entries_cond else z3.BoolVal(True, ctx=ctx)
        return [cur_expr], in_part, id_to_label

    if isinstance(query, QId):
        feat_val = co_d.compile_expr(
            query.feature_expr,
            allowed_ports=set(co_d.port_order),
            env=env,
            require_bool=False,
        )
        feat_list = list(feat_val) if isinstance(feat_val, list) else [feat_val]
        if query.obs_value is not None:
            if len(query.obs_value) != len(query.obs_ports):
                raise CFSIRError(
                    f"QId obs_value length {len(query.obs_value)} != obs_ports {len(query.obs_ports)}."
                )
            flt = _z3_and(
                ctx,
                [
                    co_d.eq_port_val(env[pid], gv, pid)
                    for pid, gv in zip(query.obs_ports, query.obs_value)
                ],
            )
        else:
            flt = z3.BoolVal(True, ctx=ctx)
        if query.mode == "fibre":
            all_state_vars = [v for pid in co_d.port_order for v in env[pid]]
            return all_state_vars, flt, {}
        if query.obs_value is not None:
            return feat_list, flt, {}
        obs_vars = [v for pid in query.obs_ports for v in env[pid]]
        return obs_vars + feat_list, flt, {}

    if isinstance(query, QObs):
        s_expr = co_d.compile_expr(query.start_pred, allowed_ports=set(co_d.port_order), env=env, require_bool=True)
        g_expr = co_d.compile_expr(query.goal_pred, allowed_ports=set(co_d.port_order), env=env, require_bool=True)
        obs_list: list[z3.ExprRef] = [s_expr, g_expr]
        if query.invariant_expr is not None:
            i_expr = co_d.compile_expr(
                query.invariant_expr, allowed_ports=set(co_d.port_order), env=env, require_bool=True
            )
            obs_list.append(i_expr)
        return obs_list, z3.BoolVal(True, ctx=ctx), {}

    if isinstance(query, QRule):
        status_vars = [v for pid in query.status_ports for v in env[pid]]
        if query.query_state is not None:
            if len(query.query_state) != len(query.state_ports):
                raise CFSIRError(
                    f"QRule query_state length {len(query.query_state)} != state_ports {len(query.state_ports)}."
                )
            flt = _z3_and(
                ctx,
                [
                    co_d.eq_port_val(env[pid], gv, pid)
                    for pid, gv in zip(query.state_ports, query.query_state)
                ],
            )
            return status_vars, flt, {}
        state_vars = [v for pid in query.state_ports for v in env[pid]]
        return state_vars + status_vars, z3.BoolVal(True, ctx=ctx), {}

    if isinstance(query, QPurposeAR):
        act_eq = co_d.eq_port_val(env[query.action_port], query.action_val, query.action_port)
        ctx_eq = co_d.eq_port_val(env[query.context_port], query.context_val, query.context_port)
        allowed_ar = set(query.effect_ports) | {query.context_port}
        goal_ok = co_d.compile_expr(query.goal_pred, allowed_ports=allowed_ar, env=env, require_bool=True)
        return [act_eq, ctx_eq, goal_ok], z3.And(act_eq, ctx_eq), {}

    if isinstance(query, QAttribute):
        tports = list(dict.fromkeys(query.outcome_ports))
        return [v for pid in tports for v in env[pid]], z3.BoolVal(True, ctx=ctx), {}

    if isinstance(query, QConsistent):
        return [], z3.BoolVal(True, ctx=ctx), {}

    raise CFSIRError(f"Unsupported QueryAST variant {type(query).__name__}.")


def _format_obs_val(
    model: z3.ModelRef,
    obs_exprs: Sequence[z3.ExprRef],
    id_to_label: dict[int, str],
) -> str:
    if id_to_label and len(obs_exprs) == 1:
        mv = model.eval(obs_exprs[0], model_completion=True)
        if isinstance(mv, z3.IntNumRef):
            code = int(mv.as_long())
            if code in id_to_label:
                return id_to_label[code]
    return "(" + ", ".join(str(model.eval(e, model_completion=True)) for e in obs_exprs) + ")"


def _check_query_factorization(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    e_comps_all: Sequence[str],
    v_q_e: Sequence[str],
    query: QueryAST,
    cfs_semantics_mode: SemanticsMode,
    timeout_ms: int,
) -> tuple[bool | None, QueryPushforwardCounterexample | None]:
    """Check ker(pi) <= ker(psi_Q) via Z3."""
    if isinstance(query, QConsistent):
        lam_map = {am.model_comp: set(am.target_comps) for am in transport.lam}
        covered_d = {j for k in e_comps_all for j in lam_map.get(k, set())}
        missing_ax = [j for j in dict.fromkeys(query.axiom_comps) if j not in covered_d]
        if missing_ax:
            return False, QueryPushforwardCounterexample(
                kind="query_pushforward_cex",
                defect_kind="factorization_collapse",
                edit_id=None,
                boundary_id=None,
                z1_witness=[],
                z2_witness=[],
                pi_val="<unanchored>",
                psi_z1=f"axiom_comps={list(query.axiom_comps)}",
                psi_z2=f"unanchored={missing_ax}",
            )
        return True, None

    ctx = co_d.ctx
    v_e_sub = _e_subnetwork_ports(co_e, e_comps_all)
    if not v_e_sub:
        v_e_sub = list(co_e.port_order)

    # Under strict_baseline on raw port QProd without partition_map, check port projection on v_q_e;
    # otherwise check full subnetwork pi factorization ker(pi) <= ker(psi_Q).
    if (
        cfs_semantics_mode == "strict_baseline"
        and isinstance(query, QProd)
        and query.partition_map is None
    ):
        pi_check_ports = list(v_q_e)
    else:
        pi_check_ports = v_e_sub

    if not pi_check_ports:
        # Check if query observable is trivially constant across X_D.
        pi_check_ports = []

    z1_env, _, dom1 = co_d.make_fresh_port_env("__qf_z1")
    z2_env, _, dom2 = co_d.make_fresh_port_env("__qf_z2")
    pi1, pi_def1 = compile_port_map_for_env(
        co_d, co_e, transport, z1_env, target_ports_e=pi_check_ports
    )
    pi2, pi_def2 = compile_port_map_for_env(
        co_d, co_e, transport, z2_env, target_ports_e=pi_check_ports
    )

    obs1, flt1, lbls = _compile_query_psi(co_d, query, z1_env)
    obs2, flt2, _ = _compile_query_psi(co_d, query, z2_env)

    # For queries conditioned on obs == obs_value (QId), state == query_state (QRule),
    # QPurposeAR, or partial QProd.partition_map, pi must distinguish whether conditioning holds
    # AND distinguish answers when it holds.
    if (
        (isinstance(query, QId) and query.obs_value is not None)
        or (isinstance(query, QRule) and query.query_state is not None)
        or (isinstance(query, QProd) and query.partition_map is not None)
        or isinstance(query, QPurposeAR)
    ):
        psi_diff = z3.Or(flt1 != flt2, z3.And(flt1, flt2, z3.Not(_exprs_eq(ctx, obs1, obs2))))
    else:
        psi_diff = z3.Not(_exprs_eq(ctx, obs1, obs2))

    s = z3.Solver(ctx=ctx)
    s.set("timeout", max(1, int(timeout_ms)))
    s.add(dom1, dom2, pi_def1, pi_def2)
    for w in pi_check_ports:
        s.add(_exprs_eq(ctx, pi1[w], pi2[w]))
    s.add(psi_diff)

    res = s.check()
    if res == z3.unknown:
        return None, None
    if res == z3.sat:
        m = s.model()
        q_d_ports = _queried_d_ports(co_d, query)
        z1_wit = _decode_bindings(co_d, m, q_d_ports, z1_env)
        z2_wit = _decode_bindings(co_d, m, q_d_ports, z2_env)
        pi_vals = [
            f"{w}={co_e.decode_port_val(m, w, env=pi1).model_dump(mode='json')}"
            for w in pi_check_ports
        ]
        return False, QueryPushforwardCounterexample(
            kind="query_pushforward_cex",
            defect_kind="factorization_collapse",
            edit_id=None,
            boundary_id=None,
            z1_witness=z1_wit,
            z2_witness=z2_wit,
            pi_val=", ".join(pi_vals) if pi_vals else "<empty>",
            psi_z1=_format_obs_val(m, obs1, lbls),
            psi_z2=_format_obs_val(m, obs2, lbls),
        )
    return True, None


def _resolve_qrule_eval_scope(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    cand: CandidateAccountIR,
    e_comps_all: Sequence[str],
    v_e_sub: Sequence[str],
    rule_comp: str,
) -> tuple[list[str], list[str], list[str]]:
    lam_map = {am.model_comp: set(am.target_comps) for am in transport.lam}
    e_rule_anchors = [k for k in e_comps_all if rule_comp in lam_map.get(k, set())]
    if e_rule_anchors:
        d_eval_comps = sorted({j for k in e_rule_anchors for j in lam_map.get(k, set())})
        for j in d_eval_comps:
            if j not in co_d.comps:
                raise CFSIRError(
                    f"Transport anchor for QRule component references unknown target component {j!r} "
                    f"in organization {co_d.org.org_id!r}.",
                    comp_id=j,
                )
        bg_all = list(dict.fromkeys([*cand.subnetwork_background, *cand.assembly_background]))
        bg_rule = _intersecting_subnetwork_bg(co_e, e_rule_anchors, bg_all)
        e_eval_comps = list(dict.fromkeys([*e_rule_anchors, *bg_rule]))
    else:
        d_eval_comps = list(co_d.comps.keys())
        e_eval_comps = list(e_comps_all)
    v_e_eval = _e_subnetwork_ports(co_e, e_eval_comps) or list(v_e_sub)
    return d_eval_comps, e_eval_comps, v_e_eval


def _resolve_qobs_step_scope(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    cand: CandidateAccountIR,
    e_comps_all: Sequence[str],
    v_e_sub: Sequence[str],
    step_comp: str,
) -> tuple[list[str], list[str], list[str], list[str]]:
    lam_map = {am.model_comp: set(am.target_comps) for am in transport.lam}
    e_step_anchors = [k for k in e_comps_all if step_comp in lam_map.get(k, set())]
    if e_step_anchors:
        d_step_comps = sorted({j for k in e_step_anchors for j in lam_map.get(k, set())})
        for j in d_step_comps:
            if j not in co_d.comps:
                raise CFSIRError(
                    f"Transport anchor for QObs step_comp references unknown target component {j!r} "
                    f"in organization {co_d.org.org_id!r}.",
                    comp_id=j,
                )
        bg_all = list(dict.fromkeys([*cand.subnetwork_background, *cand.assembly_background]))
        bg_step = _intersecting_subnetwork_bg(co_e, e_step_anchors, bg_all)
        e_step_comps = list(dict.fromkeys([*e_step_anchors, *bg_step]))
        v_e_step = _e_subnetwork_ports(co_e, e_step_comps) or list(v_e_sub)
    else:
        d_step_comps = list(co_d.comps.keys())
        e_step_comps = list(e_comps_all)
        v_e_step = list(v_e_sub)
    return e_step_anchors, d_step_comps, e_step_comps, v_e_step


def _check_s_unmap_z3(
    co_d: CompiledOrg,
    transport: TransportIR,
    sol_e_y: z3.BoolRef,
    bridge_ports: Sequence[str],
    y_env: dict[str, list[z3.ExprRef]],
    z_b_env: dict[str, list[z3.ExprRef]],
    pi_b: dict[str, list[z3.ExprRef]],
    pi_def_b_map: dict[str, z3.BoolRef],
    call_timeout: int,
) -> tuple[bool | None, z3.ModelRef | None]:
    if not bridge_ports:
        return False, None
    ctx = co_d.ctx
    bridge_set = set(bridge_ports)
    pi_src_ports = sorted(
        {sp for pm in transport.pi if pm.target_port in bridge_set for sp in pm.source_ports}
    )
    z_sub_vars = [v for pid in pi_src_ports for v in z_b_env[pid]]
    d_sub_dom = (
        co_d.all_domain_constraints(env_override=z_b_env, port_subset=pi_src_ports)
        if pi_src_ports
        else z3.BoolVal(True, ctx=ctx)
    )
    pi_def_sub = _z3_and(ctx, [pi_def_b_map[w] for w in bridge_ports])
    bridge_sub = _z3_and(
        ctx, [d_sub_dom, pi_def_sub] + [_exprs_eq(ctx, y_env[w], pi_b[w]) for w in bridge_ports]
    )
    s_unmap = z3.Solver(ctx=ctx)
    s_unmap.set("timeout", max(1, int(call_timeout)))
    s_unmap.set("mbqi", True)
    s_unmap.add(sol_e_y)
    if z_sub_vars:
        s_unmap.add(z3.ForAll(z_sub_vars, z3.Not(bridge_sub)))
    else:
        s_unmap.add(z3.Not(bridge_sub))
    res = s_unmap.check()
    if res == z3.unknown:
        return None, None
    if res == z3.sat:
        return True, s_unmap.model()
    return False, None


def _eval_id_bool_z3(
    co_d: CompiledOrg,
    query: QId,
    phi1: z3.BoolRef,
    env1: dict[str, list[z3.ExprRef]],
    phi2: z3.BoolRef,
    env2: dict[str, list[z3.ExprRef]],
    call_timeout: int,
) -> bool | None:
    ctx = co_d.ctx
    obs_1, flt_1, _ = _compile_query_psi(co_d, query, env1)
    obs_2, flt_2, _ = _compile_query_psi(co_d, query, env2)
    to = max(1, int(call_timeout))
    if query.obs_value is not None:
        s_ne = z3.Solver(ctx=ctx)
        s_ne.set("timeout", to)
        s_ne.add(phi1, flt_1)
        r_ne = s_ne.check()
        if r_ne == z3.unknown:
            return None
        if r_ne != z3.sat:
            return False
        s_id = z3.Solver(ctx=ctx)
        s_id.set("timeout", to)
        s_id.add(phi1, flt_1, phi2, flt_2, z3.Not(_exprs_eq(ctx, obs_1, obs_2)))
        r_id = s_id.check()
        if r_id == z3.unknown:
            return None
        return r_id == z3.unsat

    s_id = z3.Solver(ctx=ctx)
    s_id.set("timeout", to)
    s_id.add(phi1, phi2)
    o_vars_1 = [v for pid in query.obs_ports for v in env1[pid]]
    o_vars_2 = [v for pid in query.obs_ports for v in env2[pid]]
    s_id.add(_exprs_eq(ctx, o_vars_1, o_vars_2))
    f1_e = co_d.compile_expr(query.feature_expr, allowed_ports=set(co_d.port_order), env=env1, require_bool=False)
    f2_e = co_d.compile_expr(query.feature_expr, allowed_ports=set(co_d.port_order), env=env2, require_bool=False)
    l1 = f1_e if isinstance(f1_e, list) else [f1_e]
    l2 = f2_e if isinstance(f2_e, list) else [f2_e]
    s_id.add(z3.Not(_exprs_eq(ctx, l1, l2)))
    r_id = s_id.check()
    if r_id == z3.unknown:
        return None
    return r_id == z3.unsat


def _eval_ar_z3(
    co_d: CompiledOrg,
    query: QPurposeAR,
    phi: z3.BoolRef,
    env: dict[str, list[z3.ExprRef]],
    call_timeout: int,
) -> bool | None:
    ctx = co_d.ctx
    to = max(1, int(call_timeout))
    act_eq = co_d.eq_port_val(env[query.action_port], query.action_val, query.action_port)
    ctx_eq = co_d.eq_port_val(env[query.context_port], query.context_val, query.context_port)
    allowed_ar = set(query.effect_ports) | {query.context_port}
    goal_ok = co_d.compile_expr(query.goal_pred, allowed_ports=allowed_ar, env=env, require_bool=True)
    s1 = z3.Solver(ctx=ctx)
    s1.set("timeout", to)
    s1.add(phi, act_eq, ctx_eq)
    r1 = s1.check()
    if r1 == z3.unknown:
        return None
    if r1 != z3.sat:
        return False
    s2 = z3.Solver(ctx=ctx)
    s2.set("timeout", to)
    s2.add(phi, act_eq, ctx_eq, z3.Not(goal_ok))
    r2 = s2.check()
    if r2 == z3.unknown:
        return None
    return r2 == z3.unsat


def _eval_obs_z3(
    co_d: CompiledOrg,
    query: QObs,
    phi: z3.BoolRef,
    step_phi: z3.BoolRef,
    env: dict[str, list[z3.ExprRef]],
    call_timeout: int,
) -> tuple[bool, ...] | None:
    ctx = co_d.ctx
    to = max(1, int(call_timeout))
    sp = co_d.compile_expr(query.start_pred, allowed_ports=set(co_d.port_order), env=env, require_bool=True)
    gp = co_d.compile_expr(query.goal_pred, allowed_ports=set(co_d.port_order), env=env, require_bool=True)
    checks: list[z3.BoolRef] = [z3.And(phi, sp), z3.And(phi, gp)]
    if query.invariant_expr is not None:
        ip = co_d.compile_expr(query.invariant_expr, allowed_ports=set(co_d.port_order), env=env, require_bool=True)
        checks.extend([z3.And(phi, sp, z3.Not(ip)), z3.And(phi, ip, gp), z3.And(step_phi, z3.Not(ip))])
    out: list[bool] = []
    for cond in checks:
        sv = z3.Solver(ctx=ctx)
        sv.set("timeout", to)
        sv.add(cond)
        rk = sv.check()
        if rk == z3.unknown:
            return None
        out.append(rk == z3.sat)
    return tuple(out)


def _port_set_ctx_comps_for_edit(
    co: CompiledOrg,
    edit_id: str,
    boundary_id: str,
    base_comps: Sequence[str],
) -> list[str]:
    base_set = set(base_comps)
    base_ports = {p for cid in base_comps for p in co.comps[cid].footprint}

    def _collect_atomic(t: object) -> list[Any]:
        if isinstance(t, EditCompositeTag):
            out: list[Any] = []
            for st in t.sub_tags:
                out.extend(_collect_atomic(st))
            return out
        return [t]

    extra: list[str] = []
    for t in _collect_atomic(co.edits[edit_id].edit_tag):
        if isinstance(t, EditPortSetTag):
            ps_cid = t.assigned_comp_id
            if (
                ps_cid not in base_set
                and t.port_id in base_ports
                and ps_cid in co.comps
                and not co.is_unstated_rel(ps_cid, edit_id, boundary_id)
            ):
                if ps_cid not in extra:
                    extra.append(ps_cid)
    return list(dict.fromkeys([*base_comps, *extra]))


def _resolve_qconsistent_eval_scope(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    cand: CandidateAccountIR,
    e_comps_all: Sequence[str],
    v_e_sub: Sequence[str],
    axiom_comps: Sequence[str],
) -> tuple[list[str], list[str], list[str]]:
    d_ax_raw = list(dict.fromkeys(axiom_comps))
    d_bridges = resolve_axiom_bridge_comps(co_d, d_ax_raw)
    d_ax_base = list(dict.fromkeys([*d_ax_raw, *d_bridges]))
    ax_set = set(d_ax_base)
    lam_map = {am.model_comp: set(am.target_comps) for am in transport.lam}
    e_ax_anchors = [k for k in e_comps_all if bool(lam_map.get(k, set()) & ax_set)]
    if e_ax_anchors:
        bg_ax = _intersecting_subnetwork_bg(co_e, e_ax_anchors, cand.subnetwork_background)
        e_bridges = resolve_axiom_bridge_comps(co_e, e_ax_anchors, allowed_pool=e_comps_all)
        e_eval_comps = list(dict.fromkeys([*e_ax_anchors, *bg_ax, *e_bridges]))
    else:
        e_eval_comps = list(e_comps_all)
    v_e_eval = _e_subnetwork_ports(co_e, e_eval_comps) or list(v_e_sub)
    return d_ax_base, e_eval_comps, v_e_eval


def _eval_consistent_z3(
    co: CompiledOrg,
    phi: z3.BoolRef,
    call_timeout: int,
) -> bool | None:
    sv = z3.Solver(ctx=co.ctx)
    sv.set("timeout", max(1, int(call_timeout)))
    sv.add(phi)
    rk = sv.check()
    if rk == z3.unknown:
        return None
    return rk == z3.sat


def _compare_pair_query_answers(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    cand: CandidateAccountIR,
    e_comps_all: Sequence[str],
    v_e_sub: Sequence[str],
    query: QueryAST,
    a: str,
    b: str,
    ta: str,
    sb: str,
    caps: KernelResourceCaps,
    z_d_env: dict[str, list[z3.ExprRef]],
    d_dom_a: z3.BoolRef,
    y_e_env: dict[str, list[z3.ExprRef]],
    e_dom_y: z3.BoolRef,
    z_b_env: dict[str, list[z3.ExprRef]],
    d_dom_b: z3.BoolRef,
    pi_b: dict[str, list[z3.ExprRef]],
    pi_def_b_map: dict[str, z3.BoolRef],
    f2_certified: bool,
) -> tuple[bool | None, QueryPushforwardCounterexample | None]:
    """Compare Ans_p(a, b) vs induced Ans_{E|Gamma}(tau(a), sigma(b)) on a single pair."""
    ctx = co_d.ctx
    call_timeout = max(1, int(caps.per_call_timeout_ms))
    if isinstance(query, QConsistent):
        d_ax_base, e_ax_base, v_e_ax = _resolve_qconsistent_eval_scope(
            co_d, co_e, transport, cand, e_comps_all, v_e_sub, query.axiom_comps
        )
        d_pair_comps = _port_set_ctx_comps_for_edit(co_d, a, b, d_ax_base)
        e_pair_comps = _port_set_ctx_comps_for_edit(co_e, ta, sb, e_ax_base)
        v_e_pair = _e_subnetwork_ports(co_e, e_pair_comps) or list(v_e_ax)
        d_pair_ports = sorted({p for c in d_pair_comps for p in co_d.comps[c].footprint})
        d_dom_pair = co_d.all_domain_constraints(env_override=z_d_env, port_subset=d_pair_ports)
        sol_d_ax = z3.And(
            d_dom_pair, co_d.sol_formula(a, b, comp_subset=d_pair_comps, env=z_d_env)
        )
        ad = _eval_consistent_z3(co_d, sol_d_ax, call_timeout)
        if ad is None:
            return None, None

        if set(v_e_pair) <= set(y_e_env):
            y_ax_env = y_e_env
        else:
            y_ax_env, _, _ = co_e.make_fresh_port_env("__qa_ye_ax", port_ids=v_e_pair)
        e_dom_ax = co_e.all_domain_constraints(env_override=y_ax_env, port_subset=v_e_pair)
        sol_e_ax = _z3_and(
            ctx,
            [e_dom_ax] + [co_e.compile_component_rel(k, ta, sb, env=y_ax_env) for k in e_pair_comps],
        )
        pi_targets_ax = {pm.target_port for pm in transport.pi}
        bridge_ports_ax = [w for w in v_e_pair if w in pi_targets_ax]
        if set(bridge_ports_ax) <= set(pi_def_b_map):
            pi_b_ax = pi_b
            pi_def_b_ax = pi_def_b_map
        else:
            pi_b_ax, pi_def_b_ax = compile_port_map_with_defs(
                co_d, co_e, transport, z_b_env, target_ports_e=bridge_ports_ax
            )
        if bridge_ports_ax:
            unmap_ax, m_ua = _check_s_unmap_z3(
                co_d,
                transport,
                sol_e_ax,
                bridge_ports_ax,
                y_ax_env,
                z_b_env,
                pi_b_ax,
                pi_def_b_ax,
                call_timeout,
            )
            if unmap_ax is None:
                return None, None
            if unmap_ax:
                assert m_ua is not None
                y_vals_ax = [
                    f"{w}={co_e.decode_port_val(m_ua, w, env=y_ax_env).model_dump(mode='json')}"
                    for w in bridge_ports_ax
                ]
                return False, QueryPushforwardCounterexample(
                    kind="query_pushforward_cex",
                    defect_kind="answer_mismatch",
                    edit_id=a,
                    boundary_id=b,
                    z1_witness=[],
                    z2_witness=[],
                    pi_val=", ".join(y_vals_ax),
                    psi_z1="<unmapped E solution>",
                    psi_z2="<Ans_p>",
                )
        pi_def_eval_ax = _z3_and(ctx, [pi_def_b_ax[w] for w in bridge_ports_ax])
        bridge_ax = _z3_and(
            ctx,
            [d_dom_b, pi_def_eval_ax] + [_exprs_eq(ctx, y_ax_env[w], pi_b_ax[w]) for w in bridge_ports_ax],
        )
        ae = _eval_consistent_z3(co_d, z3.And(sol_e_ax, bridge_ax), call_timeout)
        if ae is None:
            return None, None
        if ad != ae:
            return False, QueryPushforwardCounterexample(
                kind="query_pushforward_cex",
                defect_kind="answer_mismatch",
                edit_id=a,
                boundary_id=b,
                z1_witness=[],
                z2_witness=[],
                pi_val=None,
                psi_z1=f"QConsistent={ad}",
                psi_z2=f"QConsistent={ae}",
            )
        return True, None

    q_d_ports = _queried_d_ports(co_d, query)

    if isinstance(query, QRule):
        d_eval_comps, e_eval_comps, v_e_eval = _resolve_qrule_eval_scope(
            co_d, co_e, transport, cand, e_comps_all, v_e_sub, query.rule_comp
        )
        sol_d_base = co_d.sol_formula(a, b, comp_subset=d_eval_comps, env=z_d_env)
    else:
        e_eval_comps = list(e_comps_all)
        v_e_eval = list(v_e_sub)
        sol_d_base = co_d.sol_formula(a, b, env=z_d_env)
    sol_d = z3.And(d_dom_a, sol_d_base)

    # E|Gamma bridge env: (y in Sol_{E|Gamma}(ta, sb)) linked to z_b in X_D via pi(z_b) == y.
    e_dom_eval = (
        e_dom_y
        if list(v_e_eval) == list(v_e_sub)
        else co_e.all_domain_constraints(env_override=y_e_env, port_subset=v_e_eval)
    )
    sol_e_y = _z3_and(
        ctx,
        [e_dom_eval] + [co_e.compile_component_rel(k, ta, sb, env=y_e_env) for k in e_eval_comps],
    )
    pi_def_eval = _z3_and(ctx, [pi_def_b_map[w] for w in v_e_eval])
    bridge = _z3_and(
        ctx, [d_dom_b, pi_def_eval] + [_exprs_eq(ctx, y_e_env[w], pi_b[w]) for w in v_e_eval]
    )

    obs_d, flt_d, lbls = _compile_query_psi(co_d, query, z_d_env)
    obs_b, flt_b, _ = _compile_query_psi(co_d, query, z_b_env)

    # Ensure every y in Sol_{E}(ta, sb) has a preimage under pi in X_D.
    if v_e_eval and (not f2_certified or set(e_eval_comps) != set(e_comps_all)):
        unmapped_e, m_u = _check_s_unmap_z3(
            co_d, transport, sol_e_y, v_e_eval, y_e_env, z_b_env, pi_b, pi_def_b_map, call_timeout
        )
        if unmapped_e is None:
            return None, None
        if unmapped_e:
            assert m_u is not None
            y_vals = [
                f"{w}={co_e.decode_port_val(m_u, w, env=y_e_env).model_dump(mode='json')}"
                for w in v_e_eval
            ]
            return False, QueryPushforwardCounterexample(
                kind="query_pushforward_cex",
                defect_kind="answer_mismatch",
                edit_id=a,
                boundary_id=b,
                z1_witness=[],
                z2_witness=[],
                pi_val=", ".join(y_vals),
                psi_z1="<unmapped E solution>",
                psi_z2="<Ans_p>",
            )

    def _check_boolean_pair(ans_d: bool, ans_e: bool, desc: str) -> tuple[bool, QueryPushforwardCounterexample | None]:
        if ans_d != ans_e:
            return False, QueryPushforwardCounterexample(
                kind="query_pushforward_cex",
                defect_kind="answer_mismatch",
                edit_id=a,
                boundary_id=b,
                z1_witness=[],
                z2_witness=[],
                pi_val=None,
                psi_z1=f"{desc}={ans_d}",
                psi_z2=f"{desc}={ans_e}",
            )
        return True, None

    if isinstance(query, QId) and query.mode == "identified_bool":
        z_d2, _, d_dom_2 = co_d.make_fresh_port_env("__qa_zd2")
        sol_d2 = z3.And(d_dom_2, co_d.sol_formula(a, b, env=z_d2))
        id_d = _eval_id_bool_z3(co_d, query, sol_d, z_d_env, sol_d2, z_d2, call_timeout)
        if id_d is None:
            return None, None

        y_e2, _, e_dom_y2 = co_e.make_fresh_port_env("__qa_ye2", port_ids=v_e_eval)
        z_b2, _, d_dom_b2 = co_d.make_fresh_port_env("__qa_zb2")
        pi_b2, pi_def_b2_map = compile_port_map_with_defs(
            co_d, co_e, transport, z_b2, target_ports_e=v_e_eval
        )
        pi_def_b2 = _z3_and(ctx, [pi_def_b2_map[w] for w in v_e_eval])
        sol_e2 = _z3_and(
            ctx,
            [e_dom_y2] + [co_e.compile_component_rel(k, ta, sb, env=y_e2) for k in e_eval_comps],
        )
        bridge2 = _z3_and(
            ctx, [d_dom_b2, pi_def_b2] + [_exprs_eq(ctx, y_e2[w], pi_b2[w]) for w in v_e_eval]
        )
        id_e = _eval_id_bool_z3(
            co_d,
            query,
            z3.And(sol_e_y, bridge),
            z_b_env,
            z3.And(sol_e2, bridge2),
            z_b2,
            call_timeout,
        )
        if id_e is None:
            return None, None
        return _check_boolean_pair(id_d, id_e, "identified_bool")

    if isinstance(query, QObs):
        e_step_anchors, d_step_comps, e_step_comps, v_e_step = _resolve_qobs_step_scope(
            co_d, co_e, transport, cand, e_comps_all, v_e_sub, query.step_comp
        )
        if e_step_anchors:
            step_phi_d = z3.And(d_dom_a, co_d.sol_formula(a, b, comp_subset=d_step_comps, env=z_d_env))
            e_dom_step = (
                e_dom_y
                if list(v_e_step) == list(v_e_sub)
                else co_e.all_domain_constraints(env_override=y_e_env, port_subset=v_e_step)
            )
            step_sol_e = _z3_and(
                ctx,
                [e_dom_step] + [co_e.compile_component_rel(k, ta, sb, env=y_e_env) for k in e_step_comps],
            )
            if v_e_step and (not f2_certified or set(e_step_comps) != set(e_comps_all)):
                unmap_step, m_us = _check_s_unmap_z3(
                    co_d,
                    transport,
                    step_sol_e,
                    v_e_step,
                    y_e_env,
                    z_b_env,
                    pi_b,
                    pi_def_b_map,
                    call_timeout,
                )
                if unmap_step is None:
                    return None, None
                if unmap_step:
                    assert m_us is not None
                    y_vals = [
                        f"{w}={co_e.decode_port_val(m_us, w, env=y_e_env).model_dump(mode='json')}"
                        for w in v_e_step
                    ]
                    return False, QueryPushforwardCounterexample(
                        kind="query_pushforward_cex",
                        defect_kind="answer_mismatch",
                        edit_id=a,
                        boundary_id=b,
                        z1_witness=[],
                        z2_witness=[],
                        pi_val=", ".join(y_vals),
                        psi_z1="<unmapped E step solution>",
                        psi_z2="<Ans_p>",
                    )
            step_pi_def = _z3_and(ctx, [pi_def_b_map[w] for w in v_e_step])
            step_bridge = _z3_and(
                ctx, [d_dom_b, step_pi_def] + [_exprs_eq(ctx, y_e_env[w], pi_b[w]) for w in v_e_step]
            )
            step_phi_e = z3.And(step_sol_e, step_bridge)
        else:
            step_phi_d = sol_d
            step_phi_e = z3.And(sol_e_y, bridge)

        ans_d_t = _eval_obs_z3(co_d, query, sol_d, step_phi_d, z_d_env, call_timeout)
        ans_e_t = _eval_obs_z3(co_d, query, z3.And(sol_e_y, bridge), step_phi_e, z_b_env, call_timeout)
        if ans_d_t is None or ans_e_t is None:
            return None, None
        return _check_boolean_pair(ans_d_t == ans_e_t, True, f"QObs({ans_d_t} vs {ans_e_t})")

    if isinstance(query, QPurposeAR):
        ad = _eval_ar_z3(co_d, query, sol_d, z_d_env, call_timeout)
        ae = _eval_ar_z3(co_d, query, z3.And(sol_e_y, bridge), z_b_env, call_timeout)
        if ad is None or ae is None:
            return None, None
        return _check_boolean_pair(ad, ae, "QPurposeAR")

    # Set-valued observable queries: QProd, QRule, QId (fibre/feature_set).
    phi_d = z3.And(sol_d, flt_d)
    phi_e = z3.And(sol_e_y, bridge, flt_b)
    has_real_obs = any(z3.is_real(v) for v in obs_d)
    qf_cap = min(caps.max_qf_proj_enum, 4) if (caps.max_qf_proj_enum > 0 and has_real_obs) else caps.max_qf_proj_enum

    exhausted_d = False
    if qf_cap > 0:
        s_src = z3.Solver(ctx=ctx)
        s_src.set("timeout", call_timeout)
        s_src.add(phi_d)

        s_dst = z3.Solver(ctx=ctx)
        s_dst.set("timeout", call_timeout)
        s_dst.add(phi_e)

        seen_dst_blocks: list[z3.BoolRef] = []
        dst_uses_nra = False
        while len(seen_dst_blocks) < qf_cap:
            r_src = s_src.check()
            if r_src == z3.unknown:
                return None, None
            if r_src != z3.sat:
                exhausted_d = True
                break
            m_d = s_src.model()
            vals_d = [m_d.eval(ex, model_completion=True) for ex in obs_d]
            if not dst_uses_nra and any(isinstance(v, z3.AlgebraicNumRef) for v in vals_d):
                dst_uses_nra = True
                s_dst = z3.SolverFor("QF_NRA", ctx=ctx)
                s_dst.set("timeout", call_timeout)
                s_dst.add(phi_e)
            match_dst = [ob == val for ob, val in zip(obs_b, vals_d)]
            s_dst.push()
            try:
                s_dst.add(*match_dst)
                r_dst = s_dst.check()
            finally:
                s_dst.pop()
            if r_dst == z3.unknown:
                return None, None
            if r_dst != z3.sat:
                return False, QueryPushforwardCounterexample(
                    kind="query_pushforward_cex",
                    defect_kind="answer_mismatch",
                    edit_id=a,
                    boundary_id=b,
                    z1_witness=_decode_bindings(co_d, m_d, q_d_ports, z_d_env),
                    z2_witness=[],
                    pi_val=None,
                    psi_z1=_format_obs_val(m_d, obs_d, lbls),
                    psi_z2="<missing in E|Gamma>",
                )
            block_d = _z3_and(ctx, [od == val for od, val in zip(obs_d, vals_d)])
            block_b = _z3_and(ctx, match_dst)
            seen_dst_blocks.append(block_b)
            s_src.add(z3.Not(block_d))

        if exhausted_d:
            if seen_dst_blocks:
                s_dst.add(*[z3.Not(c) for c in seen_dst_blocks])
            r_bwd = s_dst.check()
            if r_bwd == z3.unknown:
                return None, None
            if r_bwd == z3.sat:
                m_e = s_dst.model()
                return False, QueryPushforwardCounterexample(
                    kind="query_pushforward_cex",
                    defect_kind="answer_mismatch",
                    edit_id=a,
                    boundary_id=b,
                    z1_witness=[],
                    z2_witness=_decode_bindings(co_d, m_e, q_d_ports, z_b_env),
                    pi_val=None,
                    psi_z1="<extra in E|Gamma>",
                    psi_z2=_format_obs_val(m_e, obs_b, lbls),
                )
            return True, None

    # Symbolic fallback for continuous/large sets via ForAll + mbqi.
    y_vars = [v for w in v_e_eval for v in y_e_env[w]]
    z_d_vars = [v for pid in co_d.port_order for v in z_d_env[pid]]
    z_b_vars = [v for pid in co_d.port_order for v in z_b_env[pid]]

    s_fwd = z3.Solver(ctx=ctx)
    s_fwd.set("timeout", call_timeout)
    s_fwd.set("mbqi", True)
    s_fwd.add(phi_d)
    s_fwd.add(z3.ForAll(y_vars + z_b_vars, z3.Implies(phi_e, z3.Not(_exprs_eq(ctx, obs_d, obs_b)))))
    rf = s_fwd.check()
    if rf == z3.unknown:
        return None, None
    if rf == z3.sat:
        m_f = s_fwd.model()
        return False, QueryPushforwardCounterexample(
            kind="query_pushforward_cex",
            defect_kind="answer_mismatch",
            edit_id=a,
            boundary_id=b,
            z1_witness=_decode_bindings(co_d, m_f, q_d_ports, z_d_env),
            z2_witness=[],
            pi_val=None,
            psi_z1=_format_obs_val(m_f, obs_d, lbls),
            psi_z2="<missing in E|Gamma>",
        )

    s_bwd = z3.Solver(ctx=ctx)
    s_bwd.set("timeout", call_timeout)
    s_bwd.set("mbqi", True)
    s_bwd.add(phi_e)
    s_bwd.add(z3.ForAll(z_d_vars, z3.Implies(phi_d, z3.Not(_exprs_eq(ctx, obs_d, obs_b)))))
    rb = s_bwd.check()
    if rb == z3.unknown:
        return None, None
    if rb == z3.sat:
        m_b = s_bwd.model()
        return False, QueryPushforwardCounterexample(
            kind="query_pushforward_cex",
            defect_kind="answer_mismatch",
            edit_id=a,
            boundary_id=b,
            z1_witness=[],
            z2_witness=_decode_bindings(co_d, m_b, q_d_ports, z_b_env),
            pi_val=None,
            psi_z1="<extra in E|Gamma>",
            psi_z2=_format_obs_val(m_b, obs_b, lbls),
        )
    return True, None


@reports_approximate_values
def check_query_fidelity(
    co_d: CompiledOrg | OrganizationIR,
    co_e: CompiledOrg | OrganizationIR,
    question: QuestionIR,
    cand: CandidateAccountIR,
    cfs_semantics_mode: SemanticsMode | None = None,
    caps: KernelResourceCaps | None = None,
    indices: DeclaredIndices | None = None,
    *,
    enforce_respect: bool = False,
    claim_name: str = "check_query_fidelity",
    _f2_certified: bool = False,
) -> VerdictEnvelope:
    """Verify (A) question fidelity and pullback factorization ker(pi) <= ker(psi_Q) (CFS-S05)."""
    active_caps = caps if caps is not None else KernelResourceCaps()
    active_mode = _resolve_semantics_mode(question, cand, cfs_semantics_mode)
    active_indices = indices if indices is not None else _default_indices()
    co_d, co_e = ensure_shared_context(co_d, co_e)

    _validate_e_comp_groups(
        co_e, cand.active_gamma, cand.subnetwork_background, cand.assembly_background
    )
    _validate_boundary_ans_ports(co_e, cand.boundary_ans_ports_e)
    _validate_anchor_targets(co_d, cand.transport, cand.active_gamma)

    e_comps_all = _e_active_components(
        cand.active_gamma, cand.subnetwork_background, cand.assembly_background
    )
    v_e_sub = _e_subnetwork_ports(co_e, e_comps_all)
    if not v_e_sub:
        v_e_sub = list(co_e.port_order)

    pairs_list = list(dict.fromkeys(question.contract_pairs))
    tau_map = {m.src_edit: m.dst_edit for m in cand.transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in cand.transport.sigma}
    if question.baseline_boundary not in co_d.org.boundaries:
        raise CFSIRError(
            f"Unknown baseline_boundary {question.baseline_boundary!r} in organization {co_d.org.org_id!r}.",
            boundary_id=question.baseline_boundary,
        )
    _validate_transport_pairs(
        co_d,
        co_e,
        cand.transport,
        pairs_list,
        tau_map=tau_map,
        sig_map=sig_map,
    )
    _validate_pi_for_target_ports(co_d, co_e, cand.transport, v_e_sub)
    summary = f"question_id={question.question_id}, query={question.query.kind}"

    # 1. Optional respect validation.
    if question.inferred_respect == "misposed":
        return _make_verdict(
            claim_name,
            "refuted",
            active_indices,
            active_mode,
            summary,
            QueryPushforwardCounterexample(
                kind="query_pushforward_cex",
                defect_kind="misposed_respect",
                edit_id=None,
                boundary_id=None,
                z1_witness=[],
                z2_witness=[],
                pi_val=None,
                psi_z1=question.inferred_respect,
                psi_z2="valid_respect",
            ),
            {"a_passed": False, "factorizes": False, "defect_kind": "misposed_respect"},
        )
    if enforce_respect:
        inf_kind, inf_reason = infer_respect(question.query, co_d, pairs_list)
        if inf_kind == "misposed":
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                QueryPushforwardCounterexample(
                    kind="query_pushforward_cex",
                    defect_kind="misposed_respect",
                    edit_id=None,
                    boundary_id=None,
                    z1_witness=[],
                    z2_witness=[],
                    pi_val=None,
                    psi_z1=inf_kind,
                    psi_z2=inf_reason,
                ),
                {"a_passed": False, "factorizes": False, "defect_kind": "misposed_respect"},
            )

    call_cap = max(1, int(active_caps.per_call_timeout_ms))
    loop_cap = max(
        1,
        min(int(active_caps.per_loop_timeout_ms), int(active_caps.overall_timeout_ms))
        if active_caps.overall_timeout_ms is not None
        else int(active_caps.per_loop_timeout_ms),
    )
    t0_qf = time.perf_counter()

    def _rem_qf_caps() -> tuple[KernelResourceCaps | None, bool, float]:
        elapsed_ms = max(0.0, (time.perf_counter() - t0_qf) * 1000.0)
        rem_loop = float(loop_cap) - elapsed_ms
        if rem_loop <= 0.0:
            return None, True, float(loop_cap)
        eff_call = max(1, min(call_cap, int(rem_loop)))
        throttled = rem_loop < float(call_cap)
        limit_ms = float(loop_cap) if throttled else float(min(call_cap, loop_cap))
        return replace(active_caps, per_call_timeout_ms=eff_call), throttled, limit_ms

    q_d_ports = _queried_d_ports(co_d, question.query)
    cur_caps_fq, throttled_fq, limit_fq = _rem_qf_caps()
    if cur_caps_fq is None:
        return _make_verdict(
            claim_name,
            "timeout",
            active_indices,
            active_mode,
            summary,
            TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage="find_queried_e_ports",
                elapsed_ms=max(0.0, (time.perf_counter() - t0_qf) * 1000.0),
                limit_ms=float(loop_cap),
                partial_subset_checked=[],
            ),
            {"a_passed": None, "factorizes": None},
        )
    v_q_e = _find_queried_e_ports(
        co_d, co_e, cand.transport, e_comps_all, q_d_ports, cur_caps_fq.per_call_timeout_ms
    )
    if v_q_e is None:
        elapsed_fq = max(0.0, (time.perf_counter() - t0_qf) * 1000.0)
        return _make_verdict(
            claim_name,
            "timeout",
            active_indices,
            active_mode,
            summary,
            TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage="find_queried_e_ports",
                elapsed_ms=elapsed_fq,
                limit_ms=float(loop_cap) if (elapsed_fq >= loop_cap or throttled_fq) else limit_fq,
                partial_subset_checked=[],
            ),
            {"a_passed": None, "factorizes": None},
        )

    res_fin_qf = try_finite_query_fidelity(
        co_d,
        co_e,
        question,
        cand,
        e_comps_all,
        v_e_sub,
        v_q_e,
        active_mode,
        cur_caps_fq,
        f2_certified=_f2_certified,
    )
    if res_fin_qf is not None:
        a_ok, fac_fin, dkind_fin, cex_fin = res_fin_qf
        if a_ok:
            return _make_verdict(
                claim_name,
                "certified",
                active_indices,
                active_mode,
                summary,
                None,
                {"a_passed": True, "factorizes": True, "queried_e_ports": v_q_e},
            )
        return _make_verdict(
            claim_name,
            "refuted",
            active_indices,
            active_mode,
            summary,
            cex_fin,
            {
                "a_passed": False,
                "factorizes": fac_fin,
                "defect_kind": dkind_fin,
                "queried_e_ports": v_q_e,
            },
        )

    # 2. Pullback factorization gate: ker(pi) <= ker(psi_Q).
    cur_caps_fac, throttled_fac, limit_fac = _rem_qf_caps()
    if cur_caps_fac is None:
        return _make_verdict(
            claim_name,
            "timeout",
            active_indices,
            active_mode,
            summary,
            TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage="query_factorization",
                elapsed_ms=max(0.0, (time.perf_counter() - t0_qf) * 1000.0),
                limit_ms=float(loop_cap),
                partial_subset_checked=[],
            ),
            {"a_passed": None, "factorizes": None},
        )
    fac_ok, fac_cex = _check_query_factorization(
        co_d,
        co_e,
        cand.transport,
        e_comps_all,
        v_q_e,
        question.query,
        active_mode,
        cur_caps_fac.per_call_timeout_ms,
    )
    if fac_ok is None:
        elapsed_fac = max(0.0, (time.perf_counter() - t0_qf) * 1000.0)
        return _make_verdict(
            claim_name,
            "timeout",
            active_indices,
            active_mode,
            summary,
            TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage="query_factorization",
                elapsed_ms=elapsed_fac,
                limit_ms=float(loop_cap) if (elapsed_fac >= loop_cap or throttled_fac) else limit_fac,
                partial_subset_checked=[],
            ),
            {"a_passed": None, "factorizes": None},
        )
    if not fac_ok:
        return _make_verdict(
            claim_name,
            "refuted",
            active_indices,
            active_mode,
            summary,
            fac_cex,
            {
                "a_passed": False,
                "factorizes": False,
                "defect_kind": "factorization_collapse",
                "queried_e_ports": v_q_e,
            },
        )

    if isinstance(question.query, QRule):
        d_eval_a, e_eval_a, _ = _resolve_qrule_eval_scope(
            co_d, co_e, cand.transport, cand, e_comps_all, v_e_sub, question.query.rule_comp
        )
    elif isinstance(question.query, QConsistent):
        d_eval_a, e_eval_a, _ = _resolve_qconsistent_eval_scope(
            co_d, co_e, cand.transport, cand, e_comps_all, v_e_sub, question.query.axiom_comps
        )
    else:
        d_eval_a = list(co_d.comps.keys())
        e_eval_a = list(e_comps_all)

    a_unsettled: set[str] = set()
    stated_pairs_a: list[tuple[str, str]] = []
    for a, b in pairs_list:
        ta, sb = tau_map[a], sig_map[b]
        if isinstance(question.query, QConsistent):
            d_chk_a = _port_set_ctx_comps_for_edit(co_d, a, b, d_eval_a)
            e_chk_a = _port_set_ctx_comps_for_edit(co_e, ta, sb, e_eval_a)
        else:
            d_chk_a = d_eval_a
            e_chk_a = e_eval_a
        u_pair = co_d.unstated_triples_for(d_chk_a, [(a, b)]) + co_e.unstated_triples_for(
            e_chk_a, [(ta, sb)]
        )
        if u_pair:
            a_unsettled.update(u_pair)
        else:
            stated_pairs_a.append((a, b))

    if (
        not a_unsettled
        and _f2_certified
        and active_mode in ("strengthened_v1", "strengthened_v2")
        and (
            (isinstance(question.query, QProd) and question.query.partition_map is None)
            or (isinstance(question.query, QId) and question.query.mode == "feature_set")
        )
    ):
        return _make_verdict(
            claim_name,
            "certified",
            active_indices,
            active_mode,
            summary,
            None,
            {"a_passed": True, "factorizes": True, "queried_e_ports": v_q_e},
        )

    if a_unsettled and not stated_pairs_a:
        sorted_a_u = sorted(a_unsettled)
        return _make_verdict(
            claim_name,
            "unsettled",
            active_indices,
            active_mode,
            summary,
            None,
            {
                "a_passed": None,
                "factorizes": True,
                "queried_e_ports": v_q_e,
                "unsettled_reasons": sorted_a_u,
            },
            unsettled_reasons=sorted_a_u,
        )

    # 3. Contract-wide answer equality (A).
    z_d_env, _, d_dom_a = co_d.make_fresh_port_env("__qa_zd")
    y_e_env, _, e_dom_y = co_e.make_fresh_port_env("__qa_ye", port_ids=v_e_sub)
    z_b_env, _, d_dom_b = co_d.make_fresh_port_env("__qa_zb")
    pi_b, pi_def_b_map = compile_port_map_with_defs(
        co_d, co_e, cand.transport, z_b_env, target_ports_e=v_e_sub
    )
    for a, b in stated_pairs_a:
        cur_caps_p, throttled_p, limit_p = _rem_qf_caps()
        if cur_caps_p is None:
            return _make_verdict(
                claim_name,
                "timeout",
                active_indices,
                active_mode,
                summary,
                TimeoutDiagnostic(
                    kind="timeout_diagnostic",
                    stage="query_answer_equality",
                    elapsed_ms=max(0.0, (time.perf_counter() - t0_qf) * 1000.0),
                    limit_ms=float(loop_cap),
                    partial_subset_checked=[f"{a},{b}"],
                ),
                {"a_passed": None, "factorizes": True},
            )
        ta, sb = tau_map[a], sig_map[b]
        ok_a, cex_a = _compare_pair_query_answers(
            co_d,
            co_e,
            cand.transport,
            cand,
            e_comps_all,
            v_e_sub,
            question.query,
            a,
            b,
            ta,
            sb,
            cur_caps_p,
            z_d_env,
            d_dom_a,
            y_e_env,
            e_dom_y,
            z_b_env,
            d_dom_b,
            pi_b,
            pi_def_b_map,
            _f2_certified,
        )
        if ok_a is None:
            elapsed_p = max(0.0, (time.perf_counter() - t0_qf) * 1000.0)
            return _make_verdict(
                claim_name,
                "timeout",
                active_indices,
                active_mode,
                summary,
                TimeoutDiagnostic(
                    kind="timeout_diagnostic",
                    stage="query_answer_equality",
                    elapsed_ms=elapsed_p,
                    limit_ms=float(loop_cap) if (elapsed_p >= loop_cap or throttled_p) else limit_p,
                    partial_subset_checked=[f"{a},{b}"],
                ),
                {"a_passed": None, "factorizes": True},
            )
        if not ok_a:
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                cex_a,
                {
                    "a_passed": False,
                    "factorizes": True,
                    "defect_kind": "answer_mismatch",
                    "queried_e_ports": v_q_e,
                },
            )

    extra_qf_details: dict[str, Any] = {}
    if isinstance(question.query, QConsistent):
        unsat_cores: dict[str, list[str]] = {}
        for a, b in stated_pairs_a:
            cur_caps_mus, _, _ = _rem_qf_caps()
            if cur_caps_mus is None:
                return _make_verdict(
                    claim_name,
                    "timeout",
                    active_indices,
                    active_mode,
                    summary,
                    TimeoutDiagnostic(
                        kind="timeout_diagnostic",
                        stage="query_consistent_mus",
                        elapsed_ms=max(0.0, (time.perf_counter() - t0_qf) * 1000.0),
                        limit_ms=float(loop_cap),
                        partial_subset_checked=[f"{a},{b}"],
                    ),
                    {"a_passed": None, "factorizes": True},
                )
            core = extract_minimal_unsat_core(
                co_d, a, b, question.query.axiom_comps, timeout_ms=cur_caps_mus.per_call_timeout_ms
            )
            if core:
                unsat_cores[f"{a},{b}"] = core
        extra_qf_details["unsat_cores"] = unsat_cores

    if isinstance(question.query, QAttribute):
        id_d = co_d.org.identity_edit
        cand_list = list(dict.fromkeys(question.query.candidate_comps))
        cand_set = set(cand_list)
        out_ports = list(dict.fromkeys(question.query.outcome_ports))
        out_set = set(out_ports)
        lam_map = {am.model_comp: set(am.target_comps) for am in cand.transport.lam}
        stated_set_a = set(stated_pairs_a)
        attr_d_set: set[str] = set()
        attr_e_set: set[str] = set()
        first_pair_misattr: tuple[str, str, list[str], list[str]] | None = None
        for a, b in stated_pairs_a:
            if a == id_d or (id_d, b) not in stated_set_a:
                continue
            d_repl_cand = set(co_d.edits[a].repl) & cand_set
            ps_d = _edit_sets_any_port(co_d.edits[a].edit_tag) - out_set
            tested_d = (
                d_repl_cand
                if d_repl_cand
                else {
                    c
                    for c in cand_list
                    if bool((set(co_d.comps[c].footprint) - out_set) & ps_d)
                }
            )
            ta = tau_map[a]
            e_repl_sub = set(co_e.edits[ta].repl) & set(e_comps_all)
            ps_e = _edit_sets_any_port(co_e.edits[ta].edit_tag)
            tested_e = (
                {c for k in e_repl_sub for c in (lam_map.get(k, set()) & cand_set)}
                if d_repl_cand
                else {
                    c
                    for k in e_comps_all
                    if bool(set(co_e.comps[k].footprint) & ps_e)
                    for c in (lam_map.get(k, set()) & cand_set)
                }
            )
            if not tested_d and not tested_e:
                continue
            cur_caps_at, throttled_at, limit_at = _rem_qf_caps()
            if cur_caps_at is None:
                return _make_verdict(
                    claim_name,
                    "timeout",
                    active_indices,
                    active_mode,
                    summary,
                    TimeoutDiagnostic(
                        kind="timeout_diagnostic",
                        stage="query_attribution",
                        elapsed_ms=max(0.0, (time.perf_counter() - t0_qf) * 1000.0),
                        limit_ms=float(loop_cap),
                        partial_subset_checked=[f"{a},{b}"],
                    ),
                    {"a_passed": None, "factorizes": True},
                )
            eq_out = _nc_proj_sol_equal(
                co_d,
                out_ports,
                z3.And(d_dom_a, co_d.sol_formula(a, b, env=z_d_env)),
                z3.And(d_dom_b, co_d.sol_formula(id_d, b, env=z_b_env)),
                z_d_env,
                z_b_env,
                cur_caps_at,
            )
            if eq_out is None:
                elapsed_at = max(0.0, (time.perf_counter() - t0_qf) * 1000.0)
                return _make_verdict(
                    claim_name,
                    "timeout",
                    active_indices,
                    active_mode,
                    summary,
                    TimeoutDiagnostic(
                        kind="timeout_diagnostic",
                        stage="query_attribution",
                        elapsed_ms=elapsed_at,
                        limit_ms=float(loop_cap)
                        if (elapsed_at >= loop_cap or throttled_at)
                        else limit_at,
                        partial_subset_checked=[f"{a},{b}"],
                    ),
                    {"a_passed": None, "factorizes": True},
                )
            if not eq_out:
                attr_d_set.update(tested_d)
                attr_e_set.update(tested_e)
                if first_pair_misattr is None and not (tested_d <= tested_e):
                    td_list = [c for c in cand_list if c in tested_d]
                    te_list = [c for c in cand_list if c in tested_e]
                    first_pair_misattr = (a, b, td_list, te_list)

        attr_d = [c for c in cand_list if c in attr_d_set]
        attr_e = [c for c in cand_list if c in attr_e_set]
        if attr_d != attr_e:
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                QueryPushforwardCounterexample(
                    kind="query_pushforward_cex",
                    defect_kind="answer_mismatch",
                    edit_id=None,
                    boundary_id=None,
                    z1_witness=[],
                    z2_witness=[],
                    pi_val=None,
                    psi_z1=f"attributed={attr_d}",
                    psi_z2=f"attributed={attr_e}",
                ),
                {
                    "a_passed": False,
                    "factorizes": True,
                    "defect_kind": "answer_mismatch",
                    "queried_e_ports": v_q_e,
                },
            )
        if first_pair_misattr is not None:
            ma_edit, ma_bnd, td_list, te_list = first_pair_misattr
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                QueryPushforwardCounterexample(
                    kind="query_pushforward_cex",
                    defect_kind="answer_mismatch",
                    edit_id=ma_edit,
                    boundary_id=ma_bnd,
                    z1_witness=[],
                    z2_witness=[],
                    pi_val=None,
                    psi_z1=f"attributed={td_list}",
                    psi_z2=f"attributed={te_list}",
                ),
                {
                    "a_passed": False,
                    "factorizes": True,
                    "defect_kind": "answer_mismatch",
                    "queried_e_ports": v_q_e,
                },
            )
        extra_qf_details["attributed_components"] = attr_d

    if a_unsettled:
        sorted_a_u = sorted(a_unsettled)
        return _make_verdict(
            claim_name,
            "unsettled",
            active_indices,
            active_mode,
            summary,
            None,
            {
                "a_passed": None,
                "factorizes": True,
                "queried_e_ports": v_q_e,
                "unsettled_reasons": sorted_a_u,
                **extra_qf_details,
            },
            unsettled_reasons=sorted_a_u,
        )

    return _make_verdict(
        claim_name,
        "certified",
        active_indices,
        active_mode,
        summary,
        None,
        {"a_passed": True, "factorizes": True, "queried_e_ports": v_q_e, **extra_qf_details},
    )


def compute_qrange(
    co_d: CompiledOrg | OrganizationIR,
    co_e: CompiledOrg | OrganizationIR,
    transport: TransportIR,
    active_gamma: Sequence[str],
    contract_pairs: Sequence[tuple[str, str] | str],
    queries: Mapping[str, QueryAST | Mapping[str, Any] | str]
    | Sequence[tuple[str, QueryAST | Mapping[str, Any] | str]],
    *,
    baseline_boundary: str | None = None,
    subnetwork_background: Sequence[str] = (),
    assembly_background: Sequence[str] = (),
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
    caps: KernelResourceCaps | None = None,
    indices: DeclaredIndices | None = None,
) -> QRangeResult:
    """Evaluate QRange_C(t) across a lattice/collection of candidate QueryAST queries."""
    co_d, co_e = ensure_shared_context(co_d, co_e)
    if not active_gamma:
        raise CFSIRError("compute_qrange requires non-empty active_gamma.")
    if not contract_pairs and baseline_boundary is None:
        raise CFSIRError(
            "compute_qrange requires non-empty contract_pairs when baseline_boundary is None."
        )
    if isinstance(queries, Mapping):
        items: list[tuple[str, Any]] = []
        for qk, qv in queries.items():
            if not isinstance(qk, str):
                raise CFSIRError(f"compute_qrange query_id keys must be str, got {qk!r}.")
            items.append((qk, qv))
    elif isinstance(queries, Sequence) and not isinstance(queries, (str, bytes, bytearray)):
        items = []
        for raw_item in queries:
            if (
                not isinstance(raw_item, Sequence)
                or isinstance(raw_item, (str, bytes, bytearray))
                or len(raw_item) != 2
                or not isinstance(raw_item[0], str)
            ):
                raise CFSIRError(
                    f"compute_qrange query sequence entries must be (query_id, query) 2-tuples, got {raw_item!r}."
                )
            items.append((raw_item[0], raw_item[1]))
    else:
        raise CFSIRError(
            f"compute_qrange queries must be a mapping or sequence of (query_id, query) pairs, got {type(queries).__name__}."
        )
    if not contract_pairs and items:
        raise CFSIRError("compute_qrange requires non-empty contract_pairs for QuestionIR.")

    _validate_e_comp_groups(co_e, active_gamma, subnetwork_background, assembly_background)
    _validate_anchor_targets(co_d, transport, active_gamma)
    if baseline_boundary is not None:
        b0 = baseline_boundary
    else:
        first_cp = contract_pairs[0]
        if isinstance(first_cp, str):
            b0 = co_d.org.boundaries[0]
        elif (
            isinstance(first_cp, Sequence)
            and not isinstance(first_cp, (bytes, bytearray))
            and len(first_cp) == 2
            and isinstance(first_cp[1], str)
        ):
            b0 = first_cp[1]
        else:
            raise CFSIRError(
                f"compute_qrange contract_pairs entries must be edit_id str or (edit_id, boundary_id) 2-tuple, got {first_cp!r}."
            )
    if b0 not in co_d.org.boundaries:
        raise CFSIRError(
            f"Unknown baseline_boundary {b0!r} in organization {co_d.org.org_id!r}.",
            boundary_id=b0,
        )
    norm_pairs: list[tuple[str, str]] = []
    for raw_cp in contract_pairs:
        if isinstance(raw_cp, str):
            norm_pairs.append((raw_cp, b0))
        elif (
            isinstance(raw_cp, Sequence)
            and not isinstance(raw_cp, (bytes, bytearray))
            and len(raw_cp) == 2
            and isinstance(raw_cp[0], str)
            and isinstance(raw_cp[1], str)
        ):
            norm_pairs.append((raw_cp[0], raw_cp[1]))
        else:
            raise CFSIRError(
                f"compute_qrange contract_pairs entries must be edit_id str or (edit_id, boundary_id) 2-tuple, got {raw_cp!r}."
            )
    pairs_list = list(dict.fromkeys(norm_pairs))
    _validate_transport_pairs(co_d, co_e, transport, pairs_list)

    cand = CandidateAccountIR(
        candidate_id=f"qrange_{transport.transport_id}",
        question_handle="qrange_probe",
        model_org=co_e.org,
        transport=transport,
        active_gamma=list(active_gamma),
        subnetwork_background=list(subnetwork_background),
        assembly_background=list(assembly_background),
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode=cfs_semantics_mode,
    )

    qrange_ids: list[str] = []
    entries: dict[str, QRangeEntry] = {}
    ensure_unique_keys([qid for qid, _ in items], label="qrange query_id")

    for qid, q_raw in items:
        q_ast = parse_query(q_raw, port_sorts=co_d.org)
        respect_kind, _ = infer_respect(q_ast, co_d, list(pairs_list))
        q_ir = QuestionIR(
            question_id=qid,
            org_handle="qrange_org",
            baseline_boundary=b0,
            contract_pairs=list(pairs_list),
            scope_exclusions=[],
            query=q_ast,
            obligations_O=["QRange"],
            contract_provenance="declared",
            inferred_respect=respect_kind if respect_kind != "misposed" else "production",
            cfs_semantics_mode=cfs_semantics_mode,
        )
        verdict = check_query_fidelity(
            co_d,
            co_e,
            q_ir,
            cand,
            cfs_semantics_mode=cfs_semantics_mode,
            caps=caps,
            indices=indices,
            enforce_respect=False,
        )
        det = json.loads(verdict.details_json)
        fac = bool(det.get("factorizes"))
        pass_a = bool(det.get("a_passed")) and (verdict.status == "certified")
        if pass_a:
            qrange_ids.append(qid)
        entries[qid] = QRangeEntry(
            query_id=qid,
            query=q_ast,
            factorizes=fac,
            passes_a=pass_a,
            verdict=verdict,
        )

    return QRangeResult(
        qrange_ids=qrange_ids,
        entries=entries,
        cfs_semantics_mode=cfs_semantics_mode,
    )


def _edit_sets_any_port(edit_tag: Any) -> set[str]:
    if isinstance(edit_tag, EditPortSetTag):
        return {edit_tag.port_id}
    if isinstance(edit_tag, EditCompositeTag):
        res: set[str] = set()
        for st in edit_tag.sub_tags:
            res.update(_edit_sets_any_port(st))
        return res
    return set()


def _nc_expr_sol_equal(
    ctx: z3.Context,
    exprs1: Sequence[z3.ExprRef],
    phi1: z3.BoolRef,
    free_vars1: Sequence[z3.ExprRef],
    exprs2: Sequence[z3.ExprRef],
    phi2: z3.BoolRef,
    free_vars2: Sequence[z3.ExprRef],
    caps: KernelResourceCaps,
) -> bool | None:
    """Check if {eval(exprs1) | phi1} == {eval(exprs2) | phi2}; free_vars1 & free_vars2 disjoint."""
    call_timeout = max(1, int(caps.per_call_timeout_ms))
    if not exprs1:
        s1 = z3.Solver(ctx=ctx)
        s1.set("timeout", call_timeout)
        s1.add(phi1)
        r1 = s1.check()
        s2 = z3.Solver(ctx=ctx)
        s2.set("timeout", call_timeout)
        s2.add(phi2)
        r2 = s2.check()
        if r1 == z3.unknown or r2 == z3.unknown:
            return None
        return (r1 == z3.sat) == (r2 == z3.sat)

    has_real = any(z3.is_real(e) for e in (*exprs1, *exprs2, *free_vars1, *free_vars2))
    qf_cap = (
        min(caps.max_qf_proj_enum, 4)
        if (caps.max_qf_proj_enum > 0 and has_real)
        else caps.max_qf_proj_enum
    )

    exhausted1 = False
    if qf_cap > 0:
        s1 = z3.Solver(ctx=ctx)
        s1.set("timeout", call_timeout)
        s1.add(phi1)
        s2 = z3.Solver(ctx=ctx)
        s2.set("timeout", call_timeout)
        s2.add(phi2)
        blocks2: list[z3.BoolRef] = []
        s2_uses_nra = False
        while len(blocks2) < qf_cap:
            r1 = s1.check()
            if r1 == z3.unknown:
                return None
            if r1 != z3.sat:
                exhausted1 = True
                break
            m1 = s1.model()
            vals = [m1.eval(e, model_completion=True) for e in exprs1]
            if not s2_uses_nra and any(isinstance(v, z3.AlgebraicNumRef) for v in vals):
                s2_uses_nra = True
                s2 = z3.SolverFor("QF_NRA", ctx=ctx)
                s2.set("timeout", call_timeout)
                s2.add(phi2)
            eq2 = [e2 == val for e2, val in zip(exprs2, vals)]
            s2.push()
            try:
                s2.add(*eq2)
                r2 = s2.check()
            finally:
                s2.pop()
            if r2 == z3.unknown:
                return None
            if r2 != z3.sat:
                return False
            blocks2.append(_z3_and(ctx, eq2))
            s1.add(z3.Not(_z3_and(ctx, [e1 == val for e1, val in zip(exprs1, vals)])))
        if exhausted1:
            if blocks2:
                s2.add(*[z3.Not(b) for b in blocks2])
            r_b = s2.check()
            if r_b == z3.unknown:
                return None
            return r_b == z3.unsat

    # Symbolic ForAll fallback.
    eq_p = _exprs_eq(ctx, exprs1, exprs2)
    sf = z3.Solver(ctx=ctx)
    sf.set("timeout", call_timeout)
    sf.set("mbqi", True)
    sf.add(phi1)
    if free_vars2:
        sf.add(z3.ForAll(list(free_vars2), z3.Implies(phi2, z3.Not(eq_p))))
    else:
        sf.add(z3.Implies(phi2, z3.Not(eq_p)))
    rf = sf.check()
    if rf == z3.unknown:
        return None
    if rf == z3.sat:
        return False

    sb = z3.Solver(ctx=ctx)
    sb.set("timeout", call_timeout)
    sb.set("mbqi", True)
    sb.add(phi2)
    if free_vars1:
        sb.add(z3.ForAll(list(free_vars1), z3.Implies(phi1, z3.Not(eq_p))))
    else:
        sb.add(z3.Implies(phi1, z3.Not(eq_p)))
    rb = sb.check()
    if rb == z3.unknown:
        return None
    return rb == z3.unsat


def _nc_proj_sol_equal(
    co: CompiledOrg,
    ports: Sequence[str],
    phi1: z3.BoolRef,
    phi2: z3.BoolRef,
    env1: dict[str, list[z3.ExprRef]],
    env2: dict[str, list[z3.ExprRef]],
    caps: KernelResourceCaps,
) -> bool | None:
    """Check if proj_ports(phi1) == proj_ports(phi2); returns None on timeout."""
    ctx = co.ctx
    u_ports = list(dict.fromkeys(ports))
    vars1 = [v for pid in u_ports for v in env1[pid]]
    if env1 is env2:
        fb_env, _, _ = co.make_fresh_port_env("__nc_fb", port_ids=list(env1.keys()))
        vars2_cmp = [v for pid in u_ports for v in fb_env[pid]]
        subs_fb = [(ov, nv) for pid in env1 for ov, nv in zip(env1[pid], fb_env[pid])]
        phi2_cmp = z3.substitute(phi2, subs_fb) if subs_fb else phi2
        env2_cmp = fb_env
    else:
        vars2_cmp = [v for pid in u_ports for v in env2[pid]]
        phi2_cmp = phi2
        env2_cmp = env2

    all_v1 = [v for pid in env1 for v in env1[pid]]
    all_v2 = [v for pid in env2_cmp for v in env2_cmp[pid]]
    return _nc_expr_sol_equal(ctx, vars1, phi1, all_v1, vars2_cmp, phi2_cmp, all_v2, caps)


def _is_concrete_z3_val(v: z3.ExprRef) -> bool:
    return (
        z3.is_int_value(v)
        or z3.is_true(v)
        or z3.is_false(v)
        or z3.is_rational_value(v)
        or z3.is_bv_value(v)
        or v.decl().kind() == z3.Z3_OP_DT_CONSTRUCTOR
    )


def _nc_port_varies_across_c(
    co_e: CompiledOrg,
    port_id: str,
    e_comps_all: Sequence[str],
    pairs_list: Sequence[tuple[str, str]],
    tau_map: dict[str, str],
    sig_map: dict[str, str],
    caps: KernelResourceCaps,
    env1: dict[str, list[z3.ExprRef]],
    dom1: z3.BoolRef,
    sol_e_fn: Any,
    rem_caps_fn: Callable[[], tuple[KernelResourceCaps | None, bool, float]] | None = None,
    timeout_info_out: list[tuple[bool, float]] | None = None,
) -> bool | None:
    """Return True iff proj_{port_id}(Sol_{E|Gamma}(ta, sb)) takes >= 2 values across (a,b) in C."""
    del e_comps_all
    ctx = co_e.ctx
    default_call_to = max(1, int(caps.per_call_timeout_ms))

    # Check if any single pair already admits two distinct values on port_id, or any two pairs differ.
    sample_val_clauses: list[z3.ExprRef] | None = None
    for a, b in pairs_list:
        if rem_caps_fn is not None:
            cur_caps, throttled, limit_ms = rem_caps_fn()
            if cur_caps is None:
                if timeout_info_out is not None:
                    timeout_info_out[:] = [(throttled, limit_ms)]
                return None
            call_timeout = max(1, int(cur_caps.per_call_timeout_ms))
            if timeout_info_out is not None:
                timeout_info_out[:] = [(throttled, limit_ms)]
        else:
            call_timeout = default_call_to

        ta, sb = tau_map[a], sig_map[b]
        s = z3.Solver(ctx=ctx)
        s.set("timeout", call_timeout)
        s.add(sol_e_fn(env1, dom1, ta, sb))
        r1 = s.check()
        if r1 == z3.unknown:
            return None
        if r1 != z3.sat:
            continue
        m1 = s.model()
        vals1 = [m1.eval(v, model_completion=True) for v in env1[port_id]]
        if sample_val_clauses is None:
            sample_val_clauses = vals1
        else:
            if all(_is_concrete_z3_val(v) for v in vals1) and all(
                _is_concrete_z3_val(v) for v in sample_val_clauses
            ):
                if any(not v1.eq(v2) for v1, v2 in zip(vals1, sample_val_clauses)):
                    return True
            else:
                # Check if vals1 != sample_val_clauses in Z3.
                s_cmp = z3.Solver(ctx=ctx)
                s_cmp.set("timeout", call_timeout)
                s_cmp.add(z3.Not(_exprs_eq(ctx, vals1, sample_val_clauses)))
                rc = s_cmp.check()
                if rc == z3.unknown:
                    return None
                if rc == z3.sat:
                    return True
        s.add(z3.Not(_z3_and(ctx, [v == val for v, val in zip(env1[port_id], vals1)])))
        r2 = s.check()
        if r2 == z3.unknown:
            return None
        if r2 == z3.sat:
            return True
    return False


def _ports_1to1_exprvar(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    pi_map: dict[str, PortMapEntry],
    ports: Sequence[str],
) -> dict[str, str] | None:
    """Return {w: sp} iff every w in ports maps 1-to-1 via pure ExprVar(sp) with exact PortSort eq."""
    mapping: dict[str, str] = {}
    used_src: set[str] = set()
    for w in ports:
        pm = pi_map.get(w)
        if pm is None or pm.value_map is not None or pm.expr_map is None:
            return None
        if (
            len(pm.expr_map.nodes) != 1
            or pm.expr_map.root_idx != 0
            or not isinstance(pm.expr_map.nodes[0], ExprVar)
        ):
            return None
        sp = pm.expr_map.nodes[0].port_id
        if sp not in co_d.ports or w not in co_e.ports:
            return None
        if co_d.ports[sp].sort != co_e.ports[w].sort:
            return None
        if sp in used_src:
            return None
        used_src.add(sp)
        mapping[w] = sp
    return mapping


class _NcOracleDeclined(Exception):
    """The finite evaluator cannot answer this probe; the caller reruns the check with Z3."""


_NcProbe = tuple[bool | None, bool, float]  # (answer, or None on timeout; throttled_by_loop; limit_ms)


@dataclass(frozen=True)
class _NcOracle:
    """Answers the three probes of the non-circularity drivers (finite tables or Z3)."""

    name: str
    clamp_eq: Callable[[str, Sequence[str], frozenset[str], KernelResourceCaps], _NcProbe]
    aux_varies: Callable[[str, KernelResourceCaps], _NcProbe]
    pair_ans_eq: Callable[
        [str, str, str, Sequence[str], frozenset[str] | None, KernelResourceCaps], _NcProbe
    ]


def eval_noncircular(
    co_d: CompiledOrg | OrganizationIR,
    co_e: CompiledOrg | OrganizationIR,
    question: QuestionIR,
    cand: CandidateAccountIR,
    cfs_semantics_mode: SemanticsMode | None = None,
    caps: KernelResourceCaps | None = None,
    indices: DeclaredIndices | None = None,
    *,
    claim_name: str = "eval_noncircular",
) -> VerdictEnvelope:
    """Verify NonCircular under NC++ (strengthened_v1) or strict_baseline (Spec 03 §4.3)."""
    active_caps = caps if caps is not None else KernelResourceCaps()
    active_mode = _resolve_semantics_mode(question, cand, cfs_semantics_mode)
    active_indices = indices if indices is not None else _default_indices()
    co_d, co_e = ensure_shared_context(co_d, co_e)
    ctx = co_e.ctx

    _validate_e_comp_groups(
        co_e, cand.active_gamma, cand.subnetwork_background, cand.assembly_background
    )
    _validate_boundary_ans_ports(co_e, cand.boundary_ans_ports_e)
    _validate_anchor_targets(co_d, cand.transport, cand.active_gamma)

    gamma_list = list(cand.active_gamma)
    e_comps_all = _e_active_components(
        gamma_list, cand.subnetwork_background, cand.assembly_background
    )
    v_e_sub = _e_subnetwork_ports(co_e, e_comps_all)
    if not v_e_sub:
        v_e_sub = list(co_e.port_order)

    pairs_list = list(dict.fromkeys(question.contract_pairs))
    pair_set = set(pairs_list)
    tau_map = {m.src_edit: m.dst_edit for m in cand.transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in cand.transport.sigma}
    id_d = co_d.org.identity_edit
    b0 = question.baseline_boundary
    if b0 not in co_d.org.boundaries:
        raise CFSIRError(
            f"Unknown baseline_boundary {b0!r} in organization {co_d.org.org_id!r}.",
            boundary_id=b0,
        )
    _validate_transport_pairs(
        co_d,
        co_e,
        cand.transport,
        pairs_list,
        tau_map=tau_map,
        sig_map=sig_map,
        extra_pairs=[(id_d, b0)],
    )
    _validate_pi_for_target_ports(co_d, co_e, cand.transport, v_e_sub)
    summary = f"candidate_id={cand.candidate_id}, mode={active_mode}"

    q_d_ports = _queried_d_ports(co_d, question.query)
    q_d_set = set(q_d_ports)
    is_qconsistent = isinstance(question.query, QConsistent)
    pi_map = {pm.target_port: pm for pm in cand.transport.pi}

    call_cap = max(1, int(active_caps.per_call_timeout_ms))
    loop_cap = max(
        1,
        min(int(active_caps.per_loop_timeout_ms), int(active_caps.overall_timeout_ms))
        if active_caps.overall_timeout_ms is not None
        else int(active_caps.per_loop_timeout_ms),
    )
    t0_nc = time.perf_counter()

    def _rem_nc_caps() -> tuple[KernelResourceCaps | None, bool, float]:
        elapsed_ms = max(0.0, (time.perf_counter() - t0_nc) * 1000.0)
        rem_loop = float(loop_cap) - elapsed_ms
        if rem_loop <= 0.0:
            return None, True, float(loop_cap)
        eff_call = max(1, min(call_cap, int(rem_loop)))
        throttled = rem_loop < float(call_cap)
        limit_ms = float(loop_cap) if throttled else float(min(call_cap, loop_cap))
        return replace(active_caps, per_call_timeout_ms=eff_call), throttled, limit_ms

    def _nc_timeout_verdict(
        stage: str,
        partial: Sequence[str],
        *,
        throttled_by_loop: bool,
        limit_ms_hint: float,
    ) -> VerdictEnvelope:
        elapsed_diag = max(0.0, (time.perf_counter() - t0_nc) * 1000.0)
        limit_diag = (
            float(loop_cap)
            if (elapsed_diag >= float(loop_cap) or throttled_by_loop)
            else limit_ms_hint
        )
        return _make_verdict(
            claim_name,
            "timeout",
            active_indices,
            active_mode,
            summary,
            TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage=stage,
                elapsed_ms=elapsed_diag,
                limit_ms=limit_diag,
                partial_subset_checked=list(partial),
            ),
            {
                "noncircular": None,
                "per_call_timeout_ms": call_cap,
                "per_loop_timeout_ms": loop_cap,
                "elapsed_ms": elapsed_diag,
            },
        )

    cur_caps_fq, throttled_fq, limit_fq = _rem_nc_caps()
    if cur_caps_fq is None:
        return _nc_timeout_verdict(
            "find_queried_e_ports", [], throttled_by_loop=True, limit_ms_hint=float(loop_cap)
        )
    v_q_e = _find_queried_e_ports(
        co_d, co_e, cand.transport, e_comps_all, q_d_ports, cur_caps_fq.per_call_timeout_ms
    )
    if v_q_e is None:
        return _nc_timeout_verdict(
            "find_queried_e_ports", [], throttled_by_loop=throttled_fq, limit_ms_hint=limit_fq
        )
    v_q_e_set = set(v_q_e)

    # Queried E ports in no component of Gamma U bg: each becomes a factor without components (NC-1).
    v_e_sub_set = set(v_e_sub)
    orphan_ports = [p for p in co_e.port_order if p not in v_e_sub_set and p in pi_map]
    v_q_orphan: list[str] = []
    if orphan_ports:
        cur_caps_orph, throttled_orph, limit_orph = _rem_nc_caps()
        if cur_caps_orph is None:
            return _nc_timeout_verdict(
                "find_queried_e_ports", [], throttled_by_loop=True, limit_ms_hint=float(loop_cap)
            )
        v_q_orphan_res = _find_queried_e_ports(
            co_d,
            co_e,
            cand.transport,
            e_comps_all,
            q_d_ports,
            cur_caps_orph.per_call_timeout_ms,
            scan_ports=orphan_ports,
        )
        if v_q_orphan_res is None:
            return _nc_timeout_verdict(
                "find_queried_e_ports", [], throttled_by_loop=throttled_orph, limit_ms_hint=limit_orph
            )
        v_q_orphan = v_q_orphan_res

    # Pre-build connected components over active_gamma U subnetwork_background U assembly_background.
    adj: dict[str, set[str]] = {k: set() for k in e_comps_all}
    fps = {k: set(co_e.comps[k].footprint) for k in e_comps_all}
    for i, k1 in enumerate(e_comps_all):
        for k2 in e_comps_all[i + 1 :]:
            if fps[k1] & fps[k2]:
                adj[k1].add(k2)
                adj[k2].add(k1)

    comp_clusters: list[tuple[list[str], set[str]]] = []
    seen_c: set[str] = set()
    for k in e_comps_all:
        if k in seen_c:
            continue
        grp: list[str] = []
        pts: set[str] = set()
        stack = [k]
        seen_c.add(k)
        while stack:
            cur = stack.pop()
            grp.append(cur)
            pts.update(fps[cur])
            for nxt in adj[cur]:
                if nxt not in seen_c:
                    seen_c.add(nxt)
                    stack.append(nxt)
        comp_clusters.append((sorted(grp), pts))

    # Build factor list partitioning V_{Q, E} by connected subnetworks of E|Gamma U bg.
    factors: list[tuple[list[str], list[str], list[str]]] = []
    covered_vq: set[str] = set()
    for grp, pts in comp_clusters:
        vq_i = [w for w in v_q_e if w in pts]
        if vq_i:
            covered_vq.update(vq_i)
            factors.append((grp, sorted(pts), vq_i))
    for w in v_q_e:
        if w not in covered_vq:
            factors.append(([], [w], [w]))
    for w in v_q_orphan:
        factors.append(([], [w], [w]))
    if not factors:
        factors.append(([], [], []))

    # Lazily allocate distinct E environments for aux variation / 1-to-1 fast path.
    _nc_envs: tuple[
        dict[str, list[z3.ExprRef]],
        z3.BoolRef,
        dict[str, list[z3.ExprRef]],
        z3.BoolRef,
        dict[str, list[z3.ExprRef]],
    ] | None = None

    def _get_nc_envs() -> tuple[
        dict[str, list[z3.ExprRef]],
        z3.BoolRef,
        dict[str, list[z3.ExprRef]],
        z3.BoolRef,
        dict[str, list[z3.ExprRef]],
    ]:
        nonlocal _nc_envs
        if _nc_envs is None:
            dom_sub = co_e.all_domain_constraints(port_subset=v_e_sub)
            env2_fresh, _, dom2_fresh = co_e.make_fresh_port_env("__nc_e2", port_ids=v_e_sub)
            _nc_envs = (co_e.port_vars, dom_sub, env2_fresh, dom2_fresh, co_e.port_vars)
        return _nc_envs

    _sol_e_cache: dict[tuple[int, str, str, frozenset[str] | None], z3.BoolRef] = {}

    def _sol_e(
        env: dict[str, list[z3.ExprRef]],
        dom: z3.BoolRef,
        ta: str,
        sb: str,
        factor_comps: frozenset[str] | None = None,
    ) -> z3.BoolRef:
        key = (id(env), ta, sb, factor_comps)
        cached = _sol_e_cache.get(key)
        if cached is None:
            rel_env = None if env is co_e.port_vars else env
            cached = _z3_and(
                ctx,
                [dom]
                + [
                    co_e.compile_component_rel(k, _edit_for(k, ta, factor_comps), sb, env=rel_env)
                    for k in e_comps_all
                ],
            )
            _sol_e_cache[key] = cached
        return cached

    tau_1 = tau_map[id_d]
    sig_b0 = sig_map[b0]

    def _edit_for(c: str, ta: str, factor_comps: frozenset[str] | None) -> str:
        """Rule NC-F: edit ``ta`` for components of the examined factor, identity edit elsewhere."""
        return ta if factor_comps is None or c in factor_comps else tau_1

    # Precheck 1-to-1 ExprVar QProd(partition_map=None) fast-path eligibility.
    sp_of_vq: dict[str, str] | None = None
    if isinstance(question.query, QProd) and question.query.partition_map is None and v_q_e:
        cand_map = _ports_1to1_exprvar(co_d, co_e, pi_map, v_q_e)
        tports_set = set(dict.fromkeys(question.query.target_ports))
        if cand_map is not None and set(cand_map.values()) == tports_set:
            sp_of_vq = cand_map
    v_e_sub_1to1 = (
        sp_of_vq is not None and _ports_1to1_exprvar(co_d, co_e, pi_map, v_e_sub) is not None
    )

    # Pre-enumerated D factor Ans_p(1, b0) cache for 1-to-1 fast path.
    _d_1to1_cache: dict[tuple[str, ...], tuple[bool, list[list[z3.ExprRef]]] | None] = {}
    _d_sol_b0_formula: z3.BoolRef | None = None

    def _get_d_sol_b0() -> z3.BoolRef:
        nonlocal _d_sol_b0_formula
        if _d_sol_b0_formula is None:
            _d_sol_b0_formula = co_d.sol_formula(id_d, b0)
        return _d_sol_b0_formula

    def _get_1to1_d_factor_ans(
        v_q_i: Sequence[str],
        cur_caps: KernelResourceCaps,
    ) -> tuple[bool, list[list[z3.ExprRef]]] | None:
        assert sp_of_vq is not None
        key = tuple(v_q_i)
        if key in _d_1to1_cache:
            return _d_1to1_cache[key]
        d_exprs_i = [v for w in v_q_i for v in co_d.port_vars[sp_of_vq[w]]]
        has_real = any(z3.is_real(v) for v in d_exprs_i)
        qf_cap = (
            min(cur_caps.max_qf_proj_enum, 4)
            if (cur_caps.max_qf_proj_enum > 0 and has_real)
            else cur_caps.max_qf_proj_enum
        )
        if qf_cap <= 0:
            _d_1to1_cache[key] = (False, [])
            return _d_1to1_cache[key]
        sd = z3.Solver(ctx=ctx)
        sd.set("timeout", max(1, int(cur_caps.per_call_timeout_ms)))
        sd.add(_get_d_sol_b0())
        tuples_d: list[list[z3.ExprRef]] = []
        exhausted_d = False
        while len(tuples_d) < qf_cap:
            rc_loop, _, _ = _rem_nc_caps()
            if rc_loop is None:
                return None
            r = sd.check()
            if r == z3.unknown:
                return None
            if r != z3.sat:
                exhausted_d = True
                break
            m = sd.model()
            vals = [m.eval(v, model_completion=True) for v in d_exprs_i]
            tuples_d.append(vals)
            sd.add(z3.Not(_z3_and(ctx, [dv == val for dv, val in zip(d_exprs_i, vals)])))
        res = (exhausted_d, tuples_d)
        _d_1to1_cache[key] = res
        return res

    # Lazily allocated general bridged Ans environments and scope data.
    _ans_state: dict[str, Any] | None = None

    def _get_ans_state() -> dict[str, Any]:
        nonlocal _ans_state
        if _ans_state is not None:
            return _ans_state
        query = question.query
        if isinstance(query, QRule):
            d_eval_comps, e_eval_comps, v_e_eval = _resolve_qrule_eval_scope(
                co_d, co_e, cand.transport, cand, e_comps_all, v_e_sub, query.rule_comp
            )
        elif isinstance(query, QConsistent):
            d_eval_comps, e_eval_comps, v_e_eval = _resolve_qconsistent_eval_scope(
                co_d, co_e, cand.transport, cand, e_comps_all, v_e_sub, query.axiom_comps
            )
        else:
            d_eval_comps = list(co_d.comps.keys())
            e_eval_comps = list(e_comps_all)
            v_e_eval = list(v_e_sub)

        if isinstance(query, QObs):
            e_step_anchors, d_step_comps, e_step_comps, v_e_step = _resolve_qobs_step_scope(
                co_d, co_e, cand.transport, cand, e_comps_all, v_e_sub, query.step_comp
            )
        else:
            e_step_anchors, d_step_comps, e_step_comps, v_e_step = [], [], [], []

        z_d_env, z_d_vars, d_dom_a = co_d.make_fresh_port_env("__nc_zd")
        z_d2_env, _, d_dom_a2 = co_d.make_fresh_port_env("__nc_zd2")
        z_b1_env, z_b1_vars, d_dom_b1 = co_d.make_fresh_port_env("__nc_zb1")
        nc_e_port_ids = (
            list(co_e.port_order) if isinstance(query, QConsistent) else list(v_e_sub)
        )
        nc_pi_targets = (
            list(dict.fromkeys([pm.target_port for pm in cand.transport.pi]))
            if isinstance(query, QConsistent)
            else list(v_e_sub)
        )
        y_e1_env, _, _ = co_e.make_fresh_port_env("__nc_ye1", port_ids=nc_e_port_ids)
        pi_b1, pi_def_map_b1 = compile_port_map_with_defs(
            co_d, co_e, cand.transport, z_b1_env, target_ports_e=nc_pi_targets
        )
        z_b2_env, z_b2_vars, d_dom_b2 = co_d.make_fresh_port_env("__nc_zb2")
        y_e2_env, _, _ = co_e.make_fresh_port_env("__nc_ye2", port_ids=nc_e_port_ids)
        pi_b2, pi_def_map_b2 = compile_port_map_with_defs(
            co_d, co_e, cand.transport, z_b2_env, target_ports_e=nc_pi_targets
        )

        d_b0_comps = (
            _port_set_ctx_comps_for_edit(co_d, id_d, b0, d_eval_comps)
            if isinstance(query, QConsistent)
            else d_eval_comps
        )
        sol_d_b0 = z3.And(d_dom_a, co_d.sol_formula(id_d, b0, comp_subset=d_b0_comps, env=z_d_env))
        sol_d2_b0 = z3.And(d_dom_a2, co_d.sol_formula(id_d, b0, comp_subset=d_b0_comps, env=z_d2_env))
        step_phi_d_b0 = (
            z3.And(d_dom_a, co_d.sol_formula(id_d, b0, comp_subset=d_step_comps, env=z_d_env))
            if e_step_anchors
            else sol_d_b0
        )
        obs_d, flt_d, _ = _compile_query_psi(co_d, query, z_d_env)
        obs_b1, flt_b1, _ = _compile_query_psi(co_d, query, z_b1_env)
        obs_b2, flt_b2, _ = _compile_query_psi(co_d, query, z_b2_env)
        phi_d_b0 = z3.And(sol_d_b0, flt_d)

        _ans_state = {
            "d_eval_comps": d_eval_comps,
            "e_eval_comps": e_eval_comps,
            "v_e_eval": v_e_eval,
            "e_step_anchors": e_step_anchors,
            "d_step_comps": d_step_comps,
            "e_step_comps": e_step_comps,
            "v_e_step": v_e_step,
            "z_d_env": z_d_env,
            "z_d_vars": z_d_vars,
            "d_dom_a": d_dom_a,
            "z_d2_env": z_d2_env,
            "z_b1_env": z_b1_env,
            "z_b1_vars": z_b1_vars,
            "d_dom_b1": d_dom_b1,
            "y_e1_env": y_e1_env,
            "pi_b1": pi_b1,
            "pi_def_map_b1": pi_def_map_b1,
            "z_b2_env": z_b2_env,
            "z_b2_vars": z_b2_vars,
            "d_dom_b2": d_dom_b2,
            "y_e2_env": y_e2_env,
            "pi_b2": pi_b2,
            "pi_def_map_b2": pi_def_map_b2,
            "sol_d_b0": sol_d_b0,
            "sol_d2_b0": sol_d2_b0,
            "step_phi_d_b0": step_phi_d_b0,
            "obs_d": obs_d,
            "obs_b1": obs_b1,
            "flt_b1": flt_b1,
            "obs_b2": obs_b2,
            "flt_b2": flt_b2,
            "phi_d_b0": phi_d_b0,
            "ans_p_scalar_computed": False,
            "ans_p_scalar": None,
            "pair_scalar_cache": {},
            "pair_unmap_cache": {},
        }
        return _ans_state

    def _build_bridge_nc(
        bridge_ports: Sequence[str],
        y_env: dict[str, list[z3.ExprRef]],
        d_dom_b: z3.BoolRef,
        pi_b: dict[str, list[z3.ExprRef]],
        pi_def_map_b: dict[str, z3.BoolRef],
    ) -> z3.BoolRef:
        pi_def = _z3_and(ctx, [pi_def_map_b[w] for w in bridge_ports])
        return _z3_and(
            ctx, [d_dom_b, pi_def] + [_exprs_eq(ctx, y_env[w], pi_b[w]) for w in bridge_ports]
        )

    def _get_ans_p_scalar(cur_caps: KernelResourceCaps) -> Any | None:
        st = _get_ans_state()
        if st["ans_p_scalar_computed"]:
            return st["ans_p_scalar"]
        query = question.query
        to = max(1, int(cur_caps.per_call_timeout_ms))
        if isinstance(query, QId) and query.mode == "identified_bool":
            val = _eval_id_bool_z3(
                co_d, query, st["sol_d_b0"], st["z_d_env"], st["sol_d2_b0"], st["z_d2_env"], to
            )
        elif isinstance(query, QPurposeAR):
            val = _eval_ar_z3(co_d, query, st["sol_d_b0"], st["z_d_env"], to)
        elif isinstance(query, QConsistent):
            val = _eval_consistent_z3(co_d, st["sol_d_b0"], to)
        elif isinstance(query, QObs):
            val = _eval_obs_z3(co_d, query, st["sol_d_b0"], st["step_phi_d_b0"], st["z_d_env"], to)
        else:
            raise CFSIRError("Unexpected query variant in scalar Ans_p.")
        if val is None:
            return None
        st["ans_p_scalar"] = val
        st["ans_p_scalar_computed"] = True
        return val

    def _clamp_check_z3(
        k: str,
        v_q_i: Sequence[str],
        factor_comps: frozenset[str],
        cur_caps: KernelResourceCaps,
    ) -> tuple[bool | None, bool, float]:
        if not (set(co_e.comps[k].footprint) & set(v_q_i)):
            return False, False, 0.0
        if isinstance(question.query, QConsistent):
            st = _get_ans_state()
            bg_k = _intersecting_subnetwork_bg(co_e, [k], cand.subnetwork_background)
            outside_i = [c for c in e_comps_all if c not in factor_comps]
            k_base_comps = list(dict.fromkeys([k, *bg_k, *outside_i]))
            outside_i_set = set(outside_i)
            k_base_set = set(k_base_comps)
            kb_ports = {w for c in [k, *bg_k] for w in co_e.comps[c].footprint} | set(v_q_i)
            y_e1_env = st["y_e1_env"]
            z_b1_env = st["z_b1_env"]
            pi_b1 = st["pi_b1"]
            pi_def_map_b1 = st["pi_def_map_b1"]
            d_base_comps = st["d_eval_comps"]
            d_dom_a = st["d_dom_a"]
            z_d_env = st["z_d_env"]
            for a_c, b_c in pairs_list:
                ta_c, sb_c = tau_map[a_c], sig_map[b_c]
                rc_qk, thr_qk, lim_qk = _rem_nc_caps()
                if rc_qk is None:
                    return None, True, float(loop_cap)
                to_qk = max(1, int(rc_qk.per_call_timeout_ms))
                d_pair_comps = _port_set_ctx_comps_for_edit(co_d, a_c, b_c, d_base_comps)
                if co_d.unstated_triples_for(d_pair_comps, [(a_c, b_c)]):
                    continue
                k_pair_comps = _port_set_ctx_comps_for_edit(co_e, ta_c, sb_c, k_base_comps)
                k_pair_edits = [
                    (
                        c,
                        tau_1
                        if (
                            c in outside_i_set
                            or (c not in k_base_set and not (set(co_e.comps[c].footprint) & kb_ports))
                        )
                        else ta_c,
                    )
                    for c in k_pair_comps
                ]
                if any(co_e.is_unstated_rel(c, c_ed, sb_c) for c, c_ed in k_pair_edits):
                    continue
                sol_d_pair = z3.And(
                    d_dom_a,
                    co_d.sol_formula(a_c, b_c, comp_subset=d_pair_comps, env=z_d_env),
                )
                ans_d_pair = _eval_consistent_z3(co_d, sol_d_pair, to_qk)
                if ans_d_pair is None:
                    return None, thr_qk, lim_qk

                rc_ek, thr_ek, lim_ek = _rem_nc_caps()
                if rc_ek is None:
                    return None, True, float(loop_cap)
                to_ek = max(1, int(rc_ek.per_call_timeout_ms))
                k_pair_ports = sorted(
                    {w for c in k_pair_comps for w in co_e.comps[c].footprint} | set(v_q_i)
                )
                e_dom_k_pair = co_e.all_domain_constraints(
                    env_override=y_e1_env, port_subset=k_pair_ports
                )
                sol_k_pair = _z3_and(
                    ctx,
                    [e_dom_k_pair]
                    + [co_e.compile_component_rel(c, c_ed, sb_c, env=y_e1_env) for c, c_ed in k_pair_edits],
                )
                bridge_ports_kp = [w for w in k_pair_ports if w in pi_def_map_b1]
                unmap_kp, _ = _check_s_unmap_z3(
                    co_d,
                    cand.transport,
                    sol_k_pair,
                    bridge_ports_kp,
                    y_e1_env,
                    z_b1_env,
                    pi_b1,
                    pi_def_map_b1,
                    to_ek,
                )
                if unmap_kp is None:
                    return None, thr_ek, lim_ek
                if unmap_kp:
                    return False, thr_ek, lim_ek
                bridge_kp = _build_bridge_nc(
                    bridge_ports_kp, y_e1_env, st["d_dom_b1"], pi_b1, pi_def_map_b1
                )
                ans_k_pair = _eval_consistent_z3(co_d, z3.And(sol_k_pair, bridge_kp), to_ek)
                if ans_k_pair is None:
                    return None, thr_ek, lim_ek
                if ans_k_pair != ans_d_pair:
                    return False, thr_ek, lim_ek
            return True, False, 0.0
        # Rule NC-F: k alone replaces factor i; everything outside factor i is kept, and the whole
        # question (v_q_e) is asked, so v_q_i is not used here.
        bg_k = _intersecting_subnetwork_bg(co_e, [k], cand.subnetwork_background)
        outside_i = [c for c in e_comps_all if c not in factor_comps]
        k_comps = list(dict.fromkeys([k, *bg_k, *outside_i]))
        k_ports = sorted({w for c in k_comps for w in co_e.comps[c].footprint} | set(v_q_e))

        # 1-to-1 QProd(None) fast path when k_ports are also 1-to-1 ExprVar.
        if (
            sp_of_vq is not None
            and _ports_1to1_exprvar(co_d, co_e, pi_map, k_ports) is not None
        ):
            _, _, _, _, env_k = _get_nc_envs()
            env_k_arg = None if env_k is co_e.port_vars else env_k
            sol_k_dom = co_e.all_domain_constraints(env_override=env_k_arg, port_subset=k_ports)
            sol_k = _z3_and(
                ctx,
                [sol_k_dom] + [co_e.compile_component_rel(c, tau_1, sig_b0, env=env_k_arg) for c in k_comps],
            )
            d_ans_info = _get_1to1_d_factor_ans(v_q_e, cur_caps)
            if d_ans_info is None:
                return None, False, float(cur_caps.per_call_timeout_ms)
            exhausted_d, d_tuples = d_ans_info
            rc_after_d, thr, lim = _rem_nc_caps()
            if rc_after_d is None:
                return None, True, float(loop_cap)
            e_exprs_i = [v for w in v_q_e for v in env_k[w]]
            if exhausted_d:
                has_alg_d = any(
                    isinstance(v, z3.AlgebraicNumRef) for row in d_tuples for v in row
                )
                sk = z3.SolverFor("QF_NRA", ctx=ctx) if has_alg_d else z3.Solver(ctx=ctx)
                sk.set("timeout", max(1, int(rc_after_d.per_call_timeout_ms)))
                sk.add(sol_k)
                if not d_tuples:
                    rk = sk.check()
                    if rk == z3.unknown:
                        return None, thr, lim
                    return rk == z3.unsat, thr, lim
                blocks_k: list[z3.BoolRef] = []
                for vals in d_tuples:
                    rc_v, thr_v, lim_v = _rem_nc_caps()
                    if rc_v is None:
                        return None, True, float(loop_cap)
                    eq_k_v = [ev == val for ev, val in zip(e_exprs_i, vals)]
                    sk.push()
                    try:
                        sk.add(*eq_k_v)
                        rk = sk.check()
                    finally:
                        sk.pop()
                    if rk == z3.unknown:
                        return None, thr_v, lim_v
                    if rk != z3.sat:
                        return False, thr_v, lim_v
                    blocks_k.append(_z3_and(ctx, eq_k_v))
                sk.add(*[z3.Not(b) for b in blocks_k])
                rb = sk.check()
                if rb == z3.unknown:
                    return None, thr, lim
                return rb == z3.unsat, thr, lim

            # Non-exhausted fallback via disjoint d_env_fb
            d_env_fb, d_vars_fb, _ = co_d.make_fresh_port_env("__nc_dfb")
            sol_d_fb = co_d.sol_formula(id_d, b0, env=d_env_fb)
            d_exprs_fb = [v for w in v_q_e for v in d_env_fb[sp_of_vq[w]]]
            k_free_vars = [v for w in k_ports for v in env_k[w]]
            eq_fb = _nc_expr_sol_equal(
                ctx, e_exprs_i, sol_k, k_free_vars, d_exprs_fb, sol_d_fb, d_vars_fb, rc_after_d
            )
            return eq_fb, thr, lim

        # General bridged Ans Clamp(k) check.
        st = _get_ans_state()
        query = question.query
        is_qrule_or_fibre = isinstance(query, QRule) or (
            isinstance(query, QId) and query.mode == "fibre"
        )
        bridge_ports_k = (
            sorted(set(st["v_e_eval"]) | {w for c in k_comps for w in co_e.comps[c].footprint})
            if is_qrule_or_fibre
            else sorted({w for c in k_comps for w in co_e.comps[c].footprint} | set(v_q_e))
        )
        y_e1_env = st["y_e1_env"]
        z_b1_env = st["z_b1_env"]
        pi_b1 = st["pi_b1"]
        pi_def_map_b1 = st["pi_def_map_b1"]
        to = max(1, int(cur_caps.per_call_timeout_ms))

        e_dom_k = co_e.all_domain_constraints(env_override=y_e1_env, port_subset=bridge_ports_k)
        sol_k_1 = _z3_and(
            ctx,
            [e_dom_k] + [co_e.compile_component_rel(c, tau_1, sig_b0, env=y_e1_env) for c in k_comps],
        )
        unmap_k, _ = _check_s_unmap_z3(
            co_d, cand.transport, sol_k_1, bridge_ports_k, y_e1_env, z_b1_env, pi_b1, pi_def_map_b1, to
        )
        if unmap_k is None:
            return None, False, float(to)
        if unmap_k:
            return False, False, float(to)

        bridge_k1 = _build_bridge_nc(bridge_ports_k, y_e1_env, st["d_dom_b1"], pi_b1, pi_def_map_b1)
        phi_k1 = z3.And(sol_k_1, bridge_k1)

        if isinstance(query, QId) and query.mode == "identified_bool":
            ans_p = _get_ans_p_scalar(cur_caps)
            if ans_p is None:
                return None, False, float(to)
            rc_k2, thr_k2, lim_k2 = _rem_nc_caps()
            if rc_k2 is None:
                return None, True, float(loop_cap)
            y_e2_env = st["y_e2_env"]
            z_b2_env = st["z_b2_env"]
            pi_b2 = st["pi_b2"]
            pi_def_map_b2 = st["pi_def_map_b2"]
            e_dom_k2 = co_e.all_domain_constraints(env_override=y_e2_env, port_subset=bridge_ports_k)
            sol_k_2 = _z3_and(
                ctx,
                [e_dom_k2] + [co_e.compile_component_rel(c, tau_1, sig_b0, env=y_e2_env) for c in k_comps],
            )
            bridge_k2 = _build_bridge_nc(
                bridge_ports_k, y_e2_env, st["d_dom_b2"], pi_b2, pi_def_map_b2
            )
            ans_k = _eval_id_bool_z3(
                co_d,
                query,
                phi_k1,
                z_b1_env,
                z3.And(sol_k_2, bridge_k2),
                z_b2_env,
                rc_k2.per_call_timeout_ms,
            )
            if ans_k is None:
                return None, thr_k2, lim_k2
            return (ans_k == ans_p), thr_k2, lim_k2

        if isinstance(query, QPurposeAR):
            ans_p = _get_ans_p_scalar(cur_caps)
            if ans_p is None:
                return None, False, float(to)
            rc_k2, thr_k2, lim_k2 = _rem_nc_caps()
            if rc_k2 is None:
                return None, True, float(loop_cap)
            ans_k = _eval_ar_z3(co_d, query, phi_k1, z_b1_env, rc_k2.per_call_timeout_ms)
            if ans_k is None:
                return None, thr_k2, lim_k2
            return (ans_k == ans_p), thr_k2, lim_k2

        if isinstance(query, QObs):
            ans_p = _get_ans_p_scalar(cur_caps)
            if ans_p is None:
                return None, False, float(to)
            rc_k2, thr_k2, lim_k2 = _rem_nc_caps()
            if rc_k2 is None:
                return None, True, float(loop_cap)
            to_k2 = max(1, int(rc_k2.per_call_timeout_ms))
            if st["e_step_anchors"]:
                e_step_set = set(st["e_step_comps"])
                k_step_comps = [c for c in k_comps if c in e_step_set]
                step_ports_k = sorted(
                    set(st["v_e_step"]) | {w for c in k_step_comps for w in co_e.comps[c].footprint}
                )
                e_dom_sk = co_e.all_domain_constraints(env_override=y_e1_env, port_subset=step_ports_k)
                step_sol_k = _z3_and(
                    ctx,
                    [e_dom_sk]
                    + [co_e.compile_component_rel(c, tau_1, sig_b0, env=y_e1_env) for c in k_step_comps],
                )
                if k_step_comps:
                    unmap_sk, _ = _check_s_unmap_z3(
                        co_d,
                        cand.transport,
                        step_sol_k,
                        step_ports_k,
                        y_e1_env,
                        z_b1_env,
                        pi_b1,
                        pi_def_map_b1,
                        to_k2,
                    )
                    if unmap_sk is None:
                        return None, thr_k2, lim_k2
                    if unmap_sk:
                        return False, thr_k2, lim_k2
                step_bridge_k = _build_bridge_nc(
                    step_ports_k, y_e1_env, st["d_dom_b1"], pi_b1, pi_def_map_b1
                )
                step_phi_k = z3.And(step_sol_k, step_bridge_k)
            else:
                step_phi_k = phi_k1
            ans_k = _eval_obs_z3(co_d, query, phi_k1, step_phi_k, z_b1_env, to_k2)
            if ans_k is None:
                return None, thr_k2, lim_k2
            return (ans_k == ans_p), thr_k2, lim_k2

        # Set-valued general Ans: QProd, QRule, QId(fibre/feature_set).
        free_k1 = [v for w in bridge_ports_k for v in y_e1_env[w]] + st["z_b1_vars"]
        eq_k = _nc_expr_sol_equal(
            ctx,
            st["obs_b1"],
            z3.And(phi_k1, st["flt_b1"]),
            free_k1,
            st["obs_d"],
            st["phi_d_b0"],
            st["z_d_vars"],
            cur_caps,
        )
        return eq_k, False, float(to)

    def _eval_general_e_pair_scalar_or_unmap(
        ta: str,
        sb: str,
        factor_comps: frozenset[str] | None,
        cur_caps: KernelResourceCaps,
    ) -> tuple[bool, Any] | None:
        st = _get_ans_state()
        cache_s: dict[tuple[str, str, frozenset[str] | None], tuple[bool, Any]] = st["pair_scalar_cache"]
        pkey = (ta, sb, factor_comps)
        if pkey in cache_s:
            return cache_s[pkey]

        v_e_eval = st["v_e_eval"]
        e_eval_comps = st["e_eval_comps"]
        y_e1_env = st["y_e1_env"]
        z_b1_env = st["z_b1_env"]
        pi_b1 = st["pi_b1"]
        pi_def_map_b1 = st["pi_def_map_b1"]
        to = max(1, int(cur_caps.per_call_timeout_ms))
        query = question.query

        if isinstance(query, QConsistent):
            e_ctx_all = _port_set_ctx_comps_for_edit(co_e, ta, sb, e_eval_comps)
            v_e_pair = _e_subnetwork_ports(co_e, e_ctx_all) or list(v_e_eval)
            e_eval_set = set(e_eval_comps)
            f_ports = (
                {w for fc in factor_comps for w in co_e.comps[fc].footprint}
                if factor_comps is not None
                else set()
            )
            e_dom_1 = co_e.all_domain_constraints(env_override=y_e1_env, port_subset=v_e_pair)
            rel_clauses = []
            for c in e_ctx_all:
                if c in e_eval_set:
                    c_ed = _edit_for(c, ta, factor_comps)
                elif factor_comps is None or bool(set(co_e.comps[c].footprint) & f_ports):
                    c_ed = ta
                else:
                    c_ed = tau_1
                rel_clauses.append(co_e.compile_component_rel(c, c_ed, sb, env=y_e1_env))
            sol_e1 = _z3_and(ctx, [e_dom_1] + rel_clauses)
            bridge_ports_1 = [w for w in v_e_pair if w in pi_def_map_b1]
        else:
            e_dom_1 = co_e.all_domain_constraints(env_override=y_e1_env, port_subset=v_e_eval)
            sol_e1 = _z3_and(
                ctx,
                [e_dom_1]
                + [
                    co_e.compile_component_rel(c, _edit_for(c, ta, factor_comps), sb, env=y_e1_env)
                    for c in e_eval_comps
                ],
            )
            bridge_ports_1 = list(v_e_eval)
        unmap_1, _ = _check_s_unmap_z3(
            co_d, cand.transport, sol_e1, bridge_ports_1, y_e1_env, z_b1_env, pi_b1, pi_def_map_b1, to
        )
        if unmap_1 is None:
            return None
        bridge_1 = _build_bridge_nc(bridge_ports_1, y_e1_env, st["d_dom_b1"], pi_b1, pi_def_map_b1)
        phi_1 = z3.And(sol_e1, bridge_1)
        rc_2, _, _ = _rem_nc_caps()
        if rc_2 is None:
            return None
        to2 = max(1, int(rc_2.per_call_timeout_ms))

        if isinstance(query, QId) and query.mode == "identified_bool":
            y_e2_env = st["y_e2_env"]
            z_b2_env = st["z_b2_env"]
            pi_b2 = st["pi_b2"]
            pi_def_map_b2 = st["pi_def_map_b2"]
            e_dom_2 = co_e.all_domain_constraints(env_override=y_e2_env, port_subset=v_e_eval)
            sol_e2 = _z3_and(
                ctx,
                [e_dom_2]
                + [
                    co_e.compile_component_rel(c, _edit_for(c, ta, factor_comps), sb, env=y_e2_env)
                    for c in e_eval_comps
                ],
            )
            bridge_2 = _build_bridge_nc(v_e_eval, y_e2_env, st["d_dom_b2"], pi_b2, pi_def_map_b2)
            ans_val: Any = _eval_id_bool_z3(
                co_d, query, phi_1, z_b1_env, z3.And(sol_e2, bridge_2), z_b2_env, to2
            )
        elif isinstance(query, QPurposeAR):
            ans_val = _eval_ar_z3(co_d, query, phi_1, z_b1_env, to2)
        elif isinstance(query, QConsistent):
            ans_val = _eval_consistent_z3(co_d, phi_1, to2)
        elif isinstance(query, QObs):
            if st["e_step_anchors"]:
                v_e_step = st["v_e_step"]
                e_step_comps = st["e_step_comps"]
                e_dom_step = co_e.all_domain_constraints(env_override=y_e1_env, port_subset=v_e_step)
                step_sol_e = _z3_and(
                    ctx,
                    [e_dom_step]
                    + [
                        co_e.compile_component_rel(c, _edit_for(c, ta, factor_comps), sb, env=y_e1_env)
                        for c in e_step_comps
                    ],
                )
                unmap_step, _ = _check_s_unmap_z3(
                    co_d,
                    cand.transport,
                    step_sol_e,
                    v_e_step,
                    y_e1_env,
                    z_b1_env,
                    pi_b1,
                    pi_def_map_b1,
                    to2,
                )
                if unmap_step is None:
                    return None
                step_bridge = _build_bridge_nc(v_e_step, y_e1_env, st["d_dom_b1"], pi_b1, pi_def_map_b1)
                step_phi_e = z3.And(step_sol_e, step_bridge)
            else:
                unmap_step = False
                step_phi_e = phi_1
            obs_t = _eval_obs_z3(co_d, query, phi_1, step_phi_e, z_b1_env, to2)
            if obs_t is None:
                return None
            ans_val = (unmap_step, obs_t)
        else:
            raise CFSIRError("Unexpected query variant in scalar pair eval.")

        if ans_val is None:
            return None
        cache_s[pkey] = (unmap_1, ans_val)
        return cache_s[pkey]

    def _pair_ans_eq_z3(
        ta: str,
        t1: str,
        sb: str,
        proj_ports: Sequence[str],
        factor_comps: frozenset[str] | None,
        cur_caps: KernelResourceCaps,
    ) -> tuple[bool | None, bool, float]:
        if v_e_sub_1to1:
            env1, dom1, env2, dom2, _ = _get_nc_envs()
            sol_ab = _sol_e(env1, dom1, ta, sb, factor_comps)
            sol_1b = _sol_e(env2, dom2, t1, sb)
            eq_a = _nc_proj_sol_equal(co_e, proj_ports, sol_ab, sol_1b, env1, env2, cur_caps)
            return eq_a, False, float(cur_caps.per_call_timeout_ms)

        st = _get_ans_state()
        query = question.query
        if isinstance(query, (QPurposeAR, QObs, QConsistent)) or (
            isinstance(query, QId) and query.mode == "identified_bool"
        ):
            r_ab = _eval_general_e_pair_scalar_or_unmap(ta, sb, factor_comps, cur_caps)
            if r_ab is None:
                return None, False, float(cur_caps.per_call_timeout_ms)
            rc_2, thr_2, lim_2 = _rem_nc_caps()
            if rc_2 is None:
                return None, True, float(loop_cap)
            r_1b = _eval_general_e_pair_scalar_or_unmap(t1, sb, None, rc_2)
            if r_1b is None:
                return None, thr_2, lim_2
            return (r_ab == r_1b), thr_2, lim_2

        # Set-valued general Ans pair comparison.
        v_e_eval = st["v_e_eval"]
        e_eval_comps = st["e_eval_comps"]
        y_e1_env = st["y_e1_env"]
        z_b1_env = st["z_b1_env"]
        pi_b1 = st["pi_b1"]
        pi_def_map_b1 = st["pi_def_map_b1"]
        y_e2_env = st["y_e2_env"]
        z_b2_env = st["z_b2_env"]
        pi_b2 = st["pi_b2"]
        pi_def_map_b2 = st["pi_def_map_b2"]
        to = max(1, int(cur_caps.per_call_timeout_ms))

        e_dom_1 = co_e.all_domain_constraints(env_override=y_e1_env, port_subset=v_e_eval)
        sol_e1 = _z3_and(
            ctx,
            [e_dom_1]
            + [
                co_e.compile_component_rel(c, _edit_for(c, ta, factor_comps), sb, env=y_e1_env)
                for c in e_eval_comps
            ],
        )
        unmap_cache: dict[tuple[str, str, frozenset[str] | None], bool] = st["pair_unmap_cache"]
        key_ab = (ta, sb, factor_comps)
        key_1b = (t1, sb, None)
        if key_ab not in unmap_cache:
            u_ab, _ = _check_s_unmap_z3(
                co_d, cand.transport, sol_e1, v_e_eval, y_e1_env, z_b1_env, pi_b1, pi_def_map_b1, to
            )
            if u_ab is None:
                return None, False, float(to)
            unmap_cache[key_ab] = u_ab
        unmap_ab = unmap_cache[key_ab]

        rc_2, thr_2, lim_2 = _rem_nc_caps()
        if rc_2 is None:
            return None, True, float(loop_cap)
        to2 = max(1, int(rc_2.per_call_timeout_ms))
        e_dom_2 = co_e.all_domain_constraints(env_override=y_e2_env, port_subset=v_e_eval)
        sol_e2 = _z3_and(
            ctx,
            [e_dom_2] + [co_e.compile_component_rel(c, t1, sb, env=y_e2_env) for c in e_eval_comps],
        )
        if key_1b not in unmap_cache:
            u_1b, _ = _check_s_unmap_z3(
                co_d, cand.transport, sol_e2, v_e_eval, y_e2_env, z_b2_env, pi_b2, pi_def_map_b2, to2
            )
            if u_1b is None:
                return None, thr_2, lim_2
            unmap_cache[key_1b] = u_1b
        unmap_1b = unmap_cache[key_1b]

        if unmap_ab != unmap_1b:
            return False, thr_2, lim_2

        rc_3, thr_3, lim_3 = _rem_nc_caps()
        if rc_3 is None:
            return None, True, float(loop_cap)
        bridge_1 = _build_bridge_nc(v_e_eval, y_e1_env, st["d_dom_b1"], pi_b1, pi_def_map_b1)
        bridge_2 = _build_bridge_nc(v_e_eval, y_e2_env, st["d_dom_b2"], pi_b2, pi_def_map_b2)
        free_1 = [v for w in v_e_eval for v in y_e1_env[w]] + st["z_b1_vars"]
        free_2 = [v for w in v_e_eval for v in y_e2_env[w]] + st["z_b2_vars"]
        eq_a = _nc_expr_sol_equal(
            ctx,
            st["obs_b1"],
            z3.And(sol_e1, bridge_1, st["flt_b1"]),
            free_1,
            st["obs_b2"],
            z3.And(sol_e2, bridge_2, st["flt_b2"]),
            free_2,
            rc_3,
        )
        return eq_a, thr_3, lim_3

    def _z3_aux_varies(p_aux: str, caps: KernelResourceCaps) -> _NcProbe:
        env1, dom1, _, _, _ = _get_nc_envs()
        tinfo: list[tuple[bool, float]] = [(True, float(loop_cap))]
        pv = _nc_port_varies_across_c(
            co_e,
            p_aux,
            e_comps_all,
            pairs_list,
            tau_map,
            sig_map,
            caps,
            env1,
            dom1,
            _sol_e,
            rem_caps_fn=_rem_nc_caps,
            timeout_info_out=tinfo,
        )
        if pv is None:
            thr_out, lim_out = tinfo[-1]
            return None, thr_out, lim_out
        return pv, False, 0.0

    def _run_nc_pp(oracle: _NcOracle) -> VerdictEnvelope:
        gamma_set = set(gamma_list)
        if not v_q_e:
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                NonCircularityDefect(
                    kind="non_circularity_defect",
                    failed_clause="NC-1",
                    factor_comps=[],
                    clamping_comps=[],
                    reason="No port in E|Gamma corresponds to queried ports V_{Q, D}.",
                ),
                {"noncircular": False, "failed_clause": "NC-1"},
            )

        for comp_net_i, ports_net_i, v_q_i in factors:
            factor_comps_i = frozenset(comp_net_i)
            gamma_q_i = sorted(set(comp_net_i) & gamma_set)
            # NC-1: query-connected active commitments non-empty.
            if not gamma_q_i:
                return _make_verdict(
                    claim_name,
                    "refuted",
                    active_indices,
                    active_mode,
                    summary,
                    NonCircularityDefect(
                        kind="non_circularity_defect",
                        failed_clause="NC-1",
                        factor_comps=[],
                        clamping_comps=[],
                        reason=f"Queried ports {v_q_i} have empty query-connected active commitment set Gamma_{{Q,i}}.",
                    ),
                    {"noncircular": False, "failed_clause": "NC-1", "factor_ports": v_q_i},
                )

            # NC-2a: no unanalysed boundary copy on queried E-ports.
            bnd_overlap = sorted(set(v_q_i) & set(cand.boundary_ans_ports_e))
            if bnd_overlap:
                return _make_verdict(
                    claim_name,
                    "refuted",
                    active_indices,
                    active_mode,
                    summary,
                    NonCircularityDefect(
                        kind="non_circularity_defect",
                        failed_clause="NC-2a",
                        factor_comps=gamma_q_i,
                        clamping_comps=[],
                        reason=f"Queried port(s) {bnd_overlap} sit in unanalysed boundary_ans_ports_e.",
                    ),
                    {"noncircular": False, "failed_clause": "NC-2a", "factor_comps": gamma_q_i},
                )

            # NC-2b': Compute standalone answer-clamping components Clamp(Gamma_{Q, i}).
            clamping_comps: list[str] = []
            for k in gamma_q_i:
                cur_caps_c, thr_c, lim_c = _rem_nc_caps()
                if cur_caps_c is None:
                    return _nc_timeout_verdict(
                        "nc_clamp_check", [k], throttled_by_loop=True, limit_ms_hint=float(loop_cap)
                    )
                eq_k, thr_sub, lim_sub = oracle.clamp_eq(k, v_q_i, factor_comps_i, cur_caps_c)
                if eq_k is None:
                    return _nc_timeout_verdict(
                        "nc_clamp_check",
                        [k],
                        throttled_by_loop=(thr_c or thr_sub),
                        limit_ms_hint=lim_sub if thr_sub else lim_c,
                    )
                if eq_k:
                    clamping_comps.append(k)

            v_aux_i = (
                sorted(set(ports_net_i))
                if is_qconsistent
                else sorted(set(ports_net_i) - set(v_q_i))
            )
            if not v_aux_i:
                return _make_verdict(
                    claim_name,
                    "refuted",
                    active_indices,
                    active_mode,
                    summary,
                    NonCircularityDefect(
                        kind="non_circularity_defect",
                        failed_clause="NC-2b",
                        factor_comps=gamma_q_i,
                        clamping_comps=clamping_comps,
                        reason=(
                            f"Query factor {v_q_i} ({gamma_q_i}) has no non-queried auxiliary/upstream ports. "
                            "Guidance: wire an unqueried upstream trigger or auxiliary input component into this "
                            "mechanism and vary it across contract C so explanatory levers are separable from queried ports."
                        ),
                    ),
                    {"noncircular": False, "failed_clause": "NC-2b", "clamping_comps": clamping_comps},
                )

            # At least one port p in V_{aux, i} must vary across C in Sol_{E|Gamma}.
            aux_varies = False
            for p_aux in v_aux_i:
                cur_caps_a, thr_a, lim_a = _rem_nc_caps()
                if cur_caps_a is None:
                    return _nc_timeout_verdict(
                        "nc_aux_variation",
                        [p_aux],
                        throttled_by_loop=True,
                        limit_ms_hint=float(loop_cap),
                    )
                pv, thr_out, lim_out = oracle.aux_varies(p_aux, cur_caps_a)
                if pv is None:
                    return _nc_timeout_verdict(
                        "nc_aux_variation",
                        [p_aux],
                        throttled_by_loop=thr_out,
                        limit_ms_hint=lim_out,
                    )
                if pv:
                    aux_varies = True
                    break

            if not aux_varies:
                return _make_verdict(
                    claim_name,
                    "refuted",
                    active_indices,
                    active_mode,
                    summary,
                    NonCircularityDefect(
                        kind="non_circularity_defect",
                        failed_clause="NC-2b",
                        factor_comps=gamma_q_i,
                        clamping_comps=clamping_comps,
                        reason=(
                            f"Non-queried ports {v_aux_i} in query-connected subnetwork {gamma_q_i} "
                            "remain constant across all contract pairs in C. "
                            "Guidance: include an admitted upstream contrast edit or boundary in C that varies at least "
                            "one non-queried auxiliary port."
                        ),
                    ),
                    {"noncircular": False, "failed_clause": "NC-2b", "clamping_comps": clamping_comps},
                )

            # Enforce upstream EditPortSetTag mediation (must touch non-queried port / component).
            comp_net_set = set(comp_net_i)
            v_q_i_set = set(v_q_i)
            for a, b in pairs_list:
                if a == id_d or (id_d, b) not in pair_set:
                    continue
                d_ed = co_d.edits[a]
                if not isinstance(d_ed.edit_tag, EditPortSetTag):
                    continue
                if d_ed.edit_tag.port_id in q_d_set:
                    continue
                ta = tau_map[a]
                e_ed = co_e.edits[ta]
                e_repl_net = set(e_ed.repl) & comp_net_set
                ps_e_ports = _edit_sets_any_port(e_ed.edit_tag)
                if (
                    e_repl_net
                    and all(set(co_e.comps[c_id].footprint) <= v_q_i_set for c_id in e_repl_net)
                    and not (ps_e_ports - v_q_i_set)
                ):
                    return _make_verdict(
                        claim_name,
                        "refuted",
                        active_indices,
                        active_mode,
                        summary,
                        NonCircularityDefect(
                            kind="non_circularity_defect",
                            failed_clause="NC-2b",
                            factor_comps=gamma_q_i,
                            clamping_comps=clamping_comps,
                            reason=(
                                f"Upstream intervention {a!r} maps under tau to queried-only "
                                f"component replacement {sorted(e_repl_net)} without mediating "
                                "through any non-queried component."
                            ),
                        ),
                        {"noncircular": False, "failed_clause": "NC-2b", "clamping_comps": clamping_comps},
                    )

            # Require non-clamp answer variation AND NC-3 block-removal witness in Gamma_{Q, i}.
            clamping_set = set(clamping_comps)
            has_non_clamp_variation = False
            has_nc3_witness = False

            for a, b in pairs_list:
                if a == id_d or (id_d, b) not in pair_set:
                    continue
                if not is_qconsistent and (_edit_sets_any_port(co_d.edits[a].edit_tag) & q_d_set):
                    continue
                ta, t1, sb = tau_map[a], tau_map[id_d], sig_map[b]
                ps_e = _edit_sets_any_port(co_e.edits[ta].edit_tag)
                if not is_qconsistent and (ps_e & v_q_i_set):
                    continue

                cur_caps_v, thr_v, lim_v = _rem_nc_caps()
                if cur_caps_v is None:
                    return _nc_timeout_verdict(
                        "nc_variation_check",
                        [f"{a},{b}"],
                        throttled_by_loop=True,
                        limit_ms_hint=float(loop_cap),
                    )
                eq_ans, thr_sub, lim_sub = oracle.pair_ans_eq(ta, t1, sb, v_q_i, factor_comps_i, cur_caps_v)
                if eq_ans is None:
                    return _nc_timeout_verdict(
                        "nc_variation_check",
                        [f"{a},{b}"],
                        throttled_by_loop=(thr_v or thr_sub),
                        limit_ms_hint=lim_sub if thr_sub else lim_v,
                    )
                if eq_ans:
                    continue

                repl_q = set(co_e.edits[ta].repl) & set(gamma_q_i)
                touches_non_q_port = bool(ps_e) if is_qconsistent else bool(ps_e - v_q_i_set)
                touches_only_clamps = (
                    bool(repl_q)
                    and repl_q.issubset(clamping_set)
                    and not touches_non_q_port
                )
                if not touches_only_clamps:
                    has_non_clamp_variation = True
                if repl_q:
                    has_nc3_witness = True
                if has_non_clamp_variation and has_nc3_witness:
                    break

            if not has_non_clamp_variation:
                variation_guidance = (
                    "Guidance: no contrast pair in C changes the answer on this factor; for redundant or parallel "
                    "backup mechanisms (e.g. A or B), include a joint-failure edit in C that disables backups together."
                    if not clamping_comps
                    else "Guidance: add an admitted non-clamp mechanism or upstream contrast edit in C that shifts "
                    f"the answer without relying solely on standalone clamp(s) {clamping_comps}."
                )
                return _make_verdict(
                    claim_name,
                    "refuted",
                    active_indices,
                    active_mode,
                    summary,
                    NonCircularityDefect(
                        kind="non_circularity_defect",
                        failed_clause="NC-2b",
                        factor_comps=gamma_q_i,
                        clamping_comps=clamping_comps,
                        reason=(
                            f"Factor {gamma_q_i} lacks answer variation outside standalone "
                            f"clamping component(s) {clamping_comps}. {variation_guidance}"
                        ),
                    ),
                    {"noncircular": False, "failed_clause": "NC-2b", "clamping_comps": clamping_comps},
                )

            if not has_nc3_witness:
                return _make_verdict(
                    claim_name,
                    "refuted",
                    active_indices,
                    active_mode,
                    summary,
                    NonCircularityDefect(
                        kind="non_circularity_defect",
                        failed_clause="NC-3",
                        factor_comps=gamma_q_i,
                        clamping_comps=clamping_comps,
                        reason=(
                            f"No contract pair (a, b) in C removes/replaces a nonempty block "
                            f"of Gamma_{{Q,i}}={gamma_q_i} while altering Ans_{{E|Gamma}}."
                        ),
                    ),
                    {"noncircular": False, "failed_clause": "NC-3", "clamping_comps": clamping_comps},
                )

        return _make_verdict(
            claim_name,
            "certified",
            active_indices,
            active_mode,
            summary,
            None,
            {"noncircular": True, "warnings": []},
        )

    def _run_nc_strict(oracle: _NcOracle) -> VerdictEnvelope:
        # strict_baseline: NC-2a + global BlockRemovalOnly over active_gamma, plus NC++ diagnostic warning.
        bnd_overlap_all = sorted(v_q_e_set & set(cand.boundary_ans_ports_e))
        if bnd_overlap_all:
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                NonCircularityDefect(
                    kind="non_circularity_defect",
                    failed_clause="NC-2a",
                    factor_comps=gamma_list,
                    clamping_comps=[],
                    reason=f"Queried port(s) {bnd_overlap_all} sit in unanalysed boundary_ans_ports_e.",
                ),
                {"noncircular": False, "failed_clause": "NC-2a", "warnings": []},
            )

        block_witness = False
        gamma_set_all = set(gamma_list)
        for a, b in pairs_list:
            if a == id_d or (id_d, b) not in pair_set:
                continue
            if not is_qconsistent and (_edit_sets_any_port(co_d.edits[a].edit_tag) & q_d_set):
                continue
            ta, t1, sb = tau_map[a], tau_map[id_d], sig_map[b]
            if not (set(co_e.edits[ta].repl) & gamma_set_all):
                continue
            if not is_qconsistent and (_edit_sets_any_port(co_e.edits[ta].edit_tag) & v_q_e_set):
                continue
            cur_caps_b, thr_b, lim_b = _rem_nc_caps()
            if cur_caps_b is None:
                return _nc_timeout_verdict(
                    "nc_baseline_block",
                    [f"{a},{b}"],
                    throttled_by_loop=True,
                    limit_ms_hint=float(loop_cap),
                )
            eq_ans, thr_sub, lim_sub = oracle.pair_ans_eq(ta, t1, sb, v_q_e, None, cur_caps_b)
            if eq_ans is None:
                return _nc_timeout_verdict(
                    "nc_baseline_block",
                    [f"{a},{b}"],
                    throttled_by_loop=(thr_b or thr_sub),
                    limit_ms_hint=lim_sub if thr_sub else lim_b,
                )
            if not eq_ans:
                block_witness = True
                break

        if not block_witness:
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                NonCircularityDefect(
                    kind="non_circularity_defect",
                    failed_clause="NC-3",
                    factor_comps=gamma_list,
                    clamping_comps=[],
                    reason="No contract edit replaces a block of Gamma while altering the query answer.",
                ),
                {"noncircular": False, "failed_clause": "NC-3", "warnings": []},
            )

        ncpp_res = _run_nc_pp(oracle)
        if ncpp_res.status == "timeout":
            return ncpp_res
        sem_refutes = False
        if ncpp_res.status == "certified":
            cur_caps_sem, _, _ = _rem_nc_caps()
            if cur_caps_sem is None:
                return _nc_timeout_verdict(
                    "nc_semantic_recheck",
                    [],
                    throttled_by_loop=True,
                    limit_ms_hint=float(loop_cap),
                )
            sem_res = check_semantic_noncircularity(
                co_d,
                co_e,
                question,
                cand,
                "strengthened_v1",
                caps=cur_caps_sem,
                indices=active_indices,
                claim_name=claim_name,
            )
            if sem_res is not None:
                if sem_res.status == "timeout":
                    sem_diag = sem_res.counterexample
                    return _nc_timeout_verdict(
                        "nc_semantic_recheck",
                        list(getattr(sem_diag, "partial_subset_checked", [])),
                        throttled_by_loop=False,
                        limit_ms_hint=float(getattr(sem_diag, "limit_ms", call_cap)),
                    )
                sem_refutes = sem_res.status == "refuted"
        warnings: list[str] = []
        if ncpp_res.status == "refuted" or sem_refutes:
            warnings.append("BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK")
        return _make_verdict(
            claim_name,
            "certified",
            active_indices,
            active_mode,
            summary,
            None,
            {"noncircular": True, "warnings": warnings},
        )

    fin_proj_cache: dict[
        tuple[tuple[str, ...], tuple[str, ...], str, str], frozenset[Any] | None
    ] = {}

    def _fin_proj(
        comps: Sequence[str],
        sub_ports: Sequence[str],
        proj_ports: Sequence[str],
        ta: str,
        sb: str,
    ) -> frozenset[Any] | None:
        key = (tuple(comps), tuple(proj_ports), ta, sb)
        if key not in fin_proj_cache:
            fin_proj_cache[key] = finite_proj_set(co_e, comps, sub_ports, proj_ports, ta, sb)
        return fin_proj_cache[key]

    def _run_nc_v2() -> VerdictEnvelope:
        """Non-circular dependence as the canonical text states it (Part V), mode strengthened_v2."""
        read_ports = list(dict.fromkeys([*v_q_e, *v_q_orphan]))
        comps_all = list(e_comps_all)
        gamma_set_v2 = set(gamma_list)
        rule: dict[str, Any] = {"read_ports": read_ports}
        judg = list(cand.restatement_judgment)
        jd = judg[0].model_dump(mode="json") if judg else None

        def _ref(clause: str, requirement: str, reason: str, extra: dict[str, Any],
                 fc: Sequence[str] = ()) -> VerdictEnvelope:
            return _make_verdict(
                claim_name, "refuted", active_indices, active_mode, summary,
                NonCircularityDefect(kind="non_circularity_defect", failed_clause=clause,
                                     factor_comps=list(fc), clamping_comps=[], reason=reason),
                {"noncircular": False, "failed_clause": clause, "warnings": [],
                 "nc_rule": {**rule, "requirement": requirement, **extra}, "restatement_judgment": jd},
            )

        def _unsettled(requirement: str, reasons: list[str], extra: dict[str, Any]) -> VerdictEnvelope:
            return _make_verdict(
                claim_name, "unsettled", active_indices, active_mode, summary, None,
                {"noncircular": None, "warnings": [], "unsettled_reasons": reasons,
                 "nc_rule": {**rule, "requirement": requirement, **extra}, "restatement_judgment": jd},
                unsettled_reasons=reasons,
            )

        if not read_ports:
            return _ref("NC-1", "read_ports", "The query reads no port of the assembled candidate.", {})
        bnd = sorted(set(read_ports) & set(cand.boundary_ans_ports_e))
        if bnd:
            return _ref("NC-2a", "boundary_input", f"Read port(s) {bnd} are unanalysed boundary inputs.", {})
        assigner = {p: c for c in comps_all for p in co_e.comps[c].assigns}
        unassigned = [p for p in read_ports if p not in assigner]
        if unassigned:
            return _ref("NC-1", "read_port_assigned",
                        f"Read port(s) {unassigned} have no assigner in the assembled candidate.",
                        {"unassigned_read_ports": unassigned})
        t_pairs = list(dict.fromkeys((tau_map[a], sig_map[b]) for a, b in pairs_list))
        eff: dict[str, frozenset[str]] = {}
        unstated_v2: list[str] = []
        for c in comps_all:
            rc, thr, lim = _rem_nc_caps()
            if rc is None:
                return _nc_timeout_verdict("nc_rule_constrains", list(eff), throttled_by_loop=True,
                                           limit_ms_hint=float(loop_cap))
            r = compute_effective_component_ports(co_e, c, t_pairs, timeout_ms=rc.per_call_timeout_ms)
            if r.outcome == "undecided":
                return _nc_timeout_verdict("nc_rule_constrains", list(eff), throttled_by_loop=thr, limit_ms_hint=lim)
            if r.outcome == "unstated":
                unstated_v2.extend(f"{t[0]}@{t[1]}@{t[2]}" for t in r.unstated)
                continue
            eff[c] = r.ports
        idle = {c: sorted(set(co_e.comps[c].assigns) - eff[c]) for c in eff if set(co_e.comps[c].assigns) - eff[c]}
        if idle:
            return _ref("NC-2b", "assigner_constrains",
                        f"Component(s) assign port(s) they constrain at no translated pair of C: {idle}.",
                        {"idle_assignments": idle}, fc=sorted(idle))
        if unstated_v2:
            return _unsettled("relation_stated", sorted(set(unstated_v2)), {})
        read_set = set(read_ports)
        excluded = sorted({assigner[p] for p in read_ports} | {c for c, ps in eff.items() if ps & read_set})
        examined: dict[str, str] = {}
        witness: tuple[str, str] | None = None
        env1, dom1, _, _, _ = _get_nc_envs()
        t1 = tau_map[id_d]
        for a, b in pairs_list:
            if a == id_d:
                continue
            key = f"{a},{b}"
            if (id_d, b) not in pair_set:
                examined[key] = "unedited_pair_not_in_C"
                continue
            ta, sb = tau_map[a], sig_map[b]
            repl = set(co_e.edits[ta].repl)
            if not (repl & gamma_set_v2):
                examined[key] = "replaces_no_block_of_gamma"
                continue
            if repl & set(excluded):
                examined[key] = "replaces_excluded:" + ",".join(sorted(repl & set(excluded)))
                continue
            rc, thr, lim = _rem_nc_caps()
            if rc is None:
                return _nc_timeout_verdict("nc_rule_witness", [key], throttled_by_loop=True, limit_ms_hint=float(loop_cap))
            s = z3.Solver(ctx=ctx)
            s.set("timeout", max(1, int(rc.per_call_timeout_ms)))
            s.add(_sol_e(env1, dom1, ta, sb, None))
            rs = s.check()
            if rs == z3.unknown:
                return _nc_timeout_verdict("nc_rule_witness", [key], throttled_by_loop=thr, limit_ms_hint=lim)
            if rs == z3.unsat:
                examined[key] = "no_solution"
                continue
            rc, thr, lim = _rem_nc_caps()
            if rc is None:
                return _nc_timeout_verdict("nc_rule_witness", [key], throttled_by_loop=True, limit_ms_hint=float(loop_cap))
            s = z3.Solver(ctx=ctx)
            s.set("timeout", max(1, int(rc.per_call_timeout_ms)))
            s.add(_sol_e(env1, dom1, t1, sb, None))
            rs = s.check()
            if rs == z3.unknown:
                return _nc_timeout_verdict("nc_rule_witness", [key], throttled_by_loop=thr, limit_ms_hint=lim)
            if rs == z3.unsat:
                examined[key] = "unedited_pair_no_solution"
                continue
            rc, thr, lim = _rem_nc_caps()
            if rc is None:
                return _nc_timeout_verdict("nc_rule_witness", [key], throttled_by_loop=True, limit_ms_hint=float(loop_cap))
            eq, thr2, lim2 = _pair_ans_eq_z3(ta, t1, sb, list(v_q_e) or read_ports, None, rc)
            if eq is None:
                return _nc_timeout_verdict("nc_rule_witness", [key], throttled_by_loop=thr or thr2, limit_ms_hint=lim2)
            if eq:
                examined[key] = "answer_unchanged"
                continue
            examined[key] = "witness"
            witness = (a, b)
            break
        wd: dict[str, Any] = {"excluded_components": excluded, "pairs_examined": examined}
        if witness is None:
            return _ref("NC-3", "block_witness", "No pair of C is a block witness under the canonical rule.", wd,
                        fc=sorted(gamma_set_v2))
        wd["witness"] = [witness[0], witness[1]]
        if judg and judg[0].judgment == "component_restates":
            return _ref("NC-2a", "restatement_judgment",
                        f"The claimant states that {judg[0].restating_components} restate the answer.",
                        wd, fc=judg[0].restating_components)
        if not judg:
            reason = ("restatement_judgment_not_stated: the judgment of structural non-restatement is a "
                      "declared input (canonical text, Part V)")
            return _unsettled("restatement_judgment", [reason], wd)
        return _make_verdict(claim_name, "certified", active_indices, active_mode, summary, None,
                             {"noncircular": True, "warnings": [], "restatement_judgment": jd,
                              "nc_rule": {**rule, **wd, "requirement": None}})

    if active_mode == "strengthened_v2":
        return _run_nc_v2()

    e_pairs_nc = list(
        dict.fromkeys(
            [(tau_map[id_d], sig_map[b0])]
            + [(tau_map[a], sig_map[b]) for a, b in pairs_list]
            + [(tau_map[id_d], sig_map[b]) for _, b in pairs_list]
        )
    )
    nc_unsettled = sorted(
        set(co_d.unstated_triples_for(list(co_d.comps.keys()), [(id_d, b0)]))
        | set(co_e.unstated_triples_for(e_comps_all, e_pairs_nc))
    )
    if nc_unsettled:
        gamma_set_u = set(gamma_list)
        if active_mode == "strengthened_v1":
            if not v_q_e:
                return _make_verdict(
                    claim_name,
                    "refuted",
                    active_indices,
                    active_mode,
                    summary,
                    NonCircularityDefect(
                        kind="non_circularity_defect",
                        failed_clause="NC-1",
                        factor_comps=[],
                        clamping_comps=[],
                        reason="No port in E|Gamma corresponds to queried ports V_{Q, D}.",
                    ),
                    {"noncircular": False, "failed_clause": "NC-1"},
                )
            for comp_net_i, ports_net_i, v_q_i in factors:
                gamma_q_i = sorted(set(comp_net_i) & gamma_set_u)
                if not gamma_q_i:
                    return _make_verdict(
                        claim_name,
                        "refuted",
                        active_indices,
                        active_mode,
                        summary,
                        NonCircularityDefect(
                            kind="non_circularity_defect",
                            failed_clause="NC-1",
                            factor_comps=[],
                            clamping_comps=[],
                            reason=f"Queried ports {v_q_i} have empty query-connected active commitment set Gamma_{{Q,i}}.",
                        ),
                        {"noncircular": False, "failed_clause": "NC-1", "factor_ports": v_q_i},
                    )
                bnd_overlap = sorted(set(v_q_i) & set(cand.boundary_ans_ports_e))
                if bnd_overlap:
                    return _make_verdict(
                        claim_name,
                        "refuted",
                        active_indices,
                        active_mode,
                        summary,
                        NonCircularityDefect(
                            kind="non_circularity_defect",
                            failed_clause="NC-2a",
                            factor_comps=gamma_q_i,
                            clamping_comps=[],
                            reason=f"Queried port(s) {bnd_overlap} sit in unanalysed boundary_ans_ports_e.",
                        ),
                        {"noncircular": False, "failed_clause": "NC-2a", "factor_comps": gamma_q_i},
                    )
                v_aux_i = (
                    sorted(set(ports_net_i))
                    if is_qconsistent
                    else sorted(set(ports_net_i) - set(v_q_i))
                )
                if not v_aux_i:
                    return _make_verdict(
                        claim_name,
                        "refuted",
                        active_indices,
                        active_mode,
                        summary,
                        NonCircularityDefect(
                            kind="non_circularity_defect",
                            failed_clause="NC-2b",
                            factor_comps=gamma_q_i,
                            clamping_comps=[],
                            reason=f"Query factor {v_q_i} ({gamma_q_i}) has no non-queried auxiliary/upstream ports.",
                        ),
                        {"noncircular": False, "failed_clause": "NC-2b", "clamping_comps": []},
                    )
                comp_net_set = set(comp_net_i)
                v_q_i_set = set(v_q_i)
                for a, b in pairs_list:
                    if a == id_d or (id_d, b) not in pair_set:
                        continue
                    d_ed = co_d.edits[a]
                    if not isinstance(d_ed.edit_tag, EditPortSetTag):
                        continue
                    if d_ed.edit_tag.port_id in q_d_set:
                        continue
                    ta = tau_map[a]
                    e_ed = co_e.edits[ta]
                    e_repl_net = set(e_ed.repl) & comp_net_set
                    ps_e_ports = _edit_sets_any_port(e_ed.edit_tag)
                    if (
                        e_repl_net
                        and all(set(co_e.comps[c_id].footprint) <= v_q_i_set for c_id in e_repl_net)
                        and not (ps_e_ports - v_q_i_set)
                    ):
                        return _make_verdict(
                            claim_name,
                            "refuted",
                            active_indices,
                            active_mode,
                            summary,
                            NonCircularityDefect(
                                kind="non_circularity_defect",
                                failed_clause="NC-2b",
                                factor_comps=gamma_q_i,
                                clamping_comps=[],
                                reason=(
                                    f"Upstream intervention {a!r} maps under tau to queried-only "
                                    f"component replacement {sorted(e_repl_net)} without mediating "
                                    "through any non-queried component."
                                ),
                            ),
                            {"noncircular": False, "failed_clause": "NC-2b", "clamping_comps": []},
                        )
        else:
            bnd_overlap_all = sorted(v_q_e_set & set(cand.boundary_ans_ports_e))
            if bnd_overlap_all:
                return _make_verdict(
                    claim_name,
                    "refuted",
                    active_indices,
                    active_mode,
                    summary,
                    NonCircularityDefect(
                        kind="non_circularity_defect",
                        failed_clause="NC-2a",
                        factor_comps=gamma_list,
                        clamping_comps=[],
                        reason=f"Queried port(s) {bnd_overlap_all} sit in unanalysed boundary_ans_ports_e.",
                    ),
                    {"noncircular": False, "failed_clause": "NC-2a", "warnings": []},
                )
        return _make_verdict(
            claim_name,
            "unsettled",
            active_indices,
            active_mode,
            summary,
            None,
            {"noncircular": None, "warnings": [], "unsettled_reasons": nc_unsettled},
            unsettled_reasons=nc_unsettled,
        )

    cur_caps_fin, _, _ = _rem_nc_caps()
    fin_ans = (
        try_finite_eval_noncircular_answers(
            co_d, co_e, question, cand, e_comps_all, v_e_sub, v_q_e, cur_caps_fin
        )
        if cur_caps_fin is not None
        else None
    )

    z3_oracle = _NcOracle(name="z3", clamp_eq=_clamp_check_z3, aux_varies=_z3_aux_varies, pair_ans_eq=_pair_ans_eq_z3)

    finite_oracle: _NcOracle | None = None
    if fin_ans is not None:
        _, clamp_eq_fin, pair_ans_eq_fin = fin_ans

        def _fin_clamp_eq(
            k: str, ports: Sequence[str], factor_comps: frozenset[str], caps: KernelResourceCaps
        ) -> _NcProbe:
            r = clamp_eq_fin(k, ports, factor_comps)
            if r is None:
                raise _NcOracleDeclined
            return r, False, 0.0

        def _fin_aux_varies(p_aux: str, caps: KernelResourceCaps) -> _NcProbe:
            vals_seen: set[Any] = set()
            for idx, (a, b) in enumerate(pairs_list):
                # The driver's per-port clock check stands in for the first pair's check.
                if idx > 0:
                    rc_fa, _, _ = _rem_nc_caps()
                    if rc_fa is None:
                        return None, True, float(loop_cap)
                ps_set = _fin_proj(e_comps_all, v_e_sub, [p_aux], tau_map[a], sig_map[b])
                if ps_set is None:
                    raise _NcOracleDeclined
                vals_seen.update(ps_set)
                if len(vals_seen) >= 2:
                    return True, False, 0.0
            return False, False, 0.0

        def _fin_pair_ans_eq(
            ta: str,
            t1: str,
            sb: str,
            ports: Sequence[str],
            factor_comps: frozenset[str] | None,
            caps: KernelResourceCaps,
        ) -> _NcProbe:
            r = pair_ans_eq_fin(ta, t1, sb, ports, factor_comps)
            if r is None:
                raise _NcOracleDeclined
            return r, False, 0.0

        finite_oracle = _NcOracle(
            name="finite", clamp_eq=_fin_clamp_eq, aux_varies=_fin_aux_varies, pair_ans_eq=_fin_pair_ans_eq
        )

    driver = _run_nc_pp if active_mode == "strengthened_v1" else _run_nc_strict
    if finite_oracle is not None:
        try:
            return driver(finite_oracle)
        except _NcOracleDeclined:
            pass
    return driver(z3_oracle)



def eval_nonvacuous(
    co_d: CompiledOrg | OrganizationIR,
    co_e: CompiledOrg | OrganizationIR | None,
    question: QuestionIR,
    cand: CandidateAccountIR | None = None,
    ledger: ScopeAndNormalLedger | None = None,
    new_ledger_entry: ScopeLedgerEntry | None = None,
    *,
    cfs_semantics_mode: SemanticsMode | None = None,
    require_scope_exclusions: bool = True,
    relabelling_edits: Iterable[str] = (),
    caps: KernelResourceCaps | None = None,
    indices: DeclaredIndices | None = None,
    claim_name: str = "eval_nonvacuous",
) -> VerdictEnvelope:
    """Verify NonVacuous: baseline Sol_D(1, b0) != empty, pre-failure scope exclusions, non-relabel."""
    active_caps = caps if caps is not None else KernelResourceCaps()
    active_mode = _resolve_semantics_mode(question, cand, cfs_semantics_mode)
    active_indices = indices if indices is not None else _default_indices()
    if co_e is not None:
        co_d, co_e = ensure_shared_context(co_d, co_e)
    elif isinstance(co_d, OrganizationIR):
        co_d = validate_static_and_algebra(co_d, timeout_ms=active_caps.per_call_timeout_ms)
    ctx = co_d.ctx

    id_d = co_d.org.identity_edit
    if id_d not in co_d.edits:
        raise CFSIRError(
            f"Unknown identity_edit {id_d!r} in organization {co_d.org.org_id!r}.",
            edit_id=id_d,
        )
    b0 = question.baseline_boundary
    if b0 not in co_d.org.boundaries:
        raise CFSIRError(
            f"Unknown baseline_boundary {b0!r} in organization {co_d.org.org_id!r}.",
            boundary_id=b0,
        )
    pairs_list = list(dict.fromkeys(question.contract_pairs))
    for a, b in pairs_list:
        if a not in co_d.edits:
            raise CFSIRError(
                f"Unknown edit_id {a!r} in organization {co_d.org.org_id!r}.",
                edit_id=a,
            )
        if b not in co_d.org.boundaries:
            raise CFSIRError(
                f"Unknown boundary_id {b!r} in organization {co_d.org.org_id!r}.",
                boundary_id=b,
            )
    if cand is not None and co_e is not None:
        _validate_e_comp_groups(
            co_e, cand.active_gamma, cand.subnetwork_background, cand.assembly_background
        )
        _validate_boundary_ans_ports(co_e, cand.boundary_ans_ports_e)
        _validate_transport_pairs(co_d, co_e, cand.transport, pairs_list)

    pair_set = set(pairs_list)
    summary = f"question_id={question.question_id}, baseline={b0}"

    # 1. (1, b0) must belong to C.
    if (id_d, b0) not in pair_set:
        return _make_verdict(
            claim_name,
            "refuted",
            active_indices,
            active_mode,
            summary,
            NonVacuityDefect(
                kind="non_vacuity_defect",
                defect_kind="missing_b0",
                missing_edits=[],
                reason=f"Baseline pair ({id_d!r}, {b0!r}) is missing from contract C.",
            ),
            {"nonvacuous": False, "defect_kind": "missing_b0"},
        )

    # 2. Sol_D(1, b0) != empty (check stated baseline subset if UnstatedRel exists).
    all_d_comps_nv = list(co_d.comps.keys())
    nv_unstated = co_d.unstated_triples_for(all_d_comps_nv, [(id_d, b0)])
    stated_d_b0 = [c for c in all_d_comps_nv if not co_d.is_unstated_rel(c, id_d, b0)]
    call_to_nv = max(1, int(active_caps.per_call_timeout_ms))
    loop_cap_nv = max(
        1,
        min(int(active_caps.per_loop_timeout_ms), int(active_caps.overall_timeout_ms))
        if active_caps.overall_timeout_ms is not None
        else int(active_caps.per_loop_timeout_ms),
    )
    t0_nv = time.perf_counter()

    def _nv_call_cap() -> tuple[int | None, float]:
        elapsed_nv = max(0.0, (time.perf_counter() - t0_nv) * 1000.0)
        rem_nv = float(loop_cap_nv) - elapsed_nv
        if rem_nv <= 0.0:
            return None, float(loop_cap_nv)
        eff = max(1, min(call_to_nv, int(rem_nv)))
        lim = (
            float(loop_cap_nv)
            if rem_nv < float(call_to_nv)
            else float(min(call_to_nv, loop_cap_nv))
        )
        return eff, lim

    last_nv_lim = float(min(call_to_nv, loop_cap_nv))
    if nv_unstated:
        if stated_d_b0:
            eff_nv_0, last_nv_lim = _nv_call_cap()
            if eff_nv_0 is None:
                res_b0 = z3.unknown
            else:
                s_b0 = z3.Solver(ctx=ctx)
                s_b0.set("timeout", eff_nv_0)
                s_b0.add(co_d.sol_formula(id_d, b0, comp_subset=stated_d_b0))
                res_b0 = s_b0.check()
        else:
            res_b0 = z3.sat
    else:
        sol_b0_fin = (
            finite_sol_subnetwork(co_d, all_d_comps_nv, list(co_d.port_order), id_d, b0)
            if can_use_finite_single_org(co_d, active_caps)
            else None
        )
        if sol_b0_fin is not None:
            res_b0 = z3.sat if sol_b0_fin else z3.unsat
        else:
            eff_nv_0, last_nv_lim = _nv_call_cap()
            if eff_nv_0 is None:
                res_b0 = z3.unknown
            else:
                s_b0 = z3.Solver(ctx=ctx)
                s_b0.set("timeout", eff_nv_0)
                s_b0.add(co_d.sol_formula(id_d, b0))
                res_b0 = s_b0.check()
    if (
        res_b0 == z3.unsat
        and isinstance(question.query, QConsistent)
        and not nv_unstated
    ):
        saw_alt_unknown = False
        for a_alt, b_alt in pairs_list:
            if (a_alt, b_alt) == (id_d, b0):
                continue
            if co_d.unstated_triples_for(all_d_comps_nv, [(a_alt, b_alt)]):
                continue
            sol_alt_fin = (
                finite_sol_subnetwork(co_d, all_d_comps_nv, list(co_d.port_order), a_alt, b_alt)
                if can_use_finite_single_org(co_d, active_caps)
                else None
            )
            if sol_alt_fin is not None:
                if sol_alt_fin:
                    res_b0 = z3.sat
                    break
            else:
                eff_nv_alt, lim_nv_alt = _nv_call_cap()
                last_nv_lim = lim_nv_alt
                if eff_nv_alt is None:
                    saw_alt_unknown = True
                    break
                s_alt = z3.Solver(ctx=ctx)
                s_alt.set("timeout", eff_nv_alt)
                s_alt.add(co_d.sol_formula(a_alt, b_alt))
                r_alt = s_alt.check()
                if r_alt == z3.sat:
                    res_b0 = z3.sat
                    break
                if r_alt == z3.unknown:
                    saw_alt_unknown = True
        if res_b0 != z3.sat and saw_alt_unknown:
            res_b0 = z3.unknown
    if res_b0 == z3.unknown:
        elapsed_nv_diag = max(0.0, (time.perf_counter() - t0_nv) * 1000.0)
        return _make_verdict(
            claim_name,
            "timeout",
            active_indices,
            active_mode,
            summary,
            TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage="nv_baseline_sol",
                elapsed_ms=elapsed_nv_diag,
                limit_ms=float(loop_cap_nv) if elapsed_nv_diag >= float(loop_cap_nv) else last_nv_lim,
                partial_subset_checked=[],
            ),
            {"nonvacuous": None},
        )
    if res_b0 != z3.sat:
        return _make_verdict(
            claim_name,
            "refuted",
            active_indices,
            active_mode,
            summary,
            NonVacuityDefect(
                kind="non_vacuity_defect",
                defect_kind="empty_baseline",
                missing_edits=[],
                reason=f"Sol_D({id_d!r}, {b0!r}) is empty.",
            ),
            {"nonvacuous": False, "defect_kind": "empty_baseline"},
        )

    # 3. Post-failure narrowing guard against ScopeAndNormalLedger.
    if ledger is not None and new_ledger_entry is not None:
        if any(e.entry_id == new_ledger_entry.entry_id for e in ledger.entries):
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                NonVacuityDefect(
                    kind="non_vacuity_defect",
                    defect_kind="post_failure_narrowing",
                    missing_edits=[],
                    reason=f"Duplicate ScopeLedgerEntry entry_id {new_ledger_entry.entry_id!r}.",
                ),
                {"nonvacuous": False, "defect_kind": "post_failure_narrowing"},
            )
        trans_status = ledger.evaluate_append(new_ledger_entry)
        if trans_status == "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING":
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                NonVacuityDefect(
                    kind="non_vacuity_defect",
                    defect_kind="post_failure_narrowing",
                    missing_edits=[],
                    reason="NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING",
                ),
                {"nonvacuous": False, "defect_kind": "post_failure_narrowing"},
            )
    if new_ledger_entry is not None:
        q_excl_ids = {se.edit_id for se in question.scope_exclusions}
        le_excl_ids = {se.edit_id for se in new_ledger_entry.scope_exclusions}
        if (
            set(new_ledger_entry.contract_pairs) != set(question.contract_pairs)
            or le_excl_ids != q_excl_ids
        ):
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                NonVacuityDefect(
                    kind="non_vacuity_defect",
                    defect_kind="post_failure_narrowing",
                    missing_edits=[],
                    reason="ScopeLedgerEntry contract_pairs or scope_exclusions disagree with QuestionIR.",
                ),
                {"nonvacuous": False, "defect_kind": "post_failure_narrowing"},
            )
        if indices is not None and new_ledger_entry.indices != active_indices:
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                NonVacuityDefect(
                    kind="non_vacuity_defect",
                    defect_kind="post_failure_narrowing",
                    missing_edits=[],
                    reason="ScopeLedgerEntry DeclaredIndices disagree with active DeclaredIndices.",
                ),
                {"nonvacuous": False, "defect_kind": "post_failure_narrowing"},
            )

    if ledger is not None:
        q_failure_events = sorted(
            {
                ev
                for le in ledger.entries
                if le.indices.contract_id == active_indices.contract_id
                for ev in le.failure_events_preceding
            }
        )
        q_entry = ScopeLedgerEntry(
            entry_id="__question__",
            timestamp_event="__question__",
            indices=active_indices,
            contract_pairs=list(question.contract_pairs),
            scope_exclusions=list(question.scope_exclusions),
            normal_conditions_desc="",
            failure_events_preceding=q_failure_events,
        )
        if ledger.evaluate_append(q_entry) == "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING":
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                NonVacuityDefect(
                    kind="non_vacuity_defect",
                    defect_kind="post_failure_narrowing",
                    missing_edits=[],
                    reason=(
                        "The question's contract or stated scope differs from the ledger's history "
                        f"under contract_id {active_indices.contract_id}; assign a new contract_id."
                    ),
                ),
                {"nonvacuous": False, "defect_kind": "post_failure_narrowing"},
            )

    # 4. Explicit ScopeExclusion for every admitted edit outside A_C.
    c_edits = {a for a, _ in pairs_list}
    if require_scope_exclusions:
        excl_map = {se.edit_id: se for se in question.scope_exclusions}
        missing = [
            e_id
            for e_id in co_d.edits
            if e_id not in c_edits and (e_id not in excl_map or not excl_map[e_id].rationale.strip())
        ]
        if missing:
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                NonVacuityDefect(
                    kind="non_vacuity_defect",
                    defect_kind="silent_exclusions",
                    missing_edits=sorted(missing),
                    reason=f"Admitted edit(s) {sorted(missing)} excluded from C without stated ScopeExclusion.",
                ),
                {"nonvacuous": False, "defect_kind": "silent_exclusions"},
            )

    # 5. Non-relabelling and active-commitment variation check.
    relabel_set = set(relabelling_edits)
    non_relabel_edits = [
        a
        for a in c_edits
        if a != id_d
        and a not in relabel_set
        and not isinstance(co_d.edits[a].edit_tag, EditReportingTag)
    ]
    if not non_relabel_edits:
        return _make_verdict(
            claim_name,
            "refuted",
            active_indices,
            active_mode,
            summary,
            NonVacuityDefect(
                kind="non_vacuity_defect",
                defect_kind="relabelling_only",
                missing_edits=[],
                reason="Contract C contains only identity or relabelling/reporting edits.",
            ),
            {"nonvacuous": False, "defect_kind": "relabelling_only"},
        )

    if cand is not None and co_e is not None:
        tau_map = {m.src_edit: m.dst_edit for m in cand.transport.tau}
        gamma_set = set(cand.active_gamma)
        hits_gamma = any(
            bool(set(co_e.edits[tau_map[a]].repl) & gamma_set)
            for a in non_relabel_edits
            if a in tau_map and tau_map[a] in co_e.edits
        )
        if not hits_gamma:
            return _make_verdict(
                claim_name,
                "refuted",
                active_indices,
                active_mode,
                summary,
                NonVacuityDefect(
                    kind="non_vacuity_defect",
                    defect_kind="relabelling_only",
                    missing_edits=[],
                    reason="No non-relabelling edit in C affects any active commitment in Gamma.",
                ),
                {"nonvacuous": False, "defect_kind": "relabelling_only"},
            )

    if nv_unstated:
        return _make_verdict(
            claim_name,
            "unsettled",
            active_indices,
            active_mode,
            summary,
            None,
            {"nonvacuous": None, "unsettled_reasons": nv_unstated},
            unsettled_reasons=nv_unstated,
        )

    return _make_verdict(
        claim_name,
        "certified",
        active_indices,
        active_mode,
        summary,
        None,
        {"nonvacuous": True},
    )


def _default_scalar_val_for_sort(ps: ScalarSortUnion) -> ScalarGroundVal:
    if isinstance(ps, BoolSort):
        return GroundBool(kind="bool", value=False)
    if isinstance(ps, EnumSort):
        return GroundEnum(kind="enum", value=ps.symbols[0])
    if isinstance(ps, IntRangeSort):
        return GroundInt(kind="int", value=ps.lo)
    if isinstance(ps, SymbolicParamSort):
        return GroundInt(kind="int", value=0)
    if isinstance(ps, FiniteSetSort):
        return GroundBitSet(kind="finite_set", elements=[])
    if isinstance(ps, IntSort):
        if ps.lower_bound is not None:
            return GroundInt(kind="int", value=ps.lower_bound)
        if ps.upper_bound is not None:
            return GroundInt(kind="int", value=ps.upper_bound)
        return GroundInt(kind="int", value=0)
    if isinstance(ps, RealSort):
        return GroundReal(kind="real", num=1 if ps.strictly_positive else 0, den=1)
    raise FragmentViolationError(f"Unsupported scalar sort {ps!r} in semantic projection.")


def _default_ground_val_for_sort(ps: PortSort) -> GroundVal:
    if isinstance(ps, TupleSort):
        return GroundTuple(
            kind="tuple",
            items=[_default_scalar_val_for_sort(fs.sort) for fs in ps.field_sorts],
        )
    return _default_scalar_val_for_sort(ps)


def _project_expr_nodes(
    nodes: Sequence[Any],
    eff_set: set[str],
    port_map: Mapping[str, PortDecl],
    bound: frozenset[str],
) -> list[Any]:
    projected: list[Any] = []
    for nd in nodes:
        if isinstance(nd, ExprVar) and nd.port_id not in bound and nd.port_id not in eff_set:
            projected.append(
                ExprConst(kind="const", val=_default_ground_val_for_sort(port_map[nd.port_id].sort))
            )
        elif isinstance(nd, ExprFiniteForAll):
            projected.append(
                ExprFiniteForAll(
                    kind="finite_forall",
                    bound_var=nd.bound_var,
                    lo=nd.lo,
                    hi=nd.hi,
                    body_nodes=_project_expr_nodes(
                        nd.body_nodes, eff_set, port_map, bound | {nd.bound_var}
                    ),
                    body_root=nd.body_root,
                )
            )
        else:
            projected.append(nd)
    return projected


def _project_rel_spec_to_eff_ports(
    spec: RelationSpec,
    old_fp: Sequence[str],
    eff_fp: Sequence[str],
    port_map: Mapping[str, PortDecl],
) -> RelationSpec:
    if isinstance(spec, (FullRel, UnstatedRel)):
        return spec
    eff_set = set(eff_fp)
    if isinstance(spec, ExtRel):
        keep_indices = [idx for idx, pid in enumerate(old_fp) if pid in eff_set]
        new_rows: list[list[GroundVal]] = []
        seen_rows: set[tuple[Any, ...]] = set()
        for row in spec.rows:
            proj_row = [row[idx] for idx in keep_indices]
            rkey = tuple(canonical_ground_val_key(gv) for gv in proj_row)
            if rkey not in seen_rows:
                seen_rows.add(rkey)
                new_rows.append(proj_row)
        return ExtRel(kind="ext_rel", rows=new_rows)
    if isinstance(spec, SymFiniteRel):
        new_nodes: list[FlatExprNode] = _project_expr_nodes(
            spec.expr.nodes, eff_set, port_map, frozenset()
        )
        return SymFiniteRel(
            kind="sym_finite_rel",
            expr=ExprDAG(nodes=new_nodes, root_idx=spec.expr.root_idx),
        )
    if isinstance(spec, SMTRel):
        new_nodes_smt: list[FlatExprNode] = _project_expr_nodes(
            spec.expr.nodes, eff_set, port_map, frozenset()
        )
        return SMTRel(
            kind="smt_rel",
            fragment=spec.fragment,
            expr=ExprDAG(nodes=new_nodes_smt, root_idx=spec.expr.root_idx),
        )
    return spec


@dataclass(frozen=True)
class EffectivePortsResult:
    """Outcome of the dependence and tautology tests of one component (spec 03 section 4.3)."""

    outcome: Literal["decided", "undecided", "unstated"]
    ports: frozenset[str]  # effective ports; empty unless outcome == "decided"
    tautology: bool  # full relation at every pair; False unless decided
    unstated: tuple[tuple[str, str, str], ...]  # (comp_id, edit_id, boundary_id) when outcome == "unstated"


def compute_effective_component_ports(
    co: CompiledOrg | OrganizationIR,
    comp_id: str,
    active_pairs: Sequence[tuple[str, str]],
    timeout_ms: int = 3000,
) -> EffectivePortsResult:
    """Determine semantically effective ports of comp_id and whether it is a universal tautology."""
    co_c = validate_static_and_algebra(co, timeout_ms=timeout_ms) if isinstance(co, OrganizationIR) else co
    co_c.assert_fresh()
    if comp_id not in co_c.comps:
        raise CFSIRError(f"Unknown component {comp_id!r}.", comp_id=comp_id)
    pairs = list(dict.fromkeys(active_pairs))
    if not pairs:
        raise CFSIRError("compute_effective_component_ports needs at least one active pair.", comp_id=comp_id)
    unstated_triples = tuple(
        (comp_id, a, b) for a, b in pairs if co_c.is_unstated_rel(comp_id, a, b)
    )
    if unstated_triples:
        return EffectivePortsResult("unstated", frozenset(), False, unstated_triples)

    fp = list(co_c.comps[comp_id].footprint)
    eff_to = max(1, int(timeout_ms))
    u_env, _, dom_u = co_c.make_fresh_port_env("__eff_u", port_ids=fp)
    v_env, _, dom_v = co_c.make_fresh_port_env("__eff_v", port_ids=fp)
    rel_u = {pair: co_c.compile_component_rel(comp_id, pair[0], pair[1], env=u_env) for pair in pairs}
    rel_v = {pair: co_c.compile_component_rel(comp_id, pair[0], pair[1], env=v_env) for pair in pairs}

    s_dep = z3.Solver(ctx=co_c.ctx)
    s_dep.set("timeout", eff_to)
    s_dep.add(dom_u, dom_v)

    eff_ports: set[str] = set()
    for p in fp:
        other_eq = _z3_and(co_c.ctx, [_exprs_eq(co_c.ctx, u_env[q], v_env[q]) for q in fp if q != p])
        s_dep.push()
        try:
            s_dep.add(other_eq)
            for pair in pairs:
                s_dep.push()
                try:
                    s_dep.add(rel_u[pair], z3.Not(rel_v[pair]))
                    r = s_dep.check()
                finally:
                    s_dep.pop()
                if r == z3.unknown:
                    return EffectivePortsResult("undecided", frozenset(), False, ())
                if r == z3.sat:
                    eff_ports.add(p)
                    break
        finally:
            s_dep.pop()

    if eff_ports:
        return EffectivePortsResult("decided", frozenset(eff_ports), False, ())

    s_taut = z3.Solver(ctx=co_c.ctx)
    s_taut.set("timeout", eff_to)
    s_taut.add(dom_u)
    for pair in pairs:
        s_taut.push()
        try:
            s_taut.add(z3.Not(rel_u[pair]))
            rt = s_taut.check()
        finally:
            s_taut.pop()
        if rt == z3.unknown:
            return EffectivePortsResult("undecided", frozenset(), False, ())
        if rt != z3.unsat:
            return EffectivePortsResult("decided", frozenset(), False, ())
    return EffectivePortsResult("decided", frozenset(), True, ())


def _adapt_edit_for_trim(
    ed: EditDecl,
    dropped_comps: set[str],
    trimmed_fp_by_comp: Mapping[str, list[str]],
) -> tuple[EditDecl, bool]:
    tag = ed.edit_tag
    if isinstance(tag, EditNoOpTag):
        return ed, True

    kept_repl = [cid for cid in ed.repl if cid not in dropped_comps]
    if not kept_repl:
        return EditDecl(edit_id=ed.edit_id, repl=[], edit_tag=EditNoOpTag(kind="no_op")), True

    def _port_kept(cid: str, pid: str) -> bool:
        if cid in dropped_comps:
            return False
        if cid in trimmed_fp_by_comp:
            return pid in trimmed_fp_by_comp[cid]
        return True

    if isinstance(tag, EditPortSetTag):
        if not _port_kept(tag.assigned_comp_id, tag.port_id):
            return (
                EditDecl(edit_id=ed.edit_id, repl=kept_repl, edit_tag=EditRelationReplaceTag(kind="rel_replace")),
                False,
            )
        return EditDecl(edit_id=ed.edit_id, repl=kept_repl, edit_tag=tag), False

    if isinstance(tag, EditReportingTag):
        if not _port_kept(tag.reporting_comp_id, tag.reported_port_id):
            return (
                EditDecl(edit_id=ed.edit_id, repl=kept_repl, edit_tag=EditRelationReplaceTag(kind="rel_replace")),
                False,
            )
        return EditDecl(edit_id=ed.edit_id, repl=kept_repl, edit_tag=tag), False

    if isinstance(tag, EditCompDeleteTag):
        rem_del = [cid for cid in tag.deleted_comp_ids if cid not in dropped_comps]
        if not rem_del:
            return EditDecl(edit_id=ed.edit_id, repl=[], edit_tag=EditNoOpTag(kind="no_op")), True
        return (
            EditDecl(
                edit_id=ed.edit_id,
                repl=rem_del,
                edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=rem_del),
            ),
            False,
        )

    if isinstance(tag, EditCompositeTag):
        kept_subs: list[Any] = []
        need_rel_replace = False
        new_repl_set = set(kept_repl)
        for st in tag.sub_tags:
            if isinstance(st, EditPortSetTag):
                if _port_kept(st.assigned_comp_id, st.port_id):
                    kept_subs.append(st)
                else:
                    need_rel_replace = True
            elif isinstance(st, EditReportingTag):
                if _port_kept(st.reporting_comp_id, st.reported_port_id):
                    kept_subs.append(st)
                else:
                    need_rel_replace = True
            elif isinstance(st, EditCompDeleteTag):
                rem = [cid for cid in st.deleted_comp_ids if cid not in dropped_comps]
                new_repl_set -= set(st.deleted_comp_ids) & dropped_comps
                if rem:
                    kept_subs.append(EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=rem))
                else:
                    need_rel_replace = True
            else:
                kept_subs.append(st)
        final_repl = [cid for cid in kept_repl if cid in new_repl_set]
        if need_rel_replace:
            if final_repl:
                kept_subs.append(EditRelationReplaceTag(kind="rel_replace"))
            else:
                return EditDecl(edit_id=ed.edit_id, repl=[], edit_tag=EditNoOpTag(kind="no_op")), True
        if not kept_subs or not final_repl:
            return EditDecl(edit_id=ed.edit_id, repl=[], edit_tag=EditNoOpTag(kind="no_op")), True
        if len(kept_subs) == 1:
            return EditDecl(edit_id=ed.edit_id, repl=final_repl, edit_tag=kept_subs[0]), False
        return (
            EditDecl(
                edit_id=ed.edit_id,
                repl=final_repl,
                edit_tag=EditCompositeTag(kind="composite", sub_tags=kept_subs),
            ),
            False,
        )

    return EditDecl(edit_id=ed.edit_id, repl=kept_repl, edit_tag=tag), False


def _qid_relation_invariance(
    co_e: CompiledOrg,
    cid: str,
    fp: Sequence[str],
    e_pairs: Sequence[tuple[str, str]],
    id_e_pair: tuple[str, str],
    timeout_ms: int,
) -> Literal["invariant", "varies", "undecided"]:
    """Whether the relation of ``cid`` at every pair of ``e_pairs`` equals its relation at ``id_e_pair``."""
    if len(e_pairs) <= 1:
        return "invariant"
    u_env, _, dom_u = co_e.make_fresh_port_env("__qid_inv", port_ids=fp)
    base_rel = co_e.compile_component_rel(cid, id_e_pair[0], id_e_pair[1], env=u_env)
    s_inv = z3.Solver(ctx=co_e.ctx)
    s_inv.set("timeout", max(1, int(timeout_ms)))
    s_inv.add(dom_u)
    for ta, sb in e_pairs:
        if (ta, sb) == id_e_pair:
            continue
        cur_rel = co_e.compile_component_rel(cid, ta, sb, env=u_env)
        s_inv.push()
        try:
            s_inv.add(base_rel != cur_rel)
            r = s_inv.check()
        finally:
            s_inv.pop()
        if r == z3.unknown:
            return "undecided"
        if r != z3.unsat:
            return "varies"
    return "invariant"


def check_semantic_noncircularity(
    co_d: CompiledOrg | OrganizationIR,
    co_e: CompiledOrg | OrganizationIR,
    question: QuestionIR,
    cand: CandidateAccountIR,
    cfs_semantics_mode: SemanticsMode | None = None,
    caps: KernelResourceCaps | None = None,
    indices: DeclaredIndices | None = None,
    *,
    claim_name: str = "eval_noncircular",
) -> VerdictEnvelope | None:
    """Re-verify NC++ on semantically trimmed footprints/tautologies under strengthened_v1."""
    t0_recheck = time.perf_counter()
    active_caps = caps if caps is not None else KernelResourceCaps()
    active_mode = _resolve_semantics_mode(question, cand, cfs_semantics_mode)
    if active_mode != "strengthened_v1":
        return None
    active_indices = indices if indices is not None else _default_indices()
    co_d, co_e = ensure_shared_context(co_d, co_e)

    tau_map = {m.src_edit: m.dst_edit for m in cand.transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in cand.transport.sigma}
    e_pairs: list[tuple[str, str]] = [
        (tau_map[a], sig_map[b])
        for a, b in question.contract_pairs
        if a in tau_map and b in sig_map
    ]
    id_e_pair = (
        co_e.org.identity_edit,
        sig_map.get(question.baseline_boundary, co_e.org.boundaries[0]),
    )
    if id_e_pair not in e_pairs:
        e_pairs.insert(0, id_e_pair)

    active_e_comps = _e_active_components(
        cand.active_gamma, cand.subnetwork_background, cand.assembly_background
    )
    is_qid = isinstance(question.query, QId)
    feat_e_ports: set[str] = set()
    obs_only_e_ports: set[str] = set()
    edited_e_comps: set[str] = set()
    if is_qid:
        feat_d_ports = question.query.feature_expr.free_vars()
        obs_d_ports = set(question.query.obs_ports)
        for pm in cand.transport.pi:
            pm_srcs = set(pm.source_ports)
            if pm.expr_map is not None:
                pm_srcs |= pm.expr_map.free_vars()
            if pm_srcs & feat_d_ports:
                feat_e_ports.add(pm.target_port)
            elif pm_srcs & obs_d_ports:
                obs_only_e_ports.add(pm.target_port)
        id_d = co_d.org.identity_edit
        for a, _ in question.contract_pairs:
            if a != id_d and a in tau_map and tau_map[a] in co_e.edits:
                edited_e_comps.update(co_e.edits[tau_map[a]].repl)

    decided_so_far: list[str] = []

    def _recheck_timeout() -> VerdictEnvelope:
        return _make_verdict(
            claim_name,
            "timeout",
            active_indices,
            active_mode,
            f"candidate_id={cand.candidate_id}, mode={active_mode}",
            TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage="nc_semantic_recheck",
                elapsed_ms=max(0.0, (time.perf_counter() - t0_recheck) * 1000.0),
                limit_ms=float(active_caps.per_call_timeout_ms),
                partial_subset_checked=list(decided_so_far),
            ),
            {"noncircular": None, "stage": "nc_semantic_recheck"},
        )

    dropped_taut: set[str] = set()
    trimmed_fp_by_comp: dict[str, list[str]] = {}
    for cid in active_e_comps:
        old_fp = list(co_e.comps[cid].footprint)
        eff_res = compute_effective_component_ports(
            co_e, cid, e_pairs, timeout_ms=active_caps.per_call_timeout_ms
        )
        if eff_res.outcome == "undecided":
            return _recheck_timeout()
        if eff_res.outcome == "unstated":
            return _make_verdict(
                claim_name,
                "unsettled",
                active_indices,
                active_mode,
                f"candidate_id={cand.candidate_id}, mode={active_mode}",
                None,
                {"noncircular": None, "stage": "nc_semantic_recheck"},
                unsettled_reasons=[f"{c}@{a}@{b}" for c, a, b in eff_res.unstated],
            )
        eff_ports, is_taut = eff_res.ports, eff_res.tautology
        if not eff_ports and is_taut:
            dropped_taut.add(cid)
        elif eff_ports:
            eff_keep = set(eff_ports)
            if (
                is_qid
                and eff_keep <= obs_only_e_ports
                and cid not in edited_e_comps
                and (set(old_fp) & feat_e_ports)
            ):
                inv = _qid_relation_invariance(
                    co_e, cid, old_fp, e_pairs, id_e_pair, active_caps.per_call_timeout_ms
                )
                if inv == "undecided":
                    return _recheck_timeout()
                if inv == "invariant":
                    eff_keep |= set(old_fp) & feat_e_ports
            if len(eff_keep) < len(old_fp):
                trimmed_fp_by_comp[cid] = [p for p in old_fp if p in eff_keep]
        decided_so_far.append(cid)

    if not dropped_taut and not trimmed_fp_by_comp:
        return None

    sem_gamma = [c for c in cand.active_gamma if c not in dropped_taut]
    if not sem_gamma:
        return _make_verdict(
            claim_name,
            "refuted",
            active_indices,
            active_mode,
            f"candidate_id={cand.candidate_id}, mode={active_mode}",
            NonCircularityDefect(
                kind="non_circularity_defect",
                failed_clause="NC-2b",
                factor_comps=list(cand.active_gamma),
                clamping_comps=sorted(dropped_taut & set(cand.active_gamma)),
                reason="All active_gamma components are semantically tautological under C.",
            ),
            {"noncircular": False, "failed_clause": "NC-2b"},
        )

    kept_comps = [
        CompDecl(
            comp_id=c.comp_id,
            footprint=trimmed_fp_by_comp.get(c.comp_id, list(c.footprint)),
            assigns=[p for p in c.assigns if p in trimmed_fp_by_comp.get(c.comp_id, list(c.footprint))],
        )
        for c in co_e.org.components
        if c.comp_id not in dropped_taut
    ]

    new_edits: list[EditDecl] = []
    noop_edits: set[str] = set()
    repl_by_edit: dict[str, set[str]] = {}
    for ed in co_e.org.edits:
        if ed.edit_id == co_e.org.identity_edit:
            new_edits.append(ed)
            repl_by_edit[ed.edit_id] = set()
            continue
        new_ed, became_noop = _adapt_edit_for_trim(ed, dropped_taut, trimmed_fp_by_comp)
        if became_noop:
            noop_edits.add(ed.edit_id)
        repl_by_edit[ed.edit_id] = set(new_ed.repl)
        new_edits.append(new_ed)

    new_rels: list[RelationEntry] = []
    for rel in co_e.org.relations:
        if rel.comp_id in dropped_taut:
            continue
        if rel.edit_id != co_e.org.identity_edit and (
            rel.edit_id in noop_edits or rel.comp_id not in repl_by_edit[rel.edit_id]
        ):
            continue
        if rel.comp_id in trimmed_fp_by_comp:
            proj_spec = _project_rel_spec_to_eff_ports(
                rel.spec,
                co_e.comps[rel.comp_id].footprint,
                trimmed_fp_by_comp[rel.comp_id],
                co_e.ports,
            )
            new_rels.append(
                RelationEntry(
                    comp_id=rel.comp_id,
                    edit_id=rel.edit_id,
                    boundary_id=rel.boundary_id,
                    spec=proj_spec,
                )
            )
        else:
            new_rels.append(rel)

    e_sem = OrganizationIR(
        org_id=f"{co_e.org.org_id}__semtrim",
        ports=list(co_e.org.ports),
        components=kept_comps,
        boundaries=list(co_e.org.boundaries),
        identity_edit=co_e.org.identity_edit,
        edits=new_edits,
        compose_table=list(co_e.org.compose_table),
        relations=new_rels,
    )
    tr_sem = TransportIR(
        transport_id=f"{cand.transport.transport_id}__semtrim",
        src_org_id=cand.transport.src_org_id,
        dst_org_id=e_sem.org_id,
        tau=list(cand.transport.tau),
        sigma=list(cand.transport.sigma),
        lam=[am for am in cand.transport.lam if am.model_comp not in dropped_taut],
        pi=list(cand.transport.pi),
    )
    cand_sem = CandidateAccountIR(
        candidate_id=f"{cand.candidate_id}__semtrim",
        question_handle=cand.question_handle,
        model_org=e_sem,
        transport=tr_sem,
        active_gamma=sem_gamma,
        subnetwork_background=[c for c in cand.subnetwork_background if c not in dropped_taut],
        assembly_background=[c for c in cand.assembly_background if c not in dropped_taut],
        boundary_ans_ports_e=list(cand.boundary_ans_ports_e),
        author_boundary_tag=cand.author_boundary_tag,
        cfs_semantics_mode=cand.cfs_semantics_mode,
    )
    co_d_s, co_e_s = ensure_shared_context(co_d, e_sem)
    v_sem = eval_noncircular(
        co_d=co_d_s,
        co_e=co_e_s,
        question=question,
        cand=cand_sem,
        cfs_semantics_mode=active_mode,
        caps=active_caps,
        indices=active_indices,
        claim_name=claim_name,
    )
    return v_sem if v_sem.status != "certified" else None


@reports_approximate_values
def check_account(
    co_d: CompiledOrg | OrganizationIR,
    co_e: CompiledOrg | OrganizationIR,
    question: QuestionIR,
    cand: CandidateAccountIR,
    cfs_semantics_mode: SemanticsMode | None = None,
    caps: KernelResourceCaps | None = None,
    indices: DeclaredIndices | None = None,
    ledger: ScopeAndNormalLedger | None = None,
    new_ledger_entry: ScopeLedgerEntry | None = None,
    *,
    require_scope_exclusions: bool = True,
    relabelling_edits: Iterable[str] = (),
    enforce_respect: bool = False,
    claim_name: str = "check_account",
) -> VerdictEnvelope:
    """Evaluate Account(E) <=> (F1) & (F2) & (A) & NonCircular & NonVacuous (CFS Part V (E))."""
    active_caps = caps if caps is not None else KernelResourceCaps()
    active_mode = _resolve_semantics_mode(question, cand, cfs_semantics_mode)
    active_indices = indices if indices is not None else _default_indices()
    co_d, co_e = ensure_shared_context(co_d, co_e)
    if co_e.org != cand.model_org:
        raise CFSIRError(
            f"CandidateAccountIR.model_org ({cand.model_org.org_id!r}) does not match compiled model organization ({co_e.org.org_id!r}).",
            details={"co_e_org_id": co_e.org.org_id, "cand_model_org_id": cand.model_org.org_id},
        )
    if cand.transport.src_org_id != co_d.org.org_id or cand.transport.dst_org_id != co_e.org.org_id:
        raise CFSIRError(
            f"Transport {cand.transport.transport_id!r} endpoints "
            f"({cand.transport.src_org_id!r} -> {cand.transport.dst_org_id!r}) do not match "
            f"target/model organizations ({co_d.org.org_id!r} -> {co_e.org.org_id!r}).",
            details={
                "src_org_id": cand.transport.src_org_id,
                "target_org_id": co_d.org.org_id,
                "dst_org_id": cand.transport.dst_org_id,
                "model_org_id": co_e.org.org_id,
            },
        )
    bbc_warnings = check_boundary_baseline_closure(
        co_d, list(question.contract_pairs), active_mode
    )

    _validate_e_comp_groups(
        co_e, cand.active_gamma, cand.subnetwork_background, cand.assembly_background
    )
    _validate_boundary_ans_ports(co_e, cand.boundary_ans_ports_e)
    summary_acc = f"candidate_id={cand.candidate_id}, question_id={question.question_id}"

    def _timeout_account_verdict(
        sub_v: VerdictEnvelope,
        timed_out_stage: str,
        *,
        exp_ok: bool,
        f1_ok: bool | None = None,
        f2_ok: bool | None = None,
        a_ok: bool | None = None,
        nc_ok: bool | None = None,
        nv_ok: bool | None = None,
        warnings: list[str] | None = None,
        nc_failed_clause: str | None = None,
        nv_defect_kind: str | None = None,
    ) -> VerdictEnvelope:
        sub_details = json.loads(sub_v.details_json)
        return _make_verdict(
            claim_name,
            "timeout",
            active_indices,
            active_mode,
            summary_acc,
            sub_v.counterexample,
            {
                "Account": None,
                "ExposureComplete": exp_ok,
                "F1": f1_ok,
                "F2": f2_ok,
                "A": a_ok,
                "NonCircular": nc_ok,
                "NonVacuous": nv_ok,
                "warnings": warnings if warnings is not None else list(bbc_warnings),
                "nc_failed_clause": nc_failed_clause,
                "nv_defect_kind": nv_defect_kind,
                "timed_out_stage": timed_out_stage,
                "sub_details": sub_details,
            },
        )

    t0_acc = time.perf_counter()
    master_budget_ms = float(
        max(
            1,
            int(
                active_caps.overall_timeout_ms
                if active_caps.overall_timeout_ms is not None
                else active_caps.per_loop_timeout_ms
            ),
        )
    )
    master_deadline = t0_acc + master_budget_ms / 1000.0

    def _stage_caps(
        stage_name: str,
        *,
        exp_ok: bool = True,
        f1_ok: bool | None = None,
        f2_ok: bool | None = None,
        a_ok: bool | None = None,
        nc_ok: bool | None = None,
        nv_ok: bool | None = None,
        warnings: list[str] | None = None,
        nc_failed_clause: str | None = None,
    ) -> tuple[KernelResourceCaps | None, VerdictEnvelope | None]:
        elapsed_acc = max(0.0, (time.perf_counter() - t0_acc) * 1000.0)
        rem_ms = master_budget_ms - elapsed_acc
        if rem_ms <= 0.0:
            sub_v = _make_verdict(
                stage_name,
                "timeout",
                active_indices,
                active_mode,
                summary_acc,
                TimeoutDiagnostic(
                    kind="timeout_diagnostic",
                    stage=f"account_{stage_name.lower()}_budget",
                    elapsed_ms=elapsed_acc,
                    limit_ms=master_budget_ms,
                    partial_subset_checked=[],
                ),
                {"stage": stage_name, "elapsed_ms": elapsed_acc, "limit_ms": master_budget_ms},
            )
            return None, _timeout_account_verdict(
                sub_v,
                stage_name,
                exp_ok=exp_ok,
                f1_ok=f1_ok,
                f2_ok=f2_ok,
                a_ok=a_ok,
                nc_ok=nc_ok,
                nv_ok=nv_ok,
                warnings=warnings,
                nc_failed_clause=nc_failed_clause,
            )
        eff_rem = max(1, int(rem_ms))
        return (
            replace(
                active_caps,
                per_call_timeout_ms=max(1, min(active_caps.per_call_timeout_ms, eff_rem)),
                per_loop_timeout_ms=max(1, min(active_caps.per_loop_timeout_ms, eff_rem)),
                overall_timeout_ms=eff_rem,
            ),
            None,
        )

    s_caps_f1, v_pre_f1 = _stage_caps("F1", exp_ok=True)
    if v_pre_f1 is not None or s_caps_f1 is None:
        assert v_pre_f1 is not None
        return v_pre_f1

    v_f1 = verify_f1_portfolio(
        co_d=co_d,
        co_e=co_e,
        transport=cand.transport,
        active_gamma=cand.active_gamma,
        contract_pairs=question.contract_pairs,
        subnetwork_background=cand.subnetwork_background,
        cfs_semantics_mode=active_mode,
        caps=s_caps_f1,
        indices=active_indices,
        overall_deadline=master_deadline,
    )
    d_f1 = json.loads(v_f1.details_json)
    if v_f1.status == "timeout":
        return _timeout_account_verdict(
            v_f1,
            "F1",
            exp_ok=bool(d_f1.get("exposure_complete", True)),
        )

    exp_ok = bool(d_f1.get("exposure_complete", v_f1.status == "certified"))
    if isinstance(v_f1.counterexample, ExposureDefect) or (
        v_f1.status == "refuted" and not exp_ok
    ):
        return _make_verdict(
            claim_name,
            "refuted",
            active_indices,
            active_mode,
            summary_acc,
            v_f1.counterexample,
            {
                "Account": False,
                "ExposureComplete": False,
                "F1": False,
                "F2": False,
                "A": False,
                "NonCircular": False,
                "NonVacuous": False,
                "warnings": list(bbc_warnings),
                "nc_failed_clause": None,
                "nv_defect_kind": None,
            },
        )

    _validate_anchor_targets(co_d, cand.transport, cand.active_gamma)
    f1_ok = (v_f1.status == "certified") and bool(d_f1.get("f1_passed", True))

    f1_covers_f2 = False
    if (
        v_f1.status == "certified"
        and not cand.subnetwork_background
        and not cand.assembly_background
    ):
        clusters_f1 = d_f1.get("clusters", [])
        lam_comps = {
            j
            for am in cand.transport.lam
            if am.model_comp in set(cand.active_gamma)
            for j in am.target_comps
        }
        v_gamma = _e_subnetwork_ports(co_e, cand.active_gamma)
        v_gamma_set = set(v_gamma)
        lam_ports = sorted(
            {p for j in lam_comps for p in co_d.comps[j].footprint}
            | {
                sp
                for pm in cand.transport.pi
                if pm.target_port in v_gamma_set
                for sp in pm.source_ports
            }
        )
        if (
            len(clusters_f1) == 1
            and set(clusters_f1[0]) == set(cand.active_gamma)
            and lam_comps == set(co_d.comps.keys())
            and bool(v_gamma)
            and lam_ports == sorted(co_d.port_order)
        ):
            f1_covers_f2 = True

    s_caps_f2, v_pre_f2 = _stage_caps("F2", exp_ok=exp_ok, f1_ok=f1_ok)
    if v_pre_f2 is not None or s_caps_f2 is None:
        assert v_pre_f2 is not None
        return v_pre_f2

    v_f2 = check_f2_and_tau(
        co_d=co_d,
        co_e=co_e,
        transport=cand.transport,
        active_gamma=cand.active_gamma,
        contract_pairs=question.contract_pairs,
        subnetwork_background=cand.subnetwork_background,
        assembly_background=cand.assembly_background,
        cfs_semantics_mode=active_mode,
        caps=s_caps_f2,
        indices=active_indices,
        _f1_certified_whole_target=f1_covers_f2,
    )
    if v_f2.status == "timeout":
        return _timeout_account_verdict(v_f2, "F2", exp_ok=exp_ok, f1_ok=f1_ok)
    f2_ok = v_f2.status == "certified"

    s_caps_a, v_pre_a = _stage_caps("A", exp_ok=exp_ok, f1_ok=f1_ok, f2_ok=f2_ok)
    if v_pre_a is not None or s_caps_a is None:
        assert v_pre_a is not None
        return v_pre_a

    v_a = check_query_fidelity(
        co_d=co_d,
        co_e=co_e,
        question=question,
        cand=cand,
        cfs_semantics_mode=active_mode,
        caps=s_caps_a,
        indices=active_indices,
        enforce_respect=enforce_respect,
        _f2_certified=f2_ok,
    )
    if v_a.status == "timeout":
        return _timeout_account_verdict(v_a, "A", exp_ok=exp_ok, f1_ok=f1_ok, f2_ok=f2_ok)
    a_ok = v_a.status == "certified"

    s_caps_nc, v_pre_nc = _stage_caps(
        "NonCircular", exp_ok=exp_ok, f1_ok=f1_ok, f2_ok=f2_ok, a_ok=a_ok
    )
    if v_pre_nc is not None or s_caps_nc is None:
        assert v_pre_nc is not None
        return v_pre_nc

    v_nc = eval_noncircular(
        co_d=co_d,
        co_e=co_e,
        question=question,
        cand=cand,
        cfs_semantics_mode=active_mode,
        caps=s_caps_nc,
        indices=active_indices,
    )
    if v_nc.status == "timeout":
        return _timeout_account_verdict(
            v_nc, "NonCircular", exp_ok=exp_ok, f1_ok=f1_ok, f2_ok=f2_ok, a_ok=a_ok
        )
    d_nc = json.loads(v_nc.details_json)
    nc_ok = v_nc.status == "certified"
    warnings: list[str] = list(dict.fromkeys([*bbc_warnings, *d_nc.get("warnings", [])]))
    if nc_ok and active_mode == "strengthened_v1":
        v_nc_sem = check_semantic_noncircularity(
            co_d=co_d,
            co_e=co_e,
            question=question,
            cand=cand,
            cfs_semantics_mode=active_mode,
            caps=s_caps_nc,
            indices=active_indices,
            claim_name=v_nc.claim_name,
        )
        if v_nc_sem is not None:
            if v_nc_sem.status == "timeout":
                return _timeout_account_verdict(
                    v_nc_sem, "NonCircular", exp_ok=exp_ok, f1_ok=f1_ok, f2_ok=f2_ok, a_ok=a_ok
                )
            v_nc = v_nc_sem
            d_nc = json.loads(v_nc.details_json)
            nc_ok = v_nc.status == "certified"
            for w in d_nc.get("warnings", []):
                if w not in warnings:
                    warnings.append(w)

    s_caps_nv, v_pre_nv = _stage_caps(
        "NonVacuous",
        exp_ok=exp_ok,
        f1_ok=f1_ok,
        f2_ok=f2_ok,
        a_ok=a_ok,
        nc_ok=nc_ok,
        warnings=warnings,
        nc_failed_clause=d_nc.get("failed_clause"),
    )
    if v_pre_nv is not None or s_caps_nv is None:
        assert v_pre_nv is not None
        return v_pre_nv

    v_nv = eval_nonvacuous(
        co_d=co_d,
        co_e=co_e,
        question=question,
        cand=cand,
        cfs_semantics_mode=active_mode,
        ledger=ledger,
        new_ledger_entry=new_ledger_entry,
        require_scope_exclusions=require_scope_exclusions,
        relabelling_edits=relabelling_edits,
        caps=s_caps_nv,
        indices=active_indices,
    )
    if v_nv.status == "timeout":
        return _timeout_account_verdict(
            v_nv,
            "NonVacuous",
            exp_ok=exp_ok,
            f1_ok=f1_ok,
            f2_ok=f2_ok,
            a_ok=a_ok,
            nc_ok=nc_ok,
            warnings=warnings,
            nc_failed_clause=d_nc.get("failed_clause"),
        )
    d_nv = json.loads(v_nv.details_json)
    nv_ok = v_nv.status == "certified"

    d_a_det = json.loads(v_a.details_json)
    if "queried_e_ports" in d_a_det:
        q_e_ports_diag: list[str] = list(d_a_det["queried_e_ports"])
    else:
        d_nc_det = json.loads(v_nc.details_json)
        if "queried_e_ports" in d_nc_det:
            q_e_ports_diag = list(d_nc_det["queried_e_ports"])
        else:
            q_e_ports_diag = []
            try:
                e_comps_diag = _e_active_components(
                    cand.active_gamma, cand.subnetwork_background, cand.assembly_background
                )
                v_e_diag = _e_subnetwork_ports(co_e, e_comps_diag) or list(co_e.port_order)
                pi_targets_diag = {pm.target_port for pm in cand.transport.pi}
                if all(w in pi_targets_diag for w in v_e_diag):
                    q_d_diag = _queried_d_ports(co_d, question.query)
                    q_e_ports_diag = (
                        _find_queried_e_ports(
                            co_d,
                            co_e,
                            cand.transport,
                            e_comps_diag,
                            q_d_diag,
                            active_caps.per_call_timeout_ms,
                        )
                        or []
                    )
            except Exception:
                q_e_ports_diag = []
    bg_warnings = diagnose_background_placement(co_d, co_e, cand, q_e_ports_diag)

    def _cstatus(v: VerdictEnvelope) -> Literal["true", "false", "unsettled"]:
        if v.status == "certified":
            return "true"
        if v.status == "unsettled":
            return "unsettled"
        return "false"

    sub_verdicts = (v_f1, v_f2, v_a, v_nc, v_nv)
    any_refuted = any(v.status == "refuted" for v in sub_verdicts)
    any_unsettled = any(v.status == "unsettled" for v in sub_verdicts)
    conjunct_status: dict[str, Literal["true", "false", "unsettled"]] = {
        "Account": "false" if any_refuted else ("unsettled" if any_unsettled else "true"),
        "ExposureComplete": "true",
        "F1": _cstatus(v_f1),
        "F2": _cstatus(v_f2),
        "A": _cstatus(v_a),
        "NonCircular": _cstatus(v_nc),
        "NonVacuous": _cstatus(v_nv),
    }

    if any_refuted:
        first_cex: CounterexamplePayload | None = None
        for sub_v in sub_verdicts:
            if sub_v.status == "refuted" and sub_v.counterexample is not None:
                first_cex = sub_v.counterexample
                break
        details_ref: dict[str, Any] = {
            "Account": False,
            "ExposureComplete": exp_ok,
            "F1": f1_ok,
            "F2": f2_ok,
            "A": a_ok,
            "NonCircular": nc_ok,
            "NonVacuous": nv_ok,
            "conjunct_status": conjunct_status,
            "warnings": warnings,
            "background_warnings": bg_warnings,
            "nc_failed_clause": d_nc.get("failed_clause"),
            "nv_defect_kind": d_nv.get("defect_kind"),
            "active_gamma": list(cand.active_gamma),
            "subnetwork_background": list(cand.subnetwork_background),
            "assembly_background": list(cand.assembly_background),
        }
        if "unsat_cores" in d_a_det:
            details_ref["unsat_cores"] = d_a_det["unsat_cores"]
        if "attributed_components" in d_a_det:
            details_ref["attributed_components"] = d_a_det["attributed_components"]
        for _k in ("nc_rule", "restatement_judgment"):
            if _k in d_nc:
                details_ref[_k] = d_nc[_k]
        return _make_verdict(
            claim_name,
            "refuted",
            active_indices,
            active_mode,
            summary_acc,
            first_cex,
            details_ref,
        )

    if any_unsettled:
        all_unsettled: set[str] = set()
        for sub_v in sub_verdicts:
            all_unsettled.update(sub_v.unsettled_reasons)
        if indices is None:
            all_unsettled.add("missing_declared_indices")
        sorted_unsettled = sorted(all_unsettled)
        details_un: dict[str, Any] = {
            "Account": "unsettled",
            "ExposureComplete": "true",
            "F1": conjunct_status["F1"],
            "F2": conjunct_status["F2"],
            "A": conjunct_status["A"],
            "NonCircular": conjunct_status["NonCircular"],
            "NonVacuous": conjunct_status["NonVacuous"],
            "conjunct_status": conjunct_status,
            "unsettled_reasons": sorted_unsettled,
            "warnings": warnings,
            "background_warnings": bg_warnings,
            "nc_failed_clause": None,
            "nv_defect_kind": None,
            "active_gamma": list(cand.active_gamma),
            "subnetwork_background": list(cand.subnetwork_background),
            "assembly_background": list(cand.assembly_background),
        }
        if "unsat_cores" in d_a_det:
            details_un["unsat_cores"] = d_a_det["unsat_cores"]
        if "attributed_components" in d_a_det:
            details_un["attributed_components"] = d_a_det["attributed_components"]
        for _k in ("nc_rule", "restatement_judgment"):
            if _k in d_nc:
                details_un[_k] = d_nc[_k]
        return _make_verdict(
            claim_name,
            "unsettled",
            active_indices,
            active_mode,
            summary_acc,
            None,
            details_un,
            unsettled_reasons=sorted_unsettled,
        )

    details: dict[str, Any] = {
        "Account": True,
        "ExposureComplete": exp_ok,
        "F1": f1_ok,
        "F2": f2_ok,
        "A": a_ok,
        "NonCircular": nc_ok,
        "NonVacuous": nv_ok,
        "conjunct_status": conjunct_status,
        "warnings": warnings,
        "background_warnings": bg_warnings,
        "nc_failed_clause": d_nc.get("failed_clause"),
        "nv_defect_kind": d_nv.get("defect_kind"),
        "active_gamma": list(cand.active_gamma),
        "subnetwork_background": list(cand.subnetwork_background),
        "assembly_background": list(cand.assembly_background),
    }
    if "unsat_cores" in d_a_det:
        details["unsat_cores"] = d_a_det["unsat_cores"]
    if "attributed_components" in d_a_det:
        details["attributed_components"] = d_a_det["attributed_components"]
    for _k in ("nc_rule", "restatement_judgment"):
        if _k in d_nc:
            details[_k] = d_nc[_k]
    return _make_verdict(
        claim_name,
        "certified",
        active_indices,
        active_mode,
        summary_acc,
        None,
        details,
    )


def _coerce_obs_ground_val(
    val: GroundVal | bool | int | str,
    port_id: str,
) -> GroundVal:
    if isinstance(val, (GroundVal,)):
        return val
    if isinstance(val, bool):
        return GroundBool(kind="bool", value=val)
    if isinstance(val, int):
        return GroundInt(kind="int", value=val)
    if isinstance(val, str):
        return GroundEnum(kind="enum", value=val)
    raise CFSIRError(
        f"Unsupported obs_values element type {type(val).__name__} for port {port_id!r}.",
        port_id=port_id,
    )


def check_identifiability(
    co_d: CompiledOrg | OrganizationIR,
    obs_ports: Sequence[str],
    feature: str | Sequence[str] | ExprDAG,
    *,
    obs_values: Sequence[GroundVal | bool | int | str] | None = None,
    edit_id: str | None = None,
    boundary_id: str | None = None,
    timeout_ms: int = 3000,
) -> IdentifiabilityReport:
    """Check whether observed ports uniquely identify a latent port or ExprDAG feature."""
    eff_timeout = max(1, int(timeout_ms))
    if isinstance(co_d, OrganizationIR):
        co_d = validate_static_and_algebra(co_d, timeout_ms=eff_timeout)
    co_d.assert_fresh()
    ctx = co_d.ctx

    eff_edit = edit_id if edit_id is not None else co_d.org.identity_edit
    eff_bnd = boundary_id if boundary_id is not None else co_d.org.boundaries[0]
    if eff_edit not in co_d.edits:
        raise CFSIRError(
            f"Unknown edit_id {eff_edit!r} in organization {co_d.org.org_id!r}.",
            edit_id=eff_edit,
        )
    if eff_bnd not in co_d.org.boundaries:
        raise CFSIRError(
            f"Unknown boundary_id {eff_bnd!r} in organization {co_d.org.org_id!r}.",
            boundary_id=eff_bnd,
        )

    obs_list = list(dict.fromkeys(obs_ports))
    if not obs_list:
        raise CFSIRError("check_identifiability requires non-empty obs_ports.")
    for pid in obs_list:
        if pid not in co_d.ports:
            raise CFSIRError(
                f"Observed port {pid!r} not found in organization {co_d.org.org_id!r}.",
                port_id=pid,
            )

    coerced_obs: list[GroundVal] | None = None
    if obs_values is not None:
        if len(obs_values) != len(obs_list):
            raise CFSIRError(
                f"obs_values length ({len(obs_values)}) does not match obs_ports length ({len(obs_list)})."
            )
        coerced_obs = []
        for pid, raw_v in zip(obs_list, obs_values):
            gv = coerce_ground_val_for_sort(raw_v, co_d.ports[pid].sort, port_id=pid)
            validate_ground_val_against_sort(gv, co_d.ports[pid].sort, port_id=pid)
            coerced_obs.append(gv)

    if isinstance(feature, str):
        feat_s = feature.strip()
        if feature in co_d.ports:
            target_ports = [feature]

            def _feat_exprs(env: dict[str, list[z3.ExprRef]]) -> list[z3.ExprRef]:
                return list(env[feature])

        elif feat_s in co_d.ports:
            target_ports = [feat_s]

            def _feat_exprs(env: dict[str, list[z3.ExprRef]]) -> list[z3.ExprRef]:
                return list(env[feat_s])

        elif is_bare_identifier(feat_s) and feat_s not in ("true", "false", "True", "False"):
            raise CFSIRError(
                f"Target feature port {feat_s!r} not found in organization {co_d.org.org_id!r}.",
                port_id=feat_s,
            )
        else:
            port_sort_map = {pid: pd.sort for pid, pd in co_d.ports.items()}
            feature_dag = parse_expr(feat_s, port_sorts=port_sort_map)
            target_ports = sorted(feature_dag.free_vars())
            for pid in target_ports:
                if pid not in co_d.ports:
                    raise CFSIRError(
                        f"Feature ExprDAG references unknown port {pid!r} in organization {co_d.org.org_id!r}.",
                        port_id=pid,
                    )

            def _feat_exprs(env: dict[str, list[z3.ExprRef]]) -> list[z3.ExprRef]:
                compiled = co_d.compile_expr(
                    feature_dag, allowed_ports=set(co_d.port_order), env=env, require_bool=False
                )
                return list(compiled) if isinstance(compiled, list) else [compiled]

    elif isinstance(feature, ExprDAG):
        target_ports = sorted(feature.free_vars())
        for pid in target_ports:
            if pid not in co_d.ports:
                raise CFSIRError(
                    f"Feature ExprDAG references unknown port {pid!r} in organization {co_d.org.org_id!r}.",
                    port_id=pid,
                )

        def _feat_exprs(env: dict[str, list[z3.ExprRef]]) -> list[z3.ExprRef]:
            compiled = co_d.compile_expr(
                feature, allowed_ports=set(co_d.port_order), env=env, require_bool=False
            )
            return list(compiled) if isinstance(compiled, list) else [compiled]

    else:
        target_ports = list(dict.fromkeys(feature))
        if not target_ports:
            raise CFSIRError("feature sequence must specify at least one port.")
        for pid in target_ports:
            if pid not in co_d.ports:
                raise CFSIRError(
                    f"Target feature port {pid!r} not found in organization {co_d.org.org_id!r}.",
                    port_id=pid,
                )

        def _feat_exprs(env: dict[str, list[z3.ExprRef]]) -> list[z3.ExprRef]:
            return [v for pid in target_ports for v in env[pid]]

    base_details: dict[str, Any] = {
        "org_id": co_d.org.org_id,
        "edit_id": eff_edit,
        "boundary_id": eff_bnd,
        "obs_ports": obs_list,
        "target_ports": target_ports,
        "obs_values": [gv.model_dump(mode="json") for gv in coerced_obs]
        if coerced_obs is not None
        else None,
    }

    z1, _, dom1 = co_d.make_fresh_port_env("__id_z1")
    phi1 = z3.And(dom1, co_d.sol_formula(eff_edit, eff_bnd, env=z1))
    if coerced_obs is not None:
        flt1 = _z3_and(
            ctx, [co_d.eq_port_val(z1[pid], gv, pid) for pid, gv in zip(obs_list, coerced_obs)]
        )
    else:
        flt1 = z3.BoolVal(True, ctx=ctx)

    s_ne = z3.Solver(ctx=ctx)
    s_ne.set("timeout", eff_timeout)
    s_ne.add(phi1, flt1)
    r_ne = s_ne.check()
    if r_ne == z3.unknown:
        return IdentifiabilityReport(
            identified=None,
            obs_feasible=None,
            edit_id=eff_edit,
            boundary_id=eff_bnd,
            obs_ports=obs_list,
            target_ports=target_ports,
            witness_pair=None,
            status="unknown",
            details_json=json.dumps(
                {**base_details, "reason": "feasibility_timeout"}, sort_keys=True, allow_nan=False
            ),
        )
    if r_ne != z3.sat:
        return IdentifiabilityReport(
            identified=False,
            obs_feasible=False,
            edit_id=eff_edit,
            boundary_id=eff_bnd,
            obs_ports=obs_list,
            target_ports=target_ports,
            witness_pair=None,
            status="obs_infeasible",
            details_json=json.dumps(
                {**base_details, "reason": "observation_unreachable"},
                sort_keys=True,
                allow_nan=False,
            ),
        )

    z2, _, dom2 = co_d.make_fresh_port_env("__id_z2")
    phi2 = z3.And(dom2, co_d.sol_formula(eff_edit, eff_bnd, env=z2))
    if coerced_obs is not None:
        flt2 = _z3_and(
            ctx, [co_d.eq_port_val(z2[pid], gv, pid) for pid, gv in zip(obs_list, coerced_obs)]
        )
    else:
        flt2 = z3.BoolVal(True, ctx=ctx)

    obs_v1 = [v for pid in obs_list for v in z1[pid]]
    obs_v2 = [v for pid in obs_list for v in z2[pid]]
    f1 = _feat_exprs(z1)
    f2 = _feat_exprs(z2)

    s_id = z3.Solver(ctx=ctx)
    s_id.set("timeout", eff_timeout)
    s_id.add(phi1, flt1, phi2, flt2)
    if obs_v1:
        s_id.add(_exprs_eq(ctx, obs_v1, obs_v2))
    s_id.add(z3.Not(_exprs_eq(ctx, f1, f2)))
    r_id = s_id.check()

    if r_id == z3.unknown:
        return IdentifiabilityReport(
            identified=None,
            obs_feasible=True,
            edit_id=eff_edit,
            boundary_id=eff_bnd,
            obs_ports=obs_list,
            target_ports=target_ports,
            witness_pair=None,
            status="unknown",
            details_json=json.dumps(
                {**base_details, "reason": "ambiguity_check_timeout"},
                sort_keys=True,
                allow_nan=False,
            ),
        )
    if r_id == z3.unsat:
        return IdentifiabilityReport(
            identified=True,
            obs_feasible=True,
            edit_id=eff_edit,
            boundary_id=eff_bnd,
            obs_ports=obs_list,
            target_ports=target_ports,
            witness_pair=None,
            status="identified",
            details_json=json.dumps(base_details, sort_keys=True, allow_nan=False),
        )

    model = s_id.model()
    w1 = _decode_bindings(co_d, model, co_d.port_order, z1)
    w2 = _decode_bindings(co_d, model, co_d.port_order, z2)

    def _collect_approx_ports(env_map: dict[str, list[z3.ExprRef]]) -> dict[str, str]:
        approx: dict[str, str] = {}
        for pid in co_d.port_order:
            reps: list[str] = []
            for v in env_map[pid]:
                mv = model.eval(v, model_completion=True)
                if isinstance(mv, z3.AlgebraicNumRef):
                    reps.append(str(mv))
            if reps:
                approx[pid] = ", ".join(reps)
        return approx

    approx_ports = [_collect_approx_ports(z1), _collect_approx_ports(z2)]
    amb_details = {
        **base_details,
        "feature_eval_1": [str(model.eval(expr, model_completion=True)) for expr in f1],
        "feature_eval_2": [str(model.eval(expr, model_completion=True)) for expr in f2],
        "approximate_witness_ports": approx_ports,
    }
    return IdentifiabilityReport(
        identified=False,
        obs_feasible=True,
        edit_id=eff_edit,
        boundary_id=eff_bnd,
        obs_ports=obs_list,
        target_ports=target_ports,
        witness_pair=(w1, w2),
        status="ambiguous",
        details_json=json.dumps(amb_details, sort_keys=True, allow_nan=False),
    )


@reports_approximate_values
def check_dual_metamorphic(
    org_canon: CompiledOrg | OrganizationIR,
    org_obf: CompiledOrg | OrganizationIR,
    *,
    port_glossary: Mapping[str, str],
    comp_glossary: Mapping[str, str],
    edit_glossary: Mapping[str, str] | None = None,
    boundary_glossary: Mapping[str, str] | None = None,
    contract_pairs: Sequence[tuple[str, str]] | None = None,
    active_gamma_obf: Sequence[str] | None = None,
    subnetwork_background_obf: Sequence[str] = (),
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
    caps: KernelResourceCaps | None = None,
    indices: DeclaredIndices | None = None,
    check_both_directions: bool = False,
    claim_name: str = "check_dual_metamorphic",
) -> VerdictEnvelope:
    """Reference-free metamorphic F1 cross-check between dual domain formalisations via glossary bijection."""
    if not port_glossary or not comp_glossary:
        raise CFSIRError("check_dual_metamorphic requires non-empty port_glossary and comp_glossary.")
    co_canon, co_obf = ensure_shared_context(org_canon, org_obf)
    tr_fwd = build_glossary_bijection_transport(
        co_canon.org,
        co_obf.org,
        port_glossary=port_glossary,
        comp_glossary=comp_glossary,
        edit_glossary=edit_glossary,
        boundary_glossary=boundary_glossary,
        direction="obf_to_canon",
    )
    b0 = co_canon.org.boundaries[0]
    pairs = (
        list(dict.fromkeys(contract_pairs))
        if contract_pairs is not None
        else [
            (co_canon.org.identity_edit, b0),
            *[(em.src_edit, b0) for em in tr_fwd.tau if em.src_edit != co_canon.org.identity_edit],
        ]
    )
    if not pairs:
        raise CFSIRError("check_dual_metamorphic requires non-empty contract_pairs.")
    compared_components = sorted([k, v] for k, v in comp_glossary.items())
    uncompared = sorted(c for c in co_canon.comps if c not in comp_glossary) + sorted(
        c for c in co_obf.comps if c not in set(comp_glossary.values())
    )
    dual_details = {
        "compared_components": compared_components,
        "uncompared_components": uncompared,
        "compared_pairs": [list(p) for p in pairs],
    }

    def _with_dual_details(v: VerdictEnvelope) -> VerdictEnvelope:
        merged = {**json.loads(v.details_json), **dual_details}
        return v.model_copy(
            update={"details_json": json.dumps(merged, sort_keys=True, allow_nan=False)}
        )

    if uncompared:
        return _make_verdict(
            claim_name,
            "unsettled",
            indices or _default_indices(),
            cfs_semantics_mode,
            "check_dual_metamorphic: the glossary does not name every component",
            None,
            dict(dual_details),
            unsettled_reasons=[f"uncompared_component:{c}" for c in uncompared],
        )
    gamma_obf = (
        list(dict.fromkeys(active_gamma_obf))
        if active_gamma_obf is not None
        else [am.model_comp for am in tr_fwd.lam]
    )
    v_fwd = verify_f1_portfolio(
        co_canon,
        co_obf,
        tr_fwd,
        gamma_obf,
        pairs,
        subnetwork_background=subnetwork_background_obf,
        cfs_semantics_mode=cfs_semantics_mode,
        caps=caps,
        indices=indices,
        claim_name=claim_name,
    )
    if not check_both_directions or v_fwd.status != "certified" or bool(subnetwork_background_obf):
        return _with_dual_details(v_fwd)

    tr_rev = build_glossary_bijection_transport(
        co_canon.org,
        co_obf.org,
        port_glossary=port_glossary,
        comp_glossary=comp_glossary,
        edit_glossary=edit_glossary,
        boundary_glossary=boundary_glossary,
        direction="canon_to_obf",
    )
    tau_fwd = {m.src_edit: m.dst_edit for m in tr_fwd.tau}
    sig_fwd = {m.src_boundary: m.dst_boundary for m in tr_fwd.sigma}
    rev_pairs = [(tau_fwd[a], sig_fwd[b]) for a, b in pairs]
    gamma_canon = (
        list(
            dict.fromkeys(
                [
                    j
                    for am in tr_fwd.lam
                    if am.model_comp in set(gamma_obf)
                    for j in am.target_comps
                ]
            )
        )
        if active_gamma_obf is not None
        else [am.model_comp for am in tr_rev.lam]
    )
    v_rev = verify_f1_portfolio(
        co_obf,
        co_canon,
        tr_rev,
        gamma_canon,
        rev_pairs,
        cfs_semantics_mode=cfs_semantics_mode,
        caps=caps,
        indices=indices,
        claim_name=f"{claim_name}_reverse",
    )
    if v_rev.status != "certified":
        return _with_dual_details(v_rev)
    return _with_dual_details(v_fwd)


__all__ = [
    "QRangeEntry",
    "QRangeResult",
    "IdentifiabilityReport",
    "EffectivePortsResult",
    "check_f2_and_tau",
    "check_query_fidelity",
    "compute_effective_component_ports",
    "check_semantic_noncircularity",
    "compute_qrange",
    "eval_noncircular",
    "eval_nonvacuous",
    "check_account",
    "check_identifiability",
    "check_dual_metamorphic",
]
