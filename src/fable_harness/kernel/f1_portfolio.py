"""4-stage hybrid (F1) portfolio verifier, cluster factorization, and minimal CEX shrinker."""

from __future__ import annotations

import itertools
import json
import time
import weakref
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any, Literal

import z3

from fable_harness.ir.base import SemanticsMode
from fable_harness.ir.errors import CFSIRError, FragmentViolationError
from fable_harness.ir.expr_dag import ExprBinOp, FlatExprNode
from fable_harness.ir.organization import ExtRel, SMTRel
from fable_harness.ir.primitives import DeclaredIndices
from fable_harness.ir.sorts import (
    BoolSort,
    EnumSort,
    FiniteSetSort,
    IntRangeSort,
    IntSort,
    RealSort,
    ScalarSortUnion,
    TupleSort,
)
from fable_harness.ir.transport import PortMapEntry, TransportIR
from fable_harness.ir.verdicts import (
    ExposureDefect,
    F1Counterexample,
    GivenDependency,
    PortValueBinding,
    TimeoutDiagnostic,
    VerdictEnvelope,
)
from fable_harness.kernel.algebra_checks import check_exposure_completeness
from fable_harness.kernel.finite_eval import (
    can_use_finite_table_eval,
    try_finite_f1_single_subset,
    try_finite_verify_f1_portfolio,
)
from fable_harness.kernel.z3_compiler import CompiledOrg, _z3_and, _z3_or


@dataclass(frozen=True)
class KernelResourceCaps:
    """Normative verification kernel timeouts and exact-check bounds (Spec 03 §7.3)."""

    per_call_timeout_ms: int = 3000
    per_loop_timeout_ms: int = 5000
    clingo_solve_timeout_ms: int = 5000
    max_gamma_for_exact_support: int = 12
    max_qf_proj_enum: int = 64
    max_finite_forall_universe: int = 64
    max_k_fast_arity: int = 4
    max_k_fast_dom: int = 5
    random_relabelling_trials: int = 100


DomainKind = Literal["finite", "lra", "lia_nra"]


def ensure_shared_context(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
) -> tuple[CompiledOrg, CompiledOrg]:
    """Ensure co_d and co_e share one z3.Context for cross-organization checks."""
    if co_d.ctx is co_e.ctx:
        return co_d, co_e
    cache: dict[int, tuple[weakref.ref[CompiledOrg], CompiledOrg, CompiledOrg]] | None = getattr(
        co_d, "_shared_ctx_cache", None
    )
    if cache is None:
        cache = {}
        setattr(co_d, "_shared_ctx_cache", cache)
    entry = cache.get(id(co_e))
    if entry is not None and entry[0]() is co_e:
        return entry[1], entry[2]
    co_e_s = CompiledOrg(
        co_e.org,
        ctx=co_d.ctx,
        reparameterizations=co_e.reparameterizations,
        var_prefix=f"__e_{id(co_e)}__",
    )
    cache[id(co_e)] = (weakref.ref(co_e), co_d, co_e_s)
    return co_d, co_e_s


def _port_vars_eq(
    ctx: z3.Context,
    lhs: list[z3.ExprRef],
    rhs: list[z3.ExprRef],
) -> z3.BoolRef:
    return _z3_and(ctx, [lv == rv for lv, rv in zip(lhs, rhs)])


def compile_port_map_with_defs(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    z_env: dict[str, list[z3.ExprRef]],
    target_ports_e: Sequence[str] | None = None,
) -> tuple[dict[str, list[z3.ExprRef]], dict[str, z3.BoolRef]]:
    """Compile pi_w(z) Z3 expressions and per-port definedness formulas without eval()."""
    if co_d.ctx is not co_e.ctx:
        raise CFSIRError("compile_port_map_with_defs requires co_d and co_e to share a z3.Context.")
    ctx = co_d.ctx
    pi_map = {pm.target_port: pm for pm in transport.pi}
    target_list = co_e.port_order if target_ports_e is None else list(dict.fromkeys(target_ports_e))

    pi_exprs: dict[str, list[z3.ExprRef]] = {}
    pi_def_map: dict[str, z3.BoolRef] = {}

    for w in target_list:
        if w not in co_e.ports:
            raise CFSIRError(f"Unknown target port {w!r} in model organization.", port_id=w)
        if w not in pi_map:
            raise CFSIRError(f"Port {w!r} is missing from transport.pi.", port_id=w)
        pm: PortMapEntry = pi_map[w]
        target_sort = co_e.ports[w].sort
        target_tag = co_e._port_sort_to_tag(target_sort)
        field_sorts = co_e._port_field_sorts[w]

        expr_fallback: list[z3.ExprRef] | None = None
        if pm.expr_map is not None:
            raw_compiled = co_d.compile_expr(
                pm.expr_map,
                set(pm.source_ports),
                env=z_env,
                require_bool=False,
                expected_sort_tag=target_tag,
            )
            raw_list = list(raw_compiled) if isinstance(target_sort, TupleSort) else [raw_compiled]
            if len(raw_list) != len(field_sorts):
                raise FragmentViolationError(
                    f"PortMapEntry {w!r} expr_map arity {len(raw_list)} != {len(field_sorts)}.",
                    port_id=w,
                )
            norm_list: list[z3.ExprRef] = []
            for fi, (ex, fs, tv) in enumerate(zip(raw_list, field_sorts, co_e.port_vars[w])):
                if isinstance(fs, RealSort) and z3.is_int(ex):
                    ex = z3.ToReal(ex)
                if ex.sort() != tv.sort():
                    raise FragmentViolationError(
                        f"PortMapEntry {w!r} field {fi} sort {ex.sort()} != target {tv.sort()}.",
                        port_id=w,
                    )
                norm_list.append(ex)
            expr_fallback = norm_list

        if pm.value_map is not None:
            seen_keys: dict[tuple[str, ...], str] = {}
            dedup_entries: list[tuple[z3.BoolRef, list[z3.ExprRef]]] = []
            for src_vals, dst_val in pm.value_map:
                src_key = tuple(gv.model_dump_json() for gv in src_vals)
                dst_json = dst_val.model_dump_json()
                prev = seen_keys.get(src_key)
                if prev is not None and prev != dst_json:
                    raise CFSIRError(
                        f"PortMapEntry {w!r} value_map maps source tuple to conflicting outputs.",
                        port_id=w,
                    )
                if prev is not None:
                    continue
                seen_keys[src_key] = dst_json
                cond_clauses = [
                    co_d.eq_port_val(z_env[sp], gv, sp)
                    for sp, gv in zip(pm.source_ports, src_vals)
                ]
                cond = _z3_and(ctx, cond_clauses)
                if isinstance(target_sort, TupleSort):
                    dst_items = dst_val.items  # type: ignore[union-attr]
                    dst_z3 = [
                        co_e.val_to_z3(it, w, field_idx=fi)
                        for fi, it in enumerate(dst_items)
                    ]
                else:
                    dst_z3 = [co_e.val_to_z3(dst_val, w)]
                dedup_entries.append((cond, dst_z3))

            if not dedup_entries:
                if expr_fallback is not None:
                    pi_def_map[w] = z3.BoolVal(True, ctx=ctx)
                    pi_exprs[w] = expr_fallback
                else:
                    pi_def_map[w] = z3.BoolVal(False, ctx=ctx)
                    pi_exprs[w] = list(co_e.port_vars[w])
            else:
                conds = [c for c, _ in dedup_entries]
                if expr_fallback is not None:
                    pi_def_map[w] = z3.BoolVal(True, ctx=ctx)
                    cur_vec = list(expr_fallback)
                else:
                    pi_def_map[w] = _z3_or(ctx, conds)
                    cur_vec = list(dedup_entries[-1][1])
                start_idx = len(dedup_entries) - 1 if expr_fallback is not None else len(dedup_entries) - 2
                for idx in range(start_idx, -1, -1):
                    c_i, vec_i = dedup_entries[idx]
                    cur_vec = [
                        z3.If(c_i, vi, cur_f) for vi, cur_f in zip(vec_i, cur_vec)
                    ]
                pi_exprs[w] = cur_vec
        else:
            assert expr_fallback is not None
            pi_def_map[w] = z3.BoolVal(True, ctx=ctx)
            pi_exprs[w] = expr_fallback

    return pi_exprs, pi_def_map


def compile_port_map_for_env(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    z_env: dict[str, list[z3.ExprRef]],
    target_ports_e: Sequence[str] | None = None,
) -> tuple[dict[str, list[z3.ExprRef]], z3.BoolRef]:
    """Compile pi_w(z) Z3 expressions for selected (or all) ports of E without eval()."""
    target_list = co_e.port_order if target_ports_e is None else list(dict.fromkeys(target_ports_e))
    pi_exprs, pi_def_map = compile_port_map_with_defs(
        co_d, co_e, transport, z_env, target_ports_e=target_list
    )
    return pi_exprs, _z3_and(co_d.ctx, [pi_def_map[w] for w in target_list])


def connected_clusters_gamma(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    active_gamma: Sequence[str],
    subnetwork_background: Sequence[str] = (),
) -> list[list[str]]:
    """Partition active_gamma by E-ports, anchors, anchor ports, and subnetwork_background."""
    gamma_list = list(active_gamma)
    lam_map = {am.model_comp: set(am.target_comps) for am in transport.lam}

    # Connected components of subnetwork_background by shared E-ports.
    sub_bg_list = list(subnetwork_background)
    sub_bg_adj: dict[str, set[str]] = {b: set() for b in sub_bg_list}
    for i, b1 in enumerate(sub_bg_list):
        fp1 = set(co_e.comps[b1].footprint)
        for b2 in sub_bg_list[i + 1 :]:
            if fp1 & set(co_e.comps[b2].footprint):
                sub_bg_adj[b1].add(b2)
                sub_bg_adj[b2].add(b1)

    sub_bg_groups: list[set[str]] = []
    seen_bg: set[str] = set()
    for b in sub_bg_list:
        if b in seen_bg:
            continue
        grp_ports: set[str] = set()
        stack = [b]
        seen_bg.add(b)
        while stack:
            cur = stack.pop()
            grp_ports.update(co_e.comps[cur].footprint)
            for nxt in sub_bg_adj[cur]:
                if nxt not in seen_bg:
                    seen_bg.add(nxt)
                    stack.append(nxt)
        sub_bg_groups.append(grp_ports)

    vp_map = {k: set(co_e.comps[k].footprint) for k in gamma_list}
    anc_map = {k: lam_map.get(k, set()) for k in gamma_list}
    ap_map = {
        k: {pid for j in anc_map[k] for pid in co_d.comps[j].footprint}
        for k in gamma_list
    }
    bg_group_hits = {
        k: {gi for gi, grp_ports in enumerate(sub_bg_groups) if vp_map[k] & grp_ports}
        for k in gamma_list
    }

    adj: dict[str, set[str]] = {k: set() for k in gamma_list}
    for i, k1 in enumerate(gamma_list):
        for k2 in gamma_list[i + 1 :]:
            if (
                (vp_map[k1] & vp_map[k2])
                or (anc_map[k1] & anc_map[k2])
                or (ap_map[k1] & ap_map[k2])
                or (bg_group_hits[k1] & bg_group_hits[k2])
            ):
                adj[k1].add(k2)
                adj[k2].add(k1)

    seen: set[str] = set()
    clusters: list[list[str]] = []
    for k in sorted(gamma_list):
        if k in seen:
            continue
        comp: list[str] = []
        stack = [k]
        seen.add(k)
        while stack:
            cur = stack.pop()
            comp.append(cur)
            for nxt in adj[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        clusters.append(sorted(comp))

    clusters.sort(key=lambda c: c[0])
    return clusters


def _expr_dag_is_nonlinear(dag: Any) -> bool:
    """Detect whether an ExprDAG uses variable * variable multiplication."""
    degs: list[int] = []

    def _body_nonlinear(nodes: Sequence[FlatExprNode | Any]) -> bool:
        bdegs: list[int] = []
        for bn in nodes:
            if bn.kind == "var":
                bdegs.append(1)
            elif bn.kind == "const":
                bdegs.append(0)
            elif bn.kind == "unop":
                bdegs.append(bdegs[bn.arg] if bn.op == "neg" else 0)
            elif bn.kind == "binop":
                if bn.op == "mul":
                    d = bdegs[bn.left] + bdegs[bn.right]
                    if d >= 2:
                        return True
                    bdegs.append(d)
                elif bn.op in ("add", "sub"):
                    bdegs.append(max(bdegs[bn.left], bdegs[bn.right]))
                else:
                    bdegs.append(0)
            elif bn.kind == "ite":
                bdegs.append(max(bdegs[bn.then_idx], bdegs[bn.else_idx]))
            elif bn.kind == "tuple_proj":
                bdegs.append(bdegs[bn.tuple_idx])
            else:
                bdegs.append(0)
        return False

    for node in dag.nodes:
        if node.kind == "var":
            degs.append(1)
        elif node.kind == "const":
            degs.append(0)
        elif node.kind == "unop":
            degs.append(degs[node.arg] if node.op == "neg" else 0)
        elif node.kind == "binop":
            assert isinstance(node, ExprBinOp)
            if node.op == "mul":
                d = degs[node.left] + degs[node.right]
                if d >= 2:
                    return True
                degs.append(d)
            elif node.op in ("add", "sub"):
                degs.append(max(degs[node.left], degs[node.right]))
            else:
                degs.append(0)
        elif node.kind == "ite":
            degs.append(max(degs[node.then_idx], degs[node.else_idx]))
        elif node.kind == "tuple_proj":
            degs.append(degs[node.tuple_idx])
        elif node.kind == "finite_forall":
            if _body_nonlinear(node.body_nodes):
                return True
            degs.append(0)
        else:
            degs.append(0)
    return False


def classify_f1_domain(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    cluster: Sequence[str],
    subnetwork_background: Sequence[str],
    edit_a: str,
    bnd_b: str,
    tau_a: str,
    sig_b: str,
) -> DomainKind:
    """Classify a cluster at (a, b) into 'finite', 'lra', or 'lia_nra'."""
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}
    sub_bg_active = _intersecting_subnetwork_bg(co_e, cluster, subnetwork_background)

    lam_j = sorted({j for k in cluster for j in lam_map.get(k, [])})
    v_cluster = sorted({w for k in cluster for w in co_e.comps[k].footprint})
    v_e_all = sorted(
        set(v_cluster)
        | {w for bc in sub_bg_active for w in co_e.comps[bc].footprint}
    )
    lam_ports = sorted(
        {p for j in lam_j for p in co_d.comps[j].footprint}
        | {sp for w in v_cluster if w in pi_map for sp in pi_map[w].source_ports}
    )

    sorts_seen: list[ScalarSortUnion] = []
    for pid in lam_ports:
        sorts_seen.extend(co_d._port_field_sorts[pid])
    for w in v_e_all:
        sorts_seen.extend(co_e._port_field_sorts[w])

    if all(isinstance(s, (BoolSort, EnumSort, IntRangeSort, FiniteSetSort)) for s in sorts_seen):
        return "finite"

    has_real = any(isinstance(s, RealSort) for s in sorts_seen)
    has_other_non_lra = any(
        isinstance(s, (IntSort, IntRangeSort, FiniteSetSort, EnumSort)) for s in sorts_seen
    )
    if has_real and not has_other_non_lra:
        for j in lam_j:
            spec = co_d.get_effective_rel_spec(j, edit_a, bnd_b)
            if isinstance(spec, SMTRel) and (
                spec.fragment == "QF_NRA" or _expr_dag_is_nonlinear(spec.expr)
            ):
                return "lia_nra"
        for k in list(cluster) + sub_bg_active:
            spec = co_e.get_effective_rel_spec(k, tau_a, sig_b)
            if isinstance(spec, SMTRel) and (
                spec.fragment == "QF_NRA" or _expr_dag_is_nonlinear(spec.expr)
            ):
                return "lia_nra"
        for w in v_cluster:
            pm = pi_map.get(w)
            if pm is not None and pm.expr_map is not None and _expr_dag_is_nonlinear(pm.expr_map):
                return "lia_nra"
        return "lra"

    return "lia_nra"


def _intersecting_subnetwork_bg(
    co_e: CompiledOrg,
    subset: Sequence[str],
    subnetwork_background: Sequence[str],
) -> list[str]:
    """Return subnetwork_background components transitively connected to V_subset."""
    if not subnetwork_background:
        return []
    sub_bg_set = list(subnetwork_background)
    active_ports: set[str] = {w for k in subset for w in co_e.comps[k].footprint}
    selected: list[str] = []
    changed = True
    while changed:
        changed = False
        for bc in sub_bg_set:
            if bc in selected:
                continue
            fp = set(co_e.comps[bc].footprint)
            if fp & active_ports:
                selected.append(bc)
                active_ports.update(fp)
                changed = True
    return selected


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


def _default_indices(contract_id: str = "f1_contract") -> DeclaredIndices:
    return DeclaredIndices(
        grain_l="declared_default",
        boundary_beta="declared_default",
        continuity_omega="declared_default",
        contract_id=contract_id,
        standard_or_metric=None,
    )


def _check_f1_single_subset_compiled(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    subset: Sequence[str],
    subnetwork_background: Sequence[str],
    edit_a: str,
    bnd_b: str,
    tau_a: str,
    sig_b: str,
    cfs_semantics_mode: SemanticsMode,
    domain_kind: DomainKind,
    timeout_ms: int,
    skip_forward: bool,
    shared_z_env: dict[str, list[z3.ExprRef]],
    shared_y_env: dict[str, list[z3.ExprRef]],
    shared_pi_exprs: dict[str, list[z3.ExprRef]],
    shared_pi_def_map: dict[str, z3.BoolRef],
) -> tuple[bool | None, str, F1Counterexample | None]:
    """Execute exact (F1) forward + backward checks on a single subset U."""
    ctx = co_d.ctx
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}

    lam_j = sorted({j for k in subset for j in lam_map.get(k, [])})
    if not lam_j:
        return (
            False,
            "empty_anchor",
            F1Counterexample(
                kind="f1_counterexample",
                subset_U=list(subset),
                raw_subset=list(subset),
                edit_id=edit_a,
                boundary_id=bnd_b,
                direction="empty_anchor",
                y_witness=[],
                z_witness=None,
            ),
        )

    v_u = sorted({w for k in subset for w in co_e.comps[k].footprint})
    v_u_set = set(v_u)
    lam_ports = sorted(
        {p for j in lam_j for p in co_d.comps[j].footprint}
        | {sp for w in v_u if w in pi_map for sp in pi_map[w].source_ports}
    )

    inc_bg = (cfs_semantics_mode == "strengthened_v1") or (len(subset) > 1)
    bg_comps = _intersecting_subnetwork_bg(co_e, subset, subnetwork_background) if inc_bg else []
    v_bg_all = sorted(v_u_set | {w for bc in bg_comps for w in co_e.comps[bc].footprint})
    v_bg_ext = sorted(set(v_bg_all) - v_u_set)
    u_pi_def = _z3_and(ctx, [shared_pi_def_map[w] for w in v_u])

    d_dom = co_d.all_domain_constraints(env_override=shared_z_env, port_subset=lam_ports)
    d_rels = [co_d.compile_component_rel(j, edit_a, bnd_b, env=shared_z_env) for j in lam_j]
    sol_d_lam = _z3_and(ctx, [d_dom] + d_rels)

    # 1. Forward check: exists z in Sol_lam(U): pi_U(z) not in Sol_{E|U}(tau(a), sigma(b)).
    if not skip_forward:
        img_env: dict[str, list[z3.ExprRef]] = {w: shared_pi_exprs[w] for w in v_u}
        ext_env, ext_vars, ext_dom = co_e.make_fresh_port_env("__f1fwd_ext", port_ids=v_bg_ext)
        for w in v_bg_ext:
            img_env[w] = ext_env[w]

        e_img_dom = co_e.all_domain_constraints(env_override=img_env, port_subset=v_u)
        e_img_rels = [co_e.compile_component_rel(k, tau_a, sig_b, env=img_env) for k in subset]
        e_img_bg = [co_e.compile_component_rel(bc, tau_a, sig_b, env=img_env) for bc in bg_comps]
        e_img_all = _z3_and(ctx, [u_pi_def, e_img_dom] + e_img_rels + e_img_bg)

        sf = z3.Solver(ctx=ctx)
        sf.set("timeout", max(1, int(timeout_ms)))
        sf.add(sol_d_lam)
        if ext_vars:
            sf.set("mbqi", True)
            sf.add(z3.ForAll(ext_vars, z3.Implies(ext_dom, z3.Not(e_img_all))))
        else:
            sf.add(z3.Not(e_img_all))
        res_f = sf.check()
        if res_f == z3.unknown:
            return None, "timeout_forward", None
        if res_f == z3.sat:
            m = sf.model()
            z_wit = _decode_bindings(co_d, m, lam_ports, shared_z_env)
            y_wit = [
                PortValueBinding(
                    port_id=w,
                    value=co_e.decode_port_val(m, w, env=shared_pi_exprs),
                )
                for w in v_u
            ]
            return (
                False,
                "forward",
                F1Counterexample(
                    kind="f1_counterexample",
                    subset_U=list(subset),
                    raw_subset=list(subset),
                    edit_id=edit_a,
                    boundary_id=bnd_b,
                    direction="forward",
                    y_witness=y_wit,
                    z_witness=z_wit,
                ),
            )

    # 2. Backward liftability check.
    e_dom = co_e.all_domain_constraints(env_override=shared_y_env, port_subset=v_bg_all)
    e_rels = [co_e.compile_component_rel(k, tau_a, sig_b, env=shared_y_env) for k in subset]
    e_bg_rels = [co_e.compile_component_rel(bc, tau_a, sig_b, env=shared_y_env) for bc in bg_comps]
    sol_e_u = _z3_and(ctx, [e_dom] + e_rels + e_bg_rels)

    phi_eqs: list[z3.BoolRef] = [u_pi_def] + [
        _port_vars_eq(ctx, shared_y_env[w], shared_pi_exprs[w]) for w in v_u
    ]
    phi_match = _z3_and(ctx, phi_eqs)
    z_q = [v for pid in lam_ports for v in shared_z_env[pid]]

    if domain_kind == "lra" and z_q:
        g = z3.Goal(ctx=ctx)
        g.add(z3.Exists(z_q, _z3_and(ctx, [sol_d_lam, phi_match])))
        try:
            qe_res = z3.TryFor(z3.Tactic("qe", ctx=ctx), max(1, int(timeout_ms)))(g)
        except z3.Z3Exception:
            return None, "timeout_backward", None
        proj_formula = (
            _z3_or(
                ctx,
                [_z3_and(ctx, list(sg)) if len(sg) > 0 else z3.BoolVal(True, ctx=ctx) for sg in qe_res],
            )
            if len(qe_res) > 0
            else z3.BoolVal(False, ctx=ctx)
        )
        sb = z3.Solver(ctx=ctx)
        sb.set("timeout", max(1, int(timeout_ms)))
        sb.add(sol_e_u)
        sb.add(z3.Not(proj_formula))
        res_b = sb.check()
    else:
        sb = z3.Solver(ctx=ctx)
        sb.set("timeout", max(1, int(timeout_ms)))
        sb.set("mbqi", True)
        sb.add(sol_e_u)
        if z_q:
            sb.add(z3.ForAll(z_q, z3.Implies(sol_d_lam, z3.Not(phi_match))))
        else:
            sb.add(z3.Not(_z3_and(ctx, [sol_d_lam, phi_match])))
        res_b = sb.check()

    if res_b == z3.unknown:
        return None, "timeout_backward", None
    if res_b == z3.sat:
        m = sb.model()
        y_wit = _decode_bindings(co_e, m, v_u, shared_y_env)
        return (
            False,
            "backward",
            F1Counterexample(
                kind="f1_counterexample",
                subset_U=list(subset),
                raw_subset=list(subset),
                edit_id=edit_a,
                boundary_id=bnd_b,
                direction="backward",
                y_witness=y_wit,
                z_witness=None,
            ),
        )

    return True, "pass", None


def check_f1_single_subset(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    subset: Sequence[str],
    edit_a: str,
    bnd_b: str,
    tau_a: str,
    sig_b: str,
    subnetwork_background: Sequence[str] = (),
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
    timeout_ms: int = 3000,
    skip_forward: bool = False,
) -> tuple[bool | None, str, F1Counterexample | None]:
    """Verify exact (F1) forward + backward liftability on a single subset U."""
    co_d, co_e = ensure_shared_context(co_d, co_e)
    if timeout_ms >= 100 and can_use_finite_table_eval(
        co_d,
        co_e,
        transport,
        KernelResourceCaps(per_call_timeout_ms=timeout_ms, per_loop_timeout_ms=timeout_ms),
    ):
        res_fin = try_finite_f1_single_subset(
            co_d,
            co_e,
            transport,
            subset,
            subnetwork_background,
            edit_a,
            bnd_b,
            tau_a,
            sig_b,
            cfs_semantics_mode,
            skip_forward=skip_forward,
        )
        if res_fin is not None:
            return res_fin

    z_env, _, _ = co_d.make_fresh_port_env("__f1_z")
    y_env, _, _ = co_e.make_fresh_port_env("__f1_y")
    sub_ports = sorted({w for k in subset for w in co_e.comps[k].footprint})
    pi_exprs, pi_def_map = compile_port_map_with_defs(
        co_d, co_e, transport, z_env, target_ports_e=sub_ports
    )
    dkind = classify_f1_domain(
        co_d, co_e, transport, subset, subnetwork_background, edit_a, bnd_b, tau_a, sig_b
    )
    return _check_f1_single_subset_compiled(
        co_d=co_d,
        co_e=co_e,
        transport=transport,
        subset=subset,
        subnetwork_background=subnetwork_background,
        edit_a=edit_a,
        bnd_b=bnd_b,
        tau_a=tau_a,
        sig_b=sig_b,
        cfs_semantics_mode=cfs_semantics_mode,
        domain_kind=dkind,
        timeout_ms=timeout_ms,
        skip_forward=skip_forward,
        shared_z_env=z_env,
        shared_y_env=y_env,
        shared_pi_exprs=pi_exprs,
        shared_pi_def_map=pi_def_map,
    )


def extract_minimal_failing_subset(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    raw_subset: Sequence[str],
    edit_a: str,
    bnd_b: str,
    tau_a: str,
    sig_b: str,
    subnetwork_background: Sequence[str] = (),
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
    domain_kind: DomainKind | None = None,
    timeout_ms: int = 3000,
    shared_z_env: dict[str, list[z3.ExprRef]] | None = None,
    shared_y_env: dict[str, list[z3.ExprRef]] | None = None,
    shared_pi_exprs: dict[str, list[z3.ExprRef]] | None = None,
    shared_pi_def_map: dict[str, z3.BoolRef] | None = None,
) -> tuple[list[str], F1Counterexample | None, bool]:
    """Greedy + exact cardinality-minimal shrinking from a failing subset."""
    co_d, co_e = ensure_shared_context(co_d, co_e)
    z_env = shared_z_env if shared_z_env is not None else co_d.make_fresh_port_env("__f1s_z")[0]
    y_env = shared_y_env if shared_y_env is not None else co_e.make_fresh_port_env("__f1s_y")[0]
    if shared_pi_exprs is None or shared_pi_def_map is None:
        all_ports = sorted({w for k in raw_subset for w in co_e.comps[k].footprint})
        pi_exprs, pi_def_map = compile_port_map_with_defs(
            co_d, co_e, transport, z_env, target_ports_e=all_ports
        )
    else:
        pi_exprs, pi_def_map = shared_pi_exprs, shared_pi_def_map

    dkind = (
        domain_kind
        if domain_kind is not None
        else classify_f1_domain(
            co_d, co_e, transport, raw_subset, subnetwork_background, edit_a, bnd_b, tau_a, sig_b
        )
    )

    def _test(sub: Sequence[str]) -> tuple[bool | None, F1Counterexample | None]:
        ok, _, cex = _check_f1_single_subset_compiled(
            co_d=co_d,
            co_e=co_e,
            transport=transport,
            subset=sub,
            subnetwork_background=subnetwork_background,
            edit_a=edit_a,
            bnd_b=bnd_b,
            tau_a=tau_a,
            sig_b=sig_b,
            cfs_semantics_mode=cfs_semantics_mode,
            domain_kind=dkind,
            timeout_ms=timeout_ms,
            skip_forward=False,
            shared_z_env=z_env,
            shared_y_env=y_env,
            shared_pi_exprs=pi_exprs,
            shared_pi_def_map=pi_def_map,
        )
        return ok, cex

    best_cex: F1Counterexample | None = None
    cur = list(raw_subset)
    changed = True
    while changed and len(cur) > 1:
        changed = False
        for idx in range(len(cur)):
            trial = cur[:idx] + cur[idx + 1 :]
            ok, cex = _test(trial)
            if ok is None:
                return cur, best_cex, True
            if ok is False:
                cur = trial
                best_cex = cex
                changed = True
                break

    for size in range(1, len(cur)):
        for comb in itertools.combinations(raw_subset, size):
            ok, cex = _test(comb)
            if ok is None:
                return cur, best_cex, True
            if ok is False:
                final_cex = (
                    F1Counterexample(
                        kind="f1_counterexample",
                        subset_U=list(comb),
                        raw_subset=list(raw_subset),
                        edit_id=edit_a,
                        boundary_id=bnd_b,
                        direction=cex.direction,
                        y_witness=cex.y_witness,
                        z_witness=cex.z_witness,
                    )
                    if cex is not None
                    else None
                )
                return list(comb), final_cex, False

    if best_cex is None:
        ok, cex = _test(cur)
        if ok is None:
            return cur, None, True
        best_cex = cex
    if best_cex is not None:
        best_cex = F1Counterexample(
            kind="f1_counterexample",
            subset_U=list(cur),
            raw_subset=list(raw_subset),
            edit_id=edit_a,
            boundary_id=bnd_b,
            direction=best_cex.direction,
            y_witness=best_cex.y_witness,
            z_witness=best_cex.z_witness,
        )
    return cur, best_cex, False


def _stage1_folded_forward(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    active_gamma: Sequence[str],
    subnetwork_background: Sequence[str],
    edit_a: str,
    bnd_b: str,
    tau_a: str,
    sig_b: str,
    cfs_semantics_mode: SemanticsMode,
    timeout_ms: int,
    z_env: dict[str, list[z3.ExprRef]],
    pi_exprs: dict[str, list[z3.ExprRef]],
    pi_def_map: dict[str, z3.BoolRef],
) -> tuple[bool | None, list[str] | None, F1Counterexample | None]:
    """Single quantifier-free folded forward sweep over all subsets when safe to fold."""
    ctx = co_d.ctx
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}
    v_gamma = sorted({w for k in active_gamma for w in co_e.comps[k].footprint})
    v_bg_all = sorted(
        set(v_gamma) | {w for bc in subnetwork_background for w in co_e.comps[bc].footprint}
    )
    if set(v_bg_all) - set(v_gamma):
        # Partial background ports outside V_Gamma require per-subset existential projection.
        return True, None, None

    s = {k: z3.Bool(f"__f1s1_{k}", ctx=ctx) for k in active_gamma}
    sf = z3.Solver(ctx=ctx)
    sf.set("timeout", max(1, int(timeout_ms)))

    if cfs_semantics_mode == "strict_baseline" and subnetwork_background and len(active_gamma) >= 2:
        sf.add(z3.PbGe([(s[k], 1) for k in active_gamma], 2))
    else:
        sf.add(_z3_or(ctx, [s[k] for k in active_gamma]))

    lam_ports_all = sorted(
        {p for k in active_gamma for j in lam_map.get(k, []) for p in co_d.comps[j].footprint}
        | {sp for w in v_gamma if w in pi_map for sp in pi_map[w].source_ports}
    )
    sf.add(co_d.all_domain_constraints(env_override=z_env, port_subset=lam_ports_all))

    for k in active_gamma:
        j_cs = [
            co_d.compile_component_rel(j, edit_a, bnd_b, env=z_env)
            for j in lam_map.get(k, [])
        ]
        if j_cs:
            sf.add(z3.Implies(s[k], _z3_and(ctx, j_cs)))

    e_img_env = {w: pi_exprs[w] for w in v_gamma}
    bad_terms: list[z3.BoolRef] = []
    for w in v_gamma:
        w_active = _z3_or(ctx, [s[k] for k in active_gamma if w in co_e.comps[k].footprint])
        bad_terms.append(z3.And(w_active, z3.Not(pi_def_map[w])))
        bad_terms.append(z3.And(w_active, z3.Not(co_e.domain_constraint_for_port(w, var_override=e_img_env[w]))))
    for k in active_gamma:
        lk = co_e.compile_component_rel(k, tau_a, sig_b, env=e_img_env)
        bad_terms.append(z3.And(s[k], z3.Not(lk)))
    for bc in subnetwork_background:
        bc_ports = co_e.comps[bc].footprint
        if bc_ports:
            touch_lists = [
                [s[k] for k in active_gamma if w in co_e.comps[k].footprint]
                for w in bc_ports
            ]
            if all(touch_lists):
                bc_covered = _z3_and(ctx, [_z3_or(ctx, tl) for tl in touch_lists])
                lbg = co_e.compile_component_rel(bc, tau_a, sig_b, env=e_img_env)
                bad_terms.append(z3.And(bc_covered, z3.Not(lbg)))

    sf.add(_z3_or(ctx, bad_terms))
    res = sf.check()
    if res == z3.unknown:
        return None, None, None
    if res == z3.sat:
        m = sf.model()
        u_fail = [k for k in active_gamma if z3.is_true(m.eval(s[k], model_completion=True))]
        z_wit = _decode_bindings(co_d, m, lam_ports_all, z_env)
        y_wit = [
            PortValueBinding(port_id=w, value=co_e.decode_port_val(m, w, env=pi_exprs))
            for w in sorted({w for k in u_fail for w in co_e.comps[k].footprint})
        ]
        return (
            False,
            u_fail,
            F1Counterexample(
                kind="f1_counterexample",
                subset_U=u_fail,
                raw_subset=u_fail,
                edit_id=edit_a,
                boundary_id=bnd_b,
                direction="forward",
                y_witness=y_wit,
                z_witness=z_wit,
            ),
        )
    return True, None, None


def _stage4_finite_mbqi_cluster(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    cluster: Sequence[str],
    sub_bg_cluster: Sequence[str],
    edit_a: str,
    bnd_b: str,
    tau_a: str,
    sig_b: str,
    timeout_ms: int,
    z_env: dict[str, list[z3.ExprRef]],
    y_env: dict[str, list[z3.ExprRef]],
    pi_exprs: dict[str, list[z3.ExprRef]],
    pi_def_map: dict[str, z3.BoolRef],
) -> tuple[bool | None, list[str] | None, F1Counterexample | None]:
    """Selector-folded exists (s, y) forall z check for finite clusters |C_r| >= 3."""
    ctx = co_d.ctx
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}

    v_cluster = sorted({w for k in cluster for w in co_e.comps[k].footprint})
    v_all = sorted(set(v_cluster) | {w for bc in sub_bg_cluster for w in co_e.comps[bc].footprint})
    lam_ports = sorted(
        {p for k in cluster for j in lam_map.get(k, []) for p in co_d.comps[j].footprint}
        | {sp for w in v_cluster if w in pi_map for sp in pi_map[w].source_ports}
    )
    z_q = [v for pid in lam_ports for v in z_env[pid]]

    s = {k: z3.Bool(f"__f1s4_{k}", ctx=ctx) for k in cluster}
    sol = z3.Solver(ctx=ctx)
    sol.set("timeout", max(1, int(timeout_ms)))
    sol.set("mbqi", True)

    sol.add(z3.PbGe([(s[k], 1) for k in cluster], 3))
    sol.add(co_e.all_domain_constraints(env_override=y_env, port_subset=v_all))
    for k in cluster:
        lk = co_e.compile_component_rel(k, tau_a, sig_b, env=y_env)
        sol.add(z3.Implies(s[k], lk))
    for bc in sub_bg_cluster:
        bc_ports = set(co_e.comps[bc].footprint)
        bc_touch = [s[k] for k in cluster if set(co_e.comps[k].footprint) & bc_ports]
        if bc_touch:
            lbg = co_e.compile_component_rel(bc, tau_a, sig_b, env=y_env)
            sol.add(z3.Implies(_z3_or(ctx, bc_touch), lbg))

    ant_cs: list[z3.BoolRef] = [
        co_d.all_domain_constraints(env_override=z_env, port_subset=lam_ports)
    ]
    for k in cluster:
        j_cs = [co_d.compile_component_rel(j, edit_a, bnd_b, env=z_env) for j in lam_map.get(k, [])]
        if j_cs:
            ant_cs.append(z3.Implies(s[k], _z3_and(ctx, j_cs)))

    mismatch_cs: list[z3.BoolRef] = []
    for w in v_cluster:
        w_active = _z3_or(ctx, [s[k] for k in cluster if w in co_e.comps[k].footprint])
        eq_w = _port_vars_eq(ctx, y_env[w], pi_exprs[w])
        mismatch_cs.append(z3.And(w_active, z3.Or(z3.Not(pi_def_map[w]), z3.Not(eq_w))))

    if z_q:
        sol.add(z3.ForAll(z_q, z3.Implies(_z3_and(ctx, ant_cs), _z3_or(ctx, mismatch_cs))))
    else:
        sol.add(z3.Implies(_z3_and(ctx, ant_cs), _z3_or(ctx, mismatch_cs)))

    res = sol.check()
    if res == z3.unknown:
        return None, None, None
    if res == z3.sat:
        m = sol.model()
        u_raw = [k for k in cluster if z3.is_true(m.eval(s[k], model_completion=True))]
        v_raw = sorted({w for k in u_raw for w in co_e.comps[k].footprint})
        y_wit = _decode_bindings(co_e, m, v_raw, y_env)
        return (
            False,
            u_raw,
            F1Counterexample(
                kind="f1_counterexample",
                subset_U=u_raw,
                raw_subset=u_raw,
                edit_id=edit_a,
                boundary_id=bnd_b,
                direction="backward",
                y_witness=y_wit,
                z_witness=None,
            ),
        )
    return True, None, None


def _stage4_lra_cegar_cluster(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    cluster: Sequence[str],
    sub_bg_cluster: Sequence[str],
    edit_a: str,
    bnd_b: str,
    tau_a: str,
    sig_b: str,
    t0_loop: float,
    caps: KernelResourceCaps,
    y_env: dict[str, list[z3.ExprRef]],
) -> tuple[bool | None, list[str] | None, F1Counterexample | None]:
    """Maximal-Grow CEGAR + pure-conjunctive Tactic('qe') projection for QF_LRA |C_r| > 6."""
    ctx = co_d.ctx
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}
    v_cluster = sorted({w for k in cluster for w in co_e.comps[k].footprint})
    v_all = sorted(set(v_cluster) | {w for bc in sub_bg_cluster for w in co_e.comps[bc].footprint})

    s = {k: z3.Bool(f"__f1c_{k}", ctx=ctx) for k in cluster}
    outer = z3.Solver(ctx=ctx)
    outer.add(z3.PbGe([(s[k], 1) for k in cluster], 3))
    outer.add(co_e.all_domain_constraints(env_override=y_env, port_subset=v_all))
    for k in cluster:
        lk = co_e.compile_component_rel(k, tau_a, sig_b, env=y_env)
        outer.add(z3.Implies(s[k], lk))
    for bc in sub_bg_cluster:
        bc_ports = set(co_e.comps[bc].footprint)
        bc_touch = [s[k] for k in cluster if set(co_e.comps[k].footprint) & bc_ports]
        if bc_touch:
            lbg = co_e.compile_component_rel(bc, tau_a, sig_b, env=y_env)
            outer.add(z3.Implies(_z3_or(ctx, bc_touch), lbg))

    y_vars_flat = [v for w in v_cluster for v in y_env[w]]
    rel_k_cache = {k: co_e.compile_component_rel(k, tau_a, sig_b, env=y_env) for k in cluster}

    while True:
        elapsed_ms = (time.perf_counter() - t0_loop) * 1000.0
        if elapsed_ms >= caps.per_loop_timeout_ms:
            return None, None, None
        rem_ms = max(1, min(caps.per_call_timeout_ms, int(caps.per_loop_timeout_ms - elapsed_ms)))
        outer.set("timeout", rem_ms)
        res_out = outer.check()
        if res_out == z3.unknown:
            return None, None, None
        if res_out == z3.unsat:
            return True, None, None

        m_out = outer.model()
        u_star = [k for k in cluster if z3.is_true(m_out.eval(s[k], model_completion=True))]
        y_subs = [(v, m_out.eval(v, model_completion=True)) for v in y_vars_flat]

        if not sub_bg_cluster:
            u_grow = list(u_star)
            for k in cluster:
                if k not in u_grow:
                    chk = z3.Solver(ctx=ctx)
                    chk.set("timeout", rem_ms)
                    chk.add(z3.substitute(rel_k_cache[k], y_subs))
                    if chk.check() == z3.sat:
                        u_grow.append(k)
            u_star = u_grow

        lam_j = sorted({j for k in u_star for j in lam_map.get(k, [])})
        v_u = sorted({w for k in u_star for w in co_e.comps[k].footprint})
        z_in_env, _, _ = co_d.make_fresh_port_env("__f1cin")
        pi_in_exprs, pi_in_def = compile_port_map_for_env(
            co_d, co_e, transport, z_in_env, target_ports_e=v_u
        )
        lam_ports = sorted(
            {p for j in lam_j for p in co_d.comps[j].footprint}
            | {sp for w in v_u if w in pi_map for sp in pi_map[w].source_ports}
        )
        z_in_q = [v for pid in lam_ports for v in z_in_env[pid]]
        sol_d_in = _z3_and(
            ctx,
            [co_d.all_domain_constraints(env_override=z_in_env, port_subset=lam_ports)]
            + [co_d.compile_component_rel(j, edit_a, bnd_b, env=z_in_env) for j in lam_j],
        )
        inner = z3.Solver(ctx=ctx)
        inner.set("timeout", rem_ms)
        inner.add(sol_d_in)
        inner.add(pi_in_def)
        for w in v_u:
            for pi_f, val_f in zip(
                pi_in_exprs[w], [m_out.eval(v, model_completion=True) for v in y_env[w]]
            ):
                inner.add(pi_f == val_f)
        res_in = inner.check()
        if res_in == z3.unknown:
            return None, None, None
        if res_in == z3.unsat:
            y_wit = _decode_bindings(co_e, m_out, v_u, y_env)
            return (
                False,
                u_star,
                F1Counterexample(
                    kind="f1_counterexample",
                    subset_U=u_star,
                    raw_subset=u_star,
                    edit_id=edit_a,
                    boundary_id=bnd_b,
                    direction="backward",
                    y_witness=y_wit,
                    z_witness=None,
                ),
            )

        qe_cs: list[z3.BoolRef] = [sol_d_in, pi_in_def] + [
            _port_vars_eq(ctx, y_env[w], pi_in_exprs[w]) for w in v_u
        ]
        g = z3.Goal(ctx=ctx)
        if z_in_q:
            g.add(z3.Exists(z_in_q, _z3_and(ctx, qe_cs)))
        else:
            g.add(_z3_and(ctx, qe_cs))
        try:
            qe_res = z3.TryFor(z3.Tactic("qe", ctx=ctx), rem_ms)(g)
        except z3.Z3Exception:
            return None, None, None
        proj_poly = (
            _z3_or(
                ctx,
                [_z3_and(ctx, list(sg)) if len(sg) > 0 else z3.BoolVal(True, ctx=ctx) for sg in qe_res],
            )
            if len(qe_res) > 0
            else z3.BoolVal(False, ctx=ctx)
        )
        not_in_u = [s[k] for k in cluster if k not in u_star]
        outer.add(_z3_or(ctx, not_in_u + [z3.Not(proj_poly)]))


def verify_f1_portfolio(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    active_gamma: Sequence[str],
    contract_pairs: Sequence[tuple[str, str]],
    subnetwork_background: Sequence[str] = (),
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
    caps: KernelResourceCaps | None = None,
    indices: DeclaredIndices | None = None,
    claim_name: str = "verify_f1_portfolio",
) -> VerdictEnvelope:
    """Execute the 4-stage hybrid (F1) verification portfolio across all (a, b) in C."""
    active_caps = caps if caps is not None else KernelResourceCaps()
    active_indices = indices if indices is not None else _default_indices()
    gamma_list = list(active_gamma)
    sub_bg_list = list(subnetwork_background)
    pairs_list = list(dict.fromkeys(contract_pairs))

    co_d, co_e = ensure_shared_context(co_d, co_e)

    def _make_verdict(
        status: Literal["certified", "conditional_certified", "refuted", "unsettled", "timeout"],
        cex: ExposureDefect | F1Counterexample | TimeoutDiagnostic | None,
        details: dict[str, Any],
    ) -> VerdictEnvelope:
        return VerdictEnvelope(
            claim_name=claim_name,
            status=status,
            indices=active_indices,
            cfs_semantics_mode=cfs_semantics_mode,
            given=[
                GivenDependency(
                    source_kind="declared_input",
                    field_path="active_gamma",
                    summary=f"active_gamma={gamma_list}, subnetwork_background={sub_bg_list}",
                )
            ],
            unsettled_reasons=[],
            counterexample=cex,
            details_json=json.dumps(details, sort_keys=True),
        )

    exp_defect = check_exposure_completeness(
        co_d, co_e, transport, gamma_list, cfs_semantics_mode=cfs_semantics_mode
    )
    if exp_defect is not None:
        return _make_verdict(
            "refuted",
            exp_defect,
            {"exposure_complete": False, "f1_passed": False},
        )

    tau_map = {m.src_edit: m.dst_edit for m in transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in transport.sigma}
    for a, b in pairs_list:
        if a not in tau_map or b not in sig_map:
            raise CFSIRError(
                f"Transport {transport.transport_id!r} does not map contract pair ({a!r}, {b!r}).",
                edit_id=a,
                boundary_id=b,
            )

    clusters = connected_clusters_gamma(co_d, co_e, transport, gamma_list, sub_bg_list)
    v_gamma = sorted({w for k in gamma_list for w in co_e.comps[k].footprint})
    v_bg_all = sorted(
        set(v_gamma) | {w for bc in sub_bg_list for w in co_e.comps[bc].footprint}
    )
    has_ext_bg_ports = bool(set(v_bg_all) - set(v_gamma))
    fold_forward_valid = (not has_ext_bg_ports) and (len(sub_bg_list) == 0)

    checked_subsets = 0
    stages_used: list[str] = []
    res_fin_p = try_finite_verify_f1_portfolio(
        co_d,
        co_e,
        transport,
        gamma_list,
        sub_bg_list,
        pairs_list,
        tau_map,
        sig_map,
        clusters,
        cfs_semantics_mode,
        active_caps,
    )
    if res_fin_p is not None:
        ok_fin, cex_fin, details_fin = res_fin_p
        if ok_fin:
            return _make_verdict("certified", None, details_fin)
        return _make_verdict("refuted", cex_fin, details_fin)

    z_env, _, _ = co_d.make_fresh_port_env("__f1z")
    y_env, _, _ = co_e.make_fresh_port_env("__f1y")
    pi_exprs, pi_def_map = compile_port_map_with_defs(
        co_d, co_e, transport, z_env, target_ports_e=v_gamma
    )

    pairs_to_check = list(pairs_list)
    lam_map_fold = {am.model_comp: list(am.target_comps) for am in transport.lam}
    if (
        len(clusters) == 1
        and 1 <= len(gamma_list) <= 3
        and set(clusters[0]) == set(gamma_list)
        and v_gamma
        and pairs_list
        and fold_forward_valid
        and not (cfs_semantics_mode == "strict_baseline" and sub_bg_list)
        and active_caps.per_call_timeout_ms >= 100
        and active_caps.per_loop_timeout_ms >= 100
        and all(bool(lam_map_fold.get(k)) for k in gamma_list)
        and all(
            classify_f1_domain(
                co_d, co_e, transport, clusters[0], sub_bg_list, a, b, tau_map[a], sig_map[b]
            )
            == "finite"
            for a, b in pairs_list
        )
    ):
        ctx = co_d.ctx
        cluster_0 = clusters[0]
        pi_map_fold = {pm.target_port: pm for pm in transport.pi}
        lam_ports_fold = sorted(
            {p for k in cluster_0 for j in lam_map_fold[k] for p in co_d.comps[j].footprint}
            | {sp for w in v_gamma if w in pi_map_fold for sp in pi_map_fold[w].source_ports}
        )
        z_q_fold = [v for pid in lam_ports_fold for v in z_env[pid]]
        fold_rem = max(
            100, min(active_caps.per_call_timeout_ms, active_caps.per_loop_timeout_ms)
        )

        # Folded Forward over pairs_list x (nonempty U subseteq cluster_0).
        p_sel_f = [z3.Bool(f"__f1pf_{i}", ctx=ctx) for i in range(len(pairs_to_check))]
        s_f = {k: z3.Bool(f"__f1sf_{k}", ctx=ctx) for k in cluster_0}
        sf_fold = z3.Solver(ctx=ctx)
        sf_fold.set("timeout", fold_rem)
        sf_fold.add(z3.PbEq([(p, 1) for p in p_sel_f], 1))
        sf_fold.add(_z3_or(ctx, [s_f[k] for k in cluster_0]))
        sf_fold.add(co_d.all_domain_constraints(env_override=z_env, port_subset=lam_ports_fold))
        for k in cluster_0:
            for i, (a_i, b_i) in enumerate(pairs_to_check):
                j_cs = [
                    co_d.compile_component_rel(j, a_i, b_i, env=z_env) for j in lam_map_fold[k]
                ]
                sf_fold.add(z3.Implies(z3.And(p_sel_f[i], s_f[k]), _z3_and(ctx, j_cs)))
        e_img_fold = {w: pi_exprs[w] for w in v_gamma}
        bad_terms_f: list[z3.BoolRef] = []
        for w in v_gamma:
            w_act = _z3_or(ctx, [s_f[k] for k in cluster_0 if w in co_e.comps[k].footprint])
            bad_terms_f.append(z3.And(w_act, z3.Not(pi_def_map[w])))
            bad_terms_f.append(
                z3.And(
                    w_act,
                    z3.Not(co_e.domain_constraint_for_port(w, var_override=e_img_fold[w])),
                )
            )
        for i, (a_i, b_i) in enumerate(pairs_to_check):
            ta_i, sb_i = tau_map[a_i], sig_map[b_i]
            for k in cluster_0:
                lk = co_e.compile_component_rel(k, ta_i, sb_i, env=e_img_fold)
                bad_terms_f.append(z3.And(p_sel_f[i], s_f[k], z3.Not(lk)))
        sf_fold.add(_z3_or(ctx, bad_terms_f))
        res_ff = sf_fold.check()
        if res_ff == z3.sat:
            m_ff = sf_fold.model()
            fail_idx = next(
                (i for i, p in enumerate(p_sel_f) if z3.is_true(m_ff.eval(p, model_completion=True))),
                0,
            )
            pairs_to_check = pairs_to_check[fail_idx:] + pairs_to_check[:fail_idx]
        elif res_ff == z3.unsat:
            # Folded Backward MBQI over pairs_list x (nonempty U subseteq cluster_0).
            p_sel_b = [z3.Bool(f"__f1pb_{i}", ctx=ctx) for i in range(len(pairs_to_check))]
            s_b = {k: z3.Bool(f"__f1sb_{k}", ctx=ctx) for k in cluster_0}
            sb_fold = z3.Solver(ctx=ctx)
            sb_fold.set("timeout", fold_rem)
            sb_fold.set("mbqi", True)
            sb_fold.add(z3.PbEq([(p, 1) for p in p_sel_b], 1))
            sb_fold.add(_z3_or(ctx, [s_b[k] for k in cluster_0]))
            sb_fold.add(co_e.all_domain_constraints(env_override=y_env, port_subset=v_gamma))
            for i, (a_i, b_i) in enumerate(pairs_to_check):
                ta_i, sb_i = tau_map[a_i], sig_map[b_i]
                for k in cluster_0:
                    lk = co_e.compile_component_rel(k, ta_i, sb_i, env=y_env)
                    sb_fold.add(z3.Implies(z3.And(p_sel_b[i], s_b[k]), lk))
            ant_cs_b: list[z3.BoolRef] = [
                co_d.all_domain_constraints(env_override=z_env, port_subset=lam_ports_fold)
            ]
            for i, (a_i, b_i) in enumerate(pairs_to_check):
                for k in cluster_0:
                    j_cs = [
                        co_d.compile_component_rel(j, a_i, b_i, env=z_env) for j in lam_map_fold[k]
                    ]
                    ant_cs_b.append(z3.Implies(z3.And(p_sel_b[i], s_b[k]), _z3_and(ctx, j_cs)))
            mismatch_cs_b: list[z3.BoolRef] = []
            for w in v_gamma:
                w_act = _z3_or(ctx, [s_b[k] for k in cluster_0 if w in co_e.comps[k].footprint])
                eq_w = _port_vars_eq(ctx, y_env[w], pi_exprs[w])
                mismatch_cs_b.append(z3.And(w_act, z3.Or(z3.Not(pi_def_map[w]), z3.Not(eq_w))))
            if z_q_fold:
                sb_fold.add(
                    z3.ForAll(
                        z_q_fold,
                        z3.Implies(_z3_and(ctx, ant_cs_b), _z3_or(ctx, mismatch_cs_b)),
                    )
                )
            else:
                sb_fold.add(z3.Implies(_z3_and(ctx, ant_cs_b), _z3_or(ctx, mismatch_cs_b)))
            res_fb = sb_fold.check()
            if res_fb == z3.unsat:
                return _make_verdict(
                    "certified",
                    None,
                    {
                        "exposure_complete": True,
                        "f1_passed": True,
                        "clusters": clusters,
                        "subsets_checked": len(pairs_to_check) * ((1 << len(cluster_0)) - 1),
                        "stages_used": ["stage1_folded_pair_subset_mbqi"],
                    },
                )
            if res_fb == z3.sat:
                m_fb = sb_fold.model()
                fail_idx = next(
                    (
                        i
                        for i, p in enumerate(p_sel_b)
                        if z3.is_true(m_fb.eval(p, model_completion=True))
                    ),
                    0,
                )
                pairs_to_check = pairs_to_check[fail_idx:] + pairs_to_check[:fail_idx]

    for a, b in pairs_to_check:
        ta, sb = tau_map[a], sig_map[b]
        t0_pair = time.perf_counter()

        # Stage 1: Quantifier-free folded forward check (exact when sub_bg has no external ports).
        stage1_certified_fwd = False
        if not has_ext_bg_ports:
            stages_used.append("stage1_folded_forward")
            rem_s1 = max(1, min(active_caps.per_call_timeout_ms, active_caps.per_loop_timeout_ms))
            ok_fwd, u_fwd, fwd_cex = _stage1_folded_forward(
                co_d,
                co_e,
                transport,
                gamma_list,
                sub_bg_list,
                a,
                b,
                ta,
                sb,
                cfs_semantics_mode,
                rem_s1,
                z_env,
                pi_exprs,
                pi_def_map,
            )
            if ok_fwd is None:
                return _make_verdict(
                    "timeout",
                    TimeoutDiagnostic(
                        kind="timeout_diagnostic",
                        stage="f1_stage1_folded_forward",
                        elapsed_ms=(time.perf_counter() - t0_pair) * 1000.0,
                        limit_ms=float(rem_s1),
                        partial_subset_checked=gamma_list,
                    ),
                    {"subsets_checked": checked_subsets, "clusters": clusters},
                )
            if not ok_fwd:
                assert u_fwd is not None
                u_min, min_cex, timed_out = extract_minimal_failing_subset(
                    co_d,
                    co_e,
                    transport,
                    u_fwd,
                    a,
                    b,
                    ta,
                    sb,
                    subnetwork_background=sub_bg_list,
                    cfs_semantics_mode=cfs_semantics_mode,
                    timeout_ms=active_caps.per_call_timeout_ms,
                    shared_z_env=z_env,
                    shared_y_env=y_env,
                    shared_pi_exprs=pi_exprs,
                    shared_pi_def_map=pi_def_map,
                )
                if timed_out:
                    return _make_verdict(
                        "timeout",
                        TimeoutDiagnostic(
                            kind="timeout_diagnostic",
                            stage="f1_shrink_forward",
                            elapsed_ms=(time.perf_counter() - t0_pair) * 1000.0,
                            limit_ms=float(active_caps.per_loop_timeout_ms),
                            partial_subset_checked=u_min,
                        ),
                        {"subsets_checked": checked_subsets, "clusters": clusters},
                    )
                return _make_verdict(
                    "refuted",
                    min_cex if min_cex is not None else fwd_cex,
                    {"f1_passed": False, "minimal_subset": u_min, "clusters": clusters},
                )
            if fold_forward_valid and not (cfs_semantics_mode == "strict_baseline" and sub_bg_list):
                stage1_certified_fwd = True

        # Stage 2 & Stage 3: Per-cluster BFS sweep for |U_r| <= 2, then Stage 4 for |C_r| >= 3.
        stages_used.append("stage2_clusters")
        for cluster in clusters:
            dkind = classify_f1_domain(
                co_d, co_e, transport, cluster, sub_bg_list, a, b, ta, sb
            )
            sub_bg_cluster = _intersecting_subnetwork_bg(co_e, cluster, sub_bg_list)

            stages_used.append("stage3_bfs_le2")
            for sz in (1, 2):
                if sz > len(cluster):
                    continue
                for sub in itertools.combinations(cluster, sz):
                    elapsed_ms = (time.perf_counter() - t0_pair) * 1000.0
                    if elapsed_ms >= active_caps.per_loop_timeout_ms:
                        return _make_verdict(
                            "timeout",
                            TimeoutDiagnostic(
                                kind="timeout_diagnostic",
                                stage="f1_stage3_bfs_le2",
                                elapsed_ms=elapsed_ms,
                                limit_ms=float(active_caps.per_loop_timeout_ms),
                                partial_subset_checked=list(sub),
                            ),
                            {"subsets_checked": checked_subsets, "clusters": clusters},
                        )
                    checked_subsets += 1
                    rem_ms = max(
                        100,
                        min(
                            active_caps.per_call_timeout_ms,
                            int(active_caps.per_loop_timeout_ms - elapsed_ms),
                        ),
                    )
                    skip_fwd = stage1_certified_fwd and not (
                        cfs_semantics_mode == "strict_baseline" and sz == 1 and bool(sub_bg_list)
                    )
                    ok, _, cex = _check_f1_single_subset_compiled(
                        co_d=co_d,
                        co_e=co_e,
                        transport=transport,
                        subset=sub,
                        subnetwork_background=sub_bg_list,
                        edit_a=a,
                        bnd_b=b,
                        tau_a=ta,
                        sig_b=sb,
                        cfs_semantics_mode=cfs_semantics_mode,
                        domain_kind=dkind,
                        timeout_ms=rem_ms,
                        skip_forward=skip_fwd,
                        shared_z_env=z_env,
                        shared_y_env=y_env,
                        shared_pi_exprs=pi_exprs,
                        shared_pi_def_map=pi_def_map,
                    )
                    if ok is None:
                        return _make_verdict(
                            "timeout",
                            TimeoutDiagnostic(
                                kind="timeout_diagnostic",
                                stage="f1_stage3_bfs_le2",
                                elapsed_ms=(time.perf_counter() - t0_pair) * 1000.0,
                                limit_ms=float(active_caps.per_loop_timeout_ms),
                                partial_subset_checked=list(sub),
                            ),
                            {"subsets_checked": checked_subsets, "clusters": clusters},
                        )
                    if not ok:
                        return _make_verdict(
                            "refuted",
                            cex,
                            {
                                "f1_passed": False,
                                "minimal_subset": list(sub),
                                "subsets_checked": checked_subsets,
                                "clusters": clusters,
                            },
                        )

            if len(cluster) >= 3:
                elapsed_ms = (time.perf_counter() - t0_pair) * 1000.0
                if elapsed_ms >= active_caps.per_loop_timeout_ms:
                    return _make_verdict(
                        "timeout",
                        TimeoutDiagnostic(
                            kind="timeout_diagnostic",
                            stage="f1_stage4_dispatch",
                            elapsed_ms=elapsed_ms,
                            limit_ms=float(active_caps.per_loop_timeout_ms),
                            partial_subset_checked=list(cluster),
                        ),
                        {"subsets_checked": checked_subsets, "clusters": clusters},
                    )
                rem_ms = max(
                    100,
                    min(
                        active_caps.per_call_timeout_ms,
                        int(active_caps.per_loop_timeout_ms - elapsed_ms),
                    ),
                )

                if dkind == "finite":
                    stages_used.append("stage4_finite_mbqi")
                    ok4, u_raw, cex4 = _stage4_finite_mbqi_cluster(
                        co_d,
                        co_e,
                        transport,
                        cluster,
                        sub_bg_cluster,
                        a,
                        b,
                        ta,
                        sb,
                        rem_ms,
                        z_env,
                        y_env,
                        pi_exprs,
                        pi_def_map,
                    )
                    if ok4 is None:
                        return _make_verdict(
                            "timeout",
                            TimeoutDiagnostic(
                                kind="timeout_diagnostic",
                                stage="f1_stage4_finite_mbqi",
                                elapsed_ms=(time.perf_counter() - t0_pair) * 1000.0,
                                limit_ms=float(active_caps.per_loop_timeout_ms),
                                partial_subset_checked=list(cluster),
                            ),
                            {"subsets_checked": checked_subsets, "clusters": clusters},
                        )
                    if not ok4:
                        assert u_raw is not None
                        u_min, min_cex, timed_out = extract_minimal_failing_subset(
                            co_d,
                            co_e,
                            transport,
                            u_raw,
                            a,
                            b,
                            ta,
                            sb,
                            subnetwork_background=sub_bg_list,
                            cfs_semantics_mode=cfs_semantics_mode,
                            domain_kind=dkind,
                            timeout_ms=active_caps.per_call_timeout_ms,
                            shared_z_env=z_env,
                            shared_y_env=y_env,
                            shared_pi_exprs=pi_exprs,
                            shared_pi_def_map=pi_def_map,
                        )
                        if timed_out:
                            return _make_verdict(
                                "timeout",
                                TimeoutDiagnostic(
                                    kind="timeout_diagnostic",
                                    stage="f1_stage4_finite_shrink",
                                    elapsed_ms=(time.perf_counter() - t0_pair) * 1000.0,
                                    limit_ms=float(active_caps.per_loop_timeout_ms),
                                    partial_subset_checked=u_min,
                                ),
                                {"subsets_checked": checked_subsets, "clusters": clusters},
                            )
                        return _make_verdict(
                            "refuted",
                            min_cex if min_cex is not None else cex4,
                            {"f1_passed": False, "minimal_subset": u_min, "clusters": clusters},
                        )
                elif dkind == "lra" and len(cluster) > 6:
                    stages_used.append("stage4_lra_cegar_qe")
                    ok4, u_raw, cex4 = _stage4_lra_cegar_cluster(
                        co_d,
                        co_e,
                        transport,
                        cluster,
                        sub_bg_cluster,
                        a,
                        b,
                        ta,
                        sb,
                        t0_pair,
                        active_caps,
                        y_env,
                    )
                    if ok4 is None:
                        return _make_verdict(
                            "timeout",
                            TimeoutDiagnostic(
                                kind="timeout_diagnostic",
                                stage="f1_stage4_lra_cegar_qe",
                                elapsed_ms=(time.perf_counter() - t0_pair) * 1000.0,
                                limit_ms=float(active_caps.per_loop_timeout_ms),
                                partial_subset_checked=list(cluster),
                            ),
                            {"subsets_checked": checked_subsets, "clusters": clusters},
                        )
                    if not ok4:
                        assert u_raw is not None
                        u_min, min_cex, timed_out = extract_minimal_failing_subset(
                            co_d,
                            co_e,
                            transport,
                            u_raw,
                            a,
                            b,
                            ta,
                            sb,
                            subnetwork_background=sub_bg_list,
                            cfs_semantics_mode=cfs_semantics_mode,
                            domain_kind=dkind,
                            timeout_ms=active_caps.per_call_timeout_ms,
                            shared_z_env=z_env,
                            shared_y_env=y_env,
                            shared_pi_exprs=pi_exprs,
                            shared_pi_def_map=pi_def_map,
                        )
                        if timed_out:
                            return _make_verdict(
                                "timeout",
                                TimeoutDiagnostic(
                                    kind="timeout_diagnostic",
                                    stage="f1_stage4_lra_shrink",
                                    elapsed_ms=(time.perf_counter() - t0_pair) * 1000.0,
                                    limit_ms=float(active_caps.per_loop_timeout_ms),
                                    partial_subset_checked=u_min,
                                ),
                                {"subsets_checked": checked_subsets, "clusters": clusters},
                            )
                        return _make_verdict(
                            "refuted",
                            min_cex if min_cex is not None else cex4,
                            {"f1_passed": False, "minimal_subset": u_min, "clusters": clusters},
                        )
                else:
                    stage_name = "stage4_lra_per_subset_qe" if dkind == "lra" else "stage4_per_subset"
                    stages_used.append(stage_name)
                    for sz in range(3, len(cluster) + 1):
                        for sub in itertools.combinations(cluster, sz):
                            elapsed_ms = (time.perf_counter() - t0_pair) * 1000.0
                            if elapsed_ms >= active_caps.per_loop_timeout_ms:
                                return _make_verdict(
                                    "timeout",
                                    TimeoutDiagnostic(
                                        kind="timeout_diagnostic",
                                        stage=stage_name,
                                        elapsed_ms=elapsed_ms,
                                        limit_ms=float(active_caps.per_loop_timeout_ms),
                                        partial_subset_checked=list(sub),
                                    ),
                                    {"subsets_checked": checked_subsets, "clusters": clusters},
                                )
                            checked_subsets += 1
                            rem_inner = max(
                                100,
                                min(
                                    active_caps.per_call_timeout_ms,
                                    int(active_caps.per_loop_timeout_ms - elapsed_ms),
                                ),
                            )
                            ok, _, cex = _check_f1_single_subset_compiled(
                                co_d=co_d,
                                co_e=co_e,
                                transport=transport,
                                subset=sub,
                                subnetwork_background=sub_bg_list,
                                edit_a=a,
                                bnd_b=b,
                                tau_a=ta,
                                sig_b=sb,
                                cfs_semantics_mode=cfs_semantics_mode,
                                domain_kind=dkind,
                                timeout_ms=rem_inner,
                                skip_forward=stage1_certified_fwd,
                                shared_z_env=z_env,
                                shared_y_env=y_env,
                                shared_pi_exprs=pi_exprs,
                                shared_pi_def_map=pi_def_map,
                            )
                            if ok is None:
                                return _make_verdict(
                                    "timeout",
                                    TimeoutDiagnostic(
                                        kind="timeout_diagnostic",
                                        stage=stage_name,
                                        elapsed_ms=(time.perf_counter() - t0_pair) * 1000.0,
                                        limit_ms=float(active_caps.per_loop_timeout_ms),
                                        partial_subset_checked=list(sub),
                                    ),
                                    {"subsets_checked": checked_subsets, "clusters": clusters},
                                )
                            if not ok:
                                return _make_verdict(
                                    "refuted",
                                    cex,
                                    {
                                        "f1_passed": False,
                                        "minimal_subset": list(sub),
                                        "subsets_checked": checked_subsets,
                                        "clusters": clusters,
                                    },
                                )

    return _make_verdict(
        "certified",
        None,
        {
            "exposure_complete": True,
            "f1_passed": True,
            "clusters": clusters,
            "subsets_checked": checked_subsets,
            "stages_used": sorted(set(stages_used)),
        },
    )


__all__ = [
    "KernelResourceCaps",
    "DomainKind",
    "ensure_shared_context",
    "compile_port_map_for_env",
    "connected_clusters_gamma",
    "classify_f1_domain",
    "check_f1_single_subset",
    "extract_minimal_failing_subset",
    "verify_f1_portfolio",
]
