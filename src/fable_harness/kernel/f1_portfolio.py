"""4-stage hybrid (F1) portfolio verifier, cluster factorization, and minimal CEX shrinker."""

from __future__ import annotations

import itertools
import json
import time
import weakref
from collections.abc import Sequence
from dataclasses import dataclass, replace
from typing import Any, Literal

import z3

from fable_harness.ir.base import SemanticsMode
from fable_harness.ir.errors import CFSIRError, FragmentViolationError
from fable_harness.ir.expr_dag import ExprBinOp, ExprVar, FlatExprNode
from fable_harness.ir.organization import ExtRel, OrganizationIR, SMTRel
from fable_harness.ir.primitives import DeclaredIndices
from fable_harness.ir.sorts import (
    BoolSort,
    EnumSort,
    FiniteSetSort,
    GroundTuple,
    IntRangeSort,
    IntSort,
    RealSort,
    ScalarSortUnion,
    SymbolicParamSort,
    TupleSort,
    validate_ground_val_against_sort,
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
from fable_harness.kernel.algebra_checks import (
    check_exposure_completeness,
    validate_static_and_algebra,
)
from fable_harness.kernel.finite_eval import (
    can_use_finite_table_eval,
    try_finite_f1_single_subset,
    try_finite_verify_f1_portfolio,
)
from fable_harness.kernel.z3_compiler import (
    CompiledOrg,
    reports_approximate_values,
    _z3_and,
    _z3_or,
    canonical_ground_val_key,
)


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
    overall_timeout_ms: int | None = None


DomainKind = Literal["finite", "lra", "lia_nra"]


def ensure_shared_context(
    co_d: CompiledOrg | OrganizationIR,
    co_e: CompiledOrg | OrganizationIR,
) -> tuple[CompiledOrg, CompiledOrg]:
    """Ensure co_d and co_e share one z3.Context for cross-organization checks."""
    if isinstance(co_d, OrganizationIR):
        co_d = validate_static_and_algebra(co_d)
    if isinstance(co_e, OrganizationIR):
        co_e = validate_static_and_algebra(co_e)
    co_d.assert_fresh()
    co_e.assert_fresh()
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
        for sp in pm.source_ports:
            if sp not in z_env:
                raise CFSIRError(
                    f"PortMapEntry {w!r} references unknown source port {sp!r}.",
                    port_id=sp,
                )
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
            seen_keys: dict[tuple[tuple[Any, ...], ...], tuple[Any, ...]] = {}
            dedup_entries: list[tuple[z3.BoolRef, list[z3.ExprRef]]] = []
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
                cond_clauses = [
                    co_d.eq_port_val(z_env[sp], gv, sp)
                    for sp, gv in zip(pm.source_ports, src_vals)
                ]
                cond = _z3_and(ctx, cond_clauses)
                if isinstance(target_sort, TupleSort):
                    assert isinstance(dst_val, GroundTuple)
                    dst_items = dst_val.items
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


def _validate_e_comps(co_e: CompiledOrg, comps: Sequence[str], label: str) -> None:
    for cid in comps:
        if cid not in co_e.comps:
            raise CFSIRError(
                f"{label} references unknown component {cid!r} in model organization {co_e.org.org_id!r}.",
                comp_id=cid,
            )


def _validate_anchor_targets(
    co_d: CompiledOrg,
    transport: TransportIR,
    e_comps: Sequence[str],
) -> None:
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    for k in e_comps:
        for j in lam_map.get(k, []):
            if j not in co_d.comps:
                raise CFSIRError(
                    f"Transport anchor for model component {k!r} references unknown target component {j!r} "
                    f"in organization {co_d.org.org_id!r}.",
                    comp_id=j,
                )


def _validate_edit_boundary(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    edit_a: str,
    bnd_b: str,
    tau_a: str,
    sig_b: str,
) -> None:
    if edit_a not in co_d.edits:
        raise CFSIRError(
            f"Unknown edit_id {edit_a!r} in organization {co_d.org.org_id!r}.",
            edit_id=edit_a,
        )
    if bnd_b not in co_d.org.boundaries:
        raise CFSIRError(
            f"Unknown boundary_id {bnd_b!r} in organization {co_d.org.org_id!r}.",
            boundary_id=bnd_b,
        )
    if tau_a not in co_e.edits:
        raise CFSIRError(
            f"Unknown edit_id {tau_a!r} in model organization {co_e.org.org_id!r}.",
            edit_id=tau_a,
        )
    if sig_b not in co_e.org.boundaries:
        raise CFSIRError(
            f"Unknown boundary_id {sig_b!r} in model organization {co_e.org.org_id!r}.",
            boundary_id=sig_b,
        )


def _validate_pi_for_ports(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    e_comps: Sequence[str],
    *,
    require_present: bool = True,
) -> None:
    target_ports = sorted({w for k in e_comps for w in co_e.comps[k].footprint})
    pi_map = {pm.target_port: pm for pm in transport.pi}
    for w in target_ports:
        if w not in co_e.ports:
            raise CFSIRError(f"Unknown target port {w!r} in model organization.", port_id=w)
        pm = pi_map.get(w)
        if pm is None:
            if require_present:
                raise CFSIRError(f"Port {w!r} is missing from transport.pi.", port_id=w)
            continue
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
            raw_list = (
                list(raw_compiled) if isinstance(target_sort, TupleSort) else [raw_compiled]
            )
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


def _sub_bg_groups(
    co_e: CompiledOrg,
    bg_comps: Sequence[str],
) -> list[tuple[list[str], set[str]]]:
    """Partition bg_comps into connected components by shared E-port footprints."""
    bg_list = list(dict.fromkeys(bg_comps))
    if not bg_list:
        return []
    _validate_e_comps(co_e, bg_list, "subnetwork_background")
    adj: dict[str, set[str]] = {b: set() for b in bg_list}
    for i, b1 in enumerate(bg_list):
        fp1 = set(co_e.comps[b1].footprint)
        for b2 in bg_list[i + 1 :]:
            if fp1 & set(co_e.comps[b2].footprint):
                adj[b1].add(b2)
                adj[b2].add(b1)
    groups: list[tuple[list[str], set[str]]] = []
    seen: set[str] = set()
    for b in bg_list:
        if b in seen:
            continue
        grp_comps: list[str] = []
        grp_ports: set[str] = set()
        stack = [b]
        seen.add(b)
        while stack:
            cur = stack.pop()
            grp_comps.append(cur)
            grp_ports.update(co_e.comps[cur].footprint)
            for nxt in adj[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        groups.append((sorted(grp_comps), grp_ports))
    return groups


def connected_clusters_gamma(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    active_gamma: Sequence[str],
    subnetwork_background: Sequence[str] = (),
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
) -> list[list[str]]:
    """Partition active_gamma by E-ports, anchors, anchor ports, and subnetwork_background."""
    gamma_list = list(dict.fromkeys(active_gamma))
    _validate_e_comps(co_e, gamma_list, "active_gamma")
    sub_bg_list = list(dict.fromkeys(subnetwork_background))
    _validate_e_comps(co_e, sub_bg_list, "subnetwork_background")
    if not gamma_list:
        return []

    lam_map = {am.model_comp: set(am.target_comps) for am in transport.lam}
    sub_bg_groups = _sub_bg_groups(co_e, sub_bg_list)

    vp_map = {k: set(co_e.comps[k].footprint) for k in gamma_list}
    anc_map = {k: lam_map.get(k, set()) for k in gamma_list}
    for k in gamma_list:
        for j in anc_map[k]:
            if j not in co_d.comps:
                raise CFSIRError(
                    f"Anchor lambda({k!r}) references unknown target component {j!r} "
                    f"in organization {co_d.org.org_id!r}.",
                    comp_id=j,
                )
    ap_map = {
        k: {pid for j in anc_map[k] for pid in co_d.comps[j].footprint}
        for k in gamma_list
    }
    bg_group_hits = {
        k: {gi for gi, (_, grp_ports) in enumerate(sub_bg_groups) if vp_map[k] & grp_ports}
        for k in gamma_list
    }

    if cfs_semantics_mode == "strict_baseline" and any(bg_group_hits.values()):
        return [sorted(gamma_list)]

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
    cluster_list = list(dict.fromkeys(cluster))
    sub_bg_list = list(dict.fromkeys(subnetwork_background))
    _validate_e_comps(co_e, cluster_list, "cluster")
    _validate_e_comps(co_e, sub_bg_list, "subnetwork_background")
    _validate_anchor_targets(co_d, transport, cluster_list)
    _validate_edit_boundary(co_d, co_e, edit_a, bnd_b, tau_a, sig_b)
    _validate_pi_for_ports(co_d, co_e, transport, cluster_list, require_present=False)

    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}
    sub_bg_active = _intersecting_subnetwork_bg(co_e, cluster_list, sub_bg_list)

    lam_j = sorted({j for k in cluster_list for j in lam_map.get(k, [])})
    v_cluster = sorted({w for k in cluster_list for w in co_e.comps[k].footprint})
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

    if all(
        isinstance(s, (BoolSort, EnumSort, IntRangeSort, FiniteSetSort, SymbolicParamSort))
        for s in sorts_seen
    ):
        return "finite"

    has_real = any(isinstance(s, RealSort) for s in sorts_seen)
    has_other_non_lra = any(
        isinstance(s, (IntSort, IntRangeSort, FiniteSetSort, EnumSort, SymbolicParamSort))
        for s in sorts_seen
    )
    if has_real and not has_other_non_lra:
        for j in lam_j:
            spec = co_d.get_effective_rel_spec(j, edit_a, bnd_b)
            if isinstance(spec, SMTRel) and (
                spec.fragment == "QF_NRA" or _expr_dag_is_nonlinear(spec.expr)
            ):
                return "lia_nra"
        for k in cluster_list + sub_bg_active:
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


def _collect_qe_result(
    qe_res: z3.ApplyResult,
    ctx: z3.Context,
    allowed_ids: set[int],
) -> z3.BoolRef | None:
    """Materialize quantifier-free Tactic('qe') result; return None on uneliminated Q or Skolem leak."""
    if len(qe_res) == 0:
        return z3.BoolVal(False, ctx=ctx)
    proj = _z3_or(
        ctx,
        [
            _z3_and(ctx, list(sg)) if len(sg) > 0 else z3.BoolVal(True, ctx=ctx)
            for sg in qe_res
        ],
    )
    seen: set[int] = set()
    stack: list[z3.Ast] = [proj]
    while stack:
        node = stack.pop()
        nid = node.get_id()
        if nid in seen:
            continue
        seen.add(nid)
        if z3.is_quantifier(node) or not z3.is_app(node):
            return None
        if node.decl().kind() == z3.Z3_OP_UNINTERPRETED:
            if node.num_args() > 0 or nid not in allowed_ids:
                return None
        for ch in node.children():
            if ch.get_id() not in seen:
                stack.append(ch)
    return proj


def _find_subset_witness_subst(
    lam_ports: Sequence[str],
    subset_ports: Sequence[str],
    pi_map: dict[str, PortMapEntry],
    pi_def_map: dict[str, z3.BoolRef],
    z_env: dict[str, list[z3.ExprRef]],
    y_env: dict[str, list[z3.ExprRef]],
) -> list[tuple[z3.ExprRef, z3.ExprRef]] | None:
    """Return z->y substitution pairs if every p in lam_ports has an invertible ExprVar(p) witness in subset_ports."""
    by_src: dict[str, str] = {}
    for w in subset_ports:
        pm = pi_map.get(w)
        if (
            pm is not None
            and pm.value_map is None
            and pm.expr_map is not None
            and len(pm.expr_map.nodes) == 1
            and pm.expr_map.root_idx == 0
            and isinstance(pm.expr_map.nodes[0], ExprVar)
            and z3.is_true(pi_def_map[w])
        ):
            sp = pm.expr_map.nodes[0].port_id
            if sp not in by_src and sp in z_env and w in y_env:
                z_vars = z_env[sp]
                y_vars = y_env[w]
                if len(z_vars) == len(y_vars) and all(
                    zv.sort() == yv.sort() for zv, yv in zip(z_vars, y_vars)
                ):
                    by_src[sp] = w
    subst_pairs: list[tuple[z3.ExprRef, z3.ExprRef]] = []
    for p in lam_ports:
        w = by_src.get(p)
        if w is None:
            return None
        subst_pairs.extend(zip(z_env[p], y_env[w]))
    return subst_pairs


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
    *,
    budget_state: dict[str, bool] | None = None,
    per_call_cap: int | None = None,
    loop_budget_ms: float | None = None,
) -> tuple[bool | None, str, F1Counterexample | None]:
    """Execute exact (F1) forward + backward checks on a single subset U."""
    subset_list = list(dict.fromkeys(subset))
    sub_bg_list = list(dict.fromkeys(subnetwork_background))
    _validate_e_comps(co_e, subset_list, "subset")
    _validate_e_comps(co_e, sub_bg_list, "subnetwork_background")
    _validate_anchor_targets(co_d, transport, subset_list)
    _validate_edit_boundary(co_d, co_e, edit_a, bnd_b, tau_a, sig_b)
    _validate_pi_for_ports(co_d, co_e, transport, subset_list, require_present=True)

    t0_sub = time.perf_counter()
    ctx = co_d.ctx
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}

    def _rem_sub_ms() -> int | None:
        elapsed = (time.perf_counter() - t0_sub) * 1000.0
        if loop_budget_ms is not None and per_call_cap is not None:
            rem_loop_cur = loop_budget_ms - elapsed
            rem_call_cur = float(per_call_cap) - elapsed
            if budget_state is not None:
                budget_state["last_call_throttled"] = rem_loop_cur < rem_call_cur
            if rem_loop_cur <= 0.0 or rem_call_cur <= 0.0:
                return None
            return max(1, min(int(rem_call_cur), int(rem_loop_cur)))
        if elapsed >= timeout_ms:
            return None
        return max(1, int(timeout_ms - elapsed))

    lam_j = sorted({j for k in subset_list for j in lam_map.get(k, [])})
    if not lam_j:
        return (
            False,
            "empty_anchor",
            F1Counterexample(
                kind="f1_counterexample",
                subset_U=list(subset_list),
                raw_subset=list(subset_list),
                edit_id=edit_a,
                boundary_id=bnd_b,
                direction="empty_anchor",
                y_witness=[],
                z_witness=None,
            ),
        )

    v_u = sorted({w for k in subset_list for w in co_e.comps[k].footprint})
    v_u_set = set(v_u)
    lam_ports = sorted(
        {p for j in lam_j for p in co_d.comps[j].footprint}
        | {sp for w in v_u if w in pi_map for sp in pi_map[w].source_ports}
    )

    inc_bg = (cfs_semantics_mode in ("strengthened_v1", "strengthened_v2")) or (len(subset_list) > 1)
    bg_comps = _intersecting_subnetwork_bg(co_e, subset_list, sub_bg_list) if inc_bg else []
    unstated_sub = sorted(
        set(co_d.unstated_triples_for(lam_j, [(edit_a, bnd_b)]))
        | set(co_e.unstated_triples_for([*subset_list, *bg_comps], [(tau_a, sig_b)]))
    )
    if unstated_sub:
        return None, "unstated:" + ";".join(unstated_sub), None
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
        e_img_rels = [co_e.compile_component_rel(k, tau_a, sig_b, env=img_env) for k in subset_list]
        e_img_bg = [co_e.compile_component_rel(bc, tau_a, sig_b, env=img_env) for bc in bg_comps]
        e_img_all = _z3_and(ctx, [u_pi_def, e_img_dom] + e_img_rels + e_img_bg)

        rem_fwd = _rem_sub_ms()
        if rem_fwd is None:
            return None, "timeout_forward", None
        sf = z3.Solver(ctx=ctx)
        sf.set("timeout", rem_fwd)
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
                    subset_U=list(subset_list),
                    raw_subset=list(subset_list),
                    edit_id=edit_a,
                    boundary_id=bnd_b,
                    direction="forward",
                    y_witness=y_wit,
                    z_witness=z_wit,
                ),
            )

    # 2. Backward liftability check.
    e_dom = co_e.all_domain_constraints(env_override=shared_y_env, port_subset=v_bg_all)
    e_rels = [co_e.compile_component_rel(k, tau_a, sig_b, env=shared_y_env) for k in subset_list]
    e_bg_rels = [co_e.compile_component_rel(bc, tau_a, sig_b, env=shared_y_env) for bc in bg_comps]
    sol_e_u = _z3_and(ctx, [e_dom] + e_rels + e_bg_rels)

    phi_eqs: list[z3.BoolRef] = [u_pi_def] + [
        _port_vars_eq(ctx, shared_y_env[w], shared_pi_exprs[w]) for w in v_u
    ]
    phi_match = _z3_and(ctx, phi_eqs)
    z_q = [v for pid in lam_ports for v in shared_z_env[pid]]

    if domain_kind == "lra" and z_q:
        rem_qe = _rem_sub_ms()
        if rem_qe is None:
            return None, "timeout_backward", None
        g = z3.Goal(ctx=ctx)
        g.add(z3.Exists(z_q, _z3_and(ctx, [sol_d_lam, phi_match])))
        try:
            qe_res = z3.TryFor(z3.Tactic("qe", ctx=ctx), rem_qe)(g)
        except z3.Z3Exception:
            return None, "timeout_backward", None
        allowed_ids = {v.get_id() for w in v_u for v in shared_y_env[w]}
        proj_formula = _collect_qe_result(qe_res, ctx, allowed_ids)
        if proj_formula is None:
            return None, "timeout_backward", None
        rem_b = _rem_sub_ms()
        if rem_b is None:
            return None, "timeout_backward", None
        sb = z3.Solver(ctx=ctx)
        sb.set("timeout", rem_b)
        sb.add(sol_e_u)
        sb.add(z3.Not(proj_formula))
        res_b = sb.check()
    else:
        rem_b = _rem_sub_ms()
        if rem_b is None:
            return None, "timeout_backward", None
        sb = z3.Solver(ctx=ctx)
        sb.set("timeout", rem_b)
        sb.add(sol_e_u)
        z_to_y = (
            _find_subset_witness_subst(
                lam_ports,
                v_u,
                pi_map,
                shared_pi_def_map,
                shared_z_env,
                shared_y_env,
            )
            if z_q
            else []
        )
        if z_q and z_to_y is not None:
            full_match = _z3_and(ctx, [sol_d_lam, phi_match])
            sb.add(z3.Not(z3.substitute(full_match, z_to_y)))
        elif z_q:
            sb.set("mbqi", True)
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
                subset_U=list(subset_list),
                raw_subset=list(subset_list),
                edit_id=edit_a,
                boundary_id=bnd_b,
                direction="backward",
                y_witness=y_wit,
                z_witness=None,
            ),
        )

    return True, "pass", None


def check_f1_single_subset(
    co_d: CompiledOrg | OrganizationIR,
    co_e: CompiledOrg | OrganizationIR,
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
    subset_list = list(dict.fromkeys(subset))
    sub_bg_list = list(dict.fromkeys(subnetwork_background))
    _validate_e_comps(co_e, subset_list, "subset")
    _validate_e_comps(co_e, sub_bg_list, "subnetwork_background")
    _validate_anchor_targets(co_d, transport, subset_list)
    _validate_edit_boundary(co_d, co_e, edit_a, bnd_b, tau_a, sig_b)
    _validate_pi_for_ports(co_d, co_e, transport, subset_list, require_present=True)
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
            subset_list,
            sub_bg_list,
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
    sub_ports = sorted({w for k in subset_list for w in co_e.comps[k].footprint})
    pi_exprs, pi_def_map = compile_port_map_with_defs(
        co_d, co_e, transport, z_env, target_ports_e=sub_ports
    )
    dkind = classify_f1_domain(
        co_d, co_e, transport, subset_list, sub_bg_list, edit_a, bnd_b, tau_a, sig_b
    )
    return _check_f1_single_subset_compiled(
        co_d=co_d,
        co_e=co_e,
        transport=transport,
        subset=subset_list,
        subnetwork_background=sub_bg_list,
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
    co_d: CompiledOrg | OrganizationIR,
    co_e: CompiledOrg | OrganizationIR,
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
    per_loop_timeout_ms: float | int | None = None,
    budget_state: dict[str, bool] | None = None,
) -> tuple[list[str] | None, F1Counterexample | None, bool]:
    """Greedy + exact cardinality-minimal shrinking from a failing subset."""
    co_d, co_e = ensure_shared_context(co_d, co_e)
    raw_list = list(dict.fromkeys(raw_subset))
    sub_bg_list = list(dict.fromkeys(subnetwork_background))
    _validate_e_comps(co_e, raw_list, "raw_subset")
    _validate_e_comps(co_e, sub_bg_list, "subnetwork_background")
    _validate_anchor_targets(co_d, transport, raw_list)
    _validate_edit_boundary(co_d, co_e, edit_a, bnd_b, tau_a, sig_b)
    _validate_pi_for_ports(co_d, co_e, transport, raw_list, require_present=True)
    if not raw_list:
        return None, None, False

    t0_shrink = time.perf_counter()
    loop_cap = float(per_loop_timeout_ms) if per_loop_timeout_ms is not None else float(timeout_ms)

    z_env = shared_z_env if shared_z_env is not None else co_d.make_fresh_port_env("__f1s_z")[0]
    y_env = shared_y_env if shared_y_env is not None else co_e.make_fresh_port_env("__f1s_y")[0]
    if shared_pi_exprs is None or shared_pi_def_map is None:
        all_ports = sorted({w for k in raw_list for w in co_e.comps[k].footprint})
        pi_exprs, pi_def_map = compile_port_map_with_defs(
            co_d, co_e, transport, z_env, target_ports_e=all_ports
        )
    else:
        pi_exprs, pi_def_map = shared_pi_exprs, shared_pi_def_map

    dkind = (
        domain_kind
        if domain_kind is not None
        else classify_f1_domain(
            co_d, co_e, transport, raw_list, sub_bg_list, edit_a, bnd_b, tau_a, sig_b
        )
    )

    def _test(sub: Sequence[str]) -> tuple[bool | None, F1Counterexample | None]:
        elapsed_s = (time.perf_counter() - t0_shrink) * 1000.0
        rem_loop_float = loop_cap - elapsed_s
        if budget_state is not None:
            budget_state["last_call_throttled"] = rem_loop_float < float(timeout_ms)
        if rem_loop_float <= 0.0:
            return None, None
        call_to = max(1, min(int(timeout_ms), int(rem_loop_float)))
        ok, reason_tag, cex = _check_f1_single_subset_compiled(
            co_d=co_d,
            co_e=co_e,
            transport=transport,
            subset=sub,
            subnetwork_background=sub_bg_list,
            edit_a=edit_a,
            bnd_b=bnd_b,
            tau_a=tau_a,
            sig_b=sig_b,
            cfs_semantics_mode=cfs_semantics_mode,
            domain_kind=dkind,
            timeout_ms=call_to,
            skip_forward=False,
            shared_z_env=z_env,
            shared_y_env=y_env,
            shared_pi_exprs=pi_exprs,
            shared_pi_def_map=pi_def_map,
            budget_state=budget_state,
            per_call_cap=int(timeout_ms),
            loop_budget_ms=rem_loop_float,
        )
        if ok is None and reason_tag.startswith("unstated:"):
            return True, None
        return ok, cex

    best_cex: F1Counterexample | None = None
    cur = list(raw_list)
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
        for comb in itertools.combinations(raw_list, size):
            ok, cex = _test(comb)
            if ok is None:
                return cur, best_cex, True
            if ok is False:
                final_cex = (
                    F1Counterexample(
                        kind="f1_counterexample",
                        subset_U=list(comb),
                        raw_subset=list(raw_list),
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
        if ok:
            return None, None, False
        best_cex = cex
    if best_cex is not None:
        best_cex = F1Counterexample(
            kind="f1_counterexample",
            subset_U=list(cur),
            raw_subset=list(raw_list),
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
    if not (cfs_semantics_mode == "strict_baseline" and len(active_gamma) < 2):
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
    *,
    skip_forward: bool = False,
    t0_loop: float | None = None,
    caps: KernelResourceCaps | None = None,
    max_subset_size: int | None = None,
    budget_state: dict[str, bool] | None = None,
) -> tuple[bool | None, list[str] | None, F1Counterexample | None]:
    """Selector-folded forward + backward exists (s, y) forall z checks for finite |C_r| >= 3."""
    if max_subset_size is not None and max_subset_size < 3:
        return True, None, None

    ctx = co_d.ctx
    t0_eff = t0_loop if t0_loop is not None else time.perf_counter()

    def _rem_budget() -> int | None:
        elapsed = (time.perf_counter() - t0_eff) * 1000.0
        if caps is not None:
            rem_loop_float = float(caps.per_loop_timeout_ms) - elapsed
            if budget_state is not None:
                budget_state["last_call_throttled"] = rem_loop_float < float(caps.per_call_timeout_ms)
            if rem_loop_float <= 0.0:
                return None
            return max(1, min(caps.per_call_timeout_ms, int(rem_loop_float)))
        if elapsed >= timeout_ms:
            return None
        return max(1, int(timeout_ms - elapsed))

    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}

    v_cluster = sorted({w for k in cluster for w in co_e.comps[k].footprint})
    v_cluster_set = set(v_cluster)
    v_all = sorted(v_cluster_set | {w for bc in sub_bg_cluster for w in co_e.comps[bc].footprint})
    lam_ports = sorted(
        {p for k in cluster for j in lam_map.get(k, []) for p in co_d.comps[j].footprint}
        | {sp for w in v_cluster if w in pi_map for sp in pi_map[w].source_ports}
    )
    z_q = [v for pid in lam_ports for v in z_env[pid]]
    bg_groups = _sub_bg_groups(co_e, sub_bg_cluster)

    # 1. Forward check over 3 <= |U| <= max_subset_size.
    if not skip_forward:
        s_f = {k: z3.Bool(f"__f1s4f_{k}", ctx=ctx) for k in cluster}
        sf = z3.Solver(ctx=ctx)
        sf.add(z3.PbGe([(s_f[k], 1) for k in cluster], 3))
        if max_subset_size is not None:
            sf.add(z3.PbLe([(s_f[k], 1) for k in cluster], max_subset_size))
        sf.add(co_d.all_domain_constraints(env_override=z_env, port_subset=lam_ports))
        for k in cluster:
            j_cs = [
                co_d.compile_component_rel(j, edit_a, bnd_b, env=z_env)
                for j in lam_map.get(k, [])
            ]
            if j_cs:
                sf.add(z3.Implies(s_f[k], _z3_and(ctx, j_cs)))

        w_act_map = {
            w: _z3_or(ctx, [s_f[k] for k in cluster if w in co_e.comps[k].footprint])
            for w in v_cluster
        }
        direct_bad: list[z3.BoolRef] = []
        for w in v_cluster:
            w_act = w_act_map[w]
            direct_bad.append(z3.And(w_act, z3.Not(pi_def_map[w])))
            direct_bad.append(
                z3.And(
                    w_act,
                    z3.Not(co_e.domain_constraint_for_port(w, var_override=pi_exprs[w])),
                )
            )
        for k in cluster:
            lk_pi = co_e.compile_component_rel(k, tau_a, sig_b, env=pi_exprs)
            direct_bad.append(z3.And(s_f[k], z3.Not(lk_pi)))

        if bg_groups:
            bg_ports_all = sorted({w for _, gports in bg_groups for w in gports})
            always_active_ports = {
                w for w in v_cluster_set if all(w in co_e.comps[k].footprint for k in cluster)
            }
            dyn_bg_ports = sorted(set(bg_ports_all) - always_active_ports)
            if dyn_bg_ports:
                ext_env, ext_vars, ext_dom = co_e.make_fresh_port_env(
                    "__f1s4_ext", port_ids=dyn_bg_ports
                )
            else:
                ext_env, ext_vars, ext_dom = {}, [], z3.BoolVal(True, ctx=ctx)

            eff_env: dict[str, list[z3.ExprRef]] = {}
            for w in bg_ports_all:
                if w in always_active_ports:
                    eff_env[w] = pi_exprs[w]
                elif w in v_cluster_set:
                    w_act = w_act_map[w]
                    eff_env[w] = [
                        z3.If(w_act, pe, ee) for pe, ee in zip(pi_exprs[w], ext_env[w])
                    ]
                else:
                    eff_env[w] = ext_env[w]

            bg_bad: list[z3.BoolRef] = []
            for grp_comps, grp_ports in bg_groups:
                grp_touch = [s_f[k] for k in cluster if set(co_e.comps[k].footprint) & grp_ports]
                if grp_touch:
                    touch_cond = _z3_or(ctx, grp_touch)
                    for bc in grp_comps:
                        lbg = co_e.compile_component_rel(bc, tau_a, sig_b, env=eff_env)
                        bg_bad.append(z3.And(touch_cond, z3.Not(lbg)))

            if bg_bad:
                if ext_vars:
                    sf.set("mbqi", True)
                    sf.add(
                        _z3_or(
                            ctx,
                            direct_bad
                            + [z3.ForAll(ext_vars, z3.Implies(ext_dom, _z3_or(ctx, bg_bad)))],
                        )
                    )
                else:
                    sf.add(_z3_or(ctx, direct_bad + bg_bad))
            else:
                sf.add(_z3_or(ctx, direct_bad))
        else:
            sf.add(_z3_or(ctx, direct_bad))

        rem_fwd = _rem_budget()
        if rem_fwd is None:
            return None, None, None
        sf.set("timeout", rem_fwd)
        res_f = sf.check()
        if res_f == z3.unknown:
            return None, None, None
        if res_f == z3.sat:
            m = sf.model()
            u_raw = [k for k in cluster if z3.is_true(m.eval(s_f[k], model_completion=True))]
            v_raw = sorted({w for k in u_raw for w in co_e.comps[k].footprint})
            lam_ports_u = sorted(
                {p for k in u_raw for j in lam_map.get(k, []) for p in co_d.comps[j].footprint}
                | {sp for w in v_raw if w in pi_map for sp in pi_map[w].source_ports}
            )
            z_wit = _decode_bindings(co_d, m, lam_ports_u, z_env)
            y_wit = [
                PortValueBinding(
                    port_id=w,
                    value=co_e.decode_port_val(m, w, env=pi_exprs),
                )
                for w in v_raw
            ]
            return (
                False,
                u_raw,
                F1Counterexample(
                    kind="f1_counterexample",
                    subset_U=u_raw,
                    raw_subset=u_raw,
                    edit_id=edit_a,
                    boundary_id=bnd_b,
                    direction="forward",
                    y_witness=y_wit,
                    z_witness=z_wit,
                ),
            )

    # 2. Backward liftability check over 3 <= |U| <= max_subset_size.
    s = {k: z3.Bool(f"__f1s4_{k}", ctx=ctx) for k in cluster}
    sol = z3.Solver(ctx=ctx)
    sol.set("mbqi", True)

    sol.add(z3.PbGe([(s[k], 1) for k in cluster], 3))
    if max_subset_size is not None:
        sol.add(z3.PbLe([(s[k], 1) for k in cluster], max_subset_size))
    sol.add(co_e.all_domain_constraints(env_override=y_env, port_subset=v_all))
    for k in cluster:
        lk = co_e.compile_component_rel(k, tau_a, sig_b, env=y_env)
        sol.add(z3.Implies(s[k], lk))
    for grp_comps, grp_ports in bg_groups:
        grp_touch = [s[k] for k in cluster if set(co_e.comps[k].footprint) & grp_ports]
        if grp_touch:
            touch_cond = _z3_or(ctx, grp_touch)
            for bc in grp_comps:
                lbg = co_e.compile_component_rel(bc, tau_a, sig_b, env=y_env)
                sol.add(z3.Implies(touch_cond, lbg))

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

    rem_b = _rem_budget()
    if rem_b is None:
        return None, None, None
    sol.set("timeout", rem_b)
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
    *,
    skip_forward: bool = False,
    z_env: dict[str, list[z3.ExprRef]] | None = None,
    pi_exprs: dict[str, list[z3.ExprRef]] | None = None,
    pi_def_map: dict[str, z3.BoolRef] | None = None,
    max_subset_size: int | None = None,
    budget_state: dict[str, bool] | None = None,
) -> tuple[bool | None, list[str] | None, F1Counterexample | None]:
    """Forward QE-CEGAR + Maximal-Grow Backward CEGAR for QF_LRA |C_r| > 6."""
    if max_subset_size is not None and max_subset_size < 3:
        return True, None, None

    ctx = co_d.ctx
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}
    v_cluster = sorted({w for k in cluster for w in co_e.comps[k].footprint})
    v_all = sorted(set(v_cluster) | {w for bc in sub_bg_cluster for w in co_e.comps[bc].footprint})
    bg_groups = _sub_bg_groups(co_e, sub_bg_cluster)

    def _rem_budget() -> int | None:
        elapsed_ms = (time.perf_counter() - t0_loop) * 1000.0
        rem_loop_float = float(caps.per_loop_timeout_ms) - elapsed_ms
        if budget_state is not None:
            budget_state["last_call_throttled"] = rem_loop_float < float(caps.per_call_timeout_ms)
        if rem_loop_float <= 0.0:
            return None
        return max(1, min(caps.per_call_timeout_ms, int(rem_loop_float)))

    # 1. Forward verification (direct QF check + per-group Tactic('qe') CEGAR when bg_groups != []).
    if not skip_forward:
        fz_env = z_env if z_env is not None else co_d.make_fresh_port_env("__f1c_fz")[0]
        if pi_exprs is None or pi_def_map is None:
            f_pi_exprs, f_pi_def_map = compile_port_map_with_defs(
                co_d, co_e, transport, fz_env, target_ports_e=v_cluster
            )
        else:
            f_pi_exprs, f_pi_def_map = pi_exprs, pi_def_map

        lam_ports_all = sorted(
            {p for k in cluster for j in lam_map.get(k, []) for p in co_d.comps[j].footprint}
            | {sp for w in v_cluster if w in pi_map for sp in pi_map[w].source_ports}
        )
        j_cs_map: dict[str, list[z3.BoolRef]] = {}
        lk_pi_map: dict[str, z3.BoolRef] = {}
        for k in cluster:
            j_cs_map[k] = [
                co_d.compile_component_rel(j, edit_a, bnd_b, env=fz_env)
                for j in lam_map.get(k, [])
            ]
            lk_pi_map[k] = co_e.compile_component_rel(k, tau_a, sig_b, env=f_pi_exprs)

        # Step 1a: Direct quantifier-free forward check on V_cluster.
        s_f = {k: z3.Bool(f"__f1cf_{k}", ctx=ctx) for k in cluster}
        sf = z3.Solver(ctx=ctx)
        sf.add(z3.PbGe([(s_f[k], 1) for k in cluster], 3))
        if max_subset_size is not None:
            sf.add(z3.PbLe([(s_f[k], 1) for k in cluster], max_subset_size))
        sf.add(co_d.all_domain_constraints(env_override=fz_env, port_subset=lam_ports_all))
        for k in cluster:
            if j_cs_map[k]:
                sf.add(z3.Implies(s_f[k], _z3_and(ctx, j_cs_map[k])))
        direct_bad: list[z3.BoolRef] = []
        for w in v_cluster:
            w_act = _z3_or(ctx, [s_f[k] for k in cluster if w in co_e.comps[k].footprint])
            direct_bad.append(z3.And(w_act, z3.Not(f_pi_def_map[w])))
            direct_bad.append(
                z3.And(
                    w_act,
                    z3.Not(co_e.domain_constraint_for_port(w, var_override=f_pi_exprs[w])),
                )
            )
        for k in cluster:
            direct_bad.append(z3.And(s_f[k], z3.Not(lk_pi_map[k])))
        sf.add(_z3_or(ctx, direct_bad))

        rem_ms = _rem_budget()
        if rem_ms is None:
            return None, None, None
        sf.set("timeout", rem_ms)
        res_sf = sf.check()
        if res_sf == z3.unknown:
            return None, None, None
        if res_sf == z3.sat:
            m = sf.model()
            u_raw = [k for k in cluster if z3.is_true(m.eval(s_f[k], model_completion=True))]
            v_raw = sorted({w for k in u_raw for w in co_e.comps[k].footprint})
            lam_ports_u = sorted(
                {p for k in u_raw for j in lam_map.get(k, []) for p in co_d.comps[j].footprint}
                | {sp for w in v_raw if w in pi_map for sp in pi_map[w].source_ports}
            )
            z_wit = _decode_bindings(co_d, m, lam_ports_u, fz_env)
            y_wit = [
                PortValueBinding(
                    port_id=w,
                    value=co_e.decode_port_val(m, w, env=f_pi_exprs),
                )
                for w in v_raw
            ]
            return (
                False,
                u_raw,
                F1Counterexample(
                    kind="f1_counterexample",
                    subset_U=u_raw,
                    raw_subset=u_raw,
                    edit_id=edit_a,
                    boundary_id=bnd_b,
                    direction="forward",
                    y_witness=y_wit,
                    z_witness=z_wit,
                ),
            )

        # Step 1b: Per-group Tactic('qe') forward CEGAR for subnetwork_background groups.
        z_vars_flat = [v for pid in lam_ports_all for v in fz_env[pid]]
        for grp_comps, grp_ports in bg_groups:
            grp_cluster_ks = [k for k in cluster if set(co_e.comps[k].footprint) & grp_ports]
            if not grp_cluster_ks:
                continue
            grp_cluster_ports = sorted(set(v_cluster) & grp_ports)
            s_g = {k: z3.Bool(f"__f1cfg_{k}", ctx=ctx) for k in cluster}
            sf_bg = z3.Solver(ctx=ctx)
            sf_bg.add(z3.PbGe([(s_g[k], 1) for k in cluster], 3))
            if max_subset_size is not None:
                sf_bg.add(z3.PbLe([(s_g[k], 1) for k in cluster], max_subset_size))
            sf_bg.add(_z3_or(ctx, [s_g[k] for k in grp_cluster_ks]))
            sf_bg.add(co_d.all_domain_constraints(env_override=fz_env, port_subset=lam_ports_all))
            for k in cluster:
                if j_cs_map[k]:
                    sf_bg.add(z3.Implies(s_g[k], _z3_and(ctx, j_cs_map[k])))
                sf_bg.add(z3.Implies(s_g[k], lk_pi_map[k]))
            for w in v_cluster:
                w_act = _z3_or(ctx, [s_g[k] for k in cluster if w in co_e.comps[k].footprint])
                sf_bg.add(
                    z3.Implies(
                        w_act,
                        z3.And(
                            f_pi_def_map[w],
                            co_e.domain_constraint_for_port(w, var_override=f_pi_exprs[w]),
                        ),
                    )
                )

            q_grp_env, _, _ = co_e.make_fresh_port_env("__f1cfq", port_ids=sorted(grp_ports))
            poly_cache: dict[tuple[str, ...], z3.BoolRef] = {}
            while True:
                rem_ms = _rem_budget()
                if rem_ms is None:
                    return None, None, None
                sf_bg.set("timeout", rem_ms)
                r_out = sf_bg.check()
                if r_out == z3.unknown:
                    return None, None, None
                if r_out == z3.unsat:
                    break

                m_out = sf_bg.model()
                u_star = [k for k in cluster if z3.is_true(m_out.eval(s_g[k], model_completion=True))]
                z_subs = [(v, m_out.eval(v, model_completion=True)) for v in z_vars_flat]

                v_u_star = {w for k in u_star for w in co_e.comps[k].footprint}
                for k in cluster:
                    if max_subset_size is not None and len(u_star) >= max_subset_size:
                        break
                    if k in u_star:
                        continue
                    k_fp = set(co_e.comps[k].footprint)
                    if not ((k_fp & grp_ports) - v_u_star):
                        continue
                    rem_ms = _rem_budget()
                    if rem_ms is None:
                        return None, None, None
                    chk_f = z3.Solver(ctx=ctx)
                    chk_f.set("timeout", rem_ms)
                    if j_cs_map[k]:
                        cs_expr = _z3_and(ctx, j_cs_map[k])
                        chk_f.add(z3.substitute(cs_expr, z_subs) if z_subs else cs_expr)
                    for kw in k_fp:
                        pd_expr = f_pi_def_map[kw]
                        ed_expr = co_e.domain_constraint_for_port(kw, var_override=f_pi_exprs[kw])
                        chk_f.add(z3.substitute(pd_expr, z_subs) if z_subs else pd_expr)
                        chk_f.add(z3.substitute(ed_expr, z_subs) if z_subs else ed_expr)
                    lk_expr = lk_pi_map[k]
                    chk_f.add(z3.substitute(lk_expr, z_subs) if z_subs else lk_expr)
                    res_cf = chk_f.check()
                    if res_cf == z3.unknown:
                        return None, None, None
                    if res_cf == z3.sat:
                        u_star.append(k)
                        v_u_star.update(k_fp)

                pin_ports = tuple(sorted(grp_ports & v_u_star))
                free_ports = sorted(grp_ports - set(pin_ports))

                inner_env, _, _ = co_e.make_fresh_port_env("__f1cfi", port_ids=sorted(grp_ports))
                rem_ms = _rem_budget()
                if rem_ms is None:
                    return None, None, None
                inner = z3.Solver(ctx=ctx)
                inner.set("timeout", rem_ms)
                inner.add(co_e.all_domain_constraints(env_override=inner_env, port_subset=sorted(grp_ports)))
                for w in pin_ports:
                    for iv, pe in zip(inner_env[w], f_pi_exprs[w]):
                        inner.add(iv == m_out.eval(pe, model_completion=True))
                for bc in grp_comps:
                    inner.add(co_e.compile_component_rel(bc, tau_a, sig_b, env=inner_env))
                res_in = inner.check()
                if res_in == z3.unknown:
                    return None, None, None
                if res_in == z3.unsat:
                    v_raw = sorted(v_u_star)
                    lam_ports_u = sorted(
                        {p for k in u_star for j in lam_map.get(k, []) for p in co_d.comps[j].footprint}
                        | {sp for w in v_raw if w in pi_map for sp in pi_map[w].source_ports}
                    )
                    z_wit = _decode_bindings(co_d, m_out, lam_ports_u, fz_env)
                    y_wit = [
                        PortValueBinding(
                            port_id=w,
                            value=co_e.decode_port_val(m_out, w, env=f_pi_exprs),
                        )
                        for w in v_raw
                    ]
                    return (
                        False,
                        u_star,
                        F1Counterexample(
                            kind="f1_counterexample",
                            subset_U=u_star,
                            raw_subset=u_star,
                            edit_id=edit_a,
                            boundary_id=bnd_b,
                            direction="forward",
                            y_witness=y_wit,
                            z_witness=z_wit,
                        ),
                    )

                if pin_ports not in poly_cache:
                    q_dom = co_e.all_domain_constraints(
                        env_override=q_grp_env, port_subset=sorted(grp_ports)
                    )
                    q_rels = [
                        co_e.compile_component_rel(bc, tau_a, sig_b, env=q_grp_env)
                        for bc in grp_comps
                    ]
                    if not free_ports:
                        poly_cache[pin_ports] = _z3_and(ctx, [q_dom] + q_rels)
                    else:
                        free_vars = [v for w in free_ports for v in q_grp_env[w]]
                        g_f = z3.Goal(ctx=ctx)
                        g_f.add(z3.Exists(free_vars, _z3_and(ctx, [q_dom] + q_rels)))
                        rem_ms = _rem_budget()
                        if rem_ms is None:
                            return None, None, None
                        try:
                            qe_res = z3.TryFor(z3.Tactic("qe", ctx=ctx), rem_ms)(g_f)
                        except z3.Z3Exception:
                            return None, None, None
                        allowed_ids = {v.get_id() for w in pin_ports for v in q_grp_env[w]}
                        proj_poly = _collect_qe_result(qe_res, ctx, allowed_ids)
                        if proj_poly is None:
                            return None, None, None
                        poly_cache[pin_ports] = proj_poly

                pin_subs = [
                    (qv, pv) for w in pin_ports for qv, pv in zip(q_grp_env[w], f_pi_exprs[w])
                ]
                feasible_on_pi = (
                    z3.substitute(poly_cache[pin_ports], pin_subs)
                    if pin_subs
                    else poly_cache[pin_ports]
                )
                pin_set = set(pin_ports)
                inactive_rest = [
                    z3.Not(
                        _z3_or(ctx, [s_g[k] for k in cluster if w in co_e.comps[k].footprint])
                    )
                    for w in grp_cluster_ports
                    if w not in pin_set
                ]
                if inactive_rest:
                    sf_bg.add(z3.Implies(_z3_and(ctx, inactive_rest), z3.Not(feasible_on_pi)))
                else:
                    sf_bg.add(z3.Not(feasible_on_pi))

    # 2. Backward CEGAR verification.
    s = {k: z3.Bool(f"__f1c_{k}", ctx=ctx) for k in cluster}
    outer = z3.Solver(ctx=ctx)
    outer.add(z3.PbGe([(s[k], 1) for k in cluster], 3))
    if max_subset_size is not None:
        outer.add(z3.PbLe([(s[k], 1) for k in cluster], max_subset_size))
    outer.add(co_e.all_domain_constraints(env_override=y_env, port_subset=v_all))
    for k in cluster:
        lk = co_e.compile_component_rel(k, tau_a, sig_b, env=y_env)
        outer.add(z3.Implies(s[k], lk))
    for grp_comps, grp_ports in bg_groups:
        grp_touch = [s[k] for k in cluster if set(co_e.comps[k].footprint) & grp_ports]
        if grp_touch:
            touch_cond = _z3_or(ctx, grp_touch)
            for bc in grp_comps:
                lbg = co_e.compile_component_rel(bc, tau_a, sig_b, env=y_env)
                outer.add(z3.Implies(touch_cond, lbg))

    y_vars_flat = [v for w in v_cluster for v in y_env[w]]
    rel_k_cache = {k: co_e.compile_component_rel(k, tau_a, sig_b, env=y_env) for k in cluster}
    z_in_env, _, _ = co_d.make_fresh_port_env("__f1cin")
    pi_in_exprs, pi_in_def_map = compile_port_map_with_defs(
        co_d, co_e, transport, z_in_env, target_ports_e=v_cluster
    )

    while True:
        rem_ms = _rem_budget()
        if rem_ms is None:
            return None, None, None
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
                if max_subset_size is not None and len(u_grow) >= max_subset_size:
                    break
                if k not in u_grow:
                    rem_ms = _rem_budget()
                    if rem_ms is None:
                        return None, None, None
                    chk = z3.Solver(ctx=ctx)
                    chk.set("timeout", rem_ms)
                    chk.add(z3.substitute(rel_k_cache[k], y_subs) if y_subs else rel_k_cache[k])
                    res_chk = chk.check()
                    if res_chk == z3.unknown:
                        return None, None, None
                    if res_chk == z3.sat:
                        u_grow.append(k)
            u_star = u_grow

        lam_j = sorted({j for k in u_star for j in lam_map.get(k, [])})
        v_u = sorted({w for k in u_star for w in co_e.comps[k].footprint})
        if not lam_j:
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
                    direction="empty_anchor",
                    y_witness=y_wit,
                    z_witness=None,
                ),
            )
        pi_in_def = _z3_and(ctx, [pi_in_def_map[w] for w in v_u])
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
        rem_ms = _rem_budget()
        if rem_ms is None:
            return None, None, None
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
        if not z_in_q:
            proj_poly = _z3_and(ctx, qe_cs)
        else:
            rem_ms = _rem_budget()
            if rem_ms is None:
                return None, None, None
            g = z3.Goal(ctx=ctx)
            g.add(z3.Exists(z_in_q, _z3_and(ctx, qe_cs)))
            try:
                qe_res = z3.TryFor(z3.Tactic("qe", ctx=ctx), rem_ms)(g)
            except z3.Z3Exception:
                return None, None, None
            allowed_ids = {v.get_id() for w in v_u for v in y_env[w]}
            proj_poly = _collect_qe_result(qe_res, ctx, allowed_ids)
            if proj_poly is None:
                return None, None, None
        not_in_u = [s[k] for k in cluster if k not in u_star]
        outer.add(_z3_or(ctx, not_in_u + [z3.Not(proj_poly)]))


def _cluster_has_only_bounded_discrete_sorts(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    cluster: Sequence[str],
    sub_bg_cluster: Sequence[str],
) -> bool:
    """Return True iff every port in cluster/anchors/bg uses bounded finite sorts (or IntSort span <= 64)."""
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}
    v_cluster = {w for k in cluster for w in co_e.comps[k].footprint}
    v_all = v_cluster | {w for bc in sub_bg_cluster for w in co_e.comps[bc].footprint}
    lam_j = {j for k in cluster for j in lam_map.get(k, [])}
    lam_ports = {
        p for j in lam_j for p in co_d.comps[j].footprint
    } | {sp for w in v_cluster if w in pi_map for sp in pi_map[w].source_ports}
    sorts_seen: list[ScalarSortUnion] = []
    for pid in lam_ports:
        sorts_seen.extend(co_d._port_field_sorts[pid])
    for w in v_all:
        sorts_seen.extend(co_e._port_field_sorts[w])
    for s in sorts_seen:
        if isinstance(s, (BoolSort, EnumSort, IntRangeSort, FiniteSetSort, SymbolicParamSort)):
            continue
        if (
            isinstance(s, IntSort)
            and s.lower_bound is not None
            and s.upper_bound is not None
            and (s.upper_bound - s.lower_bound + 1) <= 64
        ):
            continue
        return False
    return True


def _stage4_qf_witness_subst_cluster(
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
    *,
    skip_forward: bool = False,
    t0_loop: float | None = None,
    caps: KernelResourceCaps | None = None,
    max_subset_size: int | None = None,
    budget_state: dict[str, bool] | None = None,
) -> tuple[bool | None, list[str] | None, F1Counterexample | None] | None:
    """Quantifier-free selector-folded Stage-4 solver using direct witness-port substitution.

    Returns ``None`` if witness-port substitution is structurally inapplicable to ``cluster``
    (e.g. non-invertible ``pi`` or dynamic background ports during forward sweep).
    """
    if max_subset_size is not None and max_subset_size < 3:
        return True, None, None

    ctx = co_d.ctx
    lam_map = {am.model_comp: list(am.target_comps) for am in transport.lam}
    pi_map = {pm.target_port: pm for pm in transport.pi}
    v_cluster = sorted({w for k in cluster for w in co_e.comps[k].footprint})
    v_cluster_set = set(v_cluster)
    v_all = sorted(v_cluster_set | {w for bc in sub_bg_cluster for w in co_e.comps[bc].footprint})
    bg_groups = _sub_bg_groups(co_e, sub_bg_cluster)
    bg_ports_all = sorted({w for _, gports in bg_groups for w in gports})
    always_active_ports = {
        w for w in v_cluster_set if all(w in co_e.comps[k].footprint for k in cluster)
    }
    dyn_bg_ports = sorted(set(bg_ports_all) - always_active_ports)
    if not skip_forward and bg_groups and dyn_bg_ports:
        return None

    needed_d: dict[str, set[str]] = {}
    for k in cluster:
        j_list = lam_map.get(k, [])
        for j in j_list:
            if co_d.is_unstated_rel(j, edit_a, bnd_b):
                return None
        needed_d[k] = {p for j in j_list for p in co_d.comps[j].footprint} | {
            sp for w in co_e.comps[k].footprint if w in pi_map for sp in pi_map[w].source_ports
        }
    all_needed_d = sorted({p for ks in needed_d.values() for p in ks})

    witness_w: dict[str, str] = {}
    for p in all_needed_d:
        req_ks = [k for k in cluster if p in needed_d[k]]
        found_w: str | None = None
        for w in v_cluster:
            pm = pi_map.get(w)
            if (
                pm is not None
                and pm.value_map is None
                and pm.expr_map is not None
                and len(pm.expr_map.nodes) == 1
                and pm.expr_map.root_idx == 0
                and isinstance(pm.expr_map.nodes[0], ExprVar)
                and pm.expr_map.nodes[0].port_id == p
                and z3.is_true(pi_def_map[w])
                and len(z_env[p]) == len(y_env[w])
                and all(zv.sort() == yv.sort() for zv, yv in zip(z_env[p], y_env[w]))
                and all(w in co_e.comps[k].footprint for k in req_ks)
            ):
                found_w = w
                break
        if found_w is None:
            return None
        witness_w[p] = found_w

    t0_eff = t0_loop if t0_loop is not None else time.perf_counter()

    def _rem_budget() -> int | None:
        elapsed = (time.perf_counter() - t0_eff) * 1000.0
        if caps is not None:
            rem_loop_float = float(caps.per_loop_timeout_ms) - elapsed
            if budget_state is not None:
                budget_state["last_call_throttled"] = rem_loop_float < float(caps.per_call_timeout_ms)
            if rem_loop_float <= 0.0:
                return None
            return max(1, min(caps.per_call_timeout_ms, int(rem_loop_float)))
        if elapsed >= timeout_ms:
            return None
        return max(1, int(timeout_ms - elapsed))

    # 1. Quantifier-free selector-folded forward check over 3 <= |U| <= max_subset_size.
    if not skip_forward:
        lam_ports = list(all_needed_d)
        s_f = {k: z3.Bool(f"__f1qff_{k}", ctx=ctx) for k in cluster}
        sf = z3.Solver(ctx=ctx)
        sf.add(z3.PbGe([(s_f[k], 1) for k in cluster], 3))
        if max_subset_size is not None:
            sf.add(z3.PbLe([(s_f[k], 1) for k in cluster], max_subset_size))
        sf.add(co_d.all_domain_constraints(env_override=z_env, port_subset=lam_ports))
        for k in cluster:
            j_cs = [
                co_d.compile_component_rel(j, edit_a, bnd_b, env=z_env)
                for j in lam_map.get(k, [])
            ]
            if j_cs:
                sf.add(z3.Implies(s_f[k], _z3_and(ctx, j_cs)))

        direct_bad: list[z3.BoolRef] = []
        for w in v_cluster:
            w_act = _z3_or(ctx, [s_f[k] for k in cluster if w in co_e.comps[k].footprint])
            direct_bad.append(z3.And(w_act, z3.Not(pi_def_map[w])))
            direct_bad.append(
                z3.And(
                    w_act,
                    z3.Not(co_e.domain_constraint_for_port(w, var_override=pi_exprs[w])),
                )
            )
        for k in cluster:
            lk_pi = co_e.compile_component_rel(k, tau_a, sig_b, env=pi_exprs)
            direct_bad.append(z3.And(s_f[k], z3.Not(lk_pi)))

        bg_bad: list[z3.BoolRef] = []
        if bg_groups:
            eff_env = {w: pi_exprs[w] for w in bg_ports_all}
            for grp_comps, grp_ports in bg_groups:
                grp_touch = [s_f[k] for k in cluster if set(co_e.comps[k].footprint) & grp_ports]
                if grp_touch:
                    touch_cond = _z3_or(ctx, grp_touch)
                    for bc in grp_comps:
                        lbg = co_e.compile_component_rel(bc, tau_a, sig_b, env=eff_env)
                        bg_bad.append(z3.And(touch_cond, z3.Not(lbg)))

        sf.add(_z3_or(ctx, direct_bad + bg_bad))
        rem_fwd = _rem_budget()
        if rem_fwd is None:
            return None, None, None
        sf.set("timeout", rem_fwd)
        res_f = sf.check()
        if res_f == z3.unknown:
            return None, None, None
        if res_f == z3.sat:
            m = sf.model()
            u_raw = [k for k in cluster if z3.is_true(m.eval(s_f[k], model_completion=True))]
            v_raw = sorted({w for k in u_raw for w in co_e.comps[k].footprint})
            lam_ports_u = sorted(
                {p for k in u_raw for j in lam_map.get(k, []) for p in co_d.comps[j].footprint}
                | {sp for w in v_raw if w in pi_map for sp in pi_map[w].source_ports}
            )
            z_wit = _decode_bindings(co_d, m, lam_ports_u, z_env)
            y_wit = [
                PortValueBinding(
                    port_id=w,
                    value=co_e.decode_port_val(m, w, env=pi_exprs),
                )
                for w in v_raw
            ]
            return (
                False,
                u_raw,
                F1Counterexample(
                    kind="f1_counterexample",
                    subset_U=u_raw,
                    raw_subset=u_raw,
                    edit_id=edit_a,
                    boundary_id=bnd_b,
                    direction="forward",
                    y_witness=y_wit,
                    z_witness=z_wit,
                ),
            )

    # 2. Pure quantifier-free selector-folded backward check via witness_w substitution.
    s = {k: z3.Bool(f"__f1s4qfb_{k}", ctx=ctx) for k in cluster}
    sol = z3.Solver(ctx=ctx)
    sol.add(z3.PbGe([(s[k], 1) for k in cluster], 3))
    if max_subset_size is not None:
        sol.add(z3.PbLe([(s[k], 1) for k in cluster], max_subset_size))
    sol.add(co_e.all_domain_constraints(env_override=y_env, port_subset=v_all))
    for k in cluster:
        lk = co_e.compile_component_rel(k, tau_a, sig_b, env=y_env)
        sol.add(z3.Implies(s[k], lk))
    for grp_comps, grp_ports in bg_groups:
        grp_touch = [s[k] for k in cluster if set(co_e.comps[k].footprint) & grp_ports]
        if grp_touch:
            touch_cond = _z3_or(ctx, grp_touch)
            for bc in grp_comps:
                lbg = co_e.compile_component_rel(bc, tau_a, sig_b, env=y_env)
                sol.add(z3.Implies(touch_cond, lbg))

    subst_z_env: dict[str, list[z3.ExprRef]] = dict(z_env)
    z_to_y: list[tuple[z3.ExprRef, z3.ExprRef]] = []
    for p in all_needed_d:
        wy = y_env[witness_w[p]]
        subst_z_env[p] = wy
        z_to_y.extend(zip(z_env[p], wy))

    bad_back: list[z3.BoolRef] = []
    for p in all_needed_d:
        p_act = _z3_or(ctx, [s[k] for k in cluster if p in needed_d[k]])
        bad_back.append(
            z3.And(
                p_act,
                z3.Not(co_d.domain_constraint_for_port(p, var_override=y_env[witness_w[p]])),
            )
        )
    for k in cluster:
        j_cs_sub = [
            co_d.compile_component_rel(j, edit_a, bnd_b, env=subst_z_env)
            for j in lam_map.get(k, [])
        ]
        if j_cs_sub:
            bad_back.append(z3.And(s[k], z3.Not(_z3_and(ctx, j_cs_sub))))
    for w in v_cluster:
        w_act = _z3_or(ctx, [s[k] for k in cluster if w in co_e.comps[k].footprint])
        eq_w = _port_vars_eq(ctx, y_env[w], pi_exprs[w])
        def_sub = z3.substitute(pi_def_map[w], z_to_y) if z_to_y else pi_def_map[w]
        eq_sub = z3.substitute(eq_w, z_to_y) if z_to_y else eq_w
        bad_back.append(z3.And(w_act, z3.Or(z3.Not(def_sub), z3.Not(eq_sub))))

    sol.add(_z3_or(ctx, bad_back))
    rem_b = _rem_budget()
    if rem_b is None:
        return None, None, None
    sol.set("timeout", rem_b)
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


@reports_approximate_values
def verify_f1_portfolio(
    co_d: CompiledOrg | OrganizationIR,
    co_e: CompiledOrg | OrganizationIR,
    transport: TransportIR,
    active_gamma: Sequence[str],
    contract_pairs: Sequence[tuple[str, str]],
    subnetwork_background: Sequence[str] = (),
    cfs_semantics_mode: SemanticsMode = "strengthened_v1",
    caps: KernelResourceCaps | None = None,
    indices: DeclaredIndices | None = None,
    claim_name: str = "verify_f1_portfolio",
    *,
    overall_deadline: float | None = None,
) -> VerdictEnvelope:
    """Execute the 4-stage hybrid (F1) verification portfolio across all (a, b) in C."""
    active_caps = caps if caps is not None else KernelResourceCaps()
    active_indices = indices if indices is not None else _default_indices()
    gamma_list = list(dict.fromkeys(active_gamma))
    sub_bg_list = list(dict.fromkeys(subnetwork_background))
    pairs_list = list(dict.fromkeys(contract_pairs))

    co_d, co_e = ensure_shared_context(co_d, co_e)

    def _make_verdict(
        status: Literal["certified", "conditional_certified", "refuted", "unsettled", "timeout"],
        cex: ExposureDefect | F1Counterexample | TimeoutDiagnostic | None,
        details: dict[str, Any],
        *,
        unsettled_reasons: Sequence[str] = (),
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
            unsettled_reasons=list(unsettled_reasons),
            counterexample=cex,
            details_json=json.dumps(details, sort_keys=True, allow_nan=False),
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

    _validate_e_comps(co_e, sub_bg_list, "subnetwork_background")

    tau_map = {m.src_edit: m.dst_edit for m in transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in transport.sigma}
    for a, b in pairs_list:
        if a not in tau_map or b not in sig_map:
            raise CFSIRError(
                f"Transport {transport.transport_id!r} does not map contract pair ({a!r}, {b!r}).",
                edit_id=a,
                boundary_id=b,
            )
        _validate_edit_boundary(co_d, co_e, a, b, tau_map[a], sig_map[b])

    _validate_pi_for_ports(co_d, co_e, transport, gamma_list, require_present=True)

    clusters = connected_clusters_gamma(
        co_d,
        co_e,
        transport,
        gamma_list,
        sub_bg_list,
        cfs_semantics_mode=cfs_semantics_mode,
    )
    v_gamma = sorted({w for k in gamma_list for w in co_e.comps[k].footprint})
    v_bg_all = sorted(
        set(v_gamma) | {w for bc in sub_bg_list for w in co_e.comps[bc].footprint}
    )
    has_ext_bg_ports = bool(set(v_bg_all) - set(v_gamma))
    fold_forward_valid = (not has_ext_bg_ports) and (len(sub_bg_list) == 0)

    checked_subsets = 0
    stages_used: list[str] = []

    t0_portfolio = time.perf_counter()
    eff_overall_deadline = overall_deadline
    if eff_overall_deadline is None and active_caps.overall_timeout_ms is not None:
        eff_overall_deadline = t0_portfolio + max(1, int(active_caps.overall_timeout_ms)) / 1000.0

    def _rem_loop_for_pair(t0_ref: float) -> tuple[float, bool]:
        now = time.perf_counter()
        pair_rem = float(active_caps.per_loop_timeout_ms) - (now - t0_ref) * 1000.0
        if eff_overall_deadline is None:
            return pair_rem, False
        ov_rem = (eff_overall_deadline - now) * 1000.0
        if ov_rem < pair_rem:
            return ov_rem, True
        return pair_rem, False

    def _timeout_verdict(
        stage: str,
        t0_ref: float,
        partial_subset: Sequence[str],
        *,
        throttled_by_loop: bool = False,
        used_overall: bool = False,
    ) -> VerdictEnvelope:
        ref_t0 = t0_portfolio if used_overall else t0_ref
        eff_loop_cap = float(
            active_caps.overall_timeout_ms
            if (used_overall and active_caps.overall_timeout_ms is not None)
            else active_caps.per_loop_timeout_ms
        )
        elapsed_diag = max(0.0, (time.perf_counter() - ref_t0) * 1000.0)
        limit_diag = (
            eff_loop_cap
            if (elapsed_diag >= eff_loop_cap or throttled_by_loop or used_overall)
            else float(min(active_caps.per_call_timeout_ms, eff_loop_cap))
        )
        return _make_verdict(
            "timeout",
            TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage=stage,
                elapsed_ms=elapsed_diag,
                limit_ms=limit_diag,
                partial_subset_checked=list(partial_subset),
            ),
            {
                "subsets_checked": checked_subsets,
                "clusters": clusters,
                "per_call_timeout_ms": active_caps.per_call_timeout_ms,
                "per_loop_timeout_ms": active_caps.per_loop_timeout_ms,
                "overall_timeout_ms": active_caps.overall_timeout_ms,
                "elapsed_ms": elapsed_diag,
            },
        )

    lam_map_f1 = {am.model_comp: list(am.target_comps) for am in transport.lam}
    all_lam_j_f1 = sorted({j for k in gamma_list for j in lam_map_f1.get(k, [])})
    e_pairs_f1 = [(tau_map[a], sig_map[b]) for a, b in pairs_list]
    any_f1_unstated = bool(
        co_d.unstated_triples_for(all_lam_j_f1, pairs_list)
        or co_e.unstated_triples_for([*gamma_list, *sub_bg_list], e_pairs_f1)
    )
    if any_f1_unstated:
        z_env_u, _, _ = co_d.make_fresh_port_env("__f1z")
        y_env_u, _, _ = co_e.make_fresh_port_env("__f1y")
        pi_exprs_u, pi_def_map_u = compile_port_map_with_defs(
            co_d, co_e, transport, z_env_u, target_ports_e=v_gamma
        )
        unsettled_accum: set[str] = set()
        stages_used.append("partial_stated_subset_sweep")
        for a, b in pairs_list:
            ta, sb = tau_map[a], sig_map[b]
            t0_pair = time.perf_counter()
            budget_state_u: dict[str, bool] = {"last_call_throttled": False}
            for cluster in clusters:
                stated_ge2: list[str] = []
                for k in cluster:
                    rem_loop, used_ov_k = _rem_loop_for_pair(t0_pair)
                    if rem_loop <= 0.0:
                        return _timeout_verdict(
                            "f1_partial_singleton",
                            t0_pair,
                            [k],
                            throttled_by_loop=True,
                            used_overall=used_ov_k,
                        )
                    bg_k_ge2 = _intersecting_subnetwork_bg(co_e, [k], sub_bg_list)
                    bg_k_single = bg_k_ge2 if cfs_semantics_mode in ("strengthened_v1", "strengthened_v2") else []
                    u_k = co_d.unstated_triples_for(
                        lam_map_f1.get(k, []), [(a, b)]
                    ) + co_e.unstated_triples_for([k, *bg_k_single], [(ta, sb)])
                    u_k_ge2 = co_d.unstated_triples_for(
                        lam_map_f1.get(k, []), [(a, b)]
                    ) + co_e.unstated_triples_for([k, *bg_k_ge2], [(ta, sb)])
                    if not u_k_ge2:
                        stated_ge2.append(k)
                    else:
                        unsettled_accum.update(u_k_ge2)
                    if u_k:
                        unsettled_accum.update(u_k)
                        continue
                    checked_subsets += 1
                    budget_state_u["last_call_throttled"] = rem_loop < float(
                        active_caps.per_call_timeout_ms
                    )
                    rem_ms = max(1, min(active_caps.per_call_timeout_ms, int(rem_loop)))
                    dkind_k = classify_f1_domain(
                        co_d, co_e, transport, [k], sub_bg_list, a, b, ta, sb
                    )
                    ok_k, rtag_k, cex_k = _check_f1_single_subset_compiled(
                        co_d=co_d,
                        co_e=co_e,
                        transport=transport,
                        subset=[k],
                        subnetwork_background=sub_bg_list,
                        edit_a=a,
                        bnd_b=b,
                        tau_a=ta,
                        sig_b=sb,
                        cfs_semantics_mode=cfs_semantics_mode,
                        domain_kind=dkind_k,
                        timeout_ms=rem_ms,
                        skip_forward=False,
                        shared_z_env=z_env_u,
                        shared_y_env=y_env_u,
                        shared_pi_exprs=pi_exprs_u,
                        shared_pi_def_map=pi_def_map_u,
                        budget_state=budget_state_u,
                        per_call_cap=active_caps.per_call_timeout_ms,
                        loop_budget_ms=rem_loop,
                    )
                    if ok_k is None:
                        if rtag_k.startswith("unstated:"):
                            unsettled_accum.update(rtag_k[len("unstated:") :].split(";"))
                            continue
                        return _timeout_verdict(
                            "f1_partial_singleton",
                            t0_pair,
                            [k],
                            throttled_by_loop=budget_state_u["last_call_throttled"],
                            used_overall=(
                                budget_state_u["last_call_throttled"] and used_ov_k
                            ),
                        )
                    if not ok_k:
                        return _make_verdict(
                            "refuted",
                            cex_k,
                            {
                                "exposure_complete": True,
                                "f1_passed": False,
                                "minimal_subset": [k],
                                "subsets_checked": checked_subsets,
                                "clusters": clusters,
                            },
                        )

                if len(stated_ge2) >= 2:
                    sub_clusters = connected_clusters_gamma(
                        co_d,
                        co_e,
                        transport,
                        stated_ge2,
                        sub_bg_list,
                        cfs_semantics_mode=cfs_semantics_mode,
                    )
                    for sc in sub_clusters:
                        if len(sc) < 2:
                            continue
                        sc_dkind = classify_f1_domain(
                            co_d, co_e, transport, sc, sub_bg_list, a, b, ta, sb
                        )
                        for sz in range(2, len(sc) + 1):
                            for sub in itertools.combinations(sc, sz):
                                rem_loop_sub, used_ov_sub = _rem_loop_for_pair(t0_pair)
                                if rem_loop_sub <= 0.0:
                                    return _timeout_verdict(
                                        "f1_partial_subset",
                                        t0_pair,
                                        sub,
                                        throttled_by_loop=True,
                                        used_overall=used_ov_sub,
                                    )
                                checked_subsets += 1
                                budget_state_u["last_call_throttled"] = rem_loop_sub < float(
                                    active_caps.per_call_timeout_ms
                                )
                                rem_sub_ms = max(
                                    1, min(active_caps.per_call_timeout_ms, int(rem_loop_sub))
                                )
                                ok_s, rtag_s, cex_s = _check_f1_single_subset_compiled(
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
                                    domain_kind=sc_dkind,
                                    timeout_ms=rem_sub_ms,
                                    skip_forward=False,
                                    shared_z_env=z_env_u,
                                    shared_y_env=y_env_u,
                                    shared_pi_exprs=pi_exprs_u,
                                    shared_pi_def_map=pi_def_map_u,
                                    budget_state=budget_state_u,
                                    per_call_cap=active_caps.per_call_timeout_ms,
                                    loop_budget_ms=rem_loop_sub,
                                )
                                if ok_s is None:
                                    if rtag_s.startswith("unstated:"):
                                        unsettled_accum.update(
                                            rtag_s[len("unstated:") :].split(";")
                                        )
                                        continue
                                    return _timeout_verdict(
                                        "f1_partial_subset",
                                        t0_pair,
                                        sub,
                                        throttled_by_loop=budget_state_u["last_call_throttled"],
                                        used_overall=(
                                            budget_state_u["last_call_throttled"] and used_ov_sub
                                        ),
                                    )
                                if not ok_s:
                                    return _make_verdict(
                                        "refuted",
                                        cex_s,
                                        {
                                            "exposure_complete": True,
                                            "f1_passed": False,
                                            "minimal_subset": list(sub),
                                            "subsets_checked": checked_subsets,
                                            "clusters": clusters,
                                        },
                                    )

        if unsettled_accum:
            sorted_u = sorted(unsettled_accum)
            return _make_verdict(
                "unsettled",
                None,
                {
                    "exposure_complete": True,
                    "f1_passed": None,
                    "clusters": clusters,
                    "subsets_checked": checked_subsets,
                    "stages_used": sorted(set(stages_used)),
                    "unsettled_reasons": sorted_u,
                },
                unsettled_reasons=sorted_u,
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

    fin_deadline = time.perf_counter() + active_caps.per_loop_timeout_ms / 1000.0
    if eff_overall_deadline is not None:
        fin_deadline = min(fin_deadline, eff_overall_deadline)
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
        deadline=fin_deadline,
    )
    if res_fin_p is not None:
        ok_fin, cex_fin, details_fin = res_fin_p
        if ok_fin:
            return _make_verdict("certified", None, details_fin)
        return _make_verdict("refuted", cex_fin, details_fin)
    if eff_overall_deadline is not None and time.perf_counter() >= eff_overall_deadline:
        return _timeout_verdict(
            "f1_finite_budget", t0_portfolio, gamma_list, throttled_by_loop=True, used_overall=True
        )

    z_env, _, _ = co_d.make_fresh_port_env("__f1z")
    y_env, _, _ = co_e.make_fresh_port_env("__f1y")
    pi_exprs, pi_def_map = compile_port_map_with_defs(
        co_d, co_e, transport, z_env, target_ports_e=v_gamma
    )

    pairs_to_check = list(pairs_list)
    lam_map_fold = {am.model_comp: list(am.target_comps) for am in transport.lam}
    t0_fold: float | None = None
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
        t0_fold = time.perf_counter()
        ctx = co_d.ctx
        cluster_0 = clusters[0]
        pi_map_fold = {pm.target_port: pm for pm in transport.pi}
        lam_ports_fold = sorted(
            {p for k in cluster_0 for j in lam_map_fold[k] for p in co_d.comps[j].footprint}
            | {sp for w in v_gamma if w in pi_map_fold for sp in pi_map_fold[w].source_ports}
        )
        z_q_fold = [v for pid in lam_ports_fold for v in z_env[pid]]

        # Folded Forward over pairs_list x (nonempty U subseteq cluster_0).
        p_sel_f = [z3.Bool(f"__f1pf_{i}", ctx=ctx) for i in range(len(pairs_to_check))]
        s_f = {k: z3.Bool(f"__f1sf_{k}", ctx=ctx) for k in cluster_0}
        sf_fold = z3.Solver(ctx=ctx)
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
        fold_budget_state: dict[str, bool] = {"last_call_throttled": False}
        rem_loop_ff, used_ov_ff = _rem_loop_for_pair(t0_fold)
        if rem_loop_ff <= 0.0:
            return _timeout_verdict(
                "f1_stage1_folded_pair_subset_mbqi",
                t0_fold,
                cluster_0,
                throttled_by_loop=True,
                used_overall=used_ov_ff,
            )
        fold_budget_state["last_call_throttled"] = rem_loop_ff < float(active_caps.per_call_timeout_ms)
        fold_rem_ff = max(1, min(active_caps.per_call_timeout_ms, int(rem_loop_ff)))
        sf_fold.set("timeout", fold_rem_ff)
        res_ff = sf_fold.check()
        if res_ff == z3.unknown:
            return _timeout_verdict(
                "f1_stage1_folded_pair_subset_mbqi",
                t0_fold,
                cluster_0,
                throttled_by_loop=fold_budget_state["last_call_throttled"],
                used_overall=(fold_budget_state["last_call_throttled"] and used_ov_ff),
            )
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
            rem_loop_fb, used_ov_fb = _rem_loop_for_pair(t0_fold)
            if rem_loop_fb <= 0.0:
                return _timeout_verdict(
                    "f1_stage1_folded_pair_subset_mbqi",
                    t0_fold,
                    cluster_0,
                    throttled_by_loop=True,
                    used_overall=used_ov_fb,
                )
            fold_budget_state["last_call_throttled"] = rem_loop_fb < float(active_caps.per_call_timeout_ms)
            fold_rem_fb = max(1, min(active_caps.per_call_timeout_ms, int(rem_loop_fb)))
            sb_fold.set("timeout", fold_rem_fb)
            res_fb = sb_fold.check()
            if res_fb == z3.unknown:
                return _timeout_verdict(
                    "f1_stage1_folded_pair_subset_mbqi",
                    t0_fold,
                    cluster_0,
                    throttled_by_loop=fold_budget_state["last_call_throttled"],
                    used_overall=(fold_budget_state["last_call_throttled"] and used_ov_fb),
                )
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

    for idx_pair, (a, b) in enumerate(pairs_to_check):
        ta, sb = tau_map[a], sig_map[b]
        t0_pair = t0_fold if (idx_pair == 0 and t0_fold is not None) else time.perf_counter()
        if eff_overall_deadline is not None:
            rem_ov_pair = (eff_overall_deadline - t0_pair) * 1000.0
            if rem_ov_pair <= 0.0:
                return _timeout_verdict(
                    "f1_overall_budget",
                    t0_portfolio,
                    gamma_list,
                    throttled_by_loop=True,
                    used_overall=True,
                )
            eff_pair_loop = min(active_caps.per_loop_timeout_ms, max(1, int(rem_ov_pair)))
            eff_pair_caps = replace(active_caps, per_loop_timeout_ms=eff_pair_loop)
            used_ov_pair_cap = rem_ov_pair < float(active_caps.per_loop_timeout_ms)
        else:
            eff_pair_caps = active_caps
            used_ov_pair_cap = False
        budget_state: dict[str, bool] = {"last_call_throttled": False}
        best_u: list[str] | None = None
        best_cex: F1Counterexample | None = None

        # Stage 1: Quantifier-free folded forward check (exact when sub_bg == [] and no ext bg ports).
        stage1_certified_fwd = False
        if fold_forward_valid:
            rem_loop_s1, used_ov_s1 = _rem_loop_for_pair(t0_pair)
            if rem_loop_s1 <= 0.0:
                return _timeout_verdict(
                    "f1_stage1_folded_forward",
                    t0_pair,
                    gamma_list,
                    throttled_by_loop=True,
                    used_overall=used_ov_s1,
                )
            stages_used.append("stage1_folded_forward")
            budget_state["last_call_throttled"] = rem_loop_s1 < float(active_caps.per_call_timeout_ms)
            rem_s1 = max(1, min(active_caps.per_call_timeout_ms, int(rem_loop_s1)))
            ok_fwd, u_fwd, _ = _stage1_folded_forward(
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
                return _timeout_verdict(
                    "f1_stage1_folded_forward",
                    t0_pair,
                    gamma_list,
                    throttled_by_loop=budget_state["last_call_throttled"],
                    used_overall=(budget_state["last_call_throttled"] and used_ov_s1),
                )
            if ok_fwd:
                if fold_forward_valid and not (cfs_semantics_mode == "strict_baseline" and sub_bg_list):
                    stage1_certified_fwd = True
            else:
                assert u_fwd is not None
                rem_shrink_loop, used_ov_sh = _rem_loop_for_pair(t0_pair)
                if rem_shrink_loop <= 0.0:
                    return _timeout_verdict(
                        "f1_shrink_forward",
                        t0_pair,
                        u_fwd,
                        throttled_by_loop=True,
                        used_overall=used_ov_sh,
                    )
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
                    per_loop_timeout_ms=rem_shrink_loop,
                    budget_state=budget_state,
                )
                if timed_out:
                    return _timeout_verdict(
                        "f1_shrink_forward",
                        t0_pair,
                        u_min if u_min is not None else u_fwd,
                        throttled_by_loop=budget_state["last_call_throttled"],
                        used_overall=(budget_state["last_call_throttled"] and used_ov_sh),
                    )
                if u_min is not None and min_cex is not None:
                    if len(u_min) == 1:
                        return _make_verdict(
                            "refuted",
                            min_cex,
                            {
                                "exposure_complete": True,
                                "f1_passed": False,
                                "minimal_subset": u_min,
                                "subsets_checked": checked_subsets,
                                "clusters": clusters,
                            },
                        )
                    best_u = u_min
                    best_cex = min_cex

        # Stage 2 & Stage 3: Interleaved BFS sweep for |U_r| <= 2 across all clusters.
        stages_used.append("stage2_clusters")
        cluster_meta = [
            (
                cluster,
                classify_f1_domain(
                    co_d, co_e, transport, cluster, sub_bg_list, a, b, ta, sb
                ),
                _intersecting_subnetwork_bg(co_e, cluster, sub_bg_list),
            )
            for cluster in clusters
        ]
        if any(cluster for cluster, _, _ in cluster_meta):
            stages_used.append("stage3_bfs_le2")
        for sz in (1, 2):
            if best_u is not None and sz >= len(best_u):
                break
            for cluster, dkind, _ in cluster_meta:
                if sz > len(cluster):
                    continue
                for sub in itertools.combinations(cluster, sz):
                    rem_loop_s3, used_ov_s3 = _rem_loop_for_pair(t0_pair)
                    if rem_loop_s3 <= 0.0:
                        return _timeout_verdict(
                            "f1_stage3_bfs_le2",
                            t0_pair,
                            sub,
                            throttled_by_loop=True,
                            used_overall=used_ov_s3,
                        )
                    checked_subsets += 1
                    budget_state["last_call_throttled"] = rem_loop_s3 < float(
                        active_caps.per_call_timeout_ms
                    )
                    rem_ms = max(1, min(active_caps.per_call_timeout_ms, int(rem_loop_s3)))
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
                        budget_state=budget_state,
                        per_call_cap=active_caps.per_call_timeout_ms,
                        loop_budget_ms=rem_loop_s3,
                    )
                    if ok is None:
                        return _timeout_verdict(
                            "f1_stage3_bfs_le2",
                            t0_pair,
                            sub,
                            throttled_by_loop=budget_state["last_call_throttled"],
                            used_overall=(budget_state["last_call_throttled"] and used_ov_s3),
                        )
                    if not ok:
                        return _make_verdict(
                            "refuted",
                            cex,
                            {
                                "exposure_complete": True,
                                "f1_passed": False,
                                "minimal_subset": list(sub),
                                "subsets_checked": checked_subsets,
                                "clusters": clusters,
                            },
                        )

        if best_cex is not None and best_u is not None and len(best_u) <= 3:
            return _make_verdict(
                "refuted",
                best_cex,
                {
                    "exposure_complete": True,
                    "f1_passed": False,
                    "minimal_subset": best_u,
                    "subsets_checked": checked_subsets,
                    "clusters": clusters,
                },
            )

        # Stage 4: Iterative cardinality-minimal Stage 4 verification for |C_r| >= 3.
        for cluster, dkind, sub_bg_cluster in cluster_meta:
            if len(cluster) < 3:
                continue
            if best_u is not None and len(best_u) <= 3:
                break
            fwd_cleared_cluster = stage1_certified_fwd
            while True:
                max_sz = (len(best_u) - 1) if best_u is not None else None
                if max_sz is not None and max_sz < 3:
                    break
                rem_loop_s4, used_ov_s4 = _rem_loop_for_pair(t0_pair)
                if rem_loop_s4 <= 0.0:
                    return _timeout_verdict(
                        "f1_stage4_dispatch",
                        t0_pair,
                        cluster,
                        throttled_by_loop=True,
                        used_overall=used_ov_s4,
                    )
                budget_state["last_call_throttled"] = rem_loop_s4 < float(
                    active_caps.per_call_timeout_ms
                )
                rem_ms = max(1, min(active_caps.per_call_timeout_ms, int(rem_loop_s4)))

                stage4_handled = True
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
                        skip_forward=fwd_cleared_cluster,
                        t0_loop=t0_pair,
                        caps=eff_pair_caps,
                        max_subset_size=max_sz,
                        budget_state=budget_state,
                    )
                    if ok4 is None:
                        return _timeout_verdict(
                            "f1_stage4_finite_mbqi",
                            t0_pair,
                            cluster,
                            throttled_by_loop=budget_state["last_call_throttled"],
                            used_overall=(
                                budget_state["last_call_throttled"] and used_ov_pair_cap
                            ),
                        )
                    if ok4:
                        break
                    assert u_raw is not None
                    assert cex4 is not None
                    rem_shrink_loop, used_ov_fs = _rem_loop_for_pair(t0_pair)
                    if rem_shrink_loop <= 0.0:
                        return _timeout_verdict(
                            "f1_stage4_finite_shrink",
                            t0_pair,
                            u_raw,
                            throttled_by_loop=True,
                            used_overall=used_ov_fs,
                        )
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
                        per_loop_timeout_ms=rem_shrink_loop,
                        budget_state=budget_state,
                    )
                    if timed_out:
                        return _timeout_verdict(
                            "f1_stage4_finite_shrink",
                            t0_pair,
                            u_min if u_min is not None else u_raw,
                            throttled_by_loop=budget_state["last_call_throttled"],
                            used_overall=(budget_state["last_call_throttled"] and used_ov_fs),
                        )
                    if u_min is None or min_cex is None:
                        stage4_handled = False
                    else:
                        if cex4.direction == "backward" and not fwd_cleared_cluster:
                            fwd_cleared_cluster = True
                        if len(u_min) <= 3:
                            return _make_verdict(
                                "refuted",
                                min_cex,
                                {
                                    "exposure_complete": True,
                                    "f1_passed": False,
                                    "minimal_subset": u_min,
                                    "subsets_checked": checked_subsets,
                                    "clusters": clusters,
                                },
                            )
                        if best_u is None or len(u_min) < len(best_u):
                            best_u = u_min
                            best_cex = min_cex
                            continue
                        break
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
                        eff_pair_caps,
                        y_env,
                        skip_forward=fwd_cleared_cluster,
                        z_env=z_env,
                        pi_exprs=pi_exprs,
                        pi_def_map=pi_def_map,
                        max_subset_size=max_sz,
                        budget_state=budget_state,
                    )
                    if ok4 is None:
                        return _timeout_verdict(
                            "f1_stage4_lra_cegar_qe",
                            t0_pair,
                            cluster,
                            throttled_by_loop=budget_state["last_call_throttled"],
                            used_overall=(
                                budget_state["last_call_throttled"] and used_ov_pair_cap
                            ),
                        )
                    if ok4:
                        break
                    assert u_raw is not None
                    assert cex4 is not None
                    rem_shrink_loop, used_ov_ls = _rem_loop_for_pair(t0_pair)
                    if rem_shrink_loop <= 0.0:
                        return _timeout_verdict(
                            "f1_stage4_lra_shrink",
                            t0_pair,
                            u_raw,
                            throttled_by_loop=True,
                            used_overall=used_ov_ls,
                        )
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
                        per_loop_timeout_ms=rem_shrink_loop,
                        budget_state=budget_state,
                    )
                    if timed_out:
                        return _timeout_verdict(
                            "f1_stage4_lra_shrink",
                            t0_pair,
                            u_min if u_min is not None else u_raw,
                            throttled_by_loop=budget_state["last_call_throttled"],
                            used_overall=(budget_state["last_call_throttled"] and used_ov_ls),
                        )
                    if u_min is None or min_cex is None:
                        stage4_handled = False
                    else:
                        if cex4.direction == "backward" and not fwd_cleared_cluster:
                            fwd_cleared_cluster = True
                        if len(u_min) <= 3:
                            return _make_verdict(
                                "refuted",
                                min_cex,
                                {
                                    "exposure_complete": True,
                                    "f1_passed": False,
                                    "minimal_subset": u_min,
                                    "subsets_checked": checked_subsets,
                                    "clusters": clusters,
                                },
                            )
                        if best_u is None or len(u_min) < len(best_u):
                            best_u = u_min
                            best_cex = min_cex
                            continue
                        break
                elif dkind == "lia_nra" and len(cluster) > 6:
                    qf_res = _stage4_qf_witness_subst_cluster(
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
                        skip_forward=fwd_cleared_cluster,
                        t0_loop=t0_pair,
                        caps=eff_pair_caps,
                        max_subset_size=max_sz,
                        budget_state=budget_state,
                    )
                    if qf_res is not None:
                        stages_used.append("stage4_qf_witness_subst")
                        stage_label = "f1_stage4_qf_witness_subst"
                        shrink_label = "f1_stage4_qf_witness_shrink"
                        ok4, u_raw, cex4 = qf_res
                    elif _cluster_has_only_bounded_discrete_sorts(
                        co_d,
                        co_e,
                        transport,
                        cluster,
                        sub_bg_cluster,
                    ):
                        stages_used.append("stage4_finite_mbqi")
                        stage_label = "f1_stage4_finite_mbqi"
                        shrink_label = "f1_stage4_finite_shrink"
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
                            skip_forward=fwd_cleared_cluster,
                            t0_loop=t0_pair,
                            caps=eff_pair_caps,
                            max_subset_size=max_sz,
                            budget_state=budget_state,
                        )
                    else:
                        stage4_handled = False
                        ok4, u_raw, cex4 = True, None, None

                    if stage4_handled:
                        if ok4 is None:
                            return _timeout_verdict(
                                stage_label,
                                t0_pair,
                                cluster,
                                throttled_by_loop=budget_state["last_call_throttled"],
                                used_overall=(
                                    budget_state["last_call_throttled"] and used_ov_pair_cap
                                ),
                            )
                        if ok4:
                            break
                        assert u_raw is not None
                        assert cex4 is not None
                        rem_shrink_loop, used_ov_ls = _rem_loop_for_pair(t0_pair)
                        if rem_shrink_loop <= 0.0:
                            return _timeout_verdict(
                                shrink_label,
                                t0_pair,
                                u_raw,
                                throttled_by_loop=True,
                                used_overall=used_ov_ls,
                            )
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
                            per_loop_timeout_ms=rem_shrink_loop,
                            budget_state=budget_state,
                        )
                        if timed_out:
                            return _timeout_verdict(
                                shrink_label,
                                t0_pair,
                                u_min if u_min is not None else u_raw,
                                throttled_by_loop=budget_state["last_call_throttled"],
                                used_overall=(budget_state["last_call_throttled"] and used_ov_ls),
                            )
                        if u_min is None or min_cex is None:
                            stage4_handled = False
                        else:
                            if cex4.direction == "backward" and not fwd_cleared_cluster:
                                fwd_cleared_cluster = True
                            if len(u_min) <= 3:
                                return _make_verdict(
                                    "refuted",
                                    min_cex,
                                    {
                                        "exposure_complete": True,
                                        "f1_passed": False,
                                        "minimal_subset": u_min,
                                        "subsets_checked": checked_subsets,
                                        "clusters": clusters,
                                    },
                                )
                            if best_u is None or len(u_min) < len(best_u):
                                best_u = u_min
                                best_cex = min_cex
                                continue
                            break
                else:
                    stage4_handled = False

                if not stage4_handled:
                    stage_name = "stage4_lra_per_subset_qe" if dkind == "lra" else "stage4_per_subset"
                    stages_used.append(stage_name)
                    upper_sz = min(len(cluster), max_sz) if max_sz is not None else len(cluster)
                    found_smaller = False
                    for sz in range(3, upper_sz + 1):
                        for sub in itertools.combinations(cluster, sz):
                            rem_loop_inner, used_ov_in = _rem_loop_for_pair(t0_pair)
                            if rem_loop_inner <= 0.0:
                                return _timeout_verdict(
                                    stage_name,
                                    t0_pair,
                                    sub,
                                    throttled_by_loop=True,
                                    used_overall=used_ov_in,
                                )
                            checked_subsets += 1
                            budget_state["last_call_throttled"] = rem_loop_inner < float(
                                active_caps.per_call_timeout_ms
                            )
                            rem_inner = max(
                                1, min(active_caps.per_call_timeout_ms, int(rem_loop_inner))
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
                                skip_forward=fwd_cleared_cluster,
                                shared_z_env=z_env,
                                shared_y_env=y_env,
                                shared_pi_exprs=pi_exprs,
                                shared_pi_def_map=pi_def_map,
                                budget_state=budget_state,
                                per_call_cap=active_caps.per_call_timeout_ms,
                                loop_budget_ms=rem_loop_inner,
                            )
                            if ok is None:
                                return _timeout_verdict(
                                    stage_name,
                                    t0_pair,
                                    sub,
                                    throttled_by_loop=budget_state["last_call_throttled"],
                                    used_overall=(
                                        budget_state["last_call_throttled"] and used_ov_in
                                    ),
                                )
                            if not ok:
                                if sz <= 3:
                                    return _make_verdict(
                                        "refuted",
                                        cex,
                                        {
                                            "exposure_complete": True,
                                            "f1_passed": False,
                                            "minimal_subset": list(sub),
                                            "subsets_checked": checked_subsets,
                                            "clusters": clusters,
                                        },
                                    )
                                if best_u is None or sz < len(best_u):
                                    best_u = list(sub)
                                    best_cex = cex
                                found_smaller = True
                                break
                        if found_smaller:
                            break
                    break

        if best_cex is not None and best_u is not None:
            return _make_verdict(
                "refuted",
                best_cex,
                {
                    "exposure_complete": True,
                    "f1_passed": False,
                    "minimal_subset": best_u,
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
