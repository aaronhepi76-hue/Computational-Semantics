"""Global fidelity (F2)+tau homomorphism, pullback (A)/QRange, unified NC++, and NonVacuous."""

from __future__ import annotations

import itertools
import json
import time
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from typing import Any, Literal

import z3

from fable_harness.ir.base import SemanticsMode
from fable_harness.ir.errors import CFSIRError, FragmentViolationError
from fable_harness.ir.expr_dag import ExprVar
from fable_harness.ir.organization import (
    EditCompositeTag,
    EditPortSetTag,
    EditReportingTag,
    SMTRel,
)
from fable_harness.ir.primitives import (
    DeclaredIndices,
    ScopeAndNormalLedger,
    ScopeLedgerEntry,
)
from fable_harness.ir.question import (
    QId,
    QObs,
    QProd,
    QPurposeAR,
    QRule,
    QueryAST,
    QuestionIR,
)
from fable_harness.ir.sorts import BoolSort, EnumSort, FiniteSetSort, GroundVal, IntRangeSort, IntSort, PortSort, RealSort, TupleSort
from fable_harness.ir.transport import CandidateAccountIR, PortMapEntry, TransportIR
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
from fable_harness.kernel.f1_portfolio import (
    KernelResourceCaps,
    _expr_dag_is_nonlinear,
    compile_port_map_for_env,
    ensure_shared_context,
    verify_f1_portfolio,
)
from fable_harness.kernel.finite_eval import (
    can_use_finite_single_org,
    finite_proj_set,
    finite_sol_subnetwork,
    try_finite_f2_pairs,
    try_finite_query_fidelity,
)
from fable_harness.kernel.roles import infer_respect
from fable_harness.kernel.z3_compiler import CompiledOrg, _z3_and, _z3_or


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


def _default_indices(contract_id: str = "kernel_contract") -> DeclaredIndices:
    return DeclaredIndices(
        grain_l="declared_default",
        boundary_beta="declared_default",
        continuity_omega="declared_default",
        contract_id=contract_id,
        standard_or_metric=None,
    )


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
) -> VerdictEnvelope:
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
        unsettled_reasons=[],
        counterexample=counterexample,
        details_json=json.dumps(details, sort_keys=True),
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


def check_f2_and_tau(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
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

    e_comps_all = _e_active_components(active_gamma, subnetwork_background, assembly_background)
    pairs_list = list(dict.fromkeys(contract_pairs))
    tau_map = {m.src_edit: m.dst_edit for m in transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in transport.sigma}

    for a, b in pairs_list:
        if a not in tau_map or b not in sig_map:
            raise CFSIRError(
                f"Transport {transport.transport_id!r} does not map contract pair ({a!r}, {b!r}).",
                edit_id=a,
                boundary_id=b,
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

    v_e_sub = _e_subnetwork_ports(co_e, e_comps_all)
    if not v_e_sub:
        v_e_sub = list(co_e.port_order)

    res_fin_f2 = try_finite_f2_pairs(
        co_d, co_e, transport, e_comps_all, v_e_sub, pairs_list, tau_map, sig_map, active_caps
    )
    if res_fin_f2 is not None:
        ok_f2_fin, cex_f2_fin, dkind_f2_fin = res_fin_f2
        if ok_f2_fin:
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
        co_d, co_e, transport, e_comps_all, v_e_sub, pairs_list, tau_map, sig_map
    )

    rel_d_cache: dict[tuple[str, str, str], z3.BoolRef] = {}
    rel_e_pi_cache: dict[tuple[str, str, str], z3.BoolRef] = {}
    rel_e_y_cache: dict[tuple[str, str, str], z3.BoolRef] = {}

    def _d_rel(j: str, a: str, b: str) -> z3.BoolRef:
        eff = a if j in co_d.edits[a].repl else id_d
        key = (j, eff, b)
        if key not in rel_d_cache:
            rel_d_cache[key] = co_d.compile_component_rel(j, a, b, env=z_env)
        return rel_d_cache[key]

    def _e_rel_pi(k: str, ta: str, sb: str) -> z3.BoolRef:
        eff = ta if k in co_e.edits[ta].repl else id_e
        key = (k, eff, sb)
        if key not in rel_e_pi_cache:
            rel_e_pi_cache[key] = co_e.compile_component_rel(k, ta, sb, env=pi_exprs)
        return rel_e_pi_cache[key]

    def _e_rel_y(k: str, ta: str, sb: str) -> z3.BoolRef:
        eff = ta if k in co_e.edits[ta].repl else id_e
        key = (k, eff, sb)
        if key not in rel_e_y_cache:
            rel_e_y_cache[key] = co_e.compile_component_rel(k, ta, sb, env=y_env)
        return rel_e_y_cache[key]

    call_timeout = max(1, int(active_caps.per_call_timeout_ms))
    pairs_to_check = list(pairs_list)
    if (
        not is_lra
        and len(pairs_to_check) >= 2
        and call_timeout >= 100
        and not any(z3.is_real(v) for v in z_vars)
        and not any(z3.is_real(v) for w in v_e_sub for v in y_env[w])
    ):
        p_f = [z3.Bool(f"__f2pf_{i}", ctx=ctx) for i in range(len(pairs_to_check))]
        sf_all = z3.Solver(ctx=ctx)
        sf_all.set("timeout", call_timeout)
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
            p_b = [z3.Bool(f"__f2pb_{i}", ctx=ctx) for i in range(len(pairs_to_check))]
            sb_all = z3.Solver(ctx=ctx)
            sb_all.set("timeout", call_timeout)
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
        t0_pair = time.perf_counter()

        sol_d = _z3_and(ctx, [d_dom] + [_d_rel(j, a, b) for j in co_d.comps])
        sol_e_pi = _z3_and(ctx, [pi_def, e_dom_on_pi] + [_e_rel_pi(k, ta, sb) for k in e_comps_all])

        # Forward: exists z in Sol_D(a, b) such that pi(z) not in Sol_{E|Gamma}(tau(a), sigma(b)).
        sf = z3.Solver(ctx=ctx)
        sf.set("timeout", call_timeout)
        sf.add(sol_d)
        sf.add(z3.Not(sol_e_pi))
        res_f = sf.check()
        if res_f == z3.unknown:
            return _make_verdict(
                claim_name,
                "timeout",
                active_indices,
                cfs_semantics_mode,
                summary,
                TimeoutDiagnostic(
                    kind="timeout_diagnostic",
                    stage="f2_forward",
                    elapsed_ms=(time.perf_counter() - t0_pair) * 1000.0,
                    limit_ms=float(call_timeout),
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

        if is_lra and z_vars:
            sb_sol = z3.Solver(ctx=ctx)
            sb_sol.set("timeout", call_timeout)
            g = z3.Goal(ctx=ctx)
            g.add(z3.Exists(z_vars, _z3_and(ctx, [sol_d, pi_match])))
            try:
                qe_res = z3.TryFor(z3.Tactic("qe", ctx=ctx), call_timeout)(g)
            except z3.Z3Exception:
                return _make_verdict(
                    claim_name,
                    "timeout",
                    active_indices,
                    cfs_semantics_mode,
                    summary,
                    TimeoutDiagnostic(
                        kind="timeout_diagnostic",
                        stage="f2_backward_qe",
                        elapsed_ms=(time.perf_counter() - t0_pair) * 1000.0,
                        limit_ms=float(call_timeout),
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
            sb_sol.set("timeout", call_timeout)
            sb_sol.set("mbqi", True)
            sb_sol.add(sol_e_y)
            if z_vars:
                sb_sol.add(z3.ForAll(z_vars, z3.Implies(sol_d, z3.Not(pi_match))))
            else:
                sb_sol.add(z3.Not(_z3_and(ctx, [sol_d, pi_match])))
            res_b = sb_sol.check()
        if res_b == z3.unknown:
            return _make_verdict(
                claim_name,
                "timeout",
                active_indices,
                cfs_semantics_mode,
                summary,
                TimeoutDiagnostic(
                    kind="timeout_diagnostic",
                    stage="f2_backward",
                    elapsed_ms=(time.perf_counter() - t0_pair) * 1000.0,
                    limit_ms=float(call_timeout),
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
    if isinstance(query, QProd):
        return list(dict.fromkeys(query.target_ports))
    if isinstance(query, QId):
        return sorted(set(query.obs_ports) | query.feature_expr.free_vars())
    if isinstance(query, QObs):
        ports = (
            query.start_pred.free_vars()
            | query.goal_pred.free_vars()
            | set(co_d.comps[query.step_comp].footprint)
        )
        if query.invariant_expr is not None:
            ports |= query.invariant_expr.free_vars()
        return sorted(ports)
    if isinstance(query, QRule):
        return sorted(
            set(query.state_ports)
            | set(query.status_ports)
            | set(co_d.comps[query.rule_comp].footprint)
        )
    if isinstance(query, QPurposeAR):
        return sorted(
            set(query.effect_ports)
            | {query.action_port, query.context_port}
            | query.goal_pred.free_vars()
        )
    raise CFSIRError(f"Unsupported QueryAST variant {type(query).__name__}.")


def _sort_has_at_least_two(sort: PortSort) -> bool:
    if isinstance(sort, BoolSort):
        return True
    if isinstance(sort, EnumSort):
        return len(sort.symbols) >= 2
    if isinstance(sort, IntRangeSort):
        return sort.hi > sort.lo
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
    non_q_indices = [i for i, sp in enumerate(pm.source_ports) if sp not in q_d_set]
    q_indices = [i for i, sp in enumerate(pm.source_ports) if sp in q_d_set]
    if not q_indices:
        return False
    by_non_q: dict[tuple[str, ...], dict[tuple[str, ...], str]] = {}
    for src_vals, dst_val in pm.value_map:
        non_q_key = tuple(json.dumps(src_vals[i].model_dump(mode="json"), sort_keys=True) for i in non_q_indices)
        q_key = tuple(json.dumps(src_vals[i].model_dump(mode="json"), sort_keys=True) for i in q_indices)
        dst_key = json.dumps(dst_val.model_dump(mode="json"), sort_keys=True)
        q_map = by_non_q.setdefault(non_q_key, {})
        prev = q_map.get(q_key)
        if prev is not None and prev != dst_key:
            return False
        q_map[q_key] = dst_key
    return any(len(set(q_map.values())) >= 2 for q_map in by_non_q.values())


def _find_queried_e_ports(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    e_comps_all: Sequence[str],
    queried_d_ports: Sequence[str],
    timeout_ms: int,
) -> list[str]:
    """Identify E-ports in V_{E|Gamma} semantically dependent on V_{Q, D}."""
    ctx = co_d.ctx
    v_e_sub = _e_subnetwork_ports(co_e, e_comps_all)
    if not v_e_sub:
        v_e_sub = list(co_e.port_order)
    q_d_set = set(queried_d_ports)
    non_q_d = [p for p in co_d.port_order if p not in q_d_set]
    pi_map = {pm.target_port: pm for pm in transport.pi}
    fast_sensitive: list[str] = []
    need_z3: list[str] = []
    for w in v_e_sub:
        pm = pi_map[w]
        eff_src = pm.expr_map.free_vars() if pm.expr_map is not None else set(pm.source_ports)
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
    pi1, pi_def1 = compile_port_map_for_env(co_d, co_e, transport, z1_env, target_ports_e=v_e_sub)
    pi2, pi_def2 = compile_port_map_for_env(co_d, co_e, transport, z2_env, target_ports_e=v_e_sub)

    fix_non_q = _z3_and(
        ctx, [_exprs_eq(ctx, z1_env[p], z2_env[p]) for p in non_q_d]
    )
    sensitive: list[str] = []
    syntactic: list[str] = []
    for w in v_e_sub:
        if w in fast_sensitive_set:
            sensitive.append(w)
            syntactic.append(w)
            continue
        pm = pi_map[w]
        eff_src = pm.expr_map.free_vars() if pm.expr_map is not None else set(pm.source_ports)
        if not (eff_src & q_d_set):
            continue
        syntactic.append(w)
        s = z3.Solver(ctx=ctx)
        s.set("timeout", max(1, int(timeout_ms)))
        s.add(dom1, dom2, pi_def1, pi_def2, fix_non_q)
        s.add(z3.Not(_exprs_eq(ctx, pi1[w], pi2[w])))
        if s.check() == z3.sat:
            sensitive.append(w)

    if sensitive:
        return sensitive
    if syntactic:
        return syntactic
    # Final fallback: check raw source_ports declared on PortMapEntry.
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
            return feat_list, flt, {}
        obs_vars = [v for pid in query.obs_ports for v in env[pid]]
        return obs_vars + feat_list, z3.BoolVal(True, ctx=ctx), {}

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
        goal_ok = co_d.compile_expr(query.goal_pred, allowed_ports=set(co_d.port_order), env=env, require_bool=True)
        return [act_eq, ctx_eq, goal_ok], z3.And(act_eq, ctx_eq), {}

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

    # For queries conditioned on obs == obs_value (QId) or state == query_state (QRule) or (QPurposeAR),
    # pi must allow distinguishing whether the conditioning predicate holds AND distinguishing answers when it holds.
    if (isinstance(query, QId) and query.obs_value is not None) or (
        isinstance(query, QRule) and query.query_state is not None
    ):
        psi_diff = z3.Or(flt1 != flt2, z3.And(flt1, flt2, z3.Not(_exprs_eq(ctx, obs1, obs2))))
    else:
        psi_diff = z3.Not(_exprs_eq(ctx, obs1, obs2))
        if isinstance(query, QProd) and query.partition_map is not None:
            psi_diff = z3.And(flt1, flt2, psi_diff)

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


def _compare_pair_query_answers(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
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
    pi_def_b: z3.BoolRef,
    f2_certified: bool,
) -> tuple[bool | None, QueryPushforwardCounterexample | None]:
    """Compare Ans_p(a, b) vs induced Ans_{E|Gamma}(tau(a), sigma(b)) on a single pair."""
    ctx = co_d.ctx
    call_timeout = max(1, int(caps.per_call_timeout_ms))
    q_d_ports = _queried_d_ports(co_d, query)

    if isinstance(query, QRule):
        sol_d_base = co_d.sol_formula(a, b, comp_subset=[query.rule_comp], env=z_d_env)
        lam_map = {am.model_comp: set(am.target_comps) for am in transport.lam}
        e_eval_comps = [
            k for k in e_comps_all if query.rule_comp in lam_map.get(k, set())
        ] or list(e_comps_all)
    else:
        sol_d_base = co_d.sol_formula(a, b, env=z_d_env)
        e_eval_comps = list(e_comps_all)
    sol_d = z3.And(d_dom_a, sol_d_base)

    # E|Gamma bridge env: (y in Sol_{E|Gamma}(ta, sb)) linked to z_b in X_D via pi(z_b) == y.
    sol_e_y = _z3_and(
        ctx,
        [e_dom_y] + [co_e.compile_component_rel(k, ta, sb, env=y_e_env) for k in e_eval_comps],
    )
    bridge = _z3_and(
        ctx, [d_dom_b, pi_def_b] + [_exprs_eq(ctx, y_e_env[w], pi_b[w]) for w in v_e_sub]
    )

    obs_d, flt_d, lbls = _compile_query_psi(co_d, query, z_d_env)
    obs_b, flt_b, _ = _compile_query_psi(co_d, query, z_b_env)

    # Ensure every y in Sol_{E|Gamma}(ta, sb) has a preimage under pi in X_D (when not already F2-certified).
    if v_e_sub and not f2_certified:
        pi_src_ports = sorted(
            {sp for pm in transport.pi if pm.target_port in v_e_sub for sp in pm.source_ports}
        )
        z_sub_vars = [v for pid in pi_src_ports for v in z_b_env[pid]]
        d_sub_dom = (
            co_d.all_domain_constraints(env_override=z_b_env, port_subset=pi_src_ports)
            if pi_src_ports
            else z3.BoolVal(True, ctx=ctx)
        )
        bridge_sub = _z3_and(
            ctx, [d_sub_dom, pi_def_b] + [_exprs_eq(ctx, y_e_env[w], pi_b[w]) for w in v_e_sub]
        )
        s_unmap = z3.Solver(ctx=ctx)
        s_unmap.set("timeout", call_timeout)
        s_unmap.set("mbqi", True)
        s_unmap.add(sol_e_y)
        if z_sub_vars:
            s_unmap.add(z3.ForAll(z_sub_vars, z3.Not(bridge_sub)))
        else:
            s_unmap.add(z3.Not(bridge_sub))
        res_unmap = s_unmap.check()
        if res_unmap == z3.unknown:
            return None, None
        if res_unmap == z3.sat:
            m_u = s_unmap.model()
            y_vals = [
                f"{w}={co_e.decode_port_val(m_u, w, env=y_e_env).model_dump(mode='json')}"
                for w in v_e_sub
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
        obs_d2, flt_d2, _ = _compile_query_psi(co_d, query, z_d2)
        sol_d2 = co_d.sol_formula(a, b, env=z_d2)
        s_d = z3.Solver(ctx=ctx)
        s_d.set("timeout", call_timeout)
        s_d.add(sol_d, flt_d, d_dom_2, sol_d2, flt_d2)
        if query.obs_value is None:
            o_vars_1 = [v for pid in query.obs_ports for v in z_d_env[pid]]
            o_vars_2 = [v for pid in query.obs_ports for v in z_d2[pid]]
            s_d.add(_exprs_eq(ctx, o_vars_1, o_vars_2))
            f1_e = co_d.compile_expr(query.feature_expr, allowed_ports=set(co_d.port_order), env=z_d_env, require_bool=False)
            f2_e = co_d.compile_expr(query.feature_expr, allowed_ports=set(co_d.port_order), env=z_d2, require_bool=False)
            l1 = f1_e if isinstance(f1_e, list) else [f1_e]
            l2 = f2_e if isinstance(f2_e, list) else [f2_e]
            s_d.add(z3.Not(_exprs_eq(ctx, l1, l2)))
        else:
            s_d.add(z3.Not(_exprs_eq(ctx, obs_d, obs_d2)))
        rd = s_d.check()
        if rd == z3.unknown:
            return None, None
        id_d = (rd == z3.unsat)

        y_e2, _, e_dom_y2 = co_e.make_fresh_port_env("__qa_ye2", port_ids=v_e_sub)
        z_b2, _, d_dom_b2 = co_d.make_fresh_port_env("__qa_zb2")
        pi_b2, pi_def_b2 = compile_port_map_for_env(co_d, co_e, transport, z_b2, target_ports_e=v_e_sub)
        sol_e2 = _z3_and(
            ctx,
            [e_dom_y2] + [co_e.compile_component_rel(k, ta, sb, env=y_e2) for k in e_comps_all],
        )
        bridge2 = _z3_and(
            ctx, [d_dom_b2, pi_def_b2] + [_exprs_eq(ctx, y_e2[w], pi_b2[w]) for w in v_e_sub]
        )
        obs_b2, flt_b2, _ = _compile_query_psi(co_d, query, z_b2)

        s_e = z3.Solver(ctx=ctx)
        s_e.set("timeout", call_timeout)
        s_e.add(sol_e_y, bridge, flt_b, sol_e2, bridge2, flt_b2)
        if query.obs_value is None:
            ob_1 = [v for pid in query.obs_ports for v in z_b_env[pid]]
            ob_2 = [v for pid in query.obs_ports for v in z_b2[pid]]
            s_e.add(_exprs_eq(ctx, ob_1, ob_2))
            fb1 = co_d.compile_expr(query.feature_expr, allowed_ports=set(co_d.port_order), env=z_b_env, require_bool=False)
            fb2 = co_d.compile_expr(query.feature_expr, allowed_ports=set(co_d.port_order), env=z_b2, require_bool=False)
            lb1 = fb1 if isinstance(fb1, list) else [fb1]
            lb2 = fb2 if isinstance(fb2, list) else [fb2]
            s_e.add(z3.Not(_exprs_eq(ctx, lb1, lb2)))
        else:
            s_e.add(z3.Not(_exprs_eq(ctx, obs_b, obs_b2)))
        re = s_e.check()
        if re == z3.unknown:
            return None, None
        id_e = (re == z3.unsat)
        return _check_boolean_pair(id_d, id_e, "identified_bool")

    if isinstance(query, QObs):
        def _eval_obs(phi: z3.BoolRef, env: dict[str, list[z3.ExprRef]]) -> tuple[bool, ...] | None:
            sp = co_d.compile_expr(query.start_pred, allowed_ports=set(co_d.port_order), env=env, require_bool=True)
            gp = co_d.compile_expr(query.goal_pred, allowed_ports=set(co_d.port_order), env=env, require_bool=True)
            checks = [z3.And(phi, sp), z3.And(phi, gp)]
            if query.invariant_expr is not None:
                ip = co_d.compile_expr(query.invariant_expr, allowed_ports=set(co_d.port_order), env=env, require_bool=True)
                checks.extend([z3.And(phi, sp, z3.Not(ip)), z3.And(phi, ip, gp)])
            out: list[bool] = []
            for cond in checks:
                sv = z3.Solver(ctx=ctx)
                sv.set("timeout", call_timeout)
                sv.add(cond)
                rk = sv.check()
                if rk == z3.unknown:
                    return None
                out.append(rk == z3.sat)
            return tuple(out)

        ans_d_t = _eval_obs(sol_d, z_d_env)
        ans_e_t = _eval_obs(z3.And(sol_e_y, bridge), z_b_env)
        if ans_d_t is None or ans_e_t is None:
            return None, None
        return _check_boolean_pair(ans_d_t == ans_e_t, True, f"QObs({ans_d_t} vs {ans_e_t})")

    if isinstance(query, QPurposeAR):
        def _eval_ar(phi: z3.BoolRef, env: dict[str, list[z3.ExprRef]]) -> bool | None:
            act_eq = co_d.eq_port_val(env[query.action_port], query.action_val, query.action_port)
            ctx_eq = co_d.eq_port_val(env[query.context_port], query.context_val, query.context_port)
            goal_ok = co_d.compile_expr(query.goal_pred, allowed_ports=set(co_d.port_order), env=env, require_bool=True)
            s1 = z3.Solver(ctx=ctx)
            s1.set("timeout", call_timeout)
            s1.add(phi, act_eq, ctx_eq)
            r1 = s1.check()
            if r1 == z3.unknown:
                return None
            if r1 != z3.sat:
                return False
            s2 = z3.Solver(ctx=ctx)
            s2.set("timeout", call_timeout)
            s2.add(phi, act_eq, ctx_eq, z3.Not(goal_ok))
            r2 = s2.check()
            if r2 == z3.unknown:
                return None
            return r2 == z3.unsat

        ad = _eval_ar(sol_d, z_d_env)
        ae = _eval_ar(z3.And(sol_e_y, bridge), z_b_env)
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
        while len(seen_dst_blocks) < qf_cap:
            r_src = s_src.check()
            if r_src == z3.unknown:
                return None, None
            if r_src != z3.sat:
                exhausted_d = True
                break
            m_d = s_src.model()
            vals_d = [m_d.eval(ex, model_completion=True) for ex in obs_d]
            match_dst = [ob == val for ob, val in zip(obs_b, vals_d)]
            r_dst = s_dst.check(*match_dst)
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
    y_vars = [v for w in v_e_sub for v in y_e_env[w]]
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


def check_query_fidelity(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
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
    active_mode = cfs_semantics_mode if cfs_semantics_mode is not None else cand.cfs_semantics_mode
    active_indices = indices if indices is not None else _default_indices()
    co_d, co_e = ensure_shared_context(co_d, co_e)

    e_comps_all = _e_active_components(
        cand.active_gamma, cand.subnetwork_background, cand.assembly_background
    )
    v_e_sub = _e_subnetwork_ports(co_e, e_comps_all)
    if not v_e_sub:
        v_e_sub = list(co_e.port_order)

    pairs_list = list(dict.fromkeys(question.contract_pairs))
    tau_map = {m.src_edit: m.dst_edit for m in cand.transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in cand.transport.sigma}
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

    q_d_ports = _queried_d_ports(co_d, question.query)
    v_q_e = _find_queried_e_ports(
        co_d, co_e, cand.transport, e_comps_all, q_d_ports, active_caps.per_call_timeout_ms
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
        active_caps,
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
    t0_fact = time.perf_counter()
    fac_ok, fac_cex = _check_query_factorization(
        co_d,
        co_e,
        cand.transport,
        e_comps_all,
        v_q_e,
        question.query,
        active_mode,
        active_caps.per_call_timeout_ms,
    )
    if fac_ok is None:
        return _make_verdict(
            claim_name,
            "timeout",
            active_indices,
            active_mode,
            summary,
            TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage="query_factorization",
                elapsed_ms=(time.perf_counter() - t0_fact) * 1000.0,
                limit_ms=float(active_caps.per_call_timeout_ms),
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

    if _f2_certified and active_mode == "strengthened_v1" and (
        (isinstance(question.query, QProd) and question.query.partition_map is None)
        or (isinstance(question.query, QId) and question.query.mode in ("fibre", "feature_set"))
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

    # 3. Contract-wide answer equality (A).
    z_d_env, _, d_dom_a = co_d.make_fresh_port_env("__qa_zd")
    y_e_env, _, e_dom_y = co_e.make_fresh_port_env("__qa_ye", port_ids=v_e_sub)
    z_b_env, _, d_dom_b = co_d.make_fresh_port_env("__qa_zb")
    pi_b, pi_def_b = compile_port_map_for_env(
        co_d, co_e, cand.transport, z_b_env, target_ports_e=v_e_sub
    )
    for a, b in pairs_list:
        ta, sb = tau_map[a], sig_map[b]
        t0_p = time.perf_counter()
        ok_a, cex_a = _compare_pair_query_answers(
            co_d,
            co_e,
            cand.transport,
            e_comps_all,
            v_e_sub,
            question.query,
            a,
            b,
            ta,
            sb,
            active_caps,
            z_d_env,
            d_dom_a,
            y_e_env,
            e_dom_y,
            z_b_env,
            d_dom_b,
            pi_b,
            pi_def_b,
            _f2_certified,
        )
        if ok_a is None:
            return _make_verdict(
                claim_name,
                "timeout",
                active_indices,
                active_mode,
                summary,
                TimeoutDiagnostic(
                    kind="timeout_diagnostic",
                    stage="query_answer_equality",
                    elapsed_ms=(time.perf_counter() - t0_p) * 1000.0,
                    limit_ms=float(active_caps.per_call_timeout_ms),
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

    return _make_verdict(
        claim_name,
        "certified",
        active_indices,
        active_mode,
        summary,
        None,
        {"a_passed": True, "factorizes": True, "queried_e_ports": v_q_e},
    )


def compute_qrange(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    active_gamma: Sequence[str],
    contract_pairs: Sequence[tuple[str, str]],
    queries: dict[str, QueryAST] | Sequence[tuple[str, QueryAST]],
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
    b0 = baseline_boundary if baseline_boundary is not None else contract_pairs[0][1]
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

    items = list(queries.items()) if isinstance(queries, dict) else list(queries)
    qrange_ids: list[str] = []
    entries: dict[str, QRangeEntry] = {}

    for qid, q_ast in items:
        respect_kind, _ = infer_respect(q_ast, co_d, list(contract_pairs))
        q_ir = QuestionIR(
            question_id=qid,
            org_handle="qrange_org",
            baseline_boundary=b0,
            contract_pairs=list(contract_pairs),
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
    call_timeout = max(1, int(caps.per_call_timeout_ms))
    u_ports = list(dict.fromkeys(ports))
    vars1 = [v for pid in u_ports for v in env1[pid]]
    vars2 = [v for pid in u_ports for v in env2[pid]]
    if not vars1:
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

    has_real = any(z3.is_real(v) for v in vars1)
    qf_cap = min(caps.max_qf_proj_enum, 4) if (caps.max_qf_proj_enum > 0 and has_real) else caps.max_qf_proj_enum

    exhausted1 = False
    if qf_cap > 0:
        s1 = z3.Solver(ctx=ctx)
        s1.set("timeout", call_timeout)
        s1.add(phi1)
        s2 = z3.Solver(ctx=ctx)
        s2.set("timeout", call_timeout)
        s2.add(phi2)
        blocks2: list[z3.BoolRef] = []
        while len(blocks2) < qf_cap:
            r1 = s1.check()
            if r1 == z3.unknown:
                return None
            if r1 != z3.sat:
                exhausted1 = True
                break
            m1 = s1.model()
            vals = [m1.eval(v, model_completion=True) for v in vars1]
            eq2 = [v2 == val for v2, val in zip(vars2, vals)]
            r2 = s2.check(*eq2)
            if r2 == z3.unknown:
                return None
            if r2 != z3.sat:
                return False
            blocks2.append(_z3_and(ctx, eq2))
            s1.add(z3.Not(_z3_and(ctx, [v1 == val for v1, val in zip(vars1, vals)])))
        if exhausted1:
            if blocks2:
                s2.add(*[z3.Not(b) for b in blocks2])
            r_b = s2.check()
            if r_b == z3.unknown:
                return None
            return r_b == z3.unsat

    # Symbolic ForAll fallback.
    if env1 is env2:
        fb_env, _, _ = co.make_fresh_port_env("__nc_fb")
        vars2_cmp = [v for pid in u_ports for v in fb_env[pid]]
        subs_fb = [(ov, nv) for pid in env1 for ov, nv in zip(env1[pid], fb_env[pid])]
        phi2_cmp = z3.substitute(phi2, subs_fb) if subs_fb else phi2
        env2_cmp = fb_env
    else:
        vars2_cmp = vars2
        phi2_cmp = phi2
        env2_cmp = env2

    all_v1 = [v for pid in env1 for v in env1[pid]]
    all_v2 = [v for pid in env2_cmp for v in env2_cmp[pid]]
    eq_p = _exprs_eq(ctx, vars1, vars2_cmp)

    sf = z3.Solver(ctx=ctx)
    sf.set("timeout", call_timeout)
    sf.set("mbqi", True)
    sf.add(phi1)
    sf.add(z3.ForAll(all_v2, z3.Implies(phi2_cmp, z3.Not(eq_p))))
    rf = sf.check()
    if rf == z3.unknown:
        return None
    if rf == z3.sat:
        return False

    sb = z3.Solver(ctx=ctx)
    sb.set("timeout", call_timeout)
    sb.set("mbqi", True)
    sb.add(phi2_cmp)
    sb.add(z3.ForAll(all_v1, z3.Implies(phi1, z3.Not(eq_p))))
    rb = sb.check()
    if rb == z3.unknown:
        return None
    return rb == z3.unsat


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
) -> bool | None:
    """Return True iff proj_{port_id}(Sol_{E|Gamma}(ta, sb)) takes >= 2 values across (a,b) in C."""
    ctx = co_e.ctx
    call_timeout = max(1, int(caps.per_call_timeout_ms))

    # Check if any single pair already admits two distinct values on port_id, or any two pairs differ.
    sample_val_clauses: list[z3.ExprRef] | None = None
    for a, b in pairs_list:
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
                if s_cmp.check() == z3.sat:
                    return True
        s.add(z3.Not(_z3_and(ctx, [v == val for v, val in zip(env1[port_id], vals1)])))
        r2 = s.check()
        if r2 == z3.unknown:
            return None
        if r2 == z3.sat:
            return True
    return False


def eval_noncircular(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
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
    active_mode = cfs_semantics_mode if cfs_semantics_mode is not None else cand.cfs_semantics_mode
    active_indices = indices if indices is not None else _default_indices()
    co_d, co_e = ensure_shared_context(co_d, co_e)
    ctx = co_e.ctx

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
    summary = f"candidate_id={cand.candidate_id}, mode={active_mode}"

    q_d_ports = _queried_d_ports(co_d, question.query)
    q_d_set = set(q_d_ports)
    v_q_e = _find_queried_e_ports(
        co_d, co_e, cand.transport, e_comps_all, q_d_ports, active_caps.per_call_timeout_ms
    )
    v_q_e_set = set(v_q_e)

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
    if not factors:
        factors.append(([], [], []))

    # Lazily allocate reusable environments for E projection checks (after NC-1 / NC-2a fast checks).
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
            _nc_envs = (co_e.port_vars, dom_sub, co_e.port_vars, dom_sub, co_e.port_vars)
        return _nc_envs

    _sol_e_cache: dict[tuple[int, str, str], z3.BoolRef] = {}

    def _sol_e(env: dict[str, list[z3.ExprRef]], dom: z3.BoolRef, ta: str, sb: str) -> z3.BoolRef:
        key = (id(env), ta, sb)
        cached = _sol_e_cache.get(key)
        if cached is None:
            rel_env = None if env is co_e.port_vars else env
            cached = _z3_and(
                ctx,
                [dom] + [co_e.compile_component_rel(k, ta, sb, env=rel_env) for k in e_comps_all],
            )
            _sol_e_cache[key] = cached
        return cached

    id_d = co_d.org.identity_edit
    id_e = co_e.org.identity_edit
    b0 = question.baseline_boundary
    tau_1 = tau_map[id_d]
    sig_b0 = sig_map[b0]

    def _run_nc_pp() -> VerdictEnvelope:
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
            env1, dom1, env2, dom2, env_k = _get_nc_envs()
            sol_e_base = _sol_e(env1, dom1, tau_1, sig_b0)
            clamping_comps: list[str] = []
            for k in gamma_q_i:
                k_ports = sorted(set(co_e.comps[k].footprint) | set(v_q_i))
                env_k_arg = None if env_k is co_e.port_vars else env_k
                sol_k_dom = co_e.all_domain_constraints(env_override=env_k_arg, port_subset=k_ports)
                sol_k = z3.And(sol_k_dom, co_e.compile_component_rel(k, tau_1, sig_b0, env=env_k_arg))
                eq_k = _nc_proj_sol_equal(co_e, v_q_i, sol_k, sol_e_base, env_k, env1, active_caps)
                if eq_k is None:
                    return _make_verdict(
                        claim_name,
                        "timeout",
                        active_indices,
                        active_mode,
                        summary,
                        TimeoutDiagnostic(
                            kind="timeout_diagnostic",
                            stage="nc_clamp_check",
                            elapsed_ms=0.0,
                            limit_ms=float(active_caps.per_call_timeout_ms),
                            partial_subset_checked=[k],
                        ),
                        {"noncircular": None},
                    )
                if eq_k:
                    clamping_comps.append(k)

            v_aux_i = sorted(set(ports_net_i) - set(v_q_i))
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
                        reason=f"Query factor {v_q_i} ({gamma_q_i}) has no non-queried auxiliary/upstream ports.",
                    ),
                    {"noncircular": False, "failed_clause": "NC-2b", "clamping_comps": clamping_comps},
                )

            # Check via Z3 that at least one port p in V_{aux, i} varies across C in Sol_{E|Gamma}.
            aux_varies = False
            for p_aux in v_aux_i:
                pv = _nc_port_varies_across_c(
                    co_e, p_aux, e_comps_all, pairs_list, tau_map, sig_map, active_caps, env1, dom1, _sol_e
                )
                if pv is None:
                    return _make_verdict(
                        claim_name,
                        "timeout",
                        active_indices,
                        active_mode,
                        summary,
                        TimeoutDiagnostic(
                            kind="timeout_diagnostic",
                            stage="nc_aux_variation",
                            elapsed_ms=0.0,
                            limit_ms=float(active_caps.per_call_timeout_ms),
                            partial_subset_checked=[p_aux],
                        ),
                        {"noncircular": None},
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
                            "remain constant across all contract pairs in C."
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
                if _edit_sets_any_port(co_d.edits[a].edit_tag) & q_d_set:
                    continue
                ta, t1, sb = tau_map[a], tau_map[id_d], sig_map[b]
                ps_e = _edit_sets_any_port(co_e.edits[ta].edit_tag)
                if ps_e & v_q_i_set:
                    continue

                env1, dom1, env2, dom2, _ = _get_nc_envs()
                sol_ab = _sol_e(env1, dom1, ta, sb)
                sol_1b = _sol_e(env2, dom2, t1, sb)
                eq_ans = _nc_proj_sol_equal(co_e, v_q_i, sol_ab, sol_1b, env1, env2, active_caps)
                if eq_ans is None:
                    return _make_verdict(
                        claim_name,
                        "timeout",
                        active_indices,
                        active_mode,
                        summary,
                        TimeoutDiagnostic(
                            kind="timeout_diagnostic",
                            stage="nc_variation_check",
                            elapsed_ms=0.0,
                            limit_ms=float(active_caps.per_call_timeout_ms),
                            partial_subset_checked=[f"{a},{b}"],
                        ),
                        {"noncircular": None},
                    )
                if eq_ans:
                    continue

                repl_q = set(co_e.edits[ta].repl) & set(gamma_q_i)
                touches_non_q_port = bool(ps_e - v_q_i_set)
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
                            f"clamping component(s) {clamping_comps}."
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

    def _run_nc_pp_finite() -> VerdictEnvelope | None:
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
            gamma_q_i = sorted(set(comp_net_i) & gamma_set)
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

            sol_e_base_q = _fin_proj(e_comps_all, v_e_sub, v_q_i, tau_1, sig_b0)
            if sol_e_base_q is None:
                return None
            clamping_comps: list[str] = []
            for k in gamma_q_i:
                k_ports = sorted(set(co_e.comps[k].footprint) | set(v_q_i))
                sol_k_q = _fin_proj([k], k_ports, v_q_i, tau_1, sig_b0)
                if sol_k_q is None:
                    return None
                if sol_k_q == sol_e_base_q:
                    clamping_comps.append(k)

            v_aux_i = sorted(set(ports_net_i) - set(v_q_i))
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
                        reason=f"Query factor {v_q_i} ({gamma_q_i}) has no non-queried auxiliary/upstream ports.",
                    ),
                    {"noncircular": False, "failed_clause": "NC-2b", "clamping_comps": clamping_comps},
                )

            aux_varies = False
            for p_aux in v_aux_i:
                vals_seen: set[Any] = set()
                for a, b in pairs_list:
                    ps_set = _fin_proj(e_comps_all, v_e_sub, [p_aux], tau_map[a], sig_map[b])
                    if ps_set is None:
                        return None
                    vals_seen.update(ps_set)
                    if len(vals_seen) >= 2:
                        aux_varies = True
                        break
                if aux_varies:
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
                            "remain constant across all contract pairs in C."
                        ),
                    ),
                    {"noncircular": False, "failed_clause": "NC-2b", "clamping_comps": clamping_comps},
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
                            clamping_comps=clamping_comps,
                            reason=(
                                f"Upstream intervention {a!r} maps under tau to queried-only "
                                f"component replacement {sorted(e_repl_net)} without mediating "
                                "through any non-queried component."
                            ),
                        ),
                        {"noncircular": False, "failed_clause": "NC-2b", "clamping_comps": clamping_comps},
                    )

            clamping_set = set(clamping_comps)
            has_non_clamp_variation = False
            has_nc3_witness = False

            for a, b in pairs_list:
                if a == id_d or (id_d, b) not in pair_set:
                    continue
                if _edit_sets_any_port(co_d.edits[a].edit_tag) & q_d_set:
                    continue
                ta, t1, sb = tau_map[a], tau_map[id_d], sig_map[b]
                ps_e = _edit_sets_any_port(co_e.edits[ta].edit_tag)
                if ps_e & v_q_i_set:
                    continue

                sol_ab_q = _fin_proj(e_comps_all, v_e_sub, v_q_i, ta, sb)
                sol_1b_q = _fin_proj(e_comps_all, v_e_sub, v_q_i, t1, sb)
                if sol_ab_q is None or sol_1b_q is None:
                    return None
                if sol_ab_q == sol_1b_q:
                    continue

                repl_q = set(co_e.edits[ta].repl) & set(gamma_q_i)
                touches_non_q_port = bool(ps_e - v_q_i_set)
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
                            f"clamping component(s) {clamping_comps}."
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

    if can_use_finite_single_org(co_e, active_caps):
        if active_mode == "strengthened_v1":
            res_nc_fin = _run_nc_pp_finite()
            if res_nc_fin is not None:
                return res_nc_fin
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
            fin_fallback = False
            block_witness_fin = False
            gamma_set_all = set(gamma_list)
            for a, b in pairs_list:
                if a == id_d or (id_d, b) not in pair_set:
                    continue
                if _edit_sets_any_port(co_d.edits[a].edit_tag) & q_d_set:
                    continue
                ta, t1, sb = tau_map[a], tau_map[id_d], sig_map[b]
                if not (set(co_e.edits[ta].repl) & gamma_set_all):
                    continue
                if _edit_sets_any_port(co_e.edits[ta].edit_tag) & v_q_e_set:
                    continue
                sol_ab_all = _fin_proj(e_comps_all, v_e_sub, v_q_e, ta, sb)
                sol_1b_all = _fin_proj(e_comps_all, v_e_sub, v_q_e, t1, sb)
                if sol_ab_all is None or sol_1b_all is None:
                    fin_fallback = True
                    break
                if sol_ab_all != sol_1b_all:
                    block_witness_fin = True
                    break
            if not fin_fallback:
                if not block_witness_fin:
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
                ncpp_fin = _run_nc_pp_finite()
                if ncpp_fin is not None:
                    warnings_fin: list[str] = []
                    if ncpp_fin.status == "refuted":
                        warnings_fin.append(
                            "BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK"
                        )
                    return _make_verdict(
                        claim_name,
                        "certified",
                        active_indices,
                        active_mode,
                        summary,
                        None,
                        {"noncircular": True, "warnings": warnings_fin},
                    )

    if active_mode == "strengthened_v1":
        return _run_nc_pp()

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
        if _edit_sets_any_port(co_d.edits[a].edit_tag) & q_d_set:
            continue
        ta, t1, sb = tau_map[a], tau_map[id_d], sig_map[b]
        if not (set(co_e.edits[ta].repl) & gamma_set_all):
            continue
        if _edit_sets_any_port(co_e.edits[ta].edit_tag) & v_q_e_set:
            continue
        env1, dom1, env2, dom2, _ = _get_nc_envs()
        sol_ab = _sol_e(env1, dom1, ta, sb)
        sol_1b = _sol_e(env2, dom2, t1, sb)
        eq_ans = _nc_proj_sol_equal(co_e, v_q_e, sol_ab, sol_1b, env1, env2, active_caps)
        if eq_ans is None:
            return _make_verdict(
                claim_name,
                "timeout",
                active_indices,
                active_mode,
                summary,
                TimeoutDiagnostic(
                    kind="timeout_diagnostic",
                    stage="nc_baseline_block",
                    elapsed_ms=0.0,
                    limit_ms=float(active_caps.per_call_timeout_ms),
                    partial_subset_checked=[f"{a},{b}"],
                ),
                {"noncircular": None},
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

    ncpp_res = _run_nc_pp()
    warnings: list[str] = []
    if ncpp_res.status == "refuted":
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


def eval_nonvacuous(
    co_d: CompiledOrg,
    co_e: CompiledOrg | None,
    question: QuestionIR,
    cand: CandidateAccountIR | None = None,
    ledger: ScopeAndNormalLedger | None = None,
    new_ledger_entry: ScopeLedgerEntry | None = None,
    *,
    require_scope_exclusions: bool = True,
    relabelling_edits: Iterable[str] = (),
    caps: KernelResourceCaps | None = None,
    indices: DeclaredIndices | None = None,
    claim_name: str = "eval_nonvacuous",
) -> VerdictEnvelope:
    """Verify NonVacuous: baseline Sol_D(1, b0) != empty, pre-failure scope exclusions, non-relabel."""
    active_caps = caps if caps is not None else KernelResourceCaps()
    active_mode = cand.cfs_semantics_mode if cand is not None else question.cfs_semantics_mode
    active_indices = indices if indices is not None else _default_indices()
    ctx = co_d.ctx

    id_d = co_d.org.identity_edit
    b0 = question.baseline_boundary
    pairs_list = list(dict.fromkeys(question.contract_pairs))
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

    # 2. Sol_D(1, b0) != empty.
    sol_b0_fin = (
        finite_sol_subnetwork(co_d, list(co_d.comps.keys()), list(co_d.port_order), id_d, b0)
        if can_use_finite_single_org(co_d, active_caps)
        else None
    )
    if sol_b0_fin is not None:
        res_b0 = z3.sat if sol_b0_fin else z3.unsat
    else:
        s_b0 = z3.Solver(ctx=ctx)
        s_b0.set("timeout", max(1, int(active_caps.per_call_timeout_ms)))
        s_b0.add(co_d.sol_formula(id_d, b0))
        res_b0 = s_b0.check()
    if res_b0 == z3.unknown:
        return _make_verdict(
            claim_name,
            "timeout",
            active_indices,
            active_mode,
            summary,
            TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage="nv_baseline_sol",
                elapsed_ms=0.0,
                limit_ms=float(active_caps.per_call_timeout_ms),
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

    return _make_verdict(
        claim_name,
        "certified",
        active_indices,
        active_mode,
        summary,
        None,
        {"nonvacuous": True},
    )


def check_account(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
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
    active_mode = cfs_semantics_mode if cfs_semantics_mode is not None else cand.cfs_semantics_mode
    active_indices = indices if indices is not None else _default_indices()
    co_d, co_e = ensure_shared_context(co_d, co_e)

    v_f1 = verify_f1_portfolio(
        co_d=co_d,
        co_e=co_e,
        transport=cand.transport,
        active_gamma=cand.active_gamma,
        contract_pairs=question.contract_pairs,
        subnetwork_background=cand.subnetwork_background,
        cfs_semantics_mode=active_mode,
        caps=active_caps,
        indices=active_indices,
    )
    if v_f1.status == "timeout":
        return v_f1

    f1_covers_f2 = False
    if (
        v_f1.status == "certified"
        and not cand.subnetwork_background
        and not cand.assembly_background
    ):
        f1_det = json.loads(v_f1.details_json)
        clusters_f1 = f1_det.get("clusters", [])
        lam_comps = {
            j
            for am in cand.transport.lam
            if am.model_comp in set(cand.active_gamma)
            for j in am.target_comps
        }
        v_gamma = _e_subnetwork_ports(co_e, cand.active_gamma)
        v_gamma_set = set(v_gamma)
        lam_ports = sorted(
            {p for j in co_d.comps for p in co_d.comps[j].footprint}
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

    v_f2 = check_f2_and_tau(
        co_d=co_d,
        co_e=co_e,
        transport=cand.transport,
        active_gamma=cand.active_gamma,
        contract_pairs=question.contract_pairs,
        subnetwork_background=cand.subnetwork_background,
        assembly_background=cand.assembly_background,
        cfs_semantics_mode=active_mode,
        caps=active_caps,
        indices=active_indices,
        _f1_certified_whole_target=f1_covers_f2,
    )
    if v_f2.status == "timeout":
        return v_f2

    v_a = check_query_fidelity(
        co_d=co_d,
        co_e=co_e,
        question=question,
        cand=cand,
        cfs_semantics_mode=active_mode,
        caps=active_caps,
        indices=active_indices,
        enforce_respect=enforce_respect,
        _f2_certified=(v_f2.status == "certified"),
    )
    if v_a.status == "timeout":
        return v_a

    v_nc = eval_noncircular(
        co_d=co_d,
        co_e=co_e,
        question=question,
        cand=cand,
        cfs_semantics_mode=active_mode,
        caps=active_caps,
        indices=active_indices,
    )
    if v_nc.status == "timeout":
        return v_nc

    v_nv = eval_nonvacuous(
        co_d=co_d,
        co_e=co_e,
        question=question,
        cand=cand,
        ledger=ledger,
        new_ledger_entry=new_ledger_entry,
        require_scope_exclusions=require_scope_exclusions,
        relabelling_edits=relabelling_edits,
        caps=active_caps,
        indices=active_indices,
    )
    if v_nv.status == "timeout":
        return v_nv

    d_f1 = json.loads(v_f1.details_json)
    d_f2 = json.loads(v_f2.details_json)
    d_a = json.loads(v_a.details_json)
    d_nc = json.loads(v_nc.details_json)
    d_nv = json.loads(v_nv.details_json)

    exp_ok = bool(d_f1.get("exposure_complete", v_f1.status == "certified"))
    f1_ok = (v_f1.status == "certified") and bool(d_f1.get("f1_passed", True))
    f2_ok = v_f2.status == "certified"
    a_ok = v_a.status == "certified"
    nc_ok = v_nc.status == "certified"
    nv_ok = v_nv.status == "certified"
    acc_ok = exp_ok and f1_ok and f2_ok and a_ok and nc_ok and nv_ok

    warnings: list[str] = list(d_nc.get("warnings", []))
    first_cex: CounterexamplePayload | None = None
    for sub_v in (v_f1, v_f2, v_a, v_nc, v_nv):
        if sub_v.status == "refuted" and sub_v.counterexample is not None:
            first_cex = sub_v.counterexample
            break

    details: dict[str, Any] = {
        "Account": acc_ok,
        "ExposureComplete": exp_ok,
        "F1": f1_ok,
        "F2": f2_ok,
        "A": a_ok,
        "NonCircular": nc_ok,
        "NonVacuous": nv_ok,
        "warnings": warnings,
        "nc_failed_clause": d_nc.get("failed_clause"),
        "nv_defect_kind": d_nv.get("defect_kind"),
    }
    return _make_verdict(
        claim_name,
        "certified" if acc_ok else "refuted",
        active_indices,
        active_mode,
        f"candidate_id={cand.candidate_id}, question_id={question.question_id}",
        None if acc_ok else first_cex,
        details,
    )


__all__ = [
    "QRangeEntry",
    "QRangeResult",
    "check_f2_and_tau",
    "check_query_fidelity",
    "compute_qrange",
    "eval_noncircular",
    "eval_nonvacuous",
    "check_account",
]
