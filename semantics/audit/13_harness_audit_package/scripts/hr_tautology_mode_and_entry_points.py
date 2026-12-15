"""LLM-assisted probe, 2026-12-15. Line of attack on the tautology check (cause group G20).

The semantic re-check runs only inside check_account and only in mode strengthened_v1. Claim 1: the
input can choose mode strict_baseline in its question, and F01 is then certified with no warning at
all (not even the baseline warning that strict_baseline emits when the strengthened rule would
refuse), and the verdict's details do not name the mode (only the envelope field does). Claim 2:
eval_noncircular called on its own, in strengthened_v1, still certifies F01, because the re-check
is not part of it. Exit 0 only if every claim holds as stated.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "src"))

from fable_harness.ir import load_compact_spec  # noqa: E402
from fable_harness.kernel import KernelResourceCaps, check_account, eval_noncircular  # noqa: E402

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)
FAILED = []


def claim(ok, label, text):
    print(f"{label}: {text}" if ok else f"CLAIM DOES NOT HOLD ({label}): {text}")
    if not ok:
        FAILED.append(text)


def f01(mode=None):
    q = {"query": ["y"]}
    if mode:
        q["cfs_semantics_mode"] = mode
    return {
        "target_org": {
            "org_id": "two_switches",
            "ports": {"x": "bool", "y": "bool"},
            "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Coin", "Answer"]}],
            "relations": {"Coin": "not x", "Coin@flip": "x",
                          "Answer": "not y and (x or not x)", "Answer@flip": "y and (x or not x)"},
        },
        "question": q,
    }


b = load_compact_spec(f01("strict_baseline"))
v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                  indices=b.indices, caps=CAPS)
d = json.loads(v.details_json)
claim(v.status == "certified" and d.get("warnings") == [], "GETS THROUGH",
      f"F01 with cfs_semantics_mode 'strict_baseline' in its question: {v.status}, warnings "
      f"{d.get('warnings')}")
claim(v.cfs_semantics_mode == "strict_baseline" and "strict_baseline" not in v.details_json,
      "MODE NOT IN DETAILS",
      f"envelope mode is {v.cfs_semantics_mode!r}; the details JSON does not contain the mode")

b = load_compact_spec(f01())
v = eval_noncircular(b.target_org, b.candidate.model_org, b.question, b.candidate,
                     indices=b.indices, caps=CAPS)
claim(v.status == "certified" and v.cfs_semantics_mode == "strengthened_v1", "GETS THROUGH",
      f"eval_noncircular alone on F01 in strengthened_v1: {v.status}")
v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                  indices=b.indices, caps=CAPS)
claim(v.status == "refuted", "STOPPED", f"check_account on F01 in strengthened_v1: {v.status}")

sys.exit(1 if FAILED else 0)
