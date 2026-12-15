"""LLM-assisted probe, 2026-12-15. Variants for cause groups G01 (solver names), G02 (exported
values), G03 (comparisons that compare less than supplied) and G09 (observation coercion).

Each claim keeps the cause of a package case and changes its surface. Exit 0 only if every claim
holds as stated.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "src"))

from fable_harness.ir import load_compact_organization, load_compact_spec  # noqa: E402
from fable_harness.kernel import (  # noqa: E402
    CompiledOrg,
    KernelResourceCaps,
    check_account,
    check_dual_metamorphic,
    check_identifiability,
)

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)
FAILED = []


def claim(ok, label, text):
    print(f"{label}: {text}" if ok else f"CLAIM DOES NOT HOLD ({label}): {text}")
    if not ok:
        FAILED.append(text)


def switch_lamp(sw="sw", org_id="switch_lamp_target"):
    return {
        "org_id": org_id,
        "ports": {sw: "bool", "mid": "bool", "lamp": "bool"},
        "knobs": [{"comp_id": "K_sw", "port_id": sw, "edit_id": "toggle",
                   "values": [True], "baseline": [False]}],
        "relations": {"Relay": f"mid == {sw}", "Bulb": "lamp == mid"},
    }


def account(spec):
    b = load_compact_spec(spec)
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                      indices=b.indices, caps=CAPS)
    return v.status


# G01: a port may still share a solver constant with an internal selector of the F1 check.
org = load_compact_organization(switch_lamp(sw="__f1s1_Relay"))
co = CompiledOrg(org)
var = co.port_vars["__f1s1_Relay"][0]
claim(var.decl().name() == "__f1s1_Relay", "SHARED NAME",
      "port '__f1s1_Relay' gets the solver name '__f1s1_Relay', which f1_portfolio also gives, "
      "unregistered, to the selector of component Relay (one solver constant in one context)")
st_named = account({"target_org": switch_lamp(sw="__f1s1_Relay"), "question": {"query": ["lamp"]}})
st_plain = account({"target_org": switch_lamp(), "question": {"query": ["lamp"]}})
claim(st_named == st_plain == "certified", "NO EFFECT FOUND",
      f"switch-lamp with the switch port so named: {st_named}; with 'sw': {st_plain}")

# G02: an F1 counterexample still exports an algebraic witness as an exact rational, unmarked.
def sq(y):
    return {"org_id": "d" if y == 0 else "e", "ports": {"x": "real", "y": "real", "s": "bool"},
            "knobs": [{"comp_id": "K", "port_id": "s", "edit_id": "t", "values": [True],
                       "baseline": [False]}],
            "relations": {"Sq": f"x*x == 2 and y == {y}"}}
b = load_compact_spec({"target_org": sq(0), "question": {"query": ["y"]},
                       "candidate": {"model_org": sq(1)}})
v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                  indices=b.indices, caps=CAPS)
ce = v.counterexample.model_dump(mode="json")
xv = next(w["value"] for w in ce["y_witness"] if w["port_id"] == "x")
claim(xv["kind"] == "real" and "approximate" not in xv and (xv["num"] ** 2) != 2 * xv["den"] ** 2,
      "GETS THROUGH",
      f"F1 counterexample for x*x == 2 exports x = {xv['num']}/{xv['den']} as an exact real "
      "whose square is not 2, with no mark")

# G03: a dual comparison that compares less than supplied still passes.
canon = switch_lamp(org_id="canon")
obf = json.loads(json.dumps(canon))
obf["org_id"] = "obf"
obf["relations"]["Bulb"] = "lamp != mid"
oc, oo = load_compact_organization(canon), load_compact_organization(obf)
pg = {"sw": "sw", "mid": "mid", "lamp": "lamp"}
full = check_dual_metamorphic(oc, oo, port_glossary=pg, check_both_directions=True,
                              comp_glossary={"K_sw": "K_sw", "Relay": "Relay", "Bulb": "Bulb"})
part = check_dual_metamorphic(oc, oo, port_glossary=pg, check_both_directions=True,
                              comp_glossary={"K_sw": "K_sw"}, contract_pairs=[("id", "b0")])
claim(full.status == "refuted" and part.status == "certified", "GETS THROUGH",
      f"dual check of two organizations that differ in Bulb: full glossary {full.status}; "
      f"glossary of one component and the identity pair only {part.status}, no mark in details "
      f"{sorted(json.loads(part.details_json))}")

# G09: observation values are coerced by the sort of their port.
o = load_compact_organization({"org_id": "o", "ports": {"sw": "bool", "c": "enum[red,green]",
                                                        "lamp": "bool"},
                               "relations": {"A": "lamp == sw", "B": "c == red"}})
try:
    check_identifiability(o, obs_ports=["c"], feature="sw", obs_values=[{"kind": "bool", "value": True}])
    refused = False
except Exception:
    refused = True
ok = check_identifiability(o, obs_ports=["lamp"], feature="sw",
                           obs_values=[{"kind": "bool", "value": False}]).status
claim(refused and ok == "identified", "STOPPED",
      f"a Boolean value for an enumeration port is refused; a serialized Boolean for a Boolean port "
      f"gives {ok}")

sys.exit(1 if FAILED else 0)
