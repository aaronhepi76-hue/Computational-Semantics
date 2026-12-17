"""M1(b): one target for X008's two-allele copying worlds, one joint edit per world, one question per world with
contract {id, e_W}; G under the glossary transport, O (no passing-share port, update passes 1/2) under each anchor
map of anchor_maps.json. Bounds [0,1] on p0 and the parameters, and a positivity bound (mean survival > 0), in
each update relation on both sides (POS=0 drops positivity, to compare with round 3's filed swap runs).
Run: cd /home/user/Computational-Semantics && PYTHONPATH=src .venv/bin/python .superpowers/bridge/round_4/build/m1/m1b.py MODE [MAPS] [WORLDSET]
  MODE strengthened_v1 | strengthened_v2; MAPS comma list of keys of anchor_maps.json (default all);
  WORLDSET f1 (W1..W5) | probes (W1..W5 plus Wc, Wt in one target).
Writes out_m1b_<MODE>_<WORLDSET>[_nopos].json."""
from __future__ import annotations

import json
import os
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "x008"))
sys.path.insert(0, HERE)
import lang1 as L  # noqa: E402
from same_relation import same_relation, is_world_state  # noqa: E402
from m1a import checker_commit, EXPECTED_COMMIT  # noqa: E402
from fable_harness.ir import load_compact_spec  # noqa: E402
from fable_harness.kernel import check_account  # noqa: E402

MODE = sys.argv[1] if len(sys.argv) > 1 else "strengthened_v1"
MAPS_ALL = json.load(open(os.path.join(HERE, "anchor_maps.json")))
MAPS = [m for m in (sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] != "all" else MAPS_ALL) if not m.startswith("_")]
WORLDSET = sys.argv[3] if len(sys.argv) > 3 else "f1"
POS = os.environ.get("POS", "1") == "1"
PARAMS = ["p0", "sAA", "sAa", "saa", "t"]
COMP = {"p0": "Init", "sAA": "KsAA", "sAa": "KsAa", "saa": "Ksaa", "t": "Kt"}


def world_params(w: dict) -> dict[str, str]:
    A = w["alleles"][0]
    gAA, gAa, gaa = w["genotypes"]
    return {"p0": str(L.start_shares(w)[A]), "sAA": str(w["survive"][gAA]), "sAa": str(w["survive"][gAa]),
            "saa": str(w["survive"][gaa]), "t": str(L.gamete_share(w, gAa, A))}


blocks = {b.id: b for b in L.parse(open(os.path.join(HERE, "x008", "statements.l1")).read()) if not b.refusals}
BASE = world_params(blocks["W0"].parsed)
WORLDS = {w: world_params(blocks[w].parsed) for w in ["W1", "W2", "W3", "W4", "W5"]}
if WORLDSET == "probes":
    # probe worlds of theory 4.4 (values from round_3/rerun/try/probe_anchored.py; the milestone gives only
    # "cost varied alone" and "share 51/100, start 1/2")
    WORLDS["Wc"] = dict(BASE, sAA="1/100")
    WORLDS["Wt"] = dict(BASE, p0="1/2", t="51/100")


def gen_rel(x, reads_t):
    P = x("p0")
    tt = x("t") if reads_t else "(1/2)"
    mean = f"({P}*{P}*{x('sAA')} + 2*{P}*(1-{P})*{x('sAa')} + (1-{P})*(1-{P})*{x('saa')})"
    rel = f"{x('p1')} * {mean} == {P}*{P}*{x('sAA')} + 2*{P}*(1-{P})*{x('sAa')}*{tt}"
    bounded = ["p0", "sAA", "sAa", "saa"] + (["t"] if reads_t else [])
    rel = f"({rel}) and " + " and ".join(f"{x(k)} >= 0 and {x(k)} <= 1" for k in bounded)
    if POS:
        rel += f" and {mean} > 0"
    return rel


def org(prefix, reads_t):
    x = lambda n: prefix + n
    keys = [k for k in PARAMS if reads_t or k != "t"]
    comp = {k: c for k, c in COMP.items() if k in keys}
    ports = {x(k): "real" for k in keys + ["p1"]}
    rels = {prefix + "Gen": gen_rel(x, reads_t)}
    for k, c in comp.items():
        rels[prefix + c] = f"{x(k)} == {BASE[k]}"
    edits = ["id"]
    for w, vals in WORLDS.items():
        changed = [k for k in comp if vals[k] != BASE[k]]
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
    if MODE == "strengthened_v2":
        o["assigns"] = {x("p1"): prefix + "Gen", **{x(k): prefix + c for k, c in comp.items()}}
    return o, comp


TARGET, _ = org("", True)


def candidate(variant, amap):
    if variant == "G":
        mo, comp = org("G_", True)
        names = PARAMS + ["p1"]
        tr = {"glossary": {"port_glossary": {n: "G_" + n for n in names},
                           "comp_glossary": {c: "G_" + c for c in list(COMP.values()) + ["Gen"]},
                           "edit_glossary": {"id": "id", **{"e" + v: "G_e" + v for v in WORLDS}}}}
        anchored, pm = ["Gen"], {"G_" + n: n for n in names}
    else:
        mo, comp = org("O_", False)
        keys = list(comp) + ["p1"]
        if amap == "glossary":
            tr = {"glossary": {"port_glossary": {n: "O_" + n for n in keys},
                               "comp_glossary": {c: "O_" + c for c in list(comp.values()) + ["Gen"]},
                               "edit_glossary": {"id": "id", **{"e" + v: "O_e" + v for v in WORLDS}}}}
            anchored = ["Gen"]
        else:
            tr = {"transport_id": "tr_O", "tau": {"id": "id", **{"e" + v: "O_e" + v for v in WORLDS}},
                  "lam": {"O_Gen": list(amap), **{"O_" + c: [c] for c in comp.values()}},
                  "pi": {"O_" + k: k for k in keys}}
            anchored = list(amap)
        pm = {"O_" + k: k for k in keys}
    pre = variant + "_"
    cand = {"candidate_id": "cand_" + variant, "cfs_semantics_mode": MODE, "model_org": mo, "transport": tr,
            "active_gamma": [pre + c for c in comp.values()] + [pre + "Gen"]}
    if MODE == "strengthened_v2":
        cand["restatement_judgment"] = [{"judgment": "no_component_restates", "stated_by": "m1b.py (a script, not a person)",
                                          "statement": "stated only so that the mode runs; nobody judged it",
                                          "restating_components": []}]
    return cand, anchored, pm


def check(variant, amap, w):
    cand, anchored, pm = candidate(variant, amap)
    spec = {"target_org": TARGET,
            "question": {"question_id": "q_" + w, "cfs_semantics_mode": MODE,
                         "query": {"kind": "production", "target_ports": ["p1"]},
                         "contract_pairs": ["id", "e" + w], "auto_exclude_other_edits": True},
            "candidate": cand}
    t0 = time.time()
    b = load_compact_spec(spec)
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices)
    cell = {"variant": variant, "map": amap, "world": w, "status": v.status, "mode": MODE,
            "secs": round(time.time() - t0, 2), **L.verdict_details(v)}
    cand_gen = cand["model_org"]["relations"][variant + "_Gen"]
    sr = {pair: same_relation(TARGET["relations"], cand_gen, anchored, pm, pair, TARGET["edits"])
          for pair in ("id", "e" + w)}
    cell["same_relation_by_pair"] = sr
    cell["same_relation"] = all(x == "same" for x in sr.values())
    ce = cell.get("counterexample")
    if ce:
        ce["decided_at"] = "identity pair" if ce.get("pair") == "id" else ("world's own edit" if ce.get("pair") == "e" + w else ce.get("pair"))
        pair_world = BASE if ce.get("pair") == "id" else WORLDS[w]  # the pair's own world: base at id, W at e_W
        ce["world_state"] = is_world_state(ce["y"], pair_world, pm)
        ce["world_compared"] = "W0 (base, identity pair)" if ce.get("pair") == "id" else w
    return cell


def main():
    commit, dirty = checker_commit()
    out = {"checker_commit": commit, "checker_tree_dirty": dirty, "mode": MODE, "positivity": POS,
           "worldset": WORLDSET, "base": BASE, "worlds": WORLDS, "maps": {m: MAPS_ALL[m] for m in MAPS},
           "writer": "round-4 build agent", "accepted_by": None, "cells": []}
    if commit != EXPECTED_COMMIT or dirty:
        out["FAIL"] = f"checker commit {commit} (dirty={dirty}) is not the filed {EXPECTED_COMMIT}"
        print(out["FAIL"])
    runs = [("G", None)] + [("O", MAPS_ALL[m] if MAPS_ALL[m] != "glossary" else "glossary") for m in MAPS]
    names = [None] + MAPS
    for (variant, amap), name in zip(runs, names):
        for w in WORLDS:
            try:
                cell = check(variant, amap, w)
                if cell["status"] == "timeout":
                    cell["rerun"] = check(variant, amap, w)
            except Exception as e:  # recorded, not hidden
                cell = {"variant": variant, "map": amap, "world": w, "status": "error", "error": f"{type(e).__name__}: {e}"[:400]}
            cell["map_name"] = name or "glossary(G)"
            cell["checker_commit"] = commit
            out["cells"].append(cell)
            ce = cell.get("counterexample") or {}
            cs = cell.get("conjunct_status") or {}
            print(f"{variant} {cell['map_name']:12s} {w:3s} {cell['status']:9s} same={cell.get('same_relation')} "
                  f"F1={cs.get('F1')} NV={cs.get('NonVacuous')} NC={cs.get('NonCircular')} "
                  f"at={ce.get('decided_at')} y={ce.get('y')} ws={(ce.get('world_state') or {}).get('world_state')} {cell.get('secs')}s",
                  flush=True)
    suffix = f"{MODE}_{WORLDSET}" + ("" if POS else "_nopos")
    json.dump(out, open(os.path.join(HERE, f"out_m1b_{suffix}.json"), "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
