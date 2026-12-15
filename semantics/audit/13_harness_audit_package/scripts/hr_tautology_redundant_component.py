"""LLM-assisted probe, 2026-12-15. Line of attack: the tautology family (cause group G20, cases F01 to F03).

A component that reads the read port's source but removes no solution of the organization: its
relation really depends on the port (so the per-relation dependence test keeps it), but it excludes
only values that another component already excludes. The answer still moves only because the
component fixing it is overwritten. Also checks the package's control C10, which ruling 1 (a) of
the closing batch would exclude, and that the IR has no field recording which component assigns
which port. Exit 0 only if every claim below holds as stated (a later repair should make it fail).
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "src"))

from fable_harness.ir import CompDecl, OrganizationIR, load_compact_spec  # noqa: E402
from fable_harness.kernel import KernelResourceCaps, check_account  # noqa: E402

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)
FAILED = []


def claim(ok, label, text):
    print(f"{label}: {text}" if ok else f"CLAIM DOES NOT HOLD ({label}): {text}")
    if not ok:
        FAILED.append(text)


def preset(answer0, answer1, extra=None, repl=("Coin", "Answer")):
    rel = {"Coin": "not x", "Coin@flip": "x", "Answer": answer0, "Answer@flip": answer1}
    rel.update(extra or {})
    return {
        "target_org": {
            "org_id": "two_switches",
            "ports": {"x": "bool", "y": "bool"},
            "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": list(repl)}],
            "relations": rel,
        },
        "question": {"query": ["y"]},
    }


def account(spec):
    b = load_compact_spec(spec)
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                      indices=b.indices, caps=CAPS)
    return v.status, json.loads(v.details_json).get("nc_failed_clause")


st, cl = account(preset("not y and (x or not x)", "y and (x or not x)"))
claim(st == "refuted", "STOPPED", f"F01 as packaged (tautological pad in x) is {st} ({cl})")

st, cl = account(preset("not y and not x", "y and x"))
claim(st == "certified", "GETS THROUGH",
      "Answer = 'not y and not x', under flip 'y and x' (x-dependence real but redundant with Coin): "
      f"{st}")

st, cl = account(preset("not y", "y", extra={"Bridge": "not (x and y)", "Bridge@flip": "x or not y"},
                        repl=("Coin", "Answer", "Bridge")))
claim(st == "certified", "GETS THROUGH",
      "F03 with Bridge = 'not (x and y)', under flip 'x or not y' (depends on x and y, removes no "
      f"solution): {st}")

st, cl = account(preset("not y", "y", extra={"Bridge": "x == y"}))
claim(st == "certified", "GETS THROUGH",
      "control C10 (genuine Bridge x == y beside the preset Answer; the only contrast edit replaces "
      f"Answer, which fixes y): {st}; ruling 1 (a) would exclude it")

claim(set(CompDecl.model_fields) == {"comp_id", "footprint"}, "NO ASSIGNMENT DATA",
      f"CompDecl fields are {sorted(CompDecl.model_fields)}")
claim(not any("assign" in f for f in OrganizationIR.model_fields), "NO ASSIGNMENT DATA",
      f"OrganizationIR fields are {sorted(OrganizationIR.model_fields)}")

sys.exit(1 if FAILED else 0)
