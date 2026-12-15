"""LLM-assisted probe, 2026-12-15. Line of attack on the tautology check (cause group G20): the
reverse error. Honest accounts with a real mechanism, some with a padded footprint or a spare
tautological component beside the mechanism, should stay certified after the semantic re-check.
A search that finds nothing is evidence, not proof. Exit 0 only if every claim holds as stated.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "src"))

from fable_harness.ir import load_compact_spec  # noqa: E402
from fable_harness.kernel import KernelResourceCaps, check_account  # noqa: E402

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)
FAILED = []
KNOB = [{"comp_id": "K_sw", "port_id": "sw", "edit_id": "toggle", "values": [True], "baseline": [False]}]


def claim(ok, label, text):
    print(f"{label}: {text}" if ok else f"CLAIM DOES NOT HOLD ({label}): {text}")
    if not ok:
        FAILED.append(text)


CASES = {
    "switch, relay, bulb (control C01)": (
        {"sw": "bool", "mid": "bool", "lamp": "bool"},
        {"Relay": "mid == sw", "Bulb": "lamp == mid"}, None, ["lamp"], KNOB, None),
    "gate with an enable line": (
        {"sw": "bool", "en": "bool", "lamp": "bool"},
        {"Enable": "en", "Gate": "lamp == (sw and en)"}, None, ["lamp"], KNOB, None),
    "gate with a spare tautological component": (
        {"sw": "bool", "en": "bool", "lamp": "bool", "aux": "bool"},
        {"Enable": "en", "Gate": "lamp == (sw and en)", "Spare": "aux or not aux"}, None, ["lamp"],
        KNOB, None),
    "two routes into one bulb": (
        {"sw": "bool", "m1": "bool", "m2": "bool", "lamp": "bool"},
        {"R1": "m1 == sw", "R2": "m2 == sw", "Bulb": "lamp == (m1 or m2)"}, None, ["lamp"], KNOB,
        None),
    "linear real chain": (
        {"u": "real", "v": "real", "w": "real"},
        {"A": "v == 2*u + 1", "B": "w == v - 3"}, None, ["w"],
        [{"comp_id": "K", "port_id": "u", "edit_id": "push", "values": ["1"], "baseline": ["0"]}],
        None),
    "relay with a footprint padded by the lamp port it does not read": (
        {"sw": "bool", "mid": "bool", "lamp": "bool"},
        {"Relay": "mid == sw", "Bulb": "lamp == mid"},
        {"Relay": ["mid", "sw", "lamp"], "Bulb": ["lamp", "mid"]}, ["lamp"], KNOB, None),
    "deletion of the relay as a second contrast": (
        {"sw": "bool", "mid": "bool", "lamp": "bool"},
        {"Relay": "mid == sw", "Bulb": "lamp == mid", "Pull": "not mid or sw"}, None, ["lamp"],
        KNOB, [{"edit_id": "cut", "kind": "comp_delete", "repl": ["Relay"]}]),
}

for name, (ports, rels, comps, query, knobs, edits) in CASES.items():
    org = {"org_id": "h", "ports": ports, "relations": rels, "knobs": knobs}
    if comps:
        org["components"] = comps
    q = {"question_id": "q", "query": query}
    if edits:
        org["edits"] = edits
        q["contract_pairs"] = ["id", knobs[0]["edit_id"], "cut"]
    b = load_compact_spec({"target_org": org, "question": q})
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                      indices=b.indices, caps=CAPS)
    claim(v.status == "certified", "STAYS CERTIFIED", f"{name}: {v.status}")

sys.exit(1 if FAILED else 0)
