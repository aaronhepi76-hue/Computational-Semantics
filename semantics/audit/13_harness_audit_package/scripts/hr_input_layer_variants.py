"""LLM-assisted probe, 2026-12-15. Variants for the input-layer cause groups G10 (lossy reading),
G11 (silent defaults), G12 (truncation and overwrite), G13 (lowering before validation), G14
(scope exclusions), G15 (partition maps) and G16 (feature strings).

Each claim keeps the cause of a package case and changes its surface. Exit 0 only if every claim
holds as stated.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "src"))

from fable_harness.ir import load_compact_spec, real_sort  # noqa: E402
from fable_harness.ir.formula_parser import coerce_ground_val_for_sort  # noqa: E402
from fable_harness.ir.question import QProd  # noqa: E402
from fable_harness.ir.sorts import GroundReal  # noqa: E402
from fable_harness.kernel import check_account, check_identifiability  # noqa: E402

FAILED = []


def claim(ok, label, text):
    print(f"{label}: {text}" if ok else f"CLAIM DOES NOT HOLD ({label}): {text}")
    if not ok:
        FAILED.append(text)


def c01(**question):
    return {
        "target_org": {
            "org_id": "switch_lamp_target",
            "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
            "knobs": [{"comp_id": "K_sw", "port_id": "sw", "edit_id": "toggle",
                       "values": [True], "baseline": [False]}],
            "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"},
        },
        "question": {"question_id": "q_lamp", "query": ["lamp"], **question},
    }


def refused(fn):
    try:
        fn()
        return False
    except Exception:
        return True


# G10: an explicit null candidate silently becomes a self-check.
spec = c01()
spec["candidate"] = None
b = load_compact_spec(spec)
claim(b.candidate.model_org == b.target_org and b.candidate.candidate_id == "cand_default",
      "GETS THROUGH", "'candidate': null is read as a self-check of the target, without a flag")

# G10: a binary float for an exact sort is accepted, and digits beyond its repr are lost silently.
gv = coerce_ground_val_for_sort(0.1234567890123456789012347, real_sort())
claim((gv.num, gv.den) == (1543209862654321, 12500000000000000), "GETS THROUGH",
      f"the float 0.1234567890123456789012347 is accepted as the exact real {gv.num}/{gv.den}")

# G11: empty values fall back to defaults instead of being refused.
spec = c01(cfs_semantics_mode="")
claim(load_compact_spec(spec).question.cfs_semantics_mode == "strengthened_v1", "GETS THROUGH",
      "cfs_semantics_mode '' silently becomes 'strengthened_v1'")
spec = c01()
spec["question"]["question_id"] = ""
claim(load_compact_spec(spec).question.question_id == "q_compact", "GETS THROUGH",
      "question_id '' silently becomes 'q_compact'")

# G12: a relation given twice under two spellings of its key is refused.
spec = c01()
spec["target_org"]["relations"]["Relay@id@b0"] = "mid != sw"
claim(refused(lambda: load_compact_spec(spec)), "STOPPED",
      "relations 'Relay' and 'Relay@id@b0' for the same triple are refused")

# G13: division by zero under a multiplication by zero is refused.
spec = c01()
spec["target_org"]["relations"]["Bulb"] = "lamp == mid and (0 * (1/0) == 0)"
claim(refused(lambda: load_compact_spec(spec)), "STOPPED", "'0 * (1/0)' inside a relation is refused")

# G14: an exclusion of the identity edit is accepted by the loader, which drops (id, b0) from the
# contract; the account check then raises the closure error (no certificate results).
b = load_compact_spec(c01(scope_exclusions=[{"edit_id": "id", "rationale": "x"}]))
try:
    check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices)
    msg = "no error"
except Exception as exc:
    msg = type(exc).__name__
claim(("id", "b0") not in b.question.contract_pairs and msg == "BoundaryBaselineClosureError",
      "ACCEPTED, THEN REFUSED",
      f"loader accepts an exclusion of the identity edit (contract becomes "
      f"{b.question.contract_pairs}); check_account raises {msg}")

# G15: through the IR (not the loader), a partition map giving 1/2 and 2/4 two labels is accepted.
q = QProd(kind="production", target_ports=["w"],
          partition_map=[([GroundReal(kind="real", num=1, den=2)], "low"),
                         ([GroundReal(kind="real", num=2, den=4)], "high")])
claim(len(q.partition_map) == 2, "GETS THROUGH",
      "QProd accepts value 1/2 labelled 'low' and value 2/4 labelled 'high' (the loader, which "
      "normalizes fractions first, refuses the same map)")

# G16: feature strings with surrounding white space or parentheses take one path.
b = load_compact_spec(c01())
st = [check_identifiability(b.target_org, obs_ports=["lamp"], feature=f).status
      for f in ["sw", "\tsw\n", "(sw)", "sw == true"]]
claim(len(set(st)) == 1, "STOPPED", f"features 'sw', tab-sw-newline, '(sw)', 'sw == true' give {st}")

sys.exit(1 if FAILED else 0)
