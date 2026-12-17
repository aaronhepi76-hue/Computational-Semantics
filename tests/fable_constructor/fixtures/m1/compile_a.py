"""M1 (a): X008's own compile, one target per world, in both modes, from the M1 copy of X008's library; X008's
runner over F1 (part A: every claim of G and O; part B: Gb, Ob, Cb) and the refusals; the readings of (a)'s
refuted cells, with (r2) and (r3) asked in X008's encoding rebased at each world's state. Decisions 2, 9, 11, 14,
15 and 16 of 04_m1_fixture_specification.md (as revised after the review)."""
from __future__ import annotations

import os
import time

import m1_common as C
import lang1_m1 as L  # the copy: compile_down takes a mode
import lang1b as LB  # brought in unchanged; imports the brought-in lang1 for its parser
from readings import r1, r1_model_side
from fable_harness.ir import load_compact_spec
from fable_harness.kernel import check_account

MODES = ("strengthened_v1", "strengthened_v2")
CLAIM_Q = {"G": "copies", "O": "carriers"}
STATE = ("p0", "sAA", "sAa", "saa", "t")
TARGET_ORIGIN = {"target_writer": "X008 (build session 6), compile_down",
                 "target_written_from": "G's update: the copying update reading the passing share (org(\"\", True))"}


def world_state(w: dict) -> dict[str, str]:
    A = w["alleles"][0]
    gAA, gAa, gaa = w["genotypes"]
    return {"p0": str(L.start_shares(w)[A]), "sAA": str(w["survive"][gAA]), "sAa": str(w["survive"][gAa]),
            "saa": str(w["survive"][gaa]), "t": str(L.gamete_share(w, gAa, A))}


def runner_origin(acc: str, claim: dict) -> dict:
    if claim["kind"] == "follows" and "copies" in (claim["q1"], claim["q2"]):
        return {"runner_part": "step_copying: sign of next frequency against sign of next/p - 1, both from the runner's own step",
                "no_receipt": True, "why": "read off how the runner computes the world (X008 result 2; C005)"}
    if claim["kind"] == "follows":
        return {"runner_part": "step_copying: sign of next frequency against sign of organism_next (carriers) - p",
                "no_receipt": False}
    if claim["kind"] == "fades":
        return {"runner_part": "run_blending: first and last step of the mean", "no_receipt": False}
    return {"runner_part": "knowledge_of: re-runs with passing made Mendelian and with survival made equal",
            "no_receipt": False}


def origin_from_spec(acc: str, spec: dict, g_spec: dict | None) -> dict:
    """Decision 2 after the review: the origin is written only after the compiled spec shows that the target's
    update is G's update (G's candidate relation with its prefix removed) and that the candidate is `acc`."""
    t_gen = spec["target_org"]["relations"]["Gen"]
    why = []
    if spec["candidate"]["candidate_id"] != f"cand_{acc}":
        why.append(f"candidate is {spec['candidate']['candidate_id']}, not cand_{acc}")
    if g_spec is None:
        why.append("no compiled spec for G in this world, so the target's source cannot be checked")
    elif g_spec["candidate"]["model_org"]["relations"]["G_Gen"].replace("G_", "") != t_gen:
        why.append("the target's update is not G's update")
    if why:
        return {"refused": why}
    return dict(TARGET_ORIGIN, no_receipt=(acc == "G"))


def compile_world(wid, world, base, mode):
    """compile_down with the timeout rule of decision 16: a timed-out account is compiled once more and the
    second cell kept as its re-run; an exception becomes an error record."""
    t0 = time.time()
    try:
        cd = L.compile_down(wid, world, base, CLAIM_Q, mode=mode)
    except Exception as e:  # recorded, not raised
        return {"compiled": True, "world": wid, "knobs": {}, "constants": {}, "mode": mode,
                "verdicts": {acc: {"status": "error", "error": f"{type(e).__name__}: {e}"[:500]} for acc in CLAIM_Q}}
    cd["secs"] = round(time.time() - t0, 3)
    if cd.get("compiled") and any(c.get("status") == "timeout" for c in cd["verdicts"].values()):
        try:
            cd2 = L.compile_down(wid, world, base, CLAIM_Q, mode=mode)
            again = cd2["verdicts"]
        except Exception as e:
            again = {acc: {"status": "error", "error": f"{type(e).__name__}: {e}"[:500]} for acc in CLAIM_Q}
        for acc, c in cd["verdicts"].items():
            if c.get("status") == "timeout":
                rr = dict(again.get(acc, {}))
                rr.pop("_spec", None)
                rr.pop("details", None)
                if rr.get("counterexample"):
                    rr["counterexample"].pop("raw", None)
                c["rerun"] = rr
    return cd


def at_state_call(st: dict[str, str], acc: str, mode: str) -> dict:
    """Decision 14 after the review: X008's encoding rebased at a world's state (no knob, every parameter written
    in at the state's value, p0 fixed by Init), contract {id}."""
    reads_t = CLAIM_Q[acc] == "copies"

    def org(prefix: str, reads: bool) -> dict:
        x = (lambda n: n) if prefix == "" else (lambda n: prefix + n)
        P = x("p0")
        c = lambda k: f"({st[k]})"  # noqa: E731
        tt = c("t") if reads else "(1/2)"
        rel = (f"{x('p1')} * ({P}*{P}*{c('sAA')} + 2*{P}*(1-{P})*{c('sAa')} + (1-{P})*(1-{P})*{c('saa')})"
               f" == {P}*{P}*{c('sAA')} + 2*{P}*(1-{P})*{c('sAa')}*{tt}")
        return {"org_id": f"ORG_{prefix or 'W'}", "ports": {x("p0"): "real", x("p1"): "real"}, "knobs": [],
                "relations": {f"{prefix}Init": f"{x('p0')} == {st['p0']}", f"{prefix}Gen": rel}}

    prefix = f"{acc}_"
    spec = {"target_org": org("", True),
            "question": {"question_id": "q_at_state", "cfs_semantics_mode": mode,
                         "query": {"kind": "production", "target_ports": ["p1"]}, "contract_pairs": ["id"]},
            "candidate": {"candidate_id": f"cand_{acc}", "cfs_semantics_mode": mode, "model_org": org(prefix, reads_t),
                          "transport": {"glossary": {"port_glossary": {n: prefix + n for n in ("p0", "p1")},
                                                     "comp_glossary": {"Init": f"{prefix}Init", "Gen": f"{prefix}Gen"},
                                                     "edit_glossary": {"id": "id"}}},
                          "active_gamma": [f"{prefix}Init", f"{prefix}Gen"]}}
    b = load_compact_spec(spec)
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices)
    return C.read_verdict(v)


def witness_at_state(r: dict) -> bool | None:
    e = C.effective(r)
    if e.get("status") in ("timeout", "error"):
        return None
    cs = e.get("conjunct_status") or {}
    ce = e.get("counterexample") or {}
    return cs.get("F1") == "false" and ce.get("kind") == "F1Counterexample" and ce.get("direction") in ("forward", "backward")


def pair_states(cd: dict) -> dict[str, dict[str, str]]:
    """The state of each pair of X008's compile: knobs at the base's values at id; at edit_k, knob k at the
    world's value and the others at the base's; every other parameter and p0 as written in."""
    base = {k: v[0] for k, v in cd["knobs"].items()}
    out = {"id": {**cd["constants"], **base}}
    for k, (_, wv) in cd["knobs"].items():
        out[f"edit_{k}"] = {**cd["constants"], **base, k: wv}
    return out


def world_of(st: dict[str, str], states: dict[str, dict[str, str]]) -> str | None:
    from fractions import Fraction
    for w, ws in states.items():
        if all(Fraction(st[k]) == Fraction(ws[k]) for k in STATE):
            return w
    return None


def run(checker: dict, all_states: dict[str, dict[str, str]]) -> dict:
    """all_states: the eight states of (b)'s target (W0 to W5, Wc, Wt), the worlds the readings compare with."""
    src = open(os.path.join(C.X008, "statements.l1")).read()
    blocks = L.parse(src)
    refused = {b.id: [r.as_dict() for r in b.refusals] for b in blocks if b.refusals}
    byid = {b.id: b for b in blocks if not b.refusals}
    worlds = {i: b.parsed for i, b in byid.items() if b.kind == "world"}
    runs = {i: L.run_world(w) for i, w in worlds.items()}
    F1 = byid["P1"].parsed["families"]["F1"]

    # runner, part A: every claim of G and O
    part_a = {}
    for acc in ("G", "O"):
        for c in byid[acc].parsed["claims"]:
            name = c["kind"] if c["kind"] != "fades" else "fades-without-copying"
            for wid in F1:
                r = L.CHECKS[c["kind"]](c, worlds[wid], runs[wid])
                cell = {"account": acc, "claim": c["line"], "world": wid, "verdict": r["verdict"],
                        "origin": runner_origin(acc, c)}
                if c["kind"] == "follows" and r["verdict"] != "not applicable":
                    cell["failures"] = r["failures"]
                    cell["checks"] = r["generations_checked"] * len(worlds[wid].get("alleles", [1]))
                part_a[f"{acc}/{name}/{wid}"] = cell
    w3 = runs["W3"]
    w3_run = {"first_mean_survival": w3["gens"][0]["mean_survival"], "last_mean_survival": w3["gens"][-1]["mean_survival"],
              "end": w3["end"]}

    # runner, part B
    bblocks = LB.parse(open(os.path.join(C.X008, "statements_b.l1")).read())
    for b in bblocks:
        if b.refusals:
            refused[b.id] = [r.as_dict() for r in b.refusals]
    bby = {b.id: b for b in bblocks if not b.refusals}
    part_b = {}
    for acc in ("Gb", "Ob", "Cb"):
        a = bby[acc].parsed
        for c in a["claims"]:
            for wid in bby["P2"].parsed["families"][c["family"]]:
                r = LB.check_follows_defined(c, a, worlds[wid])
                part_b[f"{acc}/{wid}"] = {"account": acc, "world": wid, "verdict": r["verdict"],
                                          "failures": r.get("failures"), "checks": r.get("checks"),
                                          "origin": {"runner_part": "the account's own quantity, evaluated by lang1b on step_copying's state",
                                                     "no_receipt": False}}

    # at-state calls in X008's encoding (decision 14 after the review)
    at_state, ats = [], {}
    for mode in MODES:
        for acc in CLAIM_Q:
            for X, st in all_states.items():
                r = C.with_rerun(lambda: at_state_call(st, acc, mode))
                r.update({"mode": mode, "variant": acc, "world": X, "witness_at_state": witness_at_state(r)})
                ats[(mode, acc, X)] = r["witness_at_state"]
                at_state.append(r)

    # compile, both modes
    compile_cells, not_compiled = {}, {}
    for mode in MODES:
        for wid in F1:
            cd = compile_world(wid, worlds[wid], worlds["W0"], mode)
            if not cd.get("compiled"):
                not_compiled[wid] = cd["why"]
                continue
            g_spec = (cd["verdicts"].get("G") or {}).get("_spec")
            pstates = pair_states(cd) if cd.get("knobs") else {}
            pworld = {p: world_of(st, all_states) for p, st in pstates.items()}
            for acc, cell in cd["verdicts"].items():
                if cell.get("status") == "not compiled":
                    not_compiled[wid] = cell["why"]
                    continue
                spec = cell.pop("_spec", None)
                cell.pop("details", None)
                ce = cell.get("counterexample")
                if ce:
                    ce.pop("raw", None)
                origin = origin_from_spec(acc, spec, g_spec) if spec else {"refused": ["no compiled spec (error)"]}
                cell.update({"compile": "a", "world": wid, "variant": acc, "knobs": cd["knobs"],
                             "pair_worlds": pworld, "checker": checker, "origin": origin})
                e = C.effective(cell)
                cs = e.get("conjunct_status") or {}
                ece = e.get("counterexample")
                if cs.get("F1") != "false" or not ece or ece.get("kind") != "F1Counterexample":
                    why = "not asked: F1 holds" if cs.get("F1") == "true" else f"not asked: F1 is {cs.get('F1')} or no F1 witness"
                    cell["r1"] = cell["r1_model_side"] = cell["r2"] = cell["r3"] = {"value": None, "why": why}
                else:
                    pm = {f"{acc}_{k}": k for k in ("p0", "p1", "sAA", "sAa", "saa", "t")}
                    cell["r1"] = r1(ece, pm, CLAIM_Q[acc] == "copies", all_states, constants=cd["constants"])
                    cell["r1_model_side"] = r1_model_side(ece, pm, all_states, constants=cd["constants"])
                    pw = pworld.get(ece.get("pair"))
                    cell["r2"] = ({"value": ats.get((mode, acc, pw)), "pair_world": pw} if pw else
                                  {"value": None, "pair_world": None, "why": "no world at the pair"})
                    cw = {p: w for p, w in pworld.items() if w}
                    if not cw:
                        cell["r3"] = {"value": None, "contract_worlds": {}, "why": "no world at any pair of the contract"}
                    else:
                        vals = {w: ats.get((mode, acc, w)) for w in cw.values()}
                        val = True if any(v is True for v in vals.values()) else (
                            None if any(v is None for v in vals.values()) else False)
                        cell["r3"] = {"value": val, "contract_worlds": vals}
                compile_cells[f"{mode}/{acc}/{wid}"] = cell
    return {"refused": refused, "runner_A": part_a, "runner_B": part_b, "W3_run": w3_run,
            "compile": compile_cells, "not_compiled": not_compiled, "states": all_states, "at_state": at_state}
