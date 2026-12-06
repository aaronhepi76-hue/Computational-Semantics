"""Exact relational hash-join fast path for small discrete ExtRel/FullRel organizations."""

from __future__ import annotations

import itertools
from collections.abc import Sequence
from typing import Any

from fable_harness.ir.base import SemanticsMode
from fable_harness.ir.expr_dag import ExprConst, ExprVar
from fable_harness.ir.organization import ExtRel, FullRel
from fable_harness.ir.question import QProd, QRule, QuestionIR
from fable_harness.ir.sorts import (
    BoolSort,
    EnumSort,
    GroundBool,
    GroundEnum,
    GroundInt,
    GroundVal,
    IntRangeSort,
)
from fable_harness.ir.transport import CandidateAccountIR, PortMapEntry, TransportIR
from fable_harness.ir.verdicts import (
    F1Counterexample,
    F2TauCounterexample,
    PortValueBinding,
    QueryPushforwardCounterexample,
)
from fable_harness.kernel.z3_compiler import CompiledOrg

TagVal = tuple[str, Any]


def _gv_to_tag(gv: GroundVal) -> TagVal:
    if isinstance(gv, GroundBool):
        return ("b", bool(gv.value))
    if isinstance(gv, GroundEnum):
        return ("e", gv.value)
    if isinstance(gv, GroundInt):
        return ("i", int(gv.value))
    raise TypeError(f"Unsupported GroundVal {type(gv).__name__} in finite relational evaluator.")


def _tag_to_gv(tv: TagVal) -> GroundVal:
    kind, val = tv
    if kind == "b":
        return GroundBool(kind="bool", value=bool(val))
    if kind == "e":
        return GroundEnum(kind="enum", value=str(val))
    if kind == "i":
        return GroundInt(kind="int", value=int(val))
    raise ValueError(f"Unknown finite tag {kind!r}.")


def _make_bindings(port_ids: Sequence[str], vals: Sequence[TagVal]) -> list[PortValueBinding]:
    return [PortValueBinding(port_id=pid, value=_tag_to_gv(tv)) for pid, tv in zip(port_ids, vals)]


def can_use_finite_single_org(co: CompiledOrg, caps: Any) -> bool:
    """Return True iff co is small, pure discrete ExtRel/FullRel, and caps >= 100 ms."""
    if caps.per_call_timeout_ms < 100 or caps.per_loop_timeout_ms < 100:
        return False
    if len(co.port_order) > 8:
        return False
    for p in co.org.ports:
        s = p.sort
        if isinstance(s, BoolSort):
            continue
        if isinstance(s, EnumSort):
            if len(s.symbols) > 16:
                return False
            continue
        if isinstance(s, IntRangeSort):
            if (s.hi - s.lo + 1) > 16:
                return False
            continue
        return False
    for rel in co.org.relations:
        if not isinstance(rel.spec, (ExtRel, FullRel)):
            return False
    return True


def _is_expr_var(pm: PortMapEntry) -> bool:
    return (
        pm.expr_map is not None
        and len(pm.expr_map.nodes) == 1
        and pm.expr_map.root_idx == 0
        and isinstance(pm.expr_map.nodes[0], ExprVar)
    )


def _is_expr_const(pm: PortMapEntry) -> bool:
    return (
        pm.expr_map is not None
        and len(pm.expr_map.nodes) == 1
        and pm.expr_map.root_idx == 0
        and isinstance(pm.expr_map.nodes[0], ExprConst)
        and isinstance(pm.expr_map.nodes[0].val, (GroundBool, GroundEnum, GroundInt))
    )


def can_use_finite_table_eval(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR | None,
    caps: Any,
) -> bool:
    """Return True iff (co_d, co_e, transport) qualifies for exact relational hash-join."""
    if not can_use_finite_single_org(co_d, caps) or not can_use_finite_single_org(co_e, caps):
        return False
    if transport is not None:
        for pm in transport.pi:
            if pm.value_map is None:
                if not (_is_expr_var(pm) or _is_expr_const(pm)):
                    return False
            else:
                if pm.expr_map is not None and not (_is_expr_var(pm) or _is_expr_const(pm)):
                    return False
    return True


def port_domain(co: CompiledOrg, pid: str) -> tuple[TagVal, ...]:
    """Return exact ordered domain of tagged values for port pid."""
    cache: dict[str, tuple[TagVal, ...]] | None = getattr(co, "_finite_port_dom_cache", None)
    if cache is None:
        cache = {}
        setattr(co, "_finite_port_dom_cache", cache)
    cached = cache.get(pid)
    if cached is not None:
        return cached
    s = co.ports[pid].sort
    if isinstance(s, BoolSort):
        dom = (("b", False), ("b", True))
    elif isinstance(s, EnumSort):
        dom = tuple(("e", sym) for sym in s.symbols)
    elif isinstance(s, IntRangeSort):
        dom = tuple(("i", v) for v in range(s.lo, s.hi + 1))
    else:
        raise TypeError(f"Unsupported sort {type(s).__name__} for finite_eval.")
    cache[pid] = dom
    return dom


def effective_comp_rows(
    co: CompiledOrg,
    comp_id: str,
    edit_id: str,
    bnd_id: str,
    max_rows: int = 1024,
) -> tuple[list[str], frozenset[tuple[TagVal, ...]], bool] | None:
    """Return (footprint, valid_rows, is_full_rel) or None if FullRel product > max_rows."""
    eff_edit = edit_id if comp_id in co.edits[edit_id].repl else co.org.identity_edit
    cache: dict[
        tuple[str, str, str], tuple[list[str], frozenset[tuple[TagVal, ...]], bool] | None
    ] | None = getattr(co, "_finite_comp_rows_cache", None)
    if cache is None:
        cache = {}
        setattr(co, "_finite_comp_rows_cache", cache)
    ckey = (comp_id, eff_edit, bnd_id)
    if ckey in cache:
        return cache[ckey]

    fp = list(co.comps[comp_id].footprint)
    spec = co.get_effective_rel_spec(comp_id, edit_id, bnd_id)
    if isinstance(spec, FullRel):
        size = 1
        doms: list[tuple[TagVal, ...]] = []
        for p in fp:
            d = port_domain(co, p)
            size *= len(d)
            if size > max_rows:
                cache[ckey] = None
                return None
            doms.append(d)
        rows = frozenset(itertools.product(*doms)) if fp else frozenset({()})
        res: tuple[list[str], frozenset[tuple[TagVal, ...]], bool] = (fp, rows, True)
        cache[ckey] = res
        return res

    if isinstance(spec, ExtRel):
        dom_sets = [set(port_domain(co, p)) for p in fp]
        valid: list[tuple[TagVal, ...]] = []
        for row in spec.rows:
            if len(row) != len(fp):
                cache[ckey] = None
                return None
            tup = tuple(_gv_to_tag(gv) for gv in row)
            if all(tv in ds for tv, ds in zip(tup, dom_sets)):
                valid.append(tup)
        res = (fp, frozenset(valid), False)
        cache[ckey] = res
        return res

    cache[ckey] = None
    return None


def finite_sol_subnetwork(
    co: CompiledOrg,
    comps: Sequence[str],
    port_list: Sequence[str],
    edit_id: str,
    bnd_id: str,
    max_rows: int = 1024,
) -> list[tuple[TagVal, ...]] | None:
    """Compute exact sorted unique tuples over port_list for subnetwork comps at (edit_id, bnd_id)."""
    u_comps = sorted(set(comps))
    u_ports = list(dict.fromkeys(port_list))
    cache: dict[
        tuple[tuple[str, ...], tuple[str, ...], str, str], list[tuple[TagVal, ...]] | None
    ] | None = getattr(co, "_finite_sol_cache", None)
    if cache is None:
        cache = {}
        setattr(co, "_finite_sol_cache", cache)
    skey = (tuple(u_comps), tuple(u_ports), edit_id, bnd_id)
    if skey in cache:
        return cache[skey]

    comp_data: list[tuple[str, list[str], frozenset[tuple[TagVal, ...]], bool]] = []
    for cid in u_comps:
        info = effective_comp_rows(co, cid, edit_id, bnd_id, max_rows=max_rows)
        if info is None:
            return None
        fp, rset, is_full = info
        if not rset:
            cache[skey] = []
            return []
        comp_data.append((cid, fp, rset, is_full))

    # Incremental hash-join ordering: non-full first, preferring shared ports and small relation size.
    remaining = list(comp_data)
    rows: list[tuple[TagVal, ...]] = [()]
    assigned: list[str] = []
    assigned_idx: dict[str, int] = {}

    while remaining:
        best_i = 0
        best_score: tuple[int, int, int] = (2, 2, 1 << 30)
        for idx_c, (_, fp, rset, is_full) in enumerate(remaining):
            shared_flag = 0 if any(p in assigned_idx for p in fp) else 1
            score = (1 if is_full else 0, shared_flag, len(rset))
            if score < best_score:
                best_score = score
                best_i = idx_c
        _, fp, rset, _ = remaining.pop(best_i)
        shared_ports = [p for p in fp if p in assigned_idx]
        new_ports = [p for p in fp if p not in assigned_idx]
        fp_idx = {p: i for i, p in enumerate(fp)}
        shared_pos_fp = [fp_idx[p] for p in shared_ports]
        shared_pos_rows = [assigned_idx[p] for p in shared_ports]
        new_pos_fp = [fp_idx[p] for p in new_ports]

        buckets: dict[tuple[TagVal, ...], list[tuple[TagVal, ...]]] = {}
        for tup in rset:
            key = tuple(tup[i] for i in shared_pos_fp)
            buckets.setdefault(key, []).append(tup)

        next_rows: list[tuple[TagVal, ...]] = []
        for row in rows:
            key = tuple(row[i] for i in shared_pos_rows)
            for tup in buckets.get(key, ()):
                next_rows.append(row + tuple(tup[i] for i in new_pos_fp))
                if len(next_rows) > max_rows:
                    return None
        rows = next_rows
        if not rows:
            cache[skey] = []
            return []
        for p in new_ports:
            assigned_idx[p] = len(assigned)
            assigned.append(p)

    # Cross-join any unconstrained ports in u_ports (validates non-empty domains).
    for p in u_ports:
        if p not in assigned_idx:
            dom = port_domain(co, p)
            if len(rows) * len(dom) > max_rows:
                return None
            rows = [row + (tv,) for row in rows for tv in dom]
            assigned_idx[p] = len(assigned)
            assigned.append(p)

    proj_pos = [assigned_idx[p] for p in u_ports]
    out_set = {tuple(row[i] for i in proj_pos) for row in rows}
    result = sorted(out_set, key=lambda tup: tuple((t[0], str(t[1]) if t[0] == "e" else int(t[1])) for t in tup))
    cache[skey] = result
    return result


def finite_proj_set(
    co: CompiledOrg,
    comps: Sequence[str],
    sub_ports: Sequence[str],
    proj_ports: Sequence[str],
    edit_id: str,
    bnd_id: str,
    max_rows: int = 1024,
) -> frozenset[tuple[TagVal, ...]] | None:
    """Compute exact projected tuple set proj_{proj_ports}(Sol_{comps}(edit_id, bnd_id))."""
    u_sub = list(dict.fromkeys(sub_ports))
    u_proj = list(dict.fromkeys(proj_ports))
    sol = finite_sol_subnetwork(co, comps, u_sub, edit_id, bnd_id, max_rows=max_rows)
    if sol is None:
        return None
    sub_idx = {p: i for i, p in enumerate(u_sub)}
    for p in u_proj:
        if p not in sub_idx:
            return None
    proj_pos = [sub_idx[p] for p in u_proj]
    return frozenset(tuple(row[i] for i in proj_pos) for row in sol)


def _build_pi_evaluators(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    target_ports: Sequence[str],
    d_port_idx: dict[str, int],
) -> (
    list[
        tuple[
            str,
            dict[tuple[TagVal, ...], TagVal] | None,
            list[int],
            int | None,
            TagVal | None,
            set[TagVal],
        ]
    ]
    | None
):
    pi_map = {pm.target_port: pm for pm in transport.pi}
    evals: list[
        tuple[
            str,
            dict[tuple[TagVal, ...], TagVal] | None,
            list[int],
            int | None,
            TagVal | None,
            set[TagVal],
        ]
    ] = []
    for w in target_ports:
        if w not in co_e.ports or w not in pi_map:
            return None
        pm = pi_map[w]
        if any(sp not in d_port_idx for sp in pm.source_ports):
            return None
        vmap: dict[tuple[TagVal, ...], TagVal] | None = None
        if pm.value_map is not None:
            vmap = {}
            for src_vals, dst_val in pm.value_map:
                if len(src_vals) != len(pm.source_ports):
                    return None
                sk = tuple(_gv_to_tag(sv) for sv in src_vals)
                dv = _gv_to_tag(dst_val)
                prev = vmap.get(sk)
                if prev is not None and prev != dv:
                    return None
                vmap[sk] = dv
        src_indices = [d_port_idx[sp] for sp in pm.source_ports]
        fallback_idx: int | None = None
        const_tag: TagVal | None = None
        if _is_expr_var(pm):
            var_pid = pm.expr_map.nodes[0].port_id  # type: ignore[union-attr]
            if var_pid not in d_port_idx:
                return None
            fallback_idx = d_port_idx[var_pid]
        elif _is_expr_const(pm):
            const_tag = _gv_to_tag(pm.expr_map.nodes[0].val)  # type: ignore[union-attr]
        e_dom_set = set(port_domain(co_e, w))
        evals.append((w, vmap, src_indices, fallback_idx, const_tag, e_dom_set))
    return evals


def _eval_pi_row(
    evals: list[
        tuple[
            str,
            dict[tuple[TagVal, ...], TagVal] | None,
            list[int],
            int | None,
            TagVal | None,
            set[TagVal],
        ]
    ],
    z_row: tuple[TagVal, ...],
) -> tuple[TagVal, ...] | None:
    out: list[TagVal] = []
    for _, vmap, src_indices, fallback_idx, const_tag, e_dom_set in evals:
        val: TagVal | None = None
        if vmap is not None:
            sk = tuple(z_row[i] for i in src_indices)
            val = vmap.get(sk)
        if val is None and fallback_idx is not None:
            val = z_row[fallback_idx]
        if val is None and const_tag is not None:
            val = const_tag
        if val is None or val not in e_dom_set:
            return None
        out.append(val)
    return tuple(out)


def _intersecting_sub_bg(
    co_e: CompiledOrg,
    subset: Sequence[str],
    subnetwork_background: Sequence[str],
) -> list[str]:
    v_u = {w for k in subset for w in co_e.comps[k].footprint}
    return [bc for bc in subnetwork_background if set(co_e.comps[bc].footprint) & v_u]


def try_finite_f1_single_subset(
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
    *,
    skip_forward: bool = False,
) -> tuple[bool, str, F1Counterexample | None] | None:
    """Exact relational-join (F1) check for a single subset U; returns None if ineligible."""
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
    d_idx = {p: i for i, p in enumerate(lam_ports)}
    evals = _build_pi_evaluators(co_d, co_e, transport, v_u, d_idx)
    if evals is None:
        return None

    inc_bg = (cfs_semantics_mode == "strengthened_v1") or (len(subset) > 1)
    bg_comps = _intersecting_sub_bg(co_e, subset, subnetwork_background) if inc_bg else []
    v_bg_all = sorted(v_u_set | {w for bc in bg_comps for w in co_e.comps[bc].footprint})
    e_idx = {w: i for i, w in enumerate(v_bg_all)}

    sol_d = finite_sol_subnetwork(co_d, lam_j, lam_ports, edit_a, bnd_b)
    sol_e_bg = finite_sol_subnetwork(co_e, list(subset) + bg_comps, v_bg_all, tau_a, sig_b)
    if sol_d is None or sol_e_bg is None:
        return None

    u_proj_pos = [e_idx[w] for w in v_u]
    sol_e_u_list = [tuple(r[i] for i in u_proj_pos) for r in sol_e_bg]
    sol_e_u_set = set(sol_e_u_list)

    img_set: set[tuple[TagVal, ...]] = set()
    for z_row in sol_d:
        y_tup = _eval_pi_row(evals, z_row)
        if y_tup is None:
            return None
        if not skip_forward and y_tup not in sol_e_u_set:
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
                    y_witness=_make_bindings(v_u, y_tup),
                    z_witness=_make_bindings(lam_ports, z_row),
                ),
            )
        img_set.add(y_tup)

    if len(sol_e_u_set - img_set) > 0:
        diff = sorted(
            sol_e_u_set - img_set,
            key=lambda tup: tuple((t[0], str(t[1]) if t[0] == "e" else int(t[1])) for t in tup),
        )
        y_bad = diff[0]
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
                y_witness=_make_bindings(v_u, y_bad),
                z_witness=None,
            ),
        )
    return True, "pass", None


def try_finite_verify_f1_portfolio(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    gamma_list: Sequence[str],
    sub_bg_list: Sequence[str],
    pairs_list: Sequence[tuple[str, str]],
    tau_map: dict[str, str],
    sig_map: dict[str, str],
    clusters: list[list[str]],
    cfs_semantics_mode: SemanticsMode,
    caps: Any,
) -> tuple[bool, F1Counterexample | None, dict[str, Any]] | None:
    """Exact relational-join (F1) portfolio over BFS clusters; returns None if ineligible."""
    if not can_use_finite_table_eval(co_d, co_e, transport, caps):
        return None
    d_port_idx_full = {p: i for i, p in enumerate(co_d.port_order)}
    v_gamma = sorted({w for k in gamma_list for w in co_e.comps[k].footprint})
    if _build_pi_evaluators(co_d, co_e, transport, v_gamma, d_port_idx_full) is None:
        return None

    checked = 0
    for a, b in pairs_list:
        ta, sb = tau_map[a], sig_map[b]
        # Forward sweep (BFS cardinality 1..len(cluster)) matches minimal counterexample order.
        for cluster in clusters:
            for sz in range(1, len(cluster) + 1):
                for sub in itertools.combinations(cluster, sz):
                    checked += 1
                    res = try_finite_f1_single_subset(
                        co_d,
                        co_e,
                        transport,
                        sub,
                        sub_bg_list,
                        a,
                        b,
                        ta,
                        sb,
                        cfs_semantics_mode,
                        skip_forward=False,
                    )
                    if res is None:
                        return None
                    ok, direction, cex = res
                    if not ok and direction in ("forward", "empty_anchor"):
                        return (
                            False,
                            cex,
                            {
                                "f1_passed": False,
                                "minimal_subset": list(sub),
                                "subsets_checked": checked,
                                "clusters": clusters,
                            },
                        )

        # Backward sweep (BFS cardinality 1..len(cluster)).
        for cluster in clusters:
            for sz in range(1, len(cluster) + 1):
                for sub in itertools.combinations(cluster, sz):
                    res = try_finite_f1_single_subset(
                        co_d,
                        co_e,
                        transport,
                        sub,
                        sub_bg_list,
                        a,
                        b,
                        ta,
                        sb,
                        cfs_semantics_mode,
                        skip_forward=True,
                    )
                    if res is None:
                        return None
                    ok, _, cex = res
                    if not ok:
                        return (
                            False,
                            cex,
                            {
                                "f1_passed": False,
                                "minimal_subset": list(sub),
                                "subsets_checked": checked,
                                "clusters": clusters,
                            },
                        )

    return (
        True,
        None,
        {
            "exposure_complete": True,
            "f1_passed": True,
            "clusters": clusters,
            "subsets_checked": checked,
            "stages_used": ["stage0_finite_rel_join"],
        },
    )


def try_finite_f2_pairs(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    transport: TransportIR,
    e_comps_all: Sequence[str],
    v_e_sub: Sequence[str],
    pairs_list: Sequence[tuple[str, str]],
    tau_map: dict[str, str],
    sig_map: dict[str, str],
    caps: Any,
) -> tuple[bool, F2TauCounterexample | None, str | None] | None:
    """Exact relational-join (F2) whole-target equality over pairs_list; None if ineligible."""
    if not can_use_finite_table_eval(co_d, co_e, transport, caps):
        return None
    d_ports = list(co_d.port_order)
    d_idx = {p: i for i, p in enumerate(d_ports)}
    e_ports = list(v_e_sub)
    evals = _build_pi_evaluators(co_d, co_e, transport, e_ports, d_idx)
    if evals is None:
        return None

    d_comps = list(co_d.comps.keys())
    for a, b in pairs_list:
        ta, sb = tau_map[a], sig_map[b]
        sol_d = finite_sol_subnetwork(co_d, d_comps, d_ports, a, b)
        sol_e = finite_sol_subnetwork(co_e, e_comps_all, e_ports, ta, sb)
        if sol_d is None or sol_e is None:
            return None
        sol_e_set = set(sol_e)
        img_set: set[tuple[TagVal, ...]] = set()
        for z_row in sol_d:
            y_tup = _eval_pi_row(evals, z_row)
            if y_tup is None or y_tup not in sol_e_set:
                if y_tup is None:
                    return None
                return (
                    False,
                    F2TauCounterexample(
                        kind="f2_tau_counterexample",
                        defect_kind="f2_forward",
                        edit_id=a,
                        boundary_id=b,
                        second_edit_id=None,
                        witness_vals=_make_bindings(d_ports, z_row),
                    ),
                    "f2_forward",
                )
            img_set.add(y_tup)

        diff = sol_e_set - img_set
        if diff:
            y_bad = sorted(
                diff,
                key=lambda tup: tuple((t[0], str(t[1]) if t[0] == "e" else int(t[1])) for t in tup),
            )[0]
            return (
                False,
                F2TauCounterexample(
                    kind="f2_tau_counterexample",
                    defect_kind="f2_backward",
                    edit_id=a,
                    boundary_id=b,
                    second_edit_id=None,
                    witness_vals=_make_bindings(e_ports, y_bad),
                ),
                "f2_backward",
            )

    return True, None, None


def try_finite_query_fidelity(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    question: QuestionIR,
    cand: CandidateAccountIR,
    e_comps_all: Sequence[str],
    v_e_sub: Sequence[str],
    v_q_e: Sequence[str],
    active_mode: SemanticsMode,
    caps: Any,
    f2_certified: bool = False,
) -> tuple[bool, bool, str | None, QueryPushforwardCounterexample | None] | None:
    """Exact finite relational check for (A) factorization + answer equality on QProd/QRule."""
    if not can_use_finite_table_eval(co_d, co_e, cand.transport, caps):
        return None
    query = question.query
    if not isinstance(query, (QProd, QRule)):
        return None

    d_ports = list(co_d.port_order)
    d_idx = {p: i for i, p in enumerate(d_ports)}
    d_doms = [port_domain(co_d, p) for p in d_ports]
    total_xd = 1
    for dom in d_doms:
        total_xd *= len(dom)
        if total_xd > 1024:
            return None
    if total_xd == 0:
        return None
    x_d_rows = list(itertools.product(*d_doms))

    try:
        if isinstance(query, QProd):
            tports = list(dict.fromkeys(query.target_ports))
            if any(p not in d_idx for p in tports):
                return None
            q_d_ports = tports
            t_indices = [d_idx[p] for p in tports]
            if query.partition_map is None:
                def _psi_row(z_row: tuple[TagVal, ...]) -> tuple[bool, tuple[Any, ...], str]:
                    obs = tuple(z_row[i] for i in t_indices)
                    return True, obs, "(" + ", ".join(str(t[1]) for t in obs) + ")"
            else:
                if len(query.partition_map) == 0:
                    def _psi_row(z_row: tuple[TagVal, ...]) -> tuple[bool, tuple[Any, ...], str]:
                        return True, ("__unmapped__",), "(-1)"
                else:
                    part_lookup: dict[tuple[TagVal, ...], str] = {}
                    for vals_list, lbl in query.partition_map:
                        if len(vals_list) != len(tports):
                            return None
                        k = tuple(_gv_to_tag(gv) for gv in vals_list)
                        if k not in part_lookup:
                            part_lookup[k] = lbl

                    def _psi_row(z_row: tuple[TagVal, ...]) -> tuple[bool, tuple[Any, ...], str]:
                        k = tuple(z_row[i] for i in t_indices)
                        lbl = part_lookup.get(k)
                        if lbl is None:
                            return False, (), ""
                        return True, ("lbl", lbl), lbl
        else:
            if query.rule_comp not in co_d.comps:
                return None
            if any(p not in d_idx for p in query.state_ports) or any(
                p not in d_idx for p in query.status_ports
            ):
                return None
            q_d_ports = sorted(
                set(query.state_ports)
                | set(query.status_ports)
                | set(co_d.comps[query.rule_comp].footprint)
            )
            st_indices = [d_idx[p] for p in query.state_ports]
            ss_indices = [d_idx[p] for p in query.status_ports]
            if query.query_state is not None:
                if len(query.query_state) != len(query.state_ports):
                    return None
                q_tags = tuple(_gv_to_tag(gv) for gv in query.query_state)

                def _psi_row(z_row: tuple[TagVal, ...]) -> tuple[bool, tuple[Any, ...], str]:
                    flt = tuple(z_row[i] for i in st_indices) == q_tags
                    if not flt:
                        return False, (), ""
                    obs = tuple(z_row[i] for i in ss_indices)
                    return True, obs, "(" + ", ".join(str(t[1]) for t in obs) + ")"
            else:
                all_r_indices = st_indices + ss_indices

                def _psi_row(z_row: tuple[TagVal, ...]) -> tuple[bool, tuple[Any, ...], str]:
                    obs = tuple(z_row[i] for i in all_r_indices)
                    return True, obs, "(" + ", ".join(str(t[1]) for t in obs) + ")"
    except TypeError:
        return None

    # 1. Pullback factorization check: ker(pi_check) <= ker(psi_Q).
    if (
        active_mode == "strict_baseline"
        and isinstance(query, QProd)
        and query.partition_map is None
    ):
        pi_check_ports = list(v_q_e)
    else:
        pi_check_ports = list(v_e_sub)

    evals_chk = _build_pi_evaluators(co_d, co_e, cand.transport, pi_check_ports, d_idx)
    if evals_chk is None:
        return None

    seen_pi: dict[tuple[TagVal, ...], tuple[tuple[Any, ...], str, tuple[TagVal, ...]]] = {}
    is_part_qprod = isinstance(query, QProd) and query.partition_map is not None
    is_filtered_qrule = isinstance(query, QRule) and query.query_state is not None
    for z_row in x_d_rows:
        pi_val = _eval_pi_row(evals_chk, z_row)
        if pi_val is None:
            return None
        flt, obs, obs_str = _psi_row(z_row)
        if is_part_qprod:
            if not flt:
                continue
            sig: tuple[Any, ...] = obs
            cur_str = obs_str
        elif is_filtered_qrule:
            sig = (flt, obs)
            cur_str = obs_str if flt else "<filtered>"
        else:
            sig = obs
            cur_str = obs_str
        prev = seen_pi.get(pi_val)
        if prev is None:
            seen_pi[pi_val] = (sig, cur_str, z_row)
        elif prev[0] != sig:
            prev_str, prev_z = prev[1], prev[2]
            return (
                False,
                False,
                "factorization_collapse",
                QueryPushforwardCounterexample(
                    kind="query_pushforward_cex",
                    defect_kind="factorization_collapse",
                    edit_id=None,
                    boundary_id=None,
                    z1_witness=[
                        PortValueBinding(port_id=p, value=_tag_to_gv(prev_z[d_idx[p]]))
                        for p in q_d_ports
                    ],
                    z2_witness=[
                        PortValueBinding(port_id=p, value=_tag_to_gv(z_row[d_idx[p]]))
                        for p in q_d_ports
                    ],
                    pi_val="(" + ", ".join(str(t[1]) for t in pi_val) + ")",
                    psi_z1=prev_str,
                    psi_z2=cur_str,
                ),
            )

    # 2. Contract-wide answer equality (A).
    evals_full = _build_pi_evaluators(co_d, co_e, cand.transport, list(v_e_sub), d_idx)
    if evals_full is None:
        return None
    preimages: dict[tuple[TagVal, ...], list[tuple[TagVal, ...]]] = {}
    for z_row in x_d_rows:
        y_full = _eval_pi_row(evals_full, z_row)
        if y_full is None:
            return None
        preimages.setdefault(y_full, []).append(z_row)

    if isinstance(query, QRule):
        d_eval_comps = [query.rule_comp]
        lam_map = {am.model_comp: set(am.target_comps) for am in cand.transport.lam}
        e_eval_comps = [
            k for k in e_comps_all if query.rule_comp in lam_map.get(k, set())
        ] or list(e_comps_all)
    else:
        d_eval_comps = list(co_d.comps.keys())
        e_eval_comps = list(e_comps_all)

    tau_map = {m.src_edit: m.dst_edit for m in cand.transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in cand.transport.sigma}
    pairs_list = list(dict.fromkeys(question.contract_pairs))

    for a, b in pairs_list:
        if a not in tau_map or b not in sig_map:
            return None
        ta, sb = tau_map[a], sig_map[b]
        sol_d = finite_sol_subnetwork(co_d, d_eval_comps, d_ports, a, b)
        sol_e = finite_sol_subnetwork(co_e, e_eval_comps, list(v_e_sub), ta, sb)
        if sol_d is None or sol_e is None:
            return None

        if v_e_sub and not f2_certified:
            for y_tup in sol_e:
                if y_tup not in preimages:
                    y_vals_str = [
                        f"{w}={_tag_to_gv(tv).model_dump(mode='json')}"
                        for w, tv in zip(v_e_sub, y_tup)
                    ]
                    return (
                        False,
                        True,
                        "answer_mismatch",
                        QueryPushforwardCounterexample(
                            kind="query_pushforward_cex",
                            defect_kind="answer_mismatch",
                            edit_id=a,
                            boundary_id=b,
                            z1_witness=[],
                            z2_witness=[],
                            pi_val=", ".join(y_vals_str),
                            psi_z1="<unmapped E solution>",
                            psi_z2="<Ans_p>",
                        ),
                    )

        ans_d: dict[tuple[Any, ...], tuple[str, tuple[TagVal, ...]]] = {}
        for z_row in sol_d:
            flt, obs, obs_str = _psi_row(z_row)
            if flt and obs not in ans_d:
                ans_d[obs] = (obs_str, z_row)

        ans_e: dict[tuple[Any, ...], tuple[str, tuple[TagVal, ...]]] = {}
        for y_tup in sol_e:
            for z_b in preimages.get(y_tup, ()):
                flt, obs, obs_str = _psi_row(z_b)
                if flt and obs not in ans_e:
                    ans_e[obs] = (obs_str, z_b)

        for k, (ostr, zr) in ans_d.items():
            if k not in ans_e:
                return (
                    False,
                    True,
                    "answer_mismatch",
                    QueryPushforwardCounterexample(
                        kind="query_pushforward_cex",
                        defect_kind="answer_mismatch",
                        edit_id=a,
                        boundary_id=b,
                        z1_witness=[
                            PortValueBinding(port_id=p, value=_tag_to_gv(zr[d_idx[p]]))
                            for p in q_d_ports
                        ],
                        z2_witness=[],
                        pi_val=None,
                        psi_z1=ostr,
                        psi_z2="<missing in E|Gamma>",
                    ),
                )

        for k, (ostr, zb) in ans_e.items():
            if k not in ans_d:
                return (
                    False,
                    True,
                    "answer_mismatch",
                    QueryPushforwardCounterexample(
                        kind="query_pushforward_cex",
                        defect_kind="answer_mismatch",
                        edit_id=a,
                        boundary_id=b,
                        z1_witness=[],
                        z2_witness=[
                            PortValueBinding(port_id=p, value=_tag_to_gv(zb[d_idx[p]]))
                            for p in q_d_ports
                        ],
                        pi_val=None,
                        psi_z1="<extra in E|Gamma>",
                        psi_z2=ostr,
                    ),
                )

    return True, True, None, None


__all__ = [
    "can_use_finite_single_org",
    "can_use_finite_table_eval",
    "finite_proj_set",
    "finite_sol_subnetwork",
    "try_finite_f1_single_subset",
    "try_finite_f2_pairs",
    "try_finite_query_fidelity",
    "try_finite_verify_f1_portfolio",
]
