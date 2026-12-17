"""M1 (b): one target for X008's two-allele copying worlds W1 to W5 and the probe worlds Wc and Wt, one joint edit
per world, one question per world with contract {id, e_W} and the other edits excluded explicitly; G and the
eight variants of O; three runs (v1, v2 with declared assignment and a script-stated judgment, v2 with no
assignment) and two bound settings; the rebased at-state calls that ask (r2) and (r3). Decisions 4 to 13 of
04_m1_fixture_specification.md. Drawn on the round 4 build's m1b.py and the round 6 m1b_atstate.py, both in
fixtures/brought_in/."""
from __future__ import annotations

import os

import m1_common as C
import lang1_m1 as L
from readings import r1, r1_model_side
from fable_harness.ir import load_compact_spec
from fable_harness.kernel import check_account

PARAMS = ["p0", "sAA", "sAa", "saa", "t"]
COMP = {"p0": "Init", "sAA": "KsAA", "sAa": "KsAa", "saa": "Ksaa", "t": "Kt"}
RUNS = {"strengthened_v1": ("strengthened_v1", False), "strengthened_v2_assigned": ("strengthened_v2", True),
        "strengthened_v2_unassigned": ("strengthened_v2", False)}
BOUNDS = ("pos", "nopos")
INPUTS = C.load_json("inputs.json")
VARIANTS = [k for k in INPUTS["variants"] if not k.startswith("_")]
JUDGMENT = INPUTS["restatement_judgment"]
EXCL = INPUTS["scope_exclusions"]
TARGET_ORIGIN = {"target_writer": INPUTS["target"]["writer"], "target_written_from": INPUTS["target"]["written_from"]}


def world_state(w: dict) -> dict[str, str]:
    A = w["alleles"][0]
    gAA, gAa, gaa = w["genotypes"]
    return {"p0": str(L.start_shares(w)[A]), "sAA": str(w["survive"][gAA]), "sAa": str(w["survive"][gAa]),
            "saa": str(w["survive"][gaa]), "t": str(L.gamete_share(w, gAa, A))}


def states() -> tuple[dict, dict]:
    blocks = {b.id: b for b in L.parse(open(os.path.join(C.X008, "statements.l1")).read()) if not b.refusals}
    base = world_state(blocks["W0"].parsed)
    worlds = {w: world_state(blocks[w].parsed) for w in ("W1", "W2", "W3", "W4", "W5")}
    for w in ("Wc", "Wt"):
        worlds[w] = dict(base, **INPUTS["worlds"][w]["changes"])
    return base, worlds


class Build:
    """One target and its candidates for one run, one bound setting, one base and a set of world edits."""

    def __init__(self, run: str, bound: str, base: dict, worlds: dict, pins: dict | None = None):
        self.run, self.bound, self.base, self.worlds, self.pins = run, bound, base, worlds, pins
        self.mode, self.assigned = RUNS[run]

    def gen_rel(self, x, reads_t: bool) -> str:
        P = x("p0")
        tt = x("t") if reads_t else "(1/2)"
        mean = f"({P}*{P}*{x('sAA')} + 2*{P}*(1-{P})*{x('sAa')} + (1-{P})*(1-{P})*{x('saa')})"
        rel = f"{x('p1')} * {mean} == {P}*{P}*{x('sAA')} + 2*{P}*(1-{P})*{x('sAa')}*{tt}"
        read = ["p0", "sAA", "sAa", "saa"] + (["t"] if reads_t else [])
        rel = f"({rel}) and " + " and ".join(f"{x(k)} <= 1" for k in read)
        if self.bound == "pos":
            rel += f" and {mean} > 0"
        if self.pins:
            rel += "".join(f" and {x(k)} == {self.pins[k]}" for k in read)
        return rel

    def org(self, prefix: str, reads_t: bool) -> tuple[dict, dict]:
        x = lambda n: prefix + n  # noqa: E731
        keys = [k for k in PARAMS if reads_t or k != "t"]
        comp = {k: c for k, c in COMP.items() if k in keys}
        ports = {x(k): "nonneg_real" for k in keys + ["p1"]}
        rels = {prefix + "Gen": self.gen_rel(x, reads_t)}
        for k, c in comp.items():
            rels[prefix + c] = f"{x(k)} == {self.base[k]}"
        edits: list = ["id"]
        for w, vals in self.worlds.items():
            changed = [k for k in comp if vals[k] != self.base[k]]
            if changed:
                edits.append({"edit_id": x("e" + w), "kind": "rel_replace", "repl": [prefix + comp[k] for k in changed]})
                for k in changed:
                    rels[f"{prefix}{comp[k]}@{x('e' + w)}"] = f"{x(k)} == {vals[k]}"
            else:
                edits.append({"edit_id": x("e" + w), "kind": "no_op"})
        comps = {prefix + c: [x(k)] for k, c in comp.items()}
        comps[prefix + "Gen"] = [x(k) for k in keys[:1] + ["p1"] + keys[1:]]
        o = {"org_id": "ORG_" + (prefix or "T"), "identity_edit": "id", "ports": ports, "components": comps,
             "edits": edits, "relations": rels}
        if self.assigned:
            o["assigns"] = {x("p1"): prefix + "Gen", **{x(k): prefix + c for k, c in comp.items()}}
        return o, comp

    def candidate(self, variant: str) -> tuple[dict, dict, bool]:
        spec_v = INPUTS["variants"][variant]
        if variant == "G":
            mo, comp = self.org("G_", True)
            names = PARAMS + ["p1"]
            tr = {"glossary": {"port_glossary": {n: "G_" + n for n in names},
                               "comp_glossary": {c: "G_" + c for c in list(COMP.values()) + ["Gen"]},
                               "edit_glossary": {"id": "id", **{"e" + w: "G_e" + w for w in self.worlds}}}}
            pm, pre, reads_t = {"G_" + n: n for n in names}, "G_", True
        else:
            mo, comp = self.org("O_", False)
            keys = list(comp) + ["p1"]
            amap = spec_v["o_gen_anchors"]
            if amap == "glossary":
                tr = {"glossary": {"port_glossary": {n: "O_" + n for n in keys},
                                   "comp_glossary": {c: "O_" + c for c in list(comp.values()) + ["Gen"]},
                                   "edit_glossary": {"id": "id", **{"e" + w: "O_e" + w for w in self.worlds}}}}
            else:
                tr = {"transport_id": "tr_O", "tau": {"id": "id", **{"e" + w: "O_e" + w for w in self.worlds}},
                      "lam": {"O_Gen": list(amap), **{"O_" + c: [c] for c in comp.values()}},
                      "pi": {"O_" + k: k for k in keys}}
            pm, pre, reads_t = {"O_" + k: k for k in keys}, "O_", False
        cand = {"candidate_id": "cand_" + variant, "cfs_semantics_mode": self.mode, "model_org": mo, "transport": tr,
                "active_gamma": [pre + c for c in comp.values()] + [pre + "Gen"]}
        if self.assigned:
            cand["restatement_judgment"] = [{"judgment": JUDGMENT["judgment"], "stated_by": JUDGMENT["stated_by"],
                                             "statement": JUDGMENT["statement"], "restating_components": []}]
        return cand, pm, reads_t

    def check(self, variant: str, job: str | None) -> dict:
        """job: a world of this target (contract {id, e_job}, other edits excluded); None: contract {id} alone."""
        target, _ = self.org("", True)
        cand, _, _ = self.candidate(variant)
        if job is None:
            q = {"question_id": "q_at_state", "cfs_semantics_mode": self.mode,
                 "query": {"kind": "production", "target_ports": ["p1"]}, "contract_pairs": ["id"],
                 "contract_provenance": "declared"}
        else:
            q = {"question_id": "q_" + job, "cfs_semantics_mode": self.mode,
                 "query": {"kind": "production", "target_ports": ["p1"]}, "contract_pairs": ["id", "e" + job],
                 "contract_provenance": "declared",
                 "scope_exclusions": [{"edit_id": "e" + w, "reason_kind": EXCL["reason_kind"],
                                       "rationale": EXCL["rationale_template"].format(edit="e" + w, world=w, job=job)}
                                      for w in self.worlds if w != job]}
        b = load_compact_spec({"target_org": target, "question": q, "candidate": cand})
        v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices)
        out = C.read_verdict(v)
        out["author_boundary_tag"] = getattr(b.candidate, "author_boundary_tag", None)
        out["scope_exclusions"] = [se.edit_id for se in b.question.scope_exclusions]
        return out


def witness_at_state(r: dict) -> bool | None:
    """Decision 12: a witness exists at the rebased state iff F1 is false, forward or backward."""
    r = C.effective(r)
    if r.get("status") in ("timeout", "error"):
        return None
    cs = r.get("conjunct_status") or {}
    ce = r.get("counterexample") or {}
    return cs.get("F1") == "false" and ce.get("kind") == "F1Counterexample" and ce.get("direction") in ("forward", "backward")


def run(checker: dict) -> dict:
    base, worlds = states()
    all_states = {"W0": base, **worlds}
    cells, at_state = [], []
    for run_name in RUNS:
        for bound in BOUNDS:
            main = Build(run_name, bound, base, worlds)
            # the rebased at-state calls (decision 12)
            ats = {}
            for variant in VARIANTS:
                for X, st in all_states.items():
                    bx = Build(run_name, bound, st, {}, pins=st)
                    r = C.with_rerun(lambda: bx.check(variant, None))
                    r.update({"run": run_name, "bound": bound, "variant": variant, "world": X,
                              "witness_at_state": witness_at_state(r)})
                    ats[(variant, X)] = r["witness_at_state"]
                    at_state.append(r)
            for variant in VARIANTS:
                _, pm, reads_t = main.candidate(variant)
                for job in worlds:
                    cell = C.with_rerun(lambda: main.check(variant, job))
                    cell.update({"compile": "b", "run": run_name, "mode": main.mode, "bound": bound,
                                 "variant": variant, "world": job, "contract": ["id", "e" + job],
                                 "checker": checker,
                                 "judgment": ({"judgment": JUDGMENT["judgment"], "stated_by": JUDGMENT["stated_by"],
                                               "script_stated": True} if main.assigned else None),
                                 "origin": dict(TARGET_ORIGIN, no_receipt=(variant == "G"))})
                    e = C.effective(cell)  # decision 16 after the review: read through a re-run
                    cs = e.get("conjunct_status") or {}
                    ce = e.get("counterexample")
                    if cs.get("F1") != "false":
                        why = "not asked: F1 holds" if cs.get("F1") == "true" else f"not asked: F1 is {cs.get('F1')}"
                        cell["r1"] = cell["r1_model_side"] = cell["r2"] = cell["r3"] = {"value": None, "why": why}
                    elif not ce or ce.get("kind") != "F1Counterexample":
                        why = "not asked: the envelope's counterexample is not F1's"
                        cell["r1"] = cell["r1_model_side"] = cell["r2"] = cell["r3"] = {"value": None, "why": why}
                    else:
                        cell["r1"] = r1(ce, pm, reads_t, all_states)
                        cell["r1_model_side"] = r1_model_side(ce, pm, all_states)
                        pair = ce.get("pair")
                        pw = "W0" if pair == "id" else (pair[1:] if pair and pair[1:] in worlds else None)
                        cell["r2"] = {"value": ats.get((variant, pw)) if pw else None, "pair_world": pw}
                        r3w = {X: ats.get((variant, X)) for X in ("W0", job)}
                        val = True if any(v is True for v in r3w.values()) else (
                            None if any(v is None for v in r3w.values()) else False)
                        cell["r3"] = {"value": val, "contract_worlds": r3w}
                    cells.append(cell)
    return {"base": base, "worlds": worlds, "cells": cells, "at_state": at_state}
