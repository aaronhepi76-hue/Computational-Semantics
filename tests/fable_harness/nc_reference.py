"""Brute-force reference for rule NC-F and the unchanged clauses of spec 03 section 4.3.

Written from the rule, by enumeration on finite domains, and independent of the kernel's evaluators:
it uses only the IR, validate_static_and_algebra and CompiledOrg.get_effective_rel_spec. It supports
the forms the model families use: IntRange port sorts, ExtRel and FullRel relations, port maps that
are a single ExprVar or a value table, and QProd queries with or without a partition_map.
"""

from __future__ import annotations

import itertools
from collections.abc import Mapping, Sequence
from typing import Any

from fable_harness.ir import (
    EditCompositeTag,
    EditPortSetTag,
    ExprVar,
    ExtRel,
    FullRel,
    GroundInt,
    IntRangeSort,
    PortMapEntry,
    QProd,
)
from fable_harness.kernel import CompiledOrg, validate_static_and_algebra

from tests.fable_harness.nc_factor_models import NcCase

Assignment = dict[str, int]
Verdict = tuple[str, str | None, list[str], list[str]]


def _int(gv: Any) -> int:
    if not isinstance(gv, GroundInt):
        raise NotImplementedError(f"reference supports integer values only, got {gv!r}")
    return gv.value


def _domain(co: CompiledOrg, port: str) -> list[int]:
    sort = co.ports[port].sort
    if not isinstance(sort, IntRangeSort):
        raise NotImplementedError(f"reference supports IntRange sorts only, port {port!r}")
    return list(range(sort.lo, sort.hi + 1))


def _rows(co: CompiledOrg, comp: str, edit: str, bnd: str) -> set[tuple[int, ...]]:
    """rows(k, e, b): the rows of the relation get_effective_rel_spec gives."""
    spec = co.get_effective_rel_spec(comp, edit, bnd)
    fp = list(co.comps[comp].footprint)
    if isinstance(spec, FullRel):
        return set(itertools.product(*(_domain(co, p) for p in fp)))
    if isinstance(spec, ExtRel):
        return {tuple(_int(v) for v in row) for row in spec.rows}
    raise NotImplementedError(f"reference supports ExtRel and FullRel only, component {comp!r}")


def _sol(
    co: CompiledOrg,
    edit_of: Mapping[str, str],
    bnd: str,
    comps: Sequence[str],
    ports: Sequence[str],
) -> set[tuple[int, ...]]:
    """sol(edit_of, b, comps, ports): assignments to ports satisfying rows(k, edit_of[k], b) for k in comps."""
    port_list = sorted(set(ports) | {p for k in comps for p in co.comps[k].footprint})
    out_idx = [port_list.index(p) for p in ports]
    tables = [
        (list(co.comps[k].footprint), _rows(co, k, edit_of[k], bnd)) for k in comps
    ]
    result: set[tuple[int, ...]] = set()
    for vals in itertools.product(*(_domain(co, p) for p in port_list)):
        z = dict(zip(port_list, vals))
        if all(tuple(z[p] for p in fp) in rows for fp, rows in tables):
            result.add(tuple(vals[i] for i in out_idx))
    return result


def _pi_value(pm: PortMapEntry, z: Assignment) -> int | None:
    """Value of E port pm.target_port at D assignment z; None where a value table is undefined."""
    if pm.expr_map is not None:
        dag = pm.expr_map
        node = dag.nodes[dag.root_idx]
        if len(dag.nodes) != 1 or not isinstance(node, ExprVar):
            raise NotImplementedError("reference supports single-ExprVar port maps only")
        return z[node.port_id]
    assert pm.value_map is not None
    key = tuple(z[p] for p in pm.source_ports)
    for src_vals, out in pm.value_map:
        if tuple(_int(v) for v in src_vals) == key:
            return _int(out)
    return None


class _Ctx:
    def __init__(self, case: NcCase) -> None:
        self.case = case
        self.co_d = validate_static_and_algebra(case.d)
        self.co_e = validate_static_and_algebra(case.e)
        query = case.question.query
        if not isinstance(query, QProd):
            raise NotImplementedError("reference supports QProd queries only")
        self.query = query
        self.labels: dict[tuple[int, ...], str] | None = None
        if query.partition_map is not None:
            self.labels = {}
            for vals, lbl in query.partition_map:
                self.labels.setdefault(tuple(_int(v) for v in vals), lbl)
        self.pi = {pm.target_port: pm for pm in case.cand.transport.pi}
        d_ports = [p.port_id for p in case.d.ports]
        self.d_assignments = [
            dict(zip(d_ports, vals))
            for vals in itertools.product(*(_domain(self.co_d, p) for p in d_ports))
        ]

    def psi(self, z: Assignment) -> Any:
        """psi(z): target-port values, or the label; None when the label map has no entry."""
        vals = tuple(z[p] for p in self.query.target_ports)
        if self.labels is None:
            return vals
        return self.labels.get(vals)

    def answer(self, sols: set[tuple[int, ...]], ports: Sequence[str]) -> tuple[bool, frozenset[Any]]:
        images: list[tuple[Assignment, tuple[int | None, ...]]] = [
            (z, tuple(_pi_value(self.pi[w], z) for w in ports)) for z in self.d_assignments
        ]
        defined = {img for _, img in images if None not in img}
        unmapped = any(s not in defined for s in sols)
        psis = {self.psi(z) for z, img in images if None not in img and img in sols}
        return unmapped, frozenset(v for v in psis if v is not None)


def _edit_sets_ports(tag: Any) -> set[str]:
    if isinstance(tag, EditPortSetTag):
        return {tag.port_id}
    if isinstance(tag, EditCompositeTag):
        out: set[str] = set()
        for sub in tag.sub_tags:
            out |= _edit_sets_ports(sub)
        return out
    return set()


def reference_noncircular(case: NcCase) -> Verdict:
    """(status, failed_clause, factor_comps, clamping_comps) under rule NC-F."""
    cx = _Ctx(case)
    co_d, co_e, cand, question = cx.co_d, cx.co_e, case.cand, case.question
    tau = {m.src_edit: m.dst_edit for m in cand.transport.tau}
    sigma = {m.src_boundary: m.dst_boundary for m in cand.transport.sigma}
    id_d, b0 = case.d.identity_edit, question.baseline_boundary
    t1 = tau[id_d]
    contract = list(dict.fromkeys(question.contract_pairs))
    contract_set = set(contract)
    gamma = list(cand.active_gamma)
    sub_bg = list(cand.subnetwork_background)

    # 1. E_comps.
    e_comps = list(dict.fromkeys([*gamma, *sub_bg, *cand.assembly_background]))
    fps = {k: set(co_e.comps[k].footprint) for k in e_comps}
    all_e_ports = [p.port_id for p in case.e.ports]

    def at(edit: str) -> dict[str, str]:
        return {k: edit for k in e_comps}

    # 4. Queried E ports and the target's baseline answer.
    targets = set(cx.query.target_ports)
    v_q_e = [
        w for w in all_e_ports
        if w in cx.pi and set(cx.pi[w].source_ports) & targets
    ]
    if not v_q_e:
        return ("refuted", "NC-1", [], [])
    d_comps = [c.comp_id for c in case.d.components]
    d_ports = [p.port_id for p in case.d.ports]
    sol_d = _sol(co_d, {j: id_d for j in d_comps}, b0, d_comps, d_ports)
    d_answer = frozenset(
        v for v in (cx.psi(dict(zip(d_ports, row))) for row in sol_d) if v is not None
    )

    # 5. Query factors: connected components of the port-incidence graph that hold a queried port.
    clusters: list[tuple[list[str], set[str]]] = []
    seen: set[str] = set()
    for k in e_comps:
        if k in seen:
            continue
        grp, pts, stack = [], set(), [k]
        seen.add(k)
        while stack:
            cur = stack.pop()
            grp.append(cur)
            pts |= fps[cur]
            for nxt in e_comps:
                if nxt not in seen and fps[nxt] & fps[cur]:
                    seen.add(nxt)
                    stack.append(nxt)
        clusters.append((grp, pts))
    factors: list[tuple[list[str], set[str], list[str]]] = []
    covered: set[str] = set()
    for grp, pts in clusters:
        vq = [w for w in v_q_e if w in pts]
        if vq:
            covered |= set(vq)
            factors.append((grp, pts, vq))
    for w in v_q_e:
        if w not in covered:
            factors.append(([], {w}, [w]))

    whole_by_pair = {
        (a, b): _sol(co_e, at(tau[a]), sigma[b], e_comps, all_e_ports) for a, b in contract
    }

    # 6. Factor by factor.
    for net_i, ports_i, vq_i in factors:
        net_set, vq_set = set(net_i), set(vq_i)
        gamma_i = sorted(net_set & set(gamma))
        outside_i = [k for k in e_comps if k not in net_set]
        if not gamma_i:                                                    # 6.1
            return ("refuted", "NC-1", [], [])
        if vq_set & set(cand.boundary_ans_ports_e):                        # 6.2
            return ("refuted", "NC-2a", gamma_i, [])

        clamps_i: list[str] = []                                           # 6.3
        for k in gamma_i:
            if not (fps[k] & vq_set):
                continue
            bg_k: list[str] = []                       # connected background: reachable through shared ports
            reach = set(fps[k])
            grew = True
            while grew:
                grew = False
                for c in sub_bg:
                    if c not in bg_k and fps[c] & reach:
                        bg_k.append(c)
                        reach |= fps[c]
                        grew = True
            comps_k = list(dict.fromkeys([k, *bg_k, *outside_i]))
            ports_k = sorted({p for c in comps_k for p in fps[c]} | set(v_q_e))
            s_k = _sol(co_e, at(t1), sigma[b0], comps_k, ports_k)
            if cx.answer(s_k, ports_k) == (False, d_answer):
                clamps_i.append(k)

        aux_i = sorted(ports_i - vq_set)
        if not aux_i:                                                      # 6.4
            return ("refuted", "NC-2b", gamma_i, clamps_i)

        aux_varies = False                                                 # 6.5
        for p in aux_i:
            idx = all_e_ports.index(p)
            values = {row[idx] for sols in whole_by_pair.values() for row in sols}
            if len(values) >= 2:
                aux_varies = True
                break
        if not aux_varies:
            return ("refuted", "NC-2b", gamma_i, clamps_i)

        for a, b in contract:                                              # 6.6
            if a == id_d or (id_d, b) not in contract_set:
                continue
            d_tag = co_d.edits[a].edit_tag
            if not isinstance(d_tag, EditPortSetTag) or d_tag.port_id in targets:
                continue
            e_edit = co_e.edits[tau[a]]
            repl_net = set(e_edit.repl) & net_set
            if (
                repl_net
                and all(fps[c] <= vq_set for c in repl_net)
                and not (_edit_sets_ports(e_edit.edit_tag) - vq_set)
            ):
                return ("refuted", "NC-2b", gamma_i, clamps_i)

        variation = nc3 = False                                            # 6.7
        for a, b in contract:
            if a == id_d or (id_d, b) not in contract_set:
                continue
            if _edit_sets_ports(co_d.edits[a].edit_tag) & targets:
                continue
            ta = tau[a]
            sets_e = _edit_sets_ports(co_e.edits[ta].edit_tag)
            if sets_e & vq_set:
                continue
            edit_of = {k: (ta if k in net_set else t1) for k in e_comps}
            ans_ab = cx.answer(_sol(co_e, edit_of, sigma[b], e_comps, all_e_ports), all_e_ports)
            ans_1b = cx.answer(_sol(co_e, at(t1), sigma[b], e_comps, all_e_ports), all_e_ports)
            if ans_ab == ans_1b:
                continue
            repl_q = set(co_e.edits[ta].repl) & set(gamma_i)
            clamp_only = bool(repl_q) and repl_q <= set(clamps_i) and not (sets_e - vq_set)
            if not clamp_only:
                variation = True
            if repl_q:
                nc3 = True

        if not variation:                                                  # 6.8
            return ("refuted", "NC-2b", gamma_i, clamps_i)
        if not nc3:
            return ("refuted", "NC-3", gamma_i, clamps_i)

    return ("certified", None, [], [])                                     # 7
