"""M1 (a): X008's own compile, one target per world, in both modes, from the M1 copy of X008's library; X008's
runner over F1 (part A: every claim of G and O; part B: Gb, Ob, Cb) and the refusals. Decisions 2, 9, 14 and 15
of 04_m1_fixture_specification.md."""
from __future__ import annotations

import os

import m1_common as C
import lang1_m1 as L  # the copy: compile_down takes a mode
import lang1b as LB  # brought in unchanged; imports the brought-in lang1 for its parser
from readings import r1

MODES = ("strengthened_v1", "strengthened_v2")
CLAIM_Q = {"G": "copies", "O": "carriers"}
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


def run(checker: dict) -> dict:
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

    # compile, both modes
    states = {w: world_state(worlds[w]) for w in ("W0", "W1", "W2", "W3", "W4", "W5")}
    compile_cells, not_compiled = {}, {}
    for mode in MODES:
        for wid in F1:
            cd = L.compile_down(wid, worlds[wid], worlds["W0"], CLAIM_Q, mode=mode)
            if not cd.get("compiled"):
                not_compiled[wid] = cd["why"]
                continue
            for acc, cell in cd["verdicts"].items():
                if cell.get("status") == "not compiled":
                    not_compiled[wid] = cell["why"]
                    continue
                cell.pop("_spec", None)
                cell.pop("details", None)
                ce = cell.get("counterexample")
                if ce:
                    ce.pop("raw", None)
                cell.update({"compile": "a", "world": wid, "variant": acc, "knobs": cd["knobs"],
                             "checker": checker,
                             "origin": dict(TARGET_ORIGIN, no_receipt=(acc == "G"))})
                cs = cell.get("conjunct_status") or {}
                if cs.get("F1") == "false":
                    pm = {f"{acc}_{k}": k for k in ("p0", "p1", "sAA", "sAa", "saa", "t")}
                    cell["r1"] = r1(ce, pm, CLAIM_Q[acc] == "copies", states, constants=cd["constants"])
                else:
                    cell["r1"] = {"value": None, "why": "not asked: F1 holds"}
                cell["r2"] = cell["r3"] = {"value": None, "why": "not asked in compile (a) (decision 14)"}
                compile_cells[f"{mode}/{acc}/{wid}"] = cell
    return {"refused": refused, "runner_A": part_a, "runner_B": part_b, "W3_run": w3_run,
            "compile": compile_cells, "not_compiled": not_compiled, "states": states}
