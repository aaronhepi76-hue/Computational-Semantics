"""Exact relational hash-join fast path for small discrete ExtRel/SymFiniteRel/FullRel organizations."""

from __future__ import annotations

import itertools
import time
from collections.abc import Callable, Iterable, Mapping, Sequence
from typing import Any

from fable_harness.ir.base import SemanticsMode
from fable_harness.ir.errors import FragmentViolationError
from fable_harness.ir.expr_dag import (
    ExprBinOp,
    ExprConst,
    ExprDAG,
    ExprIte,
    ExprUnOp,
    ExprVar,
)
from fable_harness.ir.organization import (
    EditNoOpTag,
    ExtRel,
    FullRel,
    SymFiniteRel,
    UnstatedRel,
)
from fable_harness.ir.question import QId, QProd, QRule, QuestionIR
from fable_harness.ir.sorts import (
    BoolSort,
    EnumSort,
    GroundBool,
    GroundEnum,
    GroundInt,
    GroundVal,
    IntRangeSort,
    PortSort,
    SymbolicParamSort,
    validate_ground_val_against_sort,
)
from fable_harness.ir.transport import CandidateAccountIR, PortMapEntry, TransportIR
from fable_harness.ir.verdicts import (
    F1Counterexample,
    F2TauCounterexample,
    PortValueBinding,
    QueryPushforwardCounterexample,
)
from fable_harness.kernel.z3_compiler import CompiledOrg, canonical_ground_val_key

TagVal = tuple[str, Any]

# Largest number of (pair, subset) checks the finite (F1) fast path enumerates (audit L7-03).
FINITE_F1_MAX_SUBSETS: int = 4096
# Unified state-space, component-footprint, per-port, and port-count bounds for exact finite hash joins.
FINITE_MAX_STATE_ROWS: int = 4096
FINITE_MAX_COMP_FP_ROWS: int = 1024
FINITE_MAX_PORT_CARD: int = 64
FINITE_MAX_PORTS: int = 16


def _gv_to_tag(gv: GroundVal) -> TagVal | None:
    if isinstance(gv, GroundBool):
        return ("b", bool(gv.value))
    if isinstance(gv, GroundEnum):
        return ("e", gv.value)
    if isinstance(gv, GroundInt):
        return ("i", int(gv.value))
    return None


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
    """Return True iff co is small, pure discrete ExtRel/SymFiniteRel/FullRel, and caps >= 100 ms."""
    if caps.per_call_timeout_ms < 100 or caps.per_loop_timeout_ms < 100:
        return False
    if len(co.port_order) > FINITE_MAX_PORTS:
        return False
    port_cards: dict[str, int] = {}
    total_dom_prod = 1
    for p in co.org.ports:
        s = p.sort
        if isinstance(s, BoolSort):
            card = 2
        elif isinstance(s, EnumSort):
            card = len(s.symbols)
        elif isinstance(s, IntRangeSort):
            card = s.hi - s.lo + 1
        elif isinstance(s, SymbolicParamSort):
            card = s.domain_card_bound
        else:
            return False
        if card <= 0 or card > FINITE_MAX_PORT_CARD:
            return False
        port_cards[p.port_id] = card
        total_dom_prod *= card
        if total_dom_prod > FINITE_MAX_STATE_ROWS:
            return False
    for comp in co.org.components:
        fp_prod = 1
        for pid in comp.footprint:
            fp_prod *= port_cards.get(pid, FINITE_MAX_COMP_FP_ROWS + 1)
            if fp_prod > FINITE_MAX_COMP_FP_ROWS:
                return False
    for rel in co.org.relations:
        if isinstance(rel.spec, (ExtRel, FullRel)):
            continue
        if isinstance(rel.spec, SymFiniteRel) and len(rel.spec.expr.nodes) <= 64:
            continue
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
            if pm.expr_map is not None and len(pm.expr_map.nodes) > 64:
                return False
            if pm.value_map is None:
                if pm.expr_map is None:
                    return False
            else:
                if pm.expr_map is not None and not (_is_expr_var(pm) or _is_expr_const(pm)):
                    return False
                for src_vals, dst_val in pm.value_map:
                    if len(src_vals) != len(pm.source_ports):
                        return False
                    if not isinstance(dst_val, (GroundBool, GroundEnum, GroundInt)):
                        return False
                    if not all(isinstance(sv, (GroundBool, GroundEnum, GroundInt)) for sv in src_vals):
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
    elif isinstance(s, SymbolicParamSort):
        dom = tuple(("i", v) for v in range(s.domain_card_bound))
    else:
        raise TypeError(f"Unsupported sort {type(s).__name__} for finite_eval.")
    cache[pid] = dom
    return dom


def effective_comp_rows(
    co: CompiledOrg,
    comp_id: str,
    edit_id: str,
    bnd_id: str,
    max_rows: int = FINITE_MAX_STATE_ROWS,
) -> tuple[list[str], frozenset[tuple[TagVal, ...]], bool] | None:
    """Return (footprint, valid_rows, is_full_rel) or None if domain/spec exceeds cap."""
    ed = co.edits[edit_id]
    eff_edit = (
        edit_id
        if (comp_id in ed.repl and not isinstance(ed.edit_tag, EditNoOpTag))
        else co.org.identity_edit
    )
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
    if isinstance(spec, UnstatedRel):
        cache[ckey] = None
        return None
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
            tup_items: list[TagVal] = []
            for gv in row:
                tv = _gv_to_tag(gv)
                if tv is None:
                    cache[ckey] = None
                    return None
                tup_items.append(tv)
            tup = tuple(tup_items)
            if all(tv in ds for tv, ds in zip(tup, dom_sets)):
                valid.append(tup)
        res = (fp, frozenset(valid), False)
        cache[ckey] = res
        return res

    if isinstance(spec, SymFiniteRel):
        if len(spec.expr.nodes) > 64:
            cache[ckey] = None
            return None
        fp_cap = min(max_rows, FINITE_MAX_COMP_FP_ROWS)
        size = 1
        sym_doms: list[tuple[TagVal, ...]] = []
        for p in fp:
            try:
                d = port_domain(co, p)
            except TypeError:
                cache[ckey] = None
                return None
            size *= len(d)
            if size > fp_cap:
                cache[ckey] = None
                return None
            sym_doms.append(d)
        fp_idx = {p: i for i, p in enumerate(fp)}
        sym_valid: list[tuple[TagVal, ...]] = []
        combos: Iterable[tuple[TagVal, ...]] = itertools.product(*sym_doms) if fp else ((),)
        for tup in combos:
            ev = _eval_finite_expr_dag(co, spec.expr, fp_idx, tup)
            if ev is None or ev[1] != ("bool",):
                cache[ckey] = None
                return None
            if bool(ev[0][1]):
                sym_valid.append(tup)
        res = (fp, frozenset(sym_valid), False)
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
    max_rows: int = FINITE_MAX_STATE_ROWS,
    *,
    edit_by_comp: Mapping[str, str] | None = None,
) -> list[tuple[TagVal, ...]] | None:
    """Compute exact sorted unique tuples over port_list for subnetwork comps at (edit_id, bnd_id).

    ``edit_by_comp`` names a different edit for the listed components (rule NC-F factor restriction);
    every other component uses ``edit_id``.
    """
    u_comps = sorted(set(comps))
    u_ports = list(dict.fromkeys(port_list))
    comp_edits = tuple((edit_by_comp or {}).get(c, edit_id) for c in u_comps)
    cache: dict[
        tuple[tuple[str, ...], tuple[str, ...], tuple[str, ...], str],
        list[tuple[TagVal, ...]] | None,
    ] | None = getattr(co, "_finite_sol_cache", None)
    if cache is None:
        cache = {}
        setattr(co, "_finite_sol_cache", cache)
    skey = (tuple(u_comps), tuple(u_ports), comp_edits, bnd_id)
    if skey in cache:
        return cache[skey]

    comp_data: list[tuple[str, list[str], frozenset[tuple[TagVal, ...]], bool]] = []
    for cid, cid_edit in zip(u_comps, comp_edits):
        info = effective_comp_rows(co, cid, cid_edit, bnd_id, max_rows=max_rows)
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
    max_rows: int = FINITE_MAX_STATE_ROWS,
    *,
    edit_by_comp: Mapping[str, str] | None = None,
) -> frozenset[tuple[TagVal, ...]] | None:
    """Compute exact projected tuple set proj_{proj_ports}(Sol_{comps}(edit_id, bnd_id))."""
    u_sub = list(dict.fromkeys(sub_ports))
    u_proj = list(dict.fromkeys(proj_ports))
    sol = finite_sol_subnetwork(
        co, comps, u_sub, edit_id, bnd_id, max_rows=max_rows, edit_by_comp=edit_by_comp
    )
    if sol is None:
        return None
    sub_idx = {p: i for i, p in enumerate(u_sub)}
    for p in u_proj:
        if p not in sub_idx:
            return None
    proj_pos = [sub_idx[p] for p in u_proj]
    return frozenset(tuple(row[i] for i in proj_pos) for row in sol)


def _expected_finite_stag(ps: PortSort) -> tuple[Any, ...] | None:
    if isinstance(ps, BoolSort):
        return ("bool",)
    if isinstance(ps, (IntRangeSort, SymbolicParamSort)):
        return ("int",)
    if isinstance(ps, EnumSort):
        return ("enum", tuple(ps.symbols))
    return None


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
            Callable[[tuple[TagVal, ...]], TagVal | None] | None,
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
            Callable[[tuple[TagVal, ...]], TagVal | None] | None,
            set[TagVal],
        ]
    ] = []
    for w in target_ports:
        if w not in co_e.ports or w not in pi_map:
            return None
        pm = pi_map[w]
        if any(sp not in d_port_idx or sp not in co_d.ports for sp in pm.source_ports):
            return None
        if pm.expr_map is not None and len(pm.expr_map.nodes) > 64:
            return None
        try:
            src_dom_sets = [set(port_domain(co_d, sp)) for sp in pm.source_ports]
            e_dom_set = set(port_domain(co_e, w))
        except TypeError:
            return None

        vmap: dict[tuple[TagVal, ...], TagVal] | None = None
        if pm.value_map is not None:
            if pm.expr_map is not None and not (_is_expr_var(pm) or _is_expr_const(pm)):
                return None
            vmap = {}
            canon_seen: dict[tuple[tuple[Any, ...], ...], tuple[Any, ...]] = {}
            for src_vals, dst_val in pm.value_map:
                if len(src_vals) != len(pm.source_ports):
                    return None
                try:
                    canon_sk = tuple(canonical_ground_val_key(sv) for sv in src_vals)
                    canon_dv = canonical_ground_val_key(dst_val)
                except (TypeError, ValueError, FragmentViolationError):
                    return None
                prev_c = canon_seen.get(canon_sk)
                if prev_c is not None and prev_c != canon_dv:
                    return None
                sk_list: list[TagVal] = []
                for sv in src_vals:
                    sv_tag = _gv_to_tag(sv)
                    if sv_tag is None:
                        return None
                    sk_list.append(sv_tag)
                dv = _gv_to_tag(dst_val)
                if dv is None:
                    return None
                sk = tuple(sk_list)
                if any(t not in sd for t, sd in zip(sk, src_dom_sets)) or dv not in e_dom_set:
                    return None
                canon_seen[canon_sk] = canon_dv
                vmap[sk] = dv

        src_indices = [d_port_idx[sp] for sp in pm.source_ports]
        fallback_idx: int | None = None
        const_tag: TagVal | None = None
        dag_eval: Callable[[tuple[TagVal, ...]], TagVal | None] | None = None
        if _is_expr_var(pm):
            var_pid = pm.expr_map.nodes[0].port_id  # type: ignore[union-attr]
            if var_pid not in d_port_idx or var_pid not in co_d.ports:
                return None
            try:
                if co_d._port_sort_to_tag(co_d.ports[var_pid].sort) != co_e._port_sort_to_tag(
                    co_e.ports[w].sort
                ):
                    return None
            except FragmentViolationError:
                return None
            fallback_idx = d_port_idx[var_pid]
        elif _is_expr_const(pm):
            raw_gv = pm.expr_map.nodes[0].val  # type: ignore[union-attr]
            try:
                validate_ground_val_against_sort(raw_gv, co_e.ports[w].sort, port_id=w)
            except FragmentViolationError:
                return None
            const_tag = _gv_to_tag(raw_gv)
            if const_tag is None or const_tag not in e_dom_set:
                return None
        elif pm.value_map is None:
            if pm.expr_map is None:
                return None
            target_sort = co_e.ports[w].sort
            target_stag = _expected_finite_stag(target_sort)
            if target_stag is None:
                return None
            dag_ref = pm.expr_map

            def _dag_eval(
                z_row: tuple[TagVal, ...],
                *,
                _dag: ExprDAG = dag_ref,
                _ts: PortSort = target_sort,
                _tstag: tuple[Any, ...] = target_stag,
            ) -> TagVal | None:
                res_dag = _eval_finite_expr_dag(
                    co_d, _dag, d_port_idx, z_row, expected_target_sort=_ts
                )
                if res_dag is None or res_dag[1] != _tstag:
                    return None
                return res_dag[0]

            dag_eval = _dag_eval

        evals.append((w, vmap, src_indices, fallback_idx, const_tag, dag_eval, e_dom_set))
    return evals


def _eval_pi_row(
    evals: list[
        tuple[
            str,
            dict[tuple[TagVal, ...], TagVal] | None,
            list[int],
            int | None,
            TagVal | None,
            Callable[[tuple[TagVal, ...]], TagVal | None] | None,
            set[TagVal],
        ]
    ],
    z_row: tuple[TagVal, ...],
) -> tuple[TagVal, ...] | None:
    out: list[TagVal] = []
    for _, vmap, src_indices, fallback_idx, const_tag, dag_eval, e_dom_set in evals:
        val: TagVal | None = None
        if vmap is not None:
            sk = tuple(z_row[i] for i in src_indices)
            val = vmap.get(sk)
        if val is None and fallback_idx is not None:
            val = z_row[fallback_idx]
        if val is None and const_tag is not None:
            val = const_tag
        if val is None and dag_eval is not None:
            val = dag_eval(z_row)
        if val is None or val not in e_dom_set:
            return None
        out.append(val)
    return tuple(out)


def _intersecting_sub_bg(
    co_e: CompiledOrg,
    subset: Sequence[str],
    subnetwork_background: Sequence[str],
) -> list[str]:
    """Return subnetwork_background components transitively connected to V_subset."""
    if not subnetwork_background:
        return []
    active_ports: set[str] = {w for k in subset for w in co_e.comps[k].footprint}
    selected: list[str] = []
    selected_set: set[str] = set()
    changed = True
    while changed:
        changed = False
        for bc in subnetwork_background:
            if bc in selected_set:
                continue
            fp = set(co_e.comps[bc].footprint)
            if fp & active_ports:
                selected.append(bc)
                selected_set.add(bc)
                active_ports.update(fp)
                changed = True
    return selected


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

    inc_bg = (cfs_semantics_mode in ("strengthened_v1", "strengthened_v2")) or (len(subset) > 1)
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
    *,
    deadline: float | None = None,
) -> tuple[bool, F1Counterexample | None, dict[str, Any]] | None:
    """Exact relational-join (F1) portfolio over BFS clusters; returns None if ineligible.

    Also returns None (the caller falls back to the Z3 stages) when the enumeration would
    exceed FINITE_F1_MAX_SUBSETS checks, or when time.perf_counter() has reached
    ``deadline`` before a subset check. It never emits a timeout verdict itself.
    """
    if not can_use_finite_table_eval(co_d, co_e, transport, caps):
        return None
    if not all(isinstance(r.spec, (ExtRel, FullRel)) for r in co_d.org.relations) or not all(
        isinstance(r.spec, (ExtRel, FullRel)) for r in co_e.org.relations
    ):
        return None
    if len(pairs_list) * sum(2 ** len(c) - 1 for c in clusters) > FINITE_F1_MAX_SUBSETS:
        return None
    d_port_idx_full = {p: i for i, p in enumerate(co_d.port_order)}
    v_gamma = sorted({w for k in gamma_list for w in co_e.comps[k].footprint})
    if _build_pi_evaluators(co_d, co_e, transport, v_gamma, d_port_idx_full) is None:
        return None

    checked = 0
    max_len = max((len(c) for c in clusters), default=0)
    for a, b in pairs_list:
        ta, sb = tau_map[a], sig_map[b]
        for sz in range(1, max_len + 1):
            for cluster in clusters:
                if sz > len(cluster):
                    continue
                for sub in itertools.combinations(cluster, sz):
                    if deadline is not None and time.perf_counter() >= deadline:
                        return None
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
                    ok, _, cex = res
                    if not ok:
                        return (
                            False,
                            cex,
                            {
                                "exposure_complete": True,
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


def _eval_finite_expr_dag(
    co_d: CompiledOrg,
    dag: ExprDAG,
    d_idx: dict[str, int],
    z_row: tuple[TagVal, ...],
    *,
    expected_target_sort: PortSort | None = None,
) -> tuple[TagVal, tuple[Any, ...]] | None:
    """Evaluate a pure discrete (Bool/Enum/IntRange) ExprDAG over z_row; None -> Z3 fallback."""
    if len(dag.nodes) > 64:
        return None

    def _all_lit_syms(lit_tag: tuple[Any, ...]) -> tuple[str, ...]:
        if lit_tag[0] == "enum_lit":
            return (str(lit_tag[1]),)
        if lit_tag[0] == "ite_enum_lit":
            return tuple(str(s) for s in lit_tag[2])
        return ()

    def _resolve_lit(
        val_tv: TagVal,
        lit_tag: tuple[Any, ...],
        target_tag: tuple[Any, ...],
    ) -> tuple[TagVal, tuple[Any, ...]] | None:
        if lit_tag[0] not in ("enum_lit", "ite_enum_lit"):
            return val_tv, lit_tag
        if target_tag[0] != "enum":
            return None
        all_syms = _all_lit_syms(lit_tag)
        if not all_syms or any(sym not in target_tag[1] for sym in all_syms):
            return None
        return ("e", val_tv[1]), target_tag

    def _resolve_pair(
        lv: tuple[TagVal, tuple[Any, ...], int | None],
        rv: tuple[TagVal, tuple[Any, ...], int | None],
    ) -> tuple[
        tuple[TagVal, tuple[Any, ...], int | None],
        tuple[TagVal, tuple[Any, ...], int | None],
    ] | None:
        l_tv, l_tag, l_ci = lv
        r_tv, r_tag, r_ci = rv
        l_is_lit = l_tag[0] in ("enum_lit", "ite_enum_lit")
        r_is_lit = r_tag[0] in ("enum_lit", "ite_enum_lit")
        if l_is_lit and r_is_lit:
            return None
        if l_is_lit:
            res = _resolve_lit(l_tv, l_tag, r_tag)
            if res is None:
                return None
            l_tv, l_tag = res
        elif r_is_lit:
            res = _resolve_lit(r_tv, r_tag, l_tag)
            if res is None:
                return None
            r_tv, r_tag = res
        return (l_tv, l_tag, l_ci), (r_tv, r_tag, r_ci)

    vals: list[tuple[TagVal, tuple[Any, ...], int | None]] = []
    for node in dag.nodes:
        if isinstance(node, ExprVar):
            idx = d_idx.get(node.port_id)
            if idx is None or node.port_id not in co_d.ports:
                return None
            ps = co_d.ports[node.port_id].sort
            if isinstance(ps, BoolSort):
                stag: tuple[Any, ...] = ("bool",)
            elif isinstance(ps, (IntRangeSort, SymbolicParamSort)):
                stag = ("int",)
            elif isinstance(ps, EnumSort):
                stag = ("enum", tuple(ps.symbols))
            else:
                return None
            vals.append((z_row[idx], stag, None))
        elif isinstance(node, ExprConst):
            gv = node.val
            if isinstance(gv, GroundBool):
                vals.append((("b", bool(gv.value)), ("bool",), None))
            elif isinstance(gv, GroundInt):
                iv = int(gv.value)
                vals.append((("i", iv), ("int",), iv))
            elif isinstance(gv, GroundEnum):
                vals.append((("e", str(gv.value)), ("enum_lit", str(gv.value)), None))
            else:
                return None
        elif isinstance(node, ExprUnOp):
            if node.arg >= len(vals):
                return None
            a_tv, a_tag, a_ci = vals[node.arg]
            if node.op == "not":
                if a_tag != ("bool",):
                    return None
                vals.append((("b", not bool(a_tv[1])), ("bool",), None))
            elif node.op == "neg":
                if a_tag != ("int",):
                    return None
                vals.append((("i", -int(a_tv[1])), ("int",), -a_ci if a_ci is not None else None))
            else:
                return None
        elif isinstance(node, ExprBinOp):
            if node.left >= len(vals) or node.right >= len(vals):
                return None
            lv = vals[node.left]
            rv = vals[node.right]
            op = node.op
            if op in ("and", "or", "implies", "xor", "iff"):
                if lv[1] != ("bool",) or rv[1] != ("bool",):
                    return None
                lb = bool(lv[0][1])
                rb = bool(rv[0][1])
                if op == "and":
                    res_b = lb and rb
                elif op == "or":
                    res_b = lb or rb
                elif op == "implies":
                    res_b = (not lb) or rb
                elif op == "xor":
                    res_b = lb != rb
                else:
                    res_b = lb == rb
                vals.append((("b", res_b), ("bool",), None))
            elif op in ("eq", "neq"):
                resolved = _resolve_pair(lv, rv)
                if resolved is None:
                    return None
                rl, rr = resolved
                if rl[1] != rr[1]:
                    return None
                eq_res = rl[0] == rr[0]
                vals.append((("b", eq_res if op == "eq" else not eq_res), ("bool",), None))
            elif op in ("lt", "le", "gt", "ge"):
                if lv[1] != ("int",) or rv[1] != ("int",):
                    return None
                li, ri = int(lv[0][1]), int(rv[0][1])
                if op == "lt":
                    cmp_b = li < ri
                elif op == "le":
                    cmp_b = li <= ri
                elif op == "gt":
                    cmp_b = li > ri
                else:
                    cmp_b = li >= ri
                vals.append((("b", cmp_b), ("bool",), None))
            elif op in ("add", "sub", "mul"):
                if lv[1] != ("int",) or rv[1] != ("int",):
                    return None
                li, ri = int(lv[0][1]), int(rv[0][1])
                l_ci, r_ci = lv[2], rv[2]
                if op == "add":
                    out_i = li + ri
                    out_ci = l_ci + r_ci if (l_ci is not None and r_ci is not None) else None
                elif op == "sub":
                    out_i = li - ri
                    out_ci = l_ci - r_ci if (l_ci is not None and r_ci is not None) else None
                else:
                    out_i = li * ri
                    out_ci = l_ci * r_ci if (l_ci is not None and r_ci is not None) else None
                vals.append((("i", out_i), ("int",), out_ci))
            elif op == "mod":
                if lv[1] != ("int",) or rv[1] != ("int",):
                    return None
                r_ci = rv[2]
                if r_ci is None or r_ci == 0:
                    return None
                li = int(lv[0][1])
                l_ci = lv[2]
                mod_d = abs(r_ci)
                out_i = li % mod_d
                out_ci = (l_ci % mod_d) if l_ci is not None else None
                vals.append((("i", out_i), ("int",), out_ci))
            else:
                return None
        elif isinstance(node, ExprIte):
            if (
                node.cond >= len(vals)
                or node.then_idx >= len(vals)
                or node.else_idx >= len(vals)
            ):
                return None
            cv = vals[node.cond]
            if cv[1] != ("bool",):
                return None
            tv_raw = vals[node.then_idx]
            ev_raw = vals[node.else_idx]
            if tv_raw[1][0] in ("enum_lit", "ite_enum_lit") and ev_raw[1][0] in (
                "enum_lit",
                "ite_enum_lit",
            ):
                all_syms = _all_lit_syms(tv_raw[1]) + _all_lit_syms(ev_raw[1])
                chosen_raw = tv_raw if bool(cv[0][1]) else ev_raw
                vals.append((chosen_raw[0], ("ite_enum_lit", chosen_raw[0][1], all_syms), None))
            else:
                resolved = _resolve_pair(tv_raw, ev_raw)
                if resolved is None:
                    return None
                tv_branch, ev_branch = resolved
                if tv_branch[1] != ev_branch[1]:
                    return None
                chosen = tv_branch if bool(cv[0][1]) else ev_branch
                vals.append((chosen[0], chosen[1], None))
        else:
            return None

    if dag.root_idx >= len(vals):
        return None
    root_tv, root_tag, _ = vals[dag.root_idx]
    if root_tag[0] in ("enum_lit", "ite_enum_lit"):
        if isinstance(expected_target_sort, EnumSort):
            return _resolve_lit(root_tv, root_tag, ("enum", tuple(expected_target_sort.symbols)))
        return None
    return root_tv, root_tag


def _prepare_finite_query_spec(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    cand: CandidateAccountIR,
    query: QProd | QRule | QId,
    e_comps_all: Sequence[str],
    v_e_sub: Sequence[str],
    d_ports: list[str],
    d_idx: dict[str, int],
    x_d_rows: list[tuple[TagVal, ...]],
) -> tuple[
    list[str],
    Callable[[tuple[TagVal, ...]], tuple[bool, tuple[Any, ...], str]],
    list[str],
    list[str],
    list[str],
    dict[tuple[TagVal, ...], TagVal] | None,
    list[int],
] | None:
    """Validate and compile finite evaluators/scoping for QProd/QRule/QId; None -> Z3."""
    if isinstance(query, QProd):
        tports = list(dict.fromkeys(query.target_ports))
        if any(p not in d_idx or p not in co_d.ports for p in tports):
            return None
        q_d_ports = tports
        t_indices = [d_idx[p] for p in tports]
        t_dom_sets = [set(port_domain(co_d, p)) for p in tports]
        if query.partition_map is None:
            def _psi_row(z_row: tuple[TagVal, ...]) -> tuple[bool, tuple[Any, ...], str]:
                obs = tuple(z_row[i] for i in t_indices)
                return True, obs, "(" + ", ".join(str(t[1]) for t in obs) + ")"
        elif len(query.partition_map) == 0:
            def _psi_row(z_row: tuple[TagVal, ...]) -> tuple[bool, tuple[Any, ...], str]:
                return True, ("__unmapped__",), "(-1)"
        else:
            part_lookup: dict[tuple[TagVal, ...], str] = {}
            for vals_list, lbl in query.partition_map:
                if len(vals_list) != len(tports):
                    return None
                k_items: list[TagVal] = []
                for gv, t_dom in zip(vals_list, t_dom_sets):
                    tv = _gv_to_tag(gv)
                    if tv is None or tv not in t_dom:
                        return None
                    k_items.append(tv)
                k_tup = tuple(k_items)
                if k_tup not in part_lookup:
                    part_lookup[k_tup] = lbl

            def _psi_row(z_row: tuple[TagVal, ...]) -> tuple[bool, tuple[Any, ...], str]:
                k = tuple(z_row[i] for i in t_indices)
                lbl = part_lookup.get(k)
                if lbl is None:
                    return False, (), ""
                return True, ("lbl", lbl), lbl

        return (
            q_d_ports,
            _psi_row,
            list(co_d.comps.keys()),
            list(e_comps_all),
            list(v_e_sub),
            None,
            [],
        )

    if isinstance(query, QRule):
        if query.rule_comp not in co_d.comps:
            return None
        if any(p not in d_idx or p not in co_d.ports for p in query.state_ports) or any(
            p not in d_idx or p not in co_d.ports for p in query.status_ports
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
            q_list: list[TagVal] = []
            for p, gv in zip(query.state_ports, query.query_state):
                tv = _gv_to_tag(gv)
                if tv is None or tv not in set(port_domain(co_d, p)):
                    return None
                q_list.append(tv)
            q_tags = tuple(q_list)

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

        lam_map = {am.model_comp: set(am.target_comps) for am in cand.transport.lam}
        e_rule_anchors = [
            k for k in e_comps_all if query.rule_comp in lam_map.get(k, set())
        ]
        if e_rule_anchors:
            d_eval_comps = sorted({j for k in e_rule_anchors for j in lam_map.get(k, set())})
            if any(j not in co_d.comps for j in d_eval_comps):
                return None
            bg_all = list(dict.fromkeys([*cand.subnetwork_background, *cand.assembly_background]))
            if any(bc not in co_e.comps for bc in bg_all):
                return None
            bg_rule = _intersecting_sub_bg(co_e, e_rule_anchors, bg_all)
            e_eval_comps = list(dict.fromkeys([*e_rule_anchors, *bg_rule]))
        else:
            d_eval_comps = list(co_d.comps.keys())
            e_eval_comps = list(e_comps_all)
        v_e_eval = sorted({w for k in e_eval_comps for w in co_e.comps[k].footprint}) or list(v_e_sub)
        return q_d_ports, _psi_row, d_eval_comps, e_eval_comps, v_e_eval, None, []

    # QId
    if any(p not in d_idx or p not in co_d.ports for p in query.obs_ports):
        return None
    feat_free = query.feature_expr.free_vars()
    if not feat_free <= set(d_idx):
        return None
    obs_indices = [d_idx[p] for p in query.obs_ports]
    obs_tags: tuple[TagVal, ...] | None = None
    if query.obs_value is not None:
        if len(query.obs_value) != len(query.obs_ports):
            return None
        o_list: list[TagVal] = []
        for p, gv in zip(query.obs_ports, query.obs_value):
            tv = _gv_to_tag(gv)
            if tv is None or tv not in set(port_domain(co_d, p)):
                return None
            o_list.append(tv)
        obs_tags = tuple(o_list)

    feat_by_row: dict[tuple[TagVal, ...], TagVal] = {}
    for z_row in x_d_rows:
        eval_res = _eval_finite_expr_dag(co_d, query.feature_expr, d_idx, z_row)
        if eval_res is None:
            return None
        feat_by_row[z_row] = eval_res[0]

    q_d_ports = sorted(set(query.obs_ports) | feat_free)

    def _psi_row_qid(z_row: tuple[TagVal, ...]) -> tuple[bool, tuple[Any, ...], str]:
        if obs_tags is not None and tuple(z_row[i] for i in obs_indices) != obs_tags:
            return False, (), ""
        if query.mode == "fibre":
            obs = z_row
        elif obs_tags is not None:
            obs = (feat_by_row[z_row],)
        else:
            obs = tuple(z_row[i] for i in obs_indices) + (feat_by_row[z_row],)
        return True, obs, "(" + ", ".join(str(t[1]) for t in obs) + ")"

    return (
        q_d_ports,
        _psi_row_qid,
        list(co_d.comps.keys()),
        list(e_comps_all),
        list(v_e_sub),
        feat_by_row,
        obs_indices,
    )


def _eval_qid_identified_bool_rows(
    rows: Sequence[tuple[TagVal, ...]],
    obs_value_present: bool,
    obs_indices: Sequence[int],
    psi_row: Callable[[tuple[TagVal, ...]], tuple[bool, tuple[Any, ...], str]],
    feat_by_row: dict[tuple[TagVal, ...], TagVal],
) -> bool:
    if obs_value_present:
        rows_f = [r for r in rows if psi_row(r)[0]]
        return len(rows_f) > 0 and len({feat_by_row[r] for r in rows_f}) == 1
    by_obs: dict[tuple[TagVal, ...], set[TagVal]] = {}
    for r in rows:
        ok = tuple(r[i] for i in obs_indices)
        by_obs.setdefault(ok, set()).add(feat_by_row[r])
    return all(len(fs) == 1 for fs in by_obs.values())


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
    """Exact finite relational check for (A) factorization + answer equality on QProd/QRule/QId."""
    if not can_use_finite_table_eval(co_d, co_e, cand.transport, caps):
        return None
    query = question.query
    if not isinstance(query, (QProd, QRule, QId)):
        return None
    if any(
        c not in co_e.comps
        for c in (*cand.active_gamma, *cand.subnetwork_background, *cand.assembly_background)
    ):
        return None

    d_ports = list(co_d.port_order)
    d_idx = {p: i for i, p in enumerate(d_ports)}
    d_doms = [port_domain(co_d, p) for p in d_ports]
    total_xd = 1
    for dom in d_doms:
        total_xd *= len(dom)
        if total_xd > FINITE_MAX_STATE_ROWS:
            return None
    if total_xd == 0:
        return None
    x_d_rows = list(itertools.product(*d_doms))

    prep = _prepare_finite_query_spec(
        co_d, co_e, cand, query, e_comps_all, v_e_sub, d_ports, d_idx, x_d_rows
    )
    if prep is None:
        return None
    q_d_ports, _psi_row, d_eval_comps, e_eval_comps, v_e_eval, feat_by_row, obs_indices = prep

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
    is_filtered_qid = isinstance(query, QId) and query.obs_value is not None
    for z_row in x_d_rows:
        pi_val = _eval_pi_row(evals_chk, z_row)
        if pi_val is None:
            return None
        flt, obs, obs_str = _psi_row(z_row)
        if is_part_qprod:
            sig: tuple[Any, ...] = (flt, obs)
            cur_str = obs_str if flt else "<unmapped>"
        elif is_filtered_qrule or is_filtered_qid:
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
    for z_row in x_d_rows:
        if _eval_pi_row(evals_full, z_row) is None:
            return None

    if list(v_e_eval) == list(v_e_sub):
        evals_eval = evals_full
    else:
        evals_eval = _build_pi_evaluators(co_d, co_e, cand.transport, list(v_e_eval), d_idx)
        if evals_eval is None:
            return None

    preimages_eval: dict[tuple[TagVal, ...], list[tuple[TagVal, ...]]] = {}
    for z_row in x_d_rows:
        y_eval = _eval_pi_row(evals_eval, z_row)
        if y_eval is None:
            return None
        preimages_eval.setdefault(y_eval, []).append(z_row)

    tau_map = {m.src_edit: m.dst_edit for m in cand.transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in cand.transport.sigma}
    pairs_list = list(dict.fromkeys(question.contract_pairs))
    need_unmap_check = bool(v_e_eval) and (
        not f2_certified or set(e_eval_comps) != set(e_comps_all)
    )

    for a, b in pairs_list:
        if a not in tau_map or b not in sig_map:
            return None
        ta, sb = tau_map[a], sig_map[b]
        if a not in co_d.edits or b not in co_d.org.boundaries:
            return None
        if ta not in co_e.edits or sb not in co_e.org.boundaries:
            return None
        sol_d = finite_sol_subnetwork(co_d, d_eval_comps, d_ports, a, b)
        sol_e = finite_sol_subnetwork(co_e, e_eval_comps, list(v_e_eval), ta, sb)
        if sol_d is None or sol_e is None:
            return None

        if need_unmap_check:
            for y_tup in sol_e:
                if y_tup not in preimages_eval:
                    y_vals_str = [
                        f"{w}={_tag_to_gv(tv).model_dump(mode='json')}"
                        for w, tv in zip(v_e_eval, y_tup)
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

        if isinstance(query, QId) and query.mode == "identified_bool":
            assert feat_by_row is not None
            id_d = _eval_qid_identified_bool_rows(
                sol_d,
                query.obs_value is not None,
                obs_indices,
                _psi_row,
                feat_by_row,
            )
            e_rows_pre = [z_b for y_tup in sol_e for z_b in preimages_eval.get(y_tup, ())]
            id_e = _eval_qid_identified_bool_rows(
                e_rows_pre,
                query.obs_value is not None,
                obs_indices,
                _psi_row,
                feat_by_row,
            )
            if id_d != id_e:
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
                        pi_val=None,
                        psi_z1=f"identified_bool={id_d}",
                        psi_z2=f"identified_bool={id_e}",
                    ),
                )
            continue

        ans_d: dict[tuple[Any, ...], tuple[str, tuple[TagVal, ...]]] = {}
        for z_row in sol_d:
            flt, obs, obs_str = _psi_row(z_row)
            if flt and obs not in ans_d:
                ans_d[obs] = (obs_str, z_row)

        ans_e: dict[tuple[Any, ...], tuple[str, tuple[TagVal, ...]]] = {}
        for y_tup in sol_e:
            for z_b in preimages_eval.get(y_tup, ()):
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


def _ports_1to1_exprvar_map(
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
        if pm is None or pm.value_map is not None or not _is_expr_var(pm):
            return None
        sp = pm.expr_map.nodes[0].port_id  # type: ignore[union-attr]
        if sp not in co_d.ports or w not in co_e.ports:
            return None
        if co_d.ports[sp].sort != co_e.ports[w].sort:
            return None
        if sp in used_src:
            return None
        used_src.add(sp)
        mapping[w] = sp
    return mapping


def try_finite_eval_noncircular_answers(
    co_d: CompiledOrg,
    co_e: CompiledOrg,
    question: QuestionIR,
    cand: CandidateAccountIR,
    e_comps_all: Sequence[str],
    v_e_sub: Sequence[str],
    v_q_e: Sequence[str],
    caps: Any,
) -> (
    tuple[
        bool,
        Callable[[str, Sequence[str], frozenset[str]], bool | None],
        Callable[[str, str, str, Sequence[str], frozenset[str] | None], bool | None],
    ]
    | None
):
    """Build exact finite NC++ Clamp and variation Ans evaluators; None if ineligible -> Z3."""
    if not can_use_finite_table_eval(co_d, co_e, cand.transport, caps):
        return None
    query = question.query
    if not isinstance(query, (QProd, QRule, QId)):
        return None
    if any(
        c not in co_e.comps
        for c in (*cand.active_gamma, *cand.subnetwork_background, *cand.assembly_background)
    ):
        return None

    d_ports = list(co_d.port_order)
    d_idx = {p: i for i, p in enumerate(d_ports)}
    d_doms = [port_domain(co_d, p) for p in d_ports]
    total_xd = 1
    for dom in d_doms:
        total_xd *= len(dom)
        if total_xd > FINITE_MAX_STATE_ROWS:
            return None
    if total_xd == 0:
        return None
    x_d_rows = list(itertools.product(*d_doms))

    prep = _prepare_finite_query_spec(
        co_d, co_e, cand, query, e_comps_all, v_e_sub, d_ports, d_idx, x_d_rows
    )
    if prep is None:
        return None
    _, _psi_row, d_eval_comps, e_eval_comps, v_e_eval, feat_by_row, obs_indices = prep

    evals_full = _build_pi_evaluators(co_d, co_e, cand.transport, list(v_e_sub), d_idx)
    if evals_full is None:
        return None
    for z_row in x_d_rows:
        if _eval_pi_row(evals_full, z_row) is None:
            return None

    id_d = co_d.org.identity_edit
    b0 = question.baseline_boundary
    tau_map = {m.src_edit: m.dst_edit for m in cand.transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in cand.transport.sigma}
    if id_d not in tau_map or b0 not in sig_map:
        return None
    tau_1 = tau_map[id_d]
    sig_b0 = sig_map[b0]
    if (
        id_d not in co_d.edits
        or b0 not in co_d.org.boundaries
        or tau_1 not in co_e.edits
        or sig_b0 not in co_e.org.boundaries
    ):
        return None

    pi_map = {pm.target_port: pm for pm in cand.transport.pi}
    sp_of_vq = None
    if isinstance(query, QProd) and query.partition_map is None and v_q_e:
        tports_set = set(dict.fromkeys(query.target_ports))
        cand_map = _ports_1to1_exprvar_map(co_d, co_e, pi_map, v_q_e)
        if cand_map is not None and set(cand_map.values()) == tports_set:
            sp_of_vq = cand_map

    is_1to1_qprod_separable = sp_of_vq is not None
    v_e_sub_1to1 = (
        is_1to1_qprod_separable
        and _ports_1to1_exprvar_map(co_d, co_e, pi_map, v_e_sub) is not None
    )

    sol_d_b0 = finite_sol_subnetwork(co_d, d_eval_comps, d_ports, id_d, b0)
    if sol_d_b0 is None:
        return None

    def _ans_from_d_rows(rows: Sequence[tuple[TagVal, ...]]) -> Any:
        if isinstance(query, QId) and query.mode == "identified_bool":
            assert feat_by_row is not None
            return _eval_qid_identified_bool_rows(
                rows,
                query.obs_value is not None,
                obs_indices,
                _psi_row,
                feat_by_row,
            )
        return frozenset(obs for r in rows for flt, obs, _ in [_psi_row(r)] if flt)

    ans_p_base = _ans_from_d_rows(sol_d_b0)
    preimages_cache: dict[
        tuple[str, ...], dict[tuple[TagVal, ...], list[tuple[TagVal, ...]]] | None
    ] = {}

    def _get_preimages(
        bridge_ports: Sequence[str],
    ) -> dict[tuple[TagVal, ...], list[tuple[TagVal, ...]]] | None:
        key = tuple(bridge_ports)
        if key in preimages_cache:
            return preimages_cache[key]
        evals_p = (
            evals_full
            if list(bridge_ports) == list(v_e_sub)
            else _build_pi_evaluators(co_d, co_e, cand.transport, list(bridge_ports), d_idx)
        )
        if evals_p is None:
            preimages_cache[key] = None
            return None
        pre: dict[tuple[TagVal, ...], list[tuple[TagVal, ...]]] = {}
        for z_row in x_d_rows:
            y_tup = _eval_pi_row(evals_p, z_row)
            if y_tup is None:
                preimages_cache[key] = None
                return None
            pre.setdefault(y_tup, []).append(z_row)
        preimages_cache[key] = pre
        return pre

    is_qrule_or_fibre = isinstance(query, QRule) or (
        isinstance(query, QId) and query.mode == "fibre"
    )
    d_1to1_proj_cache: dict[tuple[str, ...], frozenset[tuple[TagVal, ...]]] = {}
    pair_ans_cache: dict[
        tuple[str, str, frozenset[str] | None], tuple[bool, Any] | None
    ] = {}

    def _restricted(
        comps: Sequence[str], factor_comps: frozenset[str] | None
    ) -> dict[str, str] | None:
        """Rule NC-F: components outside the factor keep their relation under tau_1."""
        if factor_comps is None:
            return None
        return {c: tau_1 for c in comps if c not in factor_comps}

    def _clamp_eq(k: str, v_q_i: Sequence[str], factor_comps: frozenset[str]) -> bool | None:
        if not (set(co_e.comps[k].footprint) & set(v_q_i)):
            return False
        bg_k = _intersecting_sub_bg(co_e, [k], cand.subnetwork_background)
        k_comps = list(
            dict.fromkeys([k, *bg_k, *(c for c in e_comps_all if c not in factor_comps)])
        )
        k_ports = sorted({w for c in k_comps for w in co_e.comps[c].footprint} | set(v_q_e))
        if (
            sp_of_vq is not None
            and _ports_1to1_exprvar_map(co_d, co_e, pi_map, k_ports) is not None
        ):
            vq_key = tuple(v_q_e)
            if vq_key not in d_1to1_proj_cache:
                d_pos = [d_idx[sp_of_vq[w]] for w in v_q_e]
                d_1to1_proj_cache[vq_key] = frozenset(
                    tuple(row[i] for i in d_pos) for row in sol_d_b0
                )
            sol_k_q = finite_proj_set(co_e, k_comps, k_ports, v_q_e, tau_1, sig_b0)
            if sol_k_q is None:
                return None
            return sol_k_q == d_1to1_proj_cache[vq_key]

        bridge_ports_k = (
            sorted(set(v_e_eval) | {w for c in k_comps for w in co_e.comps[c].footprint})
            if is_qrule_or_fibre
            else sorted({w for c in k_comps for w in co_e.comps[c].footprint} | set(v_q_e))
        )
        pre_k = _get_preimages(bridge_ports_k)
        if pre_k is None:
            return None
        sol_k_e = finite_sol_subnetwork(co_e, k_comps, bridge_ports_k, tau_1, sig_b0)
        if sol_k_e is None:
            return None
        if any(y not in pre_k for y in sol_k_e):
            return False
        k_rows = [z_b for y in sol_k_e for z_b in pre_k[y]]
        return _ans_from_d_rows(k_rows) == ans_p_base

    def _eval_pair_state(
        ta: str, sb: str, factor_comps: frozenset[str] | None
    ) -> tuple[bool, Any] | None:
        pkey = (ta, sb, factor_comps)
        if pkey in pair_ans_cache:
            return pair_ans_cache[pkey]
        pre_eval = _get_preimages(v_e_eval)
        if pre_eval is None:
            pair_ans_cache[pkey] = None
            return None
        sol_e = finite_sol_subnetwork(
            co_e, e_eval_comps, v_e_eval, ta, sb,
            edit_by_comp=_restricted(e_eval_comps, factor_comps),
        )
        if sol_e is None:
            pair_ans_cache[pkey] = None
            return None
        unmapped = any(y not in pre_eval for y in sol_e)
        e_rows = [z_b for y in sol_e for z_b in pre_eval.get(y, ())]
        ans_val = _ans_from_d_rows(e_rows)
        pair_ans_cache[pkey] = (unmapped, ans_val)
        return pair_ans_cache[pkey]

    def _pair_ans_eq(
        ta: str, t1: str, sb: str, v_q_i: Sequence[str], factor_comps: frozenset[str] | None
    ) -> bool | None:
        if v_e_sub_1to1:
            p_ab = finite_proj_set(
                co_e, e_comps_all, v_e_sub, v_q_i, ta, sb,
                edit_by_comp=_restricted(e_comps_all, factor_comps),
            )
            p_1b = finite_proj_set(co_e, e_comps_all, v_e_sub, v_q_i, t1, sb)
            if p_ab is None or p_1b is None:
                return None
            return p_ab == p_1b
        res_ab = _eval_pair_state(ta, sb, factor_comps)
        res_1b = _eval_pair_state(t1, sb, None)
        if res_ab is None or res_1b is None:
            return None
        return res_ab == res_1b

    return is_1to1_qprod_separable, _clamp_eq, _pair_ans_eq


__all__ = [
    "can_use_finite_single_org",
    "can_use_finite_table_eval",
    "finite_proj_set",
    "finite_sol_subnetwork",
    "try_finite_eval_noncircular_answers",
    "try_finite_f1_single_subset",
    "try_finite_f2_pairs",
    "try_finite_query_fidelity",
    "try_finite_verify_f1_portfolio",
]
