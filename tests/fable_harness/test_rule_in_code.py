"""Tests of plan 2026-12-15-harness-rule-in-code (LLM-assisted)."""
from __future__ import annotations

import copy
import json

import pytest
from pydantic import ValidationError

from fable_harness.ir import BoundaryBaselineClosureError, load_compact_spec
from fable_harness.ir.errors import CFSIRError
from fable_harness.kernel import (
    KernelResourceCaps,
    check_account,
    check_boundary_baseline_closure,
    eval_noncircular,
    validate_static_and_algebra,
)

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)
V1, V2, ST = "strengthened_v1", "strengthened_v2", "strict_baseline"
KNOB = [{"comp_id": "K_sw", "port_id": "sw", "edit_id": "toggle", "values": [True], "baseline": [False]}]
C01_ASSIGNS = {"sw": "K_sw", "mid": "Relay", "lamp": "Bulb"}
JUDGMENT = {"judgment": "no_component_restates", "stated_by": "test author",
            "statement": "No component of the account merely restates the state of the lamp.",
            "restating_components": []}
RESTATES = {**JUDGMENT, "judgment": "component_restates", "statement": "Bulb restates the lamp.",
            "restating_components": ["Bulb"]}


def c01(mode=V2, assigns=C01_ASSIGNS, candidate=None):
    org = {"org_id": "switch_lamp_target", "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
           "knobs": KNOB, "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"}}
    if assigns is not None:
        org["assigns"] = dict(assigns)
    spec = {"target_org": org, "question": {"question_id": "q_lamp", "query": ["lamp"], "cfs_semantics_mode": mode}}
    if candidate is not None:
        spec["candidate"] = candidate
    return spec


def two_switches(answer, answer_flip, extra=None, assigns=None, mode=V2):
    rel = {"Coin": "not x", "Coin@flip": "x", "Answer": answer, "Answer@flip": answer_flip, **(extra or {})}
    org = {"org_id": "two_switches", "ports": {"x": "bool", "y": "bool"},
           "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Coin", "Answer"]}], "relations": rel}
    if assigns is not None:
        org["assigns"] = assigns
    return {"target_org": org, "question": {"query": ["y"], "cfs_semantics_mode": mode}}


XY = {"x": "Coin", "y": "Answer"}
F01 = lambda **k: two_switches("not y and (x or not x)", "y and (x or not x)", **k)  # noqa: E731
C10 = lambda **k: two_switches("not y", "y", extra={"Bridge": "x == y"}, **k)  # noqa: E731


def with_judgment(spec, judgment=JUDGMENT):
    s = copy.deepcopy(spec)
    s.setdefault("candidate", {})["restatement_judgment"] = dict(judgment)
    return s


def run(spec, entry="account"):
    b = load_compact_spec(spec)
    if entry == "nc":
        v = eval_noncircular(b.target_org, b.candidate.model_org, b.question, b.candidate, caps=CAPS,
                             claim_name="NonCircular")
    else:
        v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices,
                          caps=CAPS, claim_name="Account")
    return v, json.loads(v.details_json)


def nc_clause(v, d):
    return d.get("nc_failed_clause", d.get("failed_clause"))


def test_t1_v2_loads_and_keeps_every_other_conjunct():
    _, d1 = run(c01(mode=V1, assigns=None))
    v2, d2 = run(c01(assigns=None))
    assert d2["cfs_semantics_mode"] == V2 and v2.cfs_semantics_mode == V2
    for k in ("A", "ExposureComplete", "F1", "F2", "NonVacuous"):
        assert d2["conjunct_status"][k] == d1["conjunct_status"][k] == "true"


def test_t1_closure_error_names_the_active_mode():
    co = validate_static_and_algebra(load_compact_spec(c01(mode=V1, assigns=None)).target_org)
    with pytest.raises(BoundaryBaselineClosureError, match="under strengthened_v2"):
        check_boundary_baseline_closure(co, [("toggle", "b0")], V2)
