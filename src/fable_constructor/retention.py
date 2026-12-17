"""Retention by two relations, reported side by side and never merged: milestone M5 of the constructor bridge,
built from semantics/spec/06_constructor_bridge/08_m5_retention_specification.md ("the M5 specification").

Two layers (decision 1, ruling 5): functions over plain tables (a checker cell or a runner cell as a small dict),
which compute Pres(F) and Boundary by spec 03's rule in Clingo with a plain-Python twin, the runner relation under
both readings of theory 9 item 11 and both orders of decision 17, the side-by-side pairing and the report; and a
separate step that reads such tables out of a record (decision 2a). Knows no language and no case.
"""
from __future__ import annotations

import hashlib
from itertools import combinations
from typing import Any, Callable, Iterable

import clingo

from . import derive
from .cells import effective
from .origin import origin
from .record import Record, RecordError, canonical

CHECK_STATUSES = ("certified", "refuted", "unsettled", "timeout", "error")
VERDICTS = ("holds", "fails", "not applicable", "read")
READINGS = ("i", "ii")
ORDERS = ("failure_first", "nc_first")
ORIGIN_READINGS = ("T1", "T2")
CLINGO_SOLVE_TIMEOUT_MS = 5000          # spec 03 section 7.3, clingo_solve_timeout_ms

PROGRAM = """
#defined acc/2.
#external in_f(P) : job(P).
fail_f(V) :- variant(V), in_f(P), not acc(V,P).
pres_f(V) :- variant(V), not fail_f(V).
boundary(U,V,P) :- variant(U), variant(V), job(P), acc(U,P), not acc(V,P).
boundary(U,V,P) :- boundary(V,U,P).
#show pres_f/1.
#show boundary/3.
"""
PROGRAM_SHA256 = hashlib.sha256(PROGRAM.encode("utf-8")).hexdigest()


def _q(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


# ================================================================================================ Pres and Boundary

def pres_and_boundary(members: list[str], jobs: list[str], acc: Iterable[tuple[str, str]],
                      subsets: list[list[str]], timeout_ms: int = CLINGO_SOLVE_TIMEOUT_MS) -> dict:
    """Decision 7: spec 03's rule over `acc` facts, one grounding, the external in_f toggled per F. Returns the rows
    (F, pres_F in the members' order, solve ok|timeout) and the per-job boundary pairs with their union. A plain-
    Python twin is computed beside it; a difference raises."""
    acc = {(v, p) for v, p in acc}
    for v, p in acc:
        if v not in members or p not in jobs:
            raise RecordError("not_in_table", f"acc({v},{p}) names no member or job of the table")
    facts = "".join(f"variant({_q(v)}).\n" for v in members) + "".join(f"job({_q(p)}).\n" for p in jobs) + \
        "".join(f"acc({_q(v)},{_q(p)}).\n" for v, p in sorted(acc))
    ctl = clingo.Control(["--warn=none"])
    ctl.add("base", [], facts + PROGRAM)
    ctl.ground([("base", [])])
    rows, boundary_atoms = [], None
    for F in subsets:
        for p in F:
            if p not in jobs:
                raise RecordError("not_in_table", f"subset {F} names {p}, which is not a job of the table")
        for p in jobs:
            ctl.assign_external(clingo.Function("in_f", [clingo.String(p)]), p in F)
        seen: list[list[clingo.Symbol]] = []
        handle = ctl.solve(on_model=lambda m: seen.append(list(m.symbols(shown=True))), async_=True)
        done = handle.wait(timeout_ms / 1000.0)
        if not done:
            handle.cancel()
            handle.get()
            rows.append({"F": list(F), "pres_F": None, "solve": "timeout"})
            continue
        handle.get()
        if len(seen) != 1:
            raise RuntimeError(f"spec 03's program gave {len(seen)} answer sets for F = {F}")
        syms = seen[0]
        pres = {s.arguments[0].string for s in syms if s.name == "pres_f"}
        bnd = sorted((s.arguments[0].string, s.arguments[1].string, s.arguments[2].string) for s in syms if s.name == "boundary")
        boundary_atoms = bnd if boundary_atoms is None else boundary_atoms
        if bnd != boundary_atoms:
            raise RuntimeError("boundary atoms changed with in_f")
        twin = [v for v in members if all((v, p) in acc for p in F)]
        got = [v for v in members if v in pres]
        if got != twin:
            raise RuntimeError(f"Clingo's Pres {got} is not the Python twin's {twin} for F = {F}")
        rows.append({"F": list(F), "pres_F": got, "solve": "ok"})
    if boundary_atoms is None:          # no subset given: one solve for the boundary
        for p in jobs:
            ctl.assign_external(clingo.Function("in_f", [clingo.String(p)]), False)
        seen = []
        ctl.solve(on_model=lambda m: seen.append(list(m.symbols(shown=True))))
        boundary_atoms = sorted((s.arguments[0].string, s.arguments[1].string, s.arguments[2].string)
                                for s in seen[0] if s.name == "boundary")
    order = {v: i for i, v in enumerate(members)}
    bp = {p: sorted(([u, v] for u, v, q in boundary_atoms if q == p), key=lambda x: (order[x[0]], order[x[1]]))
          for p in jobs}
    twin_bp = {p: sorted(([u, v] for u in members for v in members if ((u, p) in acc) != ((v, p) in acc)),
                         key=lambda x: (order[x[0]], order[x[1]])) for p in jobs}
    if bp != twin_bp:
        raise RuntimeError("Clingo's boundary pairs are not the Python twin's")
    union = sorted({(u, v) for p in jobs for u, v in bp[p]}, key=lambda x: (order[x[0]], order[x[1]]))
    return {"rows": rows, "boundary_pairs": bp, "boundary_pairs_union": [list(x) for x in union]}


# ================================================================================================ checker tables

def _status(d: Any) -> str | None:
    return None if d is None else d.get("status")


def checker_table(cells: list[dict], members: list[str], jobs: list[str], extra_jobs: Iterable[str] = ()) -> dict:
    """Decisions 5, 9 and 22: validate a plain table of checker cells and index it by (variant, job). A cell is
    {variant, job, result: {status...}, rerun: {status...}|None} with, optionally, mode, target, transport, checker,
    marks, event. Refuses a status outside the five, a cell outside the table, two cells for one (variant, job), a
    missing cell, and a mix of modes, targets, transports for one variant, or checkers."""
    allowed_jobs = list(jobs) + list(extra_jobs)
    by: dict[tuple[str, str], dict] = {}
    for c in cells:
        for s in (_status(c["result"]), _status(c.get("rerun"))):
            if s is not None and s not in CHECK_STATUSES:
                raise RecordError("status", f"{c['variant']}/{c['job']}: status {s!r} is not one M5 reads")
        if c["variant"] not in members or c["job"] not in allowed_jobs:
            raise RecordError("not_in_table", f"{c['variant']}/{c['job']} is not a cell of the table")
        k = (c["variant"], c["job"])
        if k in by:
            raise RecordError("duplicate_cell", f"two cells for {k[0]}/{k[1]}")
        by[k] = c
    missing = [f"{v}/{j}" for v in members for j in jobs if (v, j) not in by]
    if missing:
        raise RecordError("missing_cell", f"no cell for {missing}")
    for field, code in (("mode", "mixed_modes"), ("target", "mixed_digests"), ("checker", "mixed_checkers")):
        vals = {canonical(c[field]) for c in cells if c.get(field) is not None}
        if len(vals) > 1:
            raise RecordError(code, f"the cells carry {len(vals)} values of {field}")
    tr: dict[str, set] = {}
    for c in cells:
        if c.get("transport") is not None:
            tr.setdefault(c["variant"], set()).add(c["transport"])
    bad = sorted(v for v, t in tr.items() if len(t) > 1)
    if bad:
        raise RecordError("mixed_digests", f"variants with more than one transport: {bad}")
    return by


def effective_status(cell: dict) -> str:
    return effective(cell["result"], cell.get("rerun"))["status"]


def read_through_rerun(cell: dict) -> bool:
    """Decision 9 (ruling 2): the first call timed out and the re-run returned something other than a timeout."""
    return _status(cell["result"]) == "timeout" and cell.get("rerun") is not None and _status(cell["rerun"]) != "timeout"


def checker_relation(cells: list[dict], members: list[str], jobs: list[str], subsets: list[list[str]],
                     probe_jobs: Iterable[str] = (), worlds_of: Callable[[list[str]], dict] | None = None) -> dict:
    """Sections 3 and 4: Pres(F) for every F of the list, with the out-lists, re-reads, the marked column, the
    inclusion check, the per-job boundary with its union and the undecided pairs apart, the separating jobs, and
    the probe cells. `worlds_of(F)` gives a row's worlds' admission and conjecture marks."""
    probe_jobs = list(probe_jobs)
    by = checker_table(cells, members, jobs, probe_jobs)
    eff = {k: effective_status(c) for k, c in by.items()}
    acc = [(v, j) for (v, j), s in eff.items() if s == "certified" and j in jobs]
    pb = pres_and_boundary(members, jobs, acc, subsets)
    rows = []
    for r in pb["rows"]:
        F = r["F"]
        pres = r["pres_F"] if r["pres_F"] is not None else []
        out = {k: [] for k in ("refuted", "unsettled", "timeout", "error")}
        for v in members:
            if v in pres and r["solve"] == "ok":
                continue
            st = [eff[(v, j)] for j in F]
            if "refuted" in st:
                out["refuted"].append(v)
                continue
            for s in ("unsettled", "timeout", "error"):
                if s in st:
                    out[s].append(v)
        row = {"F": F, "pres_F": r["pres_F"], "out_refuted": out["refuted"], "out_unsettled": out["unsettled"],
               "out_timeout": out["timeout"], "out_error": out["error"],
               "read_through_rerun": [f"{v}/{j}" for v in members for j in F if read_through_rerun(by[(v, j)])],
               "pres_on_marked_cells_only": [v for v in pres if all(by[(v, j)].get("marks") for j in F)],
               "solve": r["solve"]}
        if worlds_of is not None:
            row["worlds"] = worlds_of(F)
        rows.append(row)
    pos = {tuple(r["F"]): r for r in rows}
    violations = []
    pairs = 0
    for F in subsets:
        for G in subsets:
            if set(F) < set(G):
                pairs += 1
                a, b = pos[tuple(F)]["pres_F"], pos[tuple(G)]["pres_F"]
                if a is None or b is None or not set(b) <= set(a):
                    violations.append([F, G])
    decided = {"certified", "refuted"}
    undecided = {p: [[u, v] for u, v in pb["boundary_pairs"][p]
                     if not (eff[(u, p)] in decided and eff[(v, p)] in decided)] for p in jobs}
    sep = {f"{u}|{v}": [j for j in jobs if {eff[(u, j)], eff[(v, j)]} == decided] for u, v in combinations(members, 2)}
    return {"members": list(members), "jobs": list(jobs),
            "cells": {v: {j: {"event": by[(v, j)].get("event"), "status": _status(by[(v, j)]["result"]),
                              "effective_status": eff[(v, j)], "read_through_rerun": read_through_rerun(by[(v, j)]),
                              "marks": list(by[(v, j)].get("marks") or [])}
                          for j in jobs + probe_jobs if (v, j) in by} for v in members},
            "rows": rows,
            "inclusion": {"pairs": pairs, "holds": not violations, "violations": violations},
            "boundary_pairs": pb["boundary_pairs"], "boundary_pairs_union": pb["boundary_pairs_union"],
            "boundary_undecided": undecided, "separating": sep,
            "probe_cells": {v: {j: eff[(v, j)] for j in probe_jobs if (v, j) in by} for v in members}}


def restrict(cells: list[dict], members: list[str]) -> list[dict]:
    """A pair family's table: the larger family's cells, restricted to its members (decision 4)."""
    return [c for c in cells if c["variant"] in members]


# ================================================================================================ the runner relation

def world_state(verdicts: list[str], reading: str) -> str:
    """Decision 16: holds, fails or not comparable, from a variant's verdicts in one world."""
    if reading == "i":
        if any(v not in ("holds", "fails") for v in verdicts):
            return "not comparable"
        return "holds" if all(v == "holds" for v in verdicts) else "fails"
    if reading != "ii":
        raise ValueError(f"{reading!r} is not a reading of theory 9 item 11")
    left = [v for v in verdicts if v in ("holds", "fails")]
    if not left:
        return "not comparable"
    return "holds" if all(v == "holds" for v in left) else "fails"


def set_state(states: list[str], order: str) -> str:
    """Decision 17, both orders."""
    if order == "failure_first":
        return "out" if "fails" in states else ("not_comparable" if "not comparable" in states else "kept")
    if order == "nc_first":
        return "not_comparable" if "not comparable" in states else ("out" if "fails" in states else "kept")
    raise ValueError(f"{order!r} is not an order of decision 17")


def runner_relation(cells: list[dict], accounts: list[str], worlds: list[str], subsets: list[list[str]],
                    worlds_of: Callable[[list[str]], dict] | None = None) -> dict:
    """Section 5: per reading, each account's state per world, the separating worlds, and per order the rows over
    the filed subsets, with nc_worlds and failed_worlds for every account and the marked column under T1 and T2.
    A cell is {account, world, claim, verdict, marks: {T1: [...], T2: [...]}, event}."""
    by: dict[tuple[str, str], list[dict]] = {}
    seen = set()
    for c in cells:
        if c["verdict"] not in VERDICTS:
            raise RecordError("status", f"{c['account']}/{c['world']}: verdict {c['verdict']!r} is not one M5 reads")
        if c["account"] not in accounts or c["world"] not in worlds:
            raise RecordError("not_in_table", f"{c['account']}/{c['world']} is not a cell of the table")
        k = (c["account"], c["world"], c["claim"])
        if k in seen:
            raise RecordError("duplicate_cell", f"two cells for {k}")
        seen.add(k)
        by.setdefault((c["account"], c["world"]), []).append(c)
    missing = [f"{a}/{w}" for a in accounts for w in worlds if (a, w) not in by]
    if missing:
        raise RecordError("missing_cell", f"no runner cell for {missing}")
    for S in subsets:
        for w in S:
            if w not in worlds:
                raise RecordError("not_in_table", f"subset {S} names {w}, which is not a world of the table")
    out: dict[str, Any] = {"accounts": list(accounts), "worlds": list(worlds),
                           "cells": {a: {w: {str(c["claim"]): {"event": c.get("event"), "verdict": c["verdict"],
                                                                "marks": c.get("marks") or {t: [] for t in ORIGIN_READINGS}}
                                             for c in by[(a, w)]} for w in worlds} for a in accounts},
                           "readings": {}}
    for rd in READINGS:
        per = {a: {w: world_state([c["verdict"] for c in by[(a, w)]], rd) for w in worlds} for a in accounts}

        def entered(a: str, w: str) -> list[dict]:
            return by[(a, w)] if rd == "i" else [c for c in by[(a, w)] if c["verdict"] in ("holds", "fails")]

        marked = {t: {(a, w): all((c.get("marks") or {}).get(t) for c in entered(a, w)) for a in accounts for w in worlds}
                  for t in ORIGIN_READINGS}
        sep = {f"{a}|{b}": [w for w in worlds if {per[a][w], per[b][w]} == {"holds", "fails"}]
               for a, b in combinations(accounts, 2)}
        orders = {}
        for o in ORDERS:
            rows = []
            for S in subsets:
                st = {a: set_state([per[a][w] for w in S], o) for a in accounts}
                row = {"S": list(S), "kept": [a for a in accounts if st[a] == "kept"],
                       "out": [a for a in accounts if st[a] == "out"],
                       "not_comparable": [a for a in accounts if st[a] == "not_comparable"],
                       "nc_worlds": {a: [w for w in S if per[a][w] == "not comparable"] for a in accounts},
                       "failed_worlds": {a: [w for w in S if per[a][w] == "fails"] for a in accounts},
                       "kept_on_marked_cells_only": {t: [a for a in accounts if st[a] == "kept"
                                                         and all(marked[t][(a, w)] for w in S)] for t in ORIGIN_READINGS}}
                if worlds_of is not None:
                    row["worlds"] = worlds_of(list(S))
                rows.append(row)
            orders[o] = {"rows": rows}
        out["readings"][rd] = {"per_world": per, "separating": sep, "orders": orders}
    return out


# ================================================================================================ side by side, report

def side_by_side(configuration: str, family: str, checker_subsets: list[list[str]],
                 runner_lists: dict[str, list[list[str]]], base: str, world_order: list[str]) -> list[dict]:
    """Decision 20: checker row F beside each named runner source's row for F with the base world added. Indices
    only; no verdict."""
    out = []
    for i, F in enumerate(checker_subsets):
        S = sorted(set(F) | {base}, key=world_order.index)
        r = {}
        for src, lst in runner_lists.items():
            if S not in lst:
                raise RecordError("not_in_table", f"{S} is not on the runner list of {src}")
            r[src] = {"S": S, "row": lst.index(S)}
        out.append({"configuration": configuration, "family": family, "F": list(F), "checker_row": i, "runner": r})
    return out


def render(report: dict, configuration: str, family: str) -> list[str]:
    """Decision 21: one line per F; the checker row left of a single ' || ', the runner rows right of it."""
    ck = report["checker"][configuration]["families"][family]
    lines = []
    for e in report["side_by_side"]:
        if e["configuration"] != configuration or e["family"] != family:
            continue
        row = ck["rows"][e["checker_row"]]
        left = f"F={'+'.join(row['F'])}: " + ", ".join(
            f"{v} {'in' if row['pres_F'] and v in row['pres_F'] else 'out'}" for v in ck["members"])
        right = []
        for src, ent in e["runner"].items():
            rel = report["runner"][src]
            for rd in READINGS:
                for o in ORDERS:
                    rr = rel["readings"][rd]["orders"][o]["rows"][ent["row"]]
                    st = ", ".join(f"{a} {'kept' if a in rr['kept'] else 'out' if a in rr['out'] else 'nc'}" for a in rel["accounts"])
                    right.append(f"{src} ({rd}, {o}) S={'+'.join(ent['S'])}: {st}")
        lines.append(left + " || " + "; ".join(right))
    return lines


def report(derived_from: dict, families: dict, checker: dict, runner: dict, sbs: list[dict], refused: list[dict]) -> dict:
    """Decision 21: the report, derived and filed nowhere."""
    return {"derived_from": derived_from, "clingo": {"version": clingo.__version__, "program_sha256": PROGRAM_SHA256},
            "families": families, "checker": checker, "runner": runner, "side_by_side": sbs, "refused": refused}


# ================================================================================================ reading a record

def first_job_family(rec: Record) -> dict:
    fams = rec.inputs("job_family")
    if not fams:
        raise RecordError("no_job_family", "the record has no job family")
    return fams[0]


def one_target_job_sets(rec: Record) -> list[dict]:
    """Decision 2a: the one_target job sets that read the log's first job family (a vary files its own)."""
    jf = first_job_family(rec)["digest"]
    return [e for e in rec.of_kind("job_set") if e["payload"]["form"] == "one_target" and jf in e["reads"]]


def checker_cells_of(rec: Record, checks: list[dict]) -> list[dict]:
    """Decision 2a: a set of checks as a plain table, after derive.relation_cells (no_family, mixed_digests)."""
    derive.relation_cells(rec, checks)
    out = []
    for c in checks:
        comp = derive.compile_of(rec, c)["payload"]
        out.append({"variant": derive.member_name(rec, derive.account_of(rec, c)), "job": derive.job_of(rec, c),
                    "result": c["payload"]["result"], "rerun": c["payload"]["rerun"],
                    "mode": comp["spec"]["question"]["cfs_semantics_mode"], "target": comp["target_content_digest"],
                    "transport": comp["transport_content_digest"], "checker": c["payload"]["checker"],
                    "marks": ["no_receipt"] if derive.no_receipt(rec, c) else [], "event": c["digest"],
                    "label": c["payload"].get("label")})
    return out


def checker_cells_of_job_set(rec: Record, js_digest: str, family_digest: str) -> tuple[list[dict], dict]:
    """The checks of one job set that read the family, as a plain table, and the configuration read from their
    labels (refused, mixed_labels, if they disagree)."""
    checks = [c for c in derive.checks_of_job_set(rec, js_digest) if family_digest in c["reads"]]
    cells = checker_cells_of(rec, checks)
    labels = {(c["label"] or {}).get("run", None) for c in cells}, {(c["label"] or {}).get("bound", None) for c in cells}
    if len(labels[0]) != 1 or len(labels[1]) != 1:
        raise RecordError("mixed_labels", f"job set {js_digest} holds checks of {labels}")
    run, bound = next(iter(labels[0])), next(iter(labels[1]))
    return cells, {"configuration": f"{run}/{bound}", "job_set": js_digest, "mode": cells[0]["mode"],
                   "target_content_digest": cells[0]["target"], "checker": cells[0]["checker"]}


def claim_key(payload: dict) -> str:
    """Decision 15."""
    c = payload.get("claim")
    if isinstance(c, str):
        return c
    if c is not None:
        return canonical(c).decode("ascii")
    return f"claim {payload['args']['claim_index']}"


def runner_cells_of(rec: Record, events: list[dict]) -> list[dict]:
    """Decision 2a: runner cells as a plain table, with their marks under T1 and T2 (decision 19)."""
    out = []
    for e in events:
        p = e["payload"]
        base = ["no_receipt"] if derive.no_receipt(rec, e) else []
        marks = {t: base + (origin(e, t) or []) for t in ORIGIN_READINGS}
        out.append({"account": p["account"], "world": p["world"], "claim": claim_key(p), "verdict": p["verdict"],
                    "marks": marks, "event": e["digest"]})
    return out
