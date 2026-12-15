"""LLM-assisted probe, 2026-12-15. Variants for cause groups G04 (baseline closure), G05 (a verdict bound to its objects),
G06 and G07 (the contract-history record) and G08 (the query range).

Each claim keeps the cause of a package case and changes its surface. Exit 0 only if every claim
holds as stated.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "src"))

from fable_harness.ir import load_compact_organization, load_compact_spec  # noqa: E402
from fable_harness.kernel import KernelResourceCaps, check_account, compute_qrange  # noqa: E402

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)
FAILED = []


def claim(ok, label, text):
    print(f"{label}: {text}" if ok else f"CLAIM DOES NOT HOLD ({label}): {text}")
    if not ok:
        FAILED.append(text)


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


# G05: the active set submitted is not the active set checked.
b, v = run({"target_org": target(), "question": {"question_id": "q_lamp", "query": ["lamp"]},
            "candidate": {"active_gamma": []}})
claim(v.status == "certified" and b.candidate.active_gamma == ["Bulb", "K_sw"]
      and b.candidate.assembly_background == ["Relay"]
      and "Relay" not in v.details_json and "active_gamma" not in v.details_json, "GETS THROUGH",
      f"candidate submitted with active_gamma [] is checked with active_gamma "
      f"{b.candidate.active_gamma} and assembly_background {b.candidate.assembly_background}: "
      f"{v.status}, nothing in the verdict says so")

# G05: binding is by organization label, not content.
b, _ = run({"target_org": target(), "question": {"question_id": "q_lamp", "query": ["lamp"]}})
other = target()
other["relations"]["Bulb"] = "lamp != mid"
d2 = load_compact_organization(other)
v2 = check_account(d2, b.candidate.model_org, b.question, b.candidate, indices=b.indices, caps=CAPS)
claim(d2.org_id == b.target_org.org_id and d2 != b.target_org and v2.status in {"certified", "refuted"},
      "ACCEPTED",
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


# G07: after a failure, the stated scope changes and the pairs do not; same contract id.
_, v = run(ledger_spec(EX_B, {"prior_entries": [entry("e1", PAIRS, EX_A, [])],
                              "new_entry": entry("e2", PAIRS, EX_B, ["failed_once"])}))
claim(v.status == "certified", "GETS THROUGH",
      f"post-failure change of stated scope (reason and rationale of the exclusion) under the same "
      f"contract_id: {v.status}")

# G06: the ledger's only entry under the verdict's contract id records other pairs; no new entry.
_, v = run(ledger_spec(EX_A, {"prior_entries": [entry("e1", [["id", "b0"], ["old", "b0"]], [],
                                                     ["failed_old"])]}))
claim(v.status == "certified", "GETS THROUGH",
      f"verdict under contract_id htv_q_lamp while the ledger's entry for that id lists pairs "
      f"(id, old) and a failure: {v.status}")

# G08: duplicate query labels are refused in either input form.
b, _ = run({"target_org": target(), "question": {"question_id": "q_lamp", "query": ["lamp"]}})
refusals = 0
for queries in ([("same", ["lamp"]), ("same", ["mid"])],):
    try:
        compute_qrange(b.target_org, b.candidate.model_org, b.candidate.transport,
                       b.candidate.active_gamma, list(b.question.contract_pairs), queries)
    except Exception as exc:
        refusals += "Duplicate qrange query_id" in str(exc)
claim(refusals == 1, "STOPPED", "two queries under one label in a sequence are refused")

# G04: a contrast at a third boundary without its baseline pair; the closure rule is now enforced in
# strengthened_v1 by raising an exception (not by a verdict), and not at all in strict_baseline.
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


try:
    run(closure_spec("strengthened_v1"))
    outcome = "no error"
except Exception as exc:
    outcome = type(exc).__name__
_, v = run(closure_spec("strict_baseline"))
claim(outcome == "BoundaryBaselineClosureError" and v.status == "certified", "STOPPED (BY EXCEPTION)",
      f"contract with (toggle, b2) but not (id, b2): strengthened_v1 raises {outcome}; "
      f"strict_baseline gives {v.status}")

sys.exit(1 if FAILED else 0)
