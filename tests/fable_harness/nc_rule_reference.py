"""LLM-assisted. Brute-force reference of non-circular dependence in mode strengthened_v2 (canonical text, Part V).

Written from the rule by enumeration, independent of the kernel's evaluators. Scope: Boolean ports,
relations given as row tables (or deleted), one boundary, the identity transport (a self-check), and
a query that reads a list of ports. It reads the loaded IR only for the active set and backgrounds.
"""
from __future__ import annotations

import itertools
import random
from typing import Any

B = (False, True)


def _rows(case, comp, edit):
    fp = case["components"][comp]
    if edit != "id" and comp in case["edits"][edit]["repl"]:
        if case["edits"][edit]["kind"] == "comp_delete":
            return set(itertools.product(B, repeat=len(fp)))
        return {tuple(r) for r in case["edits"][edit]["rows"][comp]}
    return {tuple(r) for r in case["rows"][comp]}

def _sols(case, edit):
    ports = list(case["ports"])
    return [z for z in (dict(zip(ports, v)) for v in itertools.product(B, repeat=len(ports)))
            if all(tuple(z[p] for p in fp) in _rows(case, c, edit) for c, fp in case["components"].items())]

def _answer(case, edit):
    return frozenset(tuple(z[p] for p in case["query"]) for z in _sols(case, edit))

def constrains(case, comp, port, edits):
    fp = case["components"][comp]
    if port not in fp:
        return False
    i = fp.index(port)
    return any(t[:i] + (not t[i],) + t[i + 1:] not in rel for e in edits for rel in [_rows(case, comp, e)] for t in rel)

def reference_rule(case, gamma, judgment, *, first_half=True):
    contract, reads = case["contract"], list(case["query"])
    assigner = {p: c for c, ps in case["assigns"].items() for p in ps}
    if any(p not in assigner for p in reads):
        return ("refuted", "NC-1")
    if any(not constrains(case, c, p, contract) for c, ps in case["assigns"].items() for p in ps):
        return ("refuted", "NC-2b")
    excluded = {c for c in case["components"] if any(constrains(case, c, p, contract) for p in reads)}
    if first_half:
        excluded |= {assigner[p] for p in reads}
    base = _answer(case, "id") if "id" in contract else None
    witness = base is not None and any(
        e != "id" and set(case["edits"][e]["repl"]) & set(gamma) and not set(case["edits"][e]["repl"]) & excluded
        and _sols(case, e) and _sols(case, "id") and _answer(case, e) != base for e in contract)
    if not witness:
        return ("refuted", "NC-3")
    if judgment is None:
        return ("unsettled", None)
    return ("refuted", "NC-2a") if judgment == "component_restates" else ("certified", None)


def _nonempty_subset(rng: random.Random, universe: list[tuple[bool, ...]]) -> list[list[bool]]:
    k = rng.randint(1, len(universe))
    return [list(t) for t in rng.sample(universe, k)]


def random_rule_case(seed: int, assign_rate: float = 0.8) -> dict[str, Any]:
    rng = random.Random(seed)
    ports = [f"p{i}" for i in range(rng.randint(2, 4))]
    comps: dict[str, list[str]] = {}
    for j in range(rng.randint(2, 3)):
        comps[f"c{j}"] = rng.sample(ports, rng.randint(1, min(2, len(ports))))
    rows = {c: _nonempty_subset(rng, list(itertools.product(B, repeat=len(fp)))) for c, fp in comps.items()}
    edits: dict[str, dict[str, Any]] = {}
    for k in range(rng.randint(1, 2)):
        c = rng.choice(list(comps))
        if rng.random() < 0.25:
            edits[f"e{k}"] = {"kind": "comp_delete", "repl": [c]}
        else:
            edits[f"e{k}"] = {"kind": "rel_replace", "repl": [c],
                              "rows": {c: _nonempty_subset(rng, list(itertools.product(B, repeat=len(comps[c]))))}}
    assigns: dict[str, list[str]] = {c: [] for c in comps}
    for p in ports:
        owners = [c for c, fp in comps.items() if p in fp]
        if owners and rng.random() < assign_rate:
            assigns[rng.choice(owners)].append(p)
    used = sorted({p for fp in comps.values() for p in fp})
    contract = ["id"] + [e for e in edits if rng.random() < 0.9]
    return {"ports": ports, "components": comps, "rows": rows, "edits": edits, "assigns": assigns,
            "query": [rng.choice(used)], "contract": contract}


def _dnf(fp: list[str], rows: list[list[bool]]) -> str:
    terms = ["(" + " and ".join(v if b else f"not {v}" for v, b in zip(fp, r)) + ")" for r in rows]
    return " or ".join(terms)


def to_compact(case: dict[str, Any], mode: str = "strengthened_v2", judgment: str | None = None) -> dict[str, Any]:
    rels: dict[str, Any] = {c: _dnf(case["components"][c], r) for c, r in case["rows"].items()}
    eds = []
    for e, d in case["edits"].items():
        eds.append({"edit_id": e, "kind": d["kind"], "repl": d["repl"]})
        for c, r in d.get("rows", {}).items():
            rels[f"{c}@{e}"] = _dnf(case["components"][c], r)
    org = {"org_id": "rnd", "ports": {p: "bool" for p in case["ports"]}, "components": case["components"],
           "edits": eds, "relations": rels, "assigns": {p: c for c, ps in case["assigns"].items() for p in ps}}
    spec: dict[str, Any] = {"target_org": org, "question": {"question_id": "q", "contract_pairs": case["contract"],
                            "query": case["query"], "cfs_semantics_mode": mode}}
    if judgment is not None:
        spec["candidate"] = {"restatement_judgment": {"judgment": judgment, "stated_by": "reference test",
                             "statement": "stated for the agreement test",
                             "restating_components": [] if judgment == "no_component_restates" else [next(iter(case["components"]))]}}
    return spec
