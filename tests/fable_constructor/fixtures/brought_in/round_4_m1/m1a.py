"""M1(a): X008's compile in both modes, X008's runner (parts A and B) and refusals, from a copy of X008's library.
Run: cd /home/user/Computational-Semantics && PYTHONPATH=src .venv/bin/python .superpowers/bridge/round_4/build/m1/m1a.py
Writes out_m1a.json beside this file. Reads X008's workspace files only to assert their digests."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, *[".."] * 5))
X = os.path.join(HERE, "x008")
WS = os.path.join(REPO, ".superpowers/construction/env/work/experiments/X008_gene_level_in_L1")
sys.path.insert(0, X)
sys.path.insert(0, HERE)
import lang1 as L  # noqa: E402  (the copy, with compile_down given a mode)
import lang1b as LB  # noqa: E402
from same_relation import same_relation, is_world_state  # noqa: E402

DIGESTS = {"lang1.py": "cde389c2e4dba916", "lang1b.py": "87d14803a66eeb9c",
           "statements.l1": "5e8237bdb0029d0d", "statements_b.l1": "cde952cffcfbe85b"}
EXPECTED_COMMIT = "bbe94755cc4004906eac6f16e4153897c5a04082"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def checker_commit():
    c = subprocess.run(["git", "-C", REPO, "log", "-1", "--format=%H", "--", "src/fable_harness"],
                       capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "-C", REPO, "status", "--porcelain", "src/fable_harness"],
                           capture_output=True, text=True).stdout.strip()
    return c, bool(dirty)


def digests():
    out = {}
    for f, d in DIGESTS.items():
        out[f] = {"workspace": sha(os.path.join(WS, f)), "copy": sha(os.path.join(X, f)), "filed": d}
    return out


def mark_same(cell):
    """Same relation for X008's per-world compile: candidate Gen against target Gen, glossary ports."""
    spec = cell.pop("_spec")
    t = spec["target_org"]
    c = spec["candidate"]["model_org"]
    g = spec["candidate"]["transport"]["glossary"]
    pm = {v: k for k, v in g["port_glossary"].items()}
    tgen = [k for k in t["relations"] if k.endswith("Gen")][0]
    cgen = [k for k in c["relations"] if k.endswith("Gen")][0]
    # knob ports are free in both relations; per-world compile has no rel_replace edits
    return same_relation(t["relations"], c["relations"][cgen], [tgen], pm, "id", [])


def main():
    commit, dirty = checker_commit()
    res = {"checker_commit": commit, "checker_tree_dirty": dirty, "digests": digests(), "writer": "X008 (S06) statements; round-4 build agent fixture", "accepted_by": None}
    src = open(os.path.join(X, "statements.l1")).read()
    blocks = L.parse(src)
    res["refused"] = {b.id: [r.as_dict() for r in b.refusals] for b in blocks if b.refusals}
    byid = {b.id: b for b in blocks if not b.refusals}
    worlds = {i: b.parsed for i, b in byid.items() if b.kind == "world"}
    runs = {i: L.run_world(w) for i, w in worlds.items()}
    # part A runner
    partA = {}
    for acc in ("G", "O"):
        for c in byid[acc].parsed["claims"]:
            if c["kind"] != "follows":
                continue
            for wid in byid["P1"].parsed["families"]["F1"]:
                r = L.check_follows(c, worlds[wid], runs[wid])
                n = r.get("generations_checked", 0) * len(worlds[wid].get("alleles", [1]))
                partA[f"{acc}/{wid}"] = {"verdict": r["verdict"], "failures": r.get("failures"), "checks": n if r["verdict"] != "not applicable" else None}
    res["runner_A"] = partA
    # part B runner
    bsrc = open(os.path.join(X, "statements_b.l1")).read()
    bblocks = LB.parse(bsrc)
    for b in bblocks:
        if b.refusals:
            res["refused"][b.id] = [r.as_dict() for r in b.refusals]
    bby = {b.id: b for b in bblocks if not b.refusals}
    partB = {}
    for acc in ("Gb", "Ob", "Cb"):
        a = bby[acc].parsed
        for c in a["claims"]:
            for wid in bby["P2"].parsed["families"][c["family"]]:
                r = LB.check_follows_defined(c, a, worlds[wid])
                partB[f"{acc}/{wid}"] = {"verdict": r["verdict"], "failures": r.get("failures"), "checks": r.get("checks")}
    res["runner_B"] = partB
    # compile, both modes
    claim_q = {"G": "copies", "O": "carriers"}
    res["compile"] = {}
    for mode in ("strengthened_v1", "strengthened_v2"):
        tab = {}
        for wid in byid["P1"].parsed["families"]["F1"]:
            if wid not in worlds:
                continue
            t0 = time.time()
            cd = L.compile_down(wid, worlds[wid], worlds["W0"], claim_q, mode=mode)
            if not cd.get("compiled"):
                tab[wid] = {"compiled": False, "why": cd["why"]}
                continue
            for acc, cell in cd["verdicts"].items():
                if "_spec" in cell:
                    cell["same_relation"] = mark_same(cell)
                    cell["checker_commit"] = commit
                    ce = cell.get("counterexample")
                    if ce:
                        wvals = {"sAA": str(worlds[wid]["survive"][worlds[wid]["genotypes"][0]]),
                                 "sAa": str(worlds[wid]["survive"][worlds[wid]["genotypes"][1]]),
                                 "saa": str(worlds[wid]["survive"][worlds[wid]["genotypes"][2]]),
                                 "t": str(L.gamete_share(worlds[wid], worlds[wid]["genotypes"][1], worlds[wid]["alleles"][0]))}
                        pm = {f"{acc}_{k}": k for k in ("p0", "p1", "sAA", "sAa", "saa", "t")}
                        ce["world_state"] = is_world_state(ce["y"], wvals, pm)
                tab[f"{acc}/{wid}"] = cell
            tab[f"_knobs/{wid}"] = cd["knobs"]
            tab[f"_secs/{wid}"] = round(time.time() - t0, 2)
        res["compile"][mode] = tab
    json.dump(res, open(os.path.join(HERE, "out_m1a.json"), "w"), indent=1, default=str)
    return res


if __name__ == "__main__":
    r = main()
    print("commit", r["checker_commit"], "dirty", r["checker_tree_dirty"])
    print("digests", json.dumps(r["digests"]))
    for mode, tab in r["compile"].items():
        print("==", mode)
        for k, v in tab.items():
            if k.startswith("_"):
                continue
            if "status" in v:
                ce = v.get("counterexample") or {}
                print(f"  {k:6s} {v['status']:10s} same={v.get('same_relation','-'):9s} NC={v.get('conjunct_status') and v['conjunct_status'].get('NonCircular')} "
                      f"rule={v.get('nc_rule')} pair={ce.get('pair')} y={ce.get('y')} ws={ce.get('world_state', {}).get('world_state') if ce else None}")
            else:
                print(f"  {k:6s} {v}")
    print("== runner A");  [print(" ", k, v) for k, v in r["runner_A"].items()]
    print("== runner B");  [print(" ", k, v) for k, v in r["runner_B"].items()]
    print("== refused")
    for k, v in r["refused"].items():
        print(" ", k, [(x["line_no"], x["reason"][:60]) for x in v])
