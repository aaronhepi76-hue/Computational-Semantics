"""Leads 2, 5 and 8 (M1, compile (a)): do the readings (r1) and (r1') of compile (a)'s cells change if the
constants written into the compiled relations are not counted as part of the witness point?

Reads M1's run of record (tests/fable_constructor/fixtures/m1/report/m1_cells.json) and M1's readings.py; runs no
checker. The constants are rebuilt as lang1_m1.compile_down builds them: every parameter that is not a knob, at
the world's value, and p0. Run from the repository root: python3 semantics/audit/17_leads_on_the_built_milestones/scripts/m1_constants_check.py
"""
import json
import os
import sys

ROOT = os.getcwd()
M1 = os.path.join(ROOT, "tests", "fable_constructor", "fixtures", "m1")
sys.path.insert(0, M1)
from readings import r1, r1_model_side  # noqa: E402

d = json.load(open(os.path.join(M1, "report", "m1_cells.json")))
states = dict(d["b"]["worlds"])
states["W0"] = d["b"]["base"] if isinstance(d["b"]["base"], dict) and "p0" in d["b"]["base"] else states.get("W0")
all_states = {k: v for k, v in states.items() if v}
CLAIM_Q = {"G": "copies", "O": "carriers"}
asked = changed = 0
for key, cell in d["a"]["compile"].items():
    if cell.get("r1", {}).get("value") is None:
        continue
    asked += 1
    acc, wid = cell["variant"], cell["world"]
    st = all_states[wid]
    consts = {k: st[k] for k in ("sAA", "sAa", "saa", "t") if k not in cell["knobs"]}
    consts["p0"] = st["p0"]
    pm = {f"{acc}_{k}": k for k in ("p0", "p1", "sAA", "sAa", "saa", "t")}
    ce = cell["counterexample"]
    with_c = (r1(ce, pm, CLAIM_Q[acc] == "copies", all_states, constants=consts)["value"],
              r1_model_side(ce, pm, all_states, constants=consts)["value"])
    stored = (cell["r1"]["value"], cell["r1_model_side"]["value"])
    without = (r1(ce, pm, CLAIM_Q[acc] == "copies", all_states)["value"],
               r1_model_side(ce, pm, all_states)["value"])
    flag = "" if with_c == without else "  <- differs without constants"
    changed += with_c != without
    print(f"{key:28s} stored r1,r1'={stored} rebuilt-with-constants={with_c} without={without}{flag}")
    assert with_c == stored, (key, with_c, stored)
print(f"cells asked: {asked}; cells whose (r1) or (r1') changes without constants: {changed}")
