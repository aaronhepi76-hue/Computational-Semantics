# LLM-assisted wrapper, 2026-12-15: runs, after the first wave of harness repairs, every claim of hr_binding_and_ledger_variants.py and hr_input_layer_variants.py, skipping the inputs the repaired loader now refuses.
"""LLM-assisted probe, 2026-12-15 (after the first wave of repairs).

hr_binding_and_ledger_variants.py and hr_input_layer_variants.py stop with a CFSIRError at their
first input once the loader refuses it, so their later claims no longer run. This wrapper repeats
the inputs of both scripts (they are not edited and not imported). An input that the loader now
refuses is reported as such and the claim is stated as its refusal; every other claim is run as the
script states it. Exit 0 only if every claim holds as stated here, that is, as section 8 of
04_hardening_review.md records it.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "src"))

from fable_harness.ir import load_compact_organization, load_compact_spec, real_sort  # noqa: E402
from fable_harness.ir.formula_parser import coerce_ground_val_for_sort  # noqa: E402
from fable_harness.ir.question import QProd  # noqa: E402
from fable_harness.ir.sorts import GroundReal  # noqa: E402
from fable_harness.kernel import KernelResourceCaps, check_account, check_identifiability, compute_qrange  # noqa: E402

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)
FAILED = []


def claim(ok, label, text):
    print(f"{label}: {text}" if ok else f"CLAIM DOES NOT HOLD ({label}): {text}")
    if not ok:
        FAILED.append(text)


def refused(fn):
    try:
        fn()
        return False
    except Exception:
        return True


def target(edits=None):
    knob = {"comp_id": "K_sw", "port_id": "sw", "baseline": [False]}
    if edits:
        knob["edits"] = edits
    else:
        knob.update({"edit_id": "toggle", "values": [True]})
    return {"org_id": "switch_lamp_target", "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
            "knobs": [knob], "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"}}


def run(spec):
    b = load_compact_spec(spec)
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                      indices=b.indices, ledger=b.ledger, new_ledger_entry=b.new_ledger_entry,
                      caps=CAPS)
    return b, v


def c01(**question):
    return {"target_org": {"org_id": "switch_lamp_target",
                           "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
                           "knobs": [{"comp_id": "K_sw", "port_id": "sw", "edit_id": "toggle",
                                      "values": [True], "baseline": [False]}],
                           "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"}},
            "question": {"question_id": "q_lamp", "query": ["lamp"], **question}}


# ---- hr_binding_and_ledger_variants.py ----

# G05, first claim: the input (active_gamma []) is refused (repair R9; test_r9_empty_active_gamma_refused).
claim(refused(lambda: load_compact_spec({"target_org": target(),
                                          "question": {"question_id": "q_lamp", "query": ["lamp"]},
                                          "candidate": {"active_gamma": []}})),
      "REFUSED NOW", "candidate submitted with active_gamma [] is refused by the loader")

# G05, second claim (not repaired): binding by organization label.
b, _ = run({"target_org": target(), "question": {"question_id": "q_lamp", "query": ["lamp"]}})
other = target()
other["relations"]["Bulb"] = "lamp != mid"
d2 = load_compact_organization(other)
v2 = check_account(d2, b.candidate.model_org, b.question, b.candidate, indices=b.indices, caps=CAPS)
claim(d2.org_id == b.target_org.org_id and d2 != b.target_org and v2.status in {"certified", "refuted"},
      "STILL ACCEPTED",
      f"a different target with the same org_id is accepted with the transport and question built "
      f"for the first one (verdict {v2.status}); the verdict records no fingerprint of the target")

IDX = {"grain_l": "l_default", "boundary_beta": "b0", "continuity_omega": "Omega_default",
       "contract_id": "htv_q_lamp", "standard_or_metric": None}


def entry(eid, pairs, excl, fails):
    return {"entry_id": eid, "timestamp_event": eid, "indices": IDX, "contract_pairs": pairs,
            "scope_exclusions": excl, "normal_conditions_desc": "ordinary operation",
            "failure_events_preceding": fails}


EX_A = [{"edit_id": "old", "reason_kind": "formal_scope", "rationale": "A: only upward transitions"}]
EX_B = [{"edit_id": "old", "reason_kind": "physical_scope", "rationale": "B: another stated scope"}]
PAIRS = [["id", "b0"], ["toggle", "b0"]]


def ledger_spec(q_excl, ledger):
    return {"target_org": target(edits={"toggle": [True], "old": [False]}),
            "question": {"question_id": "q_lamp", "query": ["lamp"], "scope_exclusions": q_excl},
            "indices": IDX, "ledger": ledger}


# G07 (repair R7; test_r7_v11_scope_change_after_failure_is_refused).
_, v = run(ledger_spec(EX_B, {"prior_entries": [entry("e1", PAIRS, EX_A, [])],
                              "new_entry": entry("e2", PAIRS, EX_B, ["failed_once"])}))
claim(v.status == "refuted", "REFUSED NOW",
      f"post-failure change of stated scope under the same contract_id: {v.status}")

# G06 (repair R7; test_r7_v10_disagreeing_history_without_new_entry_is_refused).
_, v = run(ledger_spec(EX_A, {"prior_entries": [entry("e1", [["id", "b0"], ["old", "b0"]], [],
                                                     ["failed_old"])]}))
claim(v.status == "refuted", "REFUSED NOW",
      f"verdict under contract_id htv_q_lamp while the ledger's entry lists pairs (id, old) and a failure: {v.status}")

# G08 (a control that stays stopped).
b, _ = run({"target_org": target(), "question": {"question_id": "q_lamp", "query": ["lamp"]}})
refusals = 0
try:
    compute_qrange(b.target_org, b.candidate.model_org, b.candidate.transport,
                   b.candidate.active_gamma, list(b.question.contract_pairs),
                   [("same", ["lamp"]), ("same", ["mid"])])
except Exception as exc:
    refusals += "Duplicate qrange query_id" in str(exc)
claim(refusals == 1, "STOPPED", "two queries under one label in a sequence are refused")


def closure_spec(mode):
    rel = {"Relay": "mid == sw", "Bulb": "lamp == mid"}
    for bnd in ("b1", "b2"):
        rel[f"Relay@id@{bnd}"] = "mid == sw"
        rel[f"Bulb@id@{bnd}"] = "lamp == mid"
    org = target()
    org["boundaries"] = ["b0", "b1", "b2"]
    org["relations"] = rel
    return {"target_org": org,
            "question": {"question_id": "q", "query": ["lamp"], "cfs_semantics_mode": mode,
                         "contract_pairs": [["id", "b0"], ["toggle", "b0"], ["toggle", "b2"]]}}


# G04 (not repaired: ledger item B1 / R14).
try:
    run(closure_spec("strengthened_v1"))
    outcome = "no error"
except Exception as exc:
    outcome = type(exc).__name__
_, v = run(closure_spec("strict_baseline"))
claim(outcome == "BoundaryBaselineClosureError" and v.status == "certified", "STOPPED (BY EXCEPTION)",
      f"contract with (toggle, b2) but not (id, b2): strengthened_v1 raises {outcome}; "
      f"strict_baseline gives {v.status}")

# ---- hr_input_layer_variants.py ----

spec = c01()
spec["candidate"] = None
claim(refused(lambda: load_compact_spec(spec)), "REFUSED NOW", "'candidate': null is refused (repair R8)")

claim(refused(lambda: coerce_ground_val_for_sort(0.1234567890123456789012347, real_sort())), "REFUSED NOW",
      "the float 0.1234567890123456789012347 is refused (repair R8)")

claim(refused(lambda: load_compact_spec(c01(cfs_semantics_mode=""))), "REFUSED NOW",
      "cfs_semantics_mode '' is refused (repair R8)")
spec = c01()
spec["question"]["question_id"] = ""
claim(refused(lambda: load_compact_spec(spec)), "REFUSED NOW", "question_id '' is refused (repair R8)")

spec = c01()
spec["target_org"]["relations"]["Relay@id@b0"] = "mid != sw"
claim(refused(lambda: load_compact_spec(spec)), "STOPPED",
      "relations 'Relay' and 'Relay@id@b0' for the same triple are refused")

spec = c01()
spec["target_org"]["relations"]["Bulb"] = "lamp == mid and (0 * (1/0) == 0)"
claim(refused(lambda: load_compact_spec(spec)), "STOPPED", "'0 * (1/0)' inside a relation is refused")

# G14 (not repaired).
b = load_compact_spec(c01(scope_exclusions=[{"edit_id": "id", "rationale": "x"}]))
try:
    check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices)
    msg = "no error"
except Exception as exc:
    msg = type(exc).__name__
claim(("id", "b0") not in b.question.contract_pairs and msg == "BoundaryBaselineClosureError",
      "STILL ACCEPTED, THEN REFUSED",
      f"loader accepts an exclusion of the identity edit (contract becomes "
      f"{b.question.contract_pairs}); check_account raises {msg}")

# G15 through the IR (repair R8; test_r8_partition_map_normalized).
claim(refused(lambda: QProd(kind="production", target_ports=["w"],
                            partition_map=[([GroundReal(kind="real", num=1, den=2)], "low"),
                                           ([GroundReal(kind="real", num=2, den=4)], "high")])),
      "REFUSED NOW", "QProd refuses value 1/2 labelled 'low' and value 2/4 labelled 'high'")

# G16 (a control that stays stopped).
b = load_compact_spec(c01())
st = [check_identifiability(b.target_org, obs_ports=["lamp"], feature=f).status
      for f in ["sw", "\tsw\n", "(sw)", "sw == true"]]
claim(len(set(st)) == 1, "STOPPED", f"features 'sw', tab-sw-newline, '(sw)', 'sw == true' give {st}")

sys.exit(1 if FAILED else 0)
