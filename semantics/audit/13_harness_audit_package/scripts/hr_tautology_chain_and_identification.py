"""LLM-assisted probe, 2026-12-15. Lines of attack on the tautology check (cause group G20).

Claim 1 (chain): the answer is fixed through a chain. Pin fixes an auxiliary port z (z false, and
true under the edit), Copy sets y == z, and the query reads y. It is certified, and so is the
switch-relay-bulb control of the package (C01), which has the same shape; no check that reads only
relations can tell them apart, and the kernel has no input for the restatement judgment, so it
certifies where ruling 1 (c) of the closing batch asks for unsettled until the judgment is stated.
Claim 2 (identification queries): the special handling of identification queries puts back into a
component's footprint the feature ports its relation does not constrain. A constant observation
channel padded with the feature port ('o and (x or not x)') is certified; the same channel without
the pad is refuted. The verdict turns on a footprint port the relation does not constrain, which is
the cause of F02. Exit 0 only if every claim holds as stated.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "src"))

from fable_harness.ir import load_compact_spec  # noqa: E402
from fable_harness.kernel import KernelResourceCaps, check_account  # noqa: E402

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)
FAILED = []


def claim(ok, label, text):
    print(f"{label}: {text}" if ok else f"CLAIM DOES NOT HOLD ({label}): {text}")
    if not ok:
        FAILED.append(text)


def account(spec):
    b = load_compact_spec(spec)
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                      indices=b.indices, caps=CAPS)
    return v.status, json.loads(v.details_json).get("nc_failed_clause")


chain = {
    "target_org": {
        "org_id": "chain",
        "ports": {"z": "bool", "y": "bool"},
        "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Pin"]}],
        "relations": {"Pin": "not z", "Pin@flip": "z", "Copy": "y == z"},
    },
    "question": {"query": ["y"]},
}
st, _ = account(chain)
claim(st == "certified", "CERTIFIED", f"chain Pin (z preset) -> Copy (y == z), query y: {st}")
c01 = {
    "target_org": {
        "org_id": "switch_lamp_target",
        "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
        "knobs": [{"comp_id": "K_sw", "port_id": "sw", "edit_id": "toggle",
                   "values": [True], "baseline": [False]}],
        "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"},
    },
    "question": {"question_id": "q_lamp", "query": ["lamp"]},
}
st, _ = account(c01)
claim(st == "certified", "CERTIFIED", f"control C01 (switch, relay, bulb), same shape: {st}")


def qid(co_rel, co_fp):
    return {
        "target_org": {
            "org_id": "q",
            "ports": {"s": "bool", "x": "bool", "o": "bool"},
            "edits": [{"edit_id": "flip_s", "kind": "rel_replace", "repl": ["cs"]}],
            "relations": {"cs": "s", "cs@flip_s": "s or not s", "cx": "x == s", "co": co_rel},
            "components": {"cs": ["s"], "cx": ["x", "s"], "co": co_fp},
        },
        "question": {"question_id": "qq", "contract_pairs": ["id", "flip_s"],
                     "query": {"kind": "identification", "obs_ports": ["o"], "feature": "x"}},
    }


st, _ = account(qid("o and (x or not x)", ["o", "x"]))
claim(st == "certified", "GETS THROUGH",
      f"identification query, constant observation channel padded with the feature: {st}")
st, _ = account(qid("o and (o or x)", ["o", "x"]))
claim(st == "certified", "GETS THROUGH",
      f"same, pad written as 'o and (o or x)' (equivalent to 'o'): {st}")
st, cl = account(qid("o", ["o"]))
claim(st == "refuted", "STOPPED", f"same channel without the pad: {st} ({cl})")

sys.exit(1 if FAILED else 0)
