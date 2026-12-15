"""LLM-assisted probe, 2026-12-15. Line of attack on the tautology check (cause group G20).

check_semantic_noncircularity leaves a component untouched when compute_effective_component_ports
returns None, which it does when the solver answers "unknown" (time limit) on any port of the
component, or when the component's relation is unstated at some pair. Claim 1: an input can force
"unknown" on purpose by adding to the preset component of F01 a hard polynomial conjunct over fresh
real ports (a sum-of-squares inequality that is always true), and the padded preset is then
certified, with no warning and no unsettled reason. Claim 2: a relation left unstated at a contract
pair does not get a certificate (the account is unsettled). Runs in about 10 seconds.
Exit 0 only if every claim holds as stated.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "src"))

from fable_harness.ir import load_compact_spec  # noqa: E402
from fable_harness.kernel import (  # noqa: E402
    KernelResourceCaps,
    check_account,
    compute_effective_component_ports,
)

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)
FAILED = []


def claim(ok, label, text):
    print(f"{label}: {text}" if ok else f"CLAIM DOES NOT HOLD ({label}): {text}")
    if not ok:
        FAILED.append(text)


HARD = ("(a1*a2*a3 - a4*a5*a6 + 1)**2 + (a1*a4 - a2*a5 + a3*a6 - 1)**2"
        " + (a1+a2+a3+a4+a5+a6)**2*(a1*a6-a2*a5)**2 >= 0")
ports = {"x": "bool", "y": "bool", **{f"a{i}": "real" for i in range(1, 7)}}
spec = {
    "target_org": {
        "org_id": "two_switches",
        "ports": ports,
        "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Coin", "Answer"]}],
        "relations": {
            "Coin": "not x",
            "Coin@flip": "x",
            "Answer": f"not y and (x or not x) and ({HARD})",
            "Answer@flip": f"y and (x or not x) and ({HARD})",
        },
    },
    "question": {"query": ["y"]},
}
b = load_compact_spec(spec)
eff = compute_effective_component_ports(b.target_org, "Answer", [("id", "b0"), ("flip", "b0")],
                                        timeout_ms=4000)
claim(eff == (None, False), "SOLVER GIVES UP",
      f"compute_effective_component_ports on the padded Answer returns {eff}")
v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                  indices=b.indices, caps=CAPS)
d = json.loads(v.details_json)
claim(v.status == "certified" and not d.get("warnings") and not v.unsettled_reasons,
      "GETS THROUGH",
      f"F01 with a hard always-true real conjunct added to Answer: {v.status}, warnings "
      f"{d.get('warnings')}, unsettled reasons {v.unsettled_reasons}")

unst = {
    "target_org": {
        "org_id": "t",
        "ports": {"x": "bool", "y": "bool"},
        "edits": [
            {"edit_id": "flip", "kind": "rel_replace", "repl": ["Coin", "Answer"]},
            {"edit_id": "probe", "kind": "rel_replace", "repl": ["Answer"]},
        ],
        "relations": {
            "Coin": "not x", "Coin@flip": "x",
            "Answer": "not y and (x or not x)", "Answer@flip": "y and (x or not x)",
            "Answer@probe": "unstated",
        },
    },
    "question": {"query": ["y"], "contract_pairs": ["id", "flip", "probe"]},
}
b = load_compact_spec(unst)
v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                  indices=b.indices, caps=CAPS)
claim(v.status == "unsettled", "STOPPED",
      f"F01 with Answer unstated at a third contract pair: {v.status} {v.unsettled_reasons}")

sys.exit(1 if FAILED else 0)
