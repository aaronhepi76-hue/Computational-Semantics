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


def test_t2_assignment_is_loaded_in_every_mode():
    for mode in (V1, ST, V2):
        b = load_compact_spec(c01(mode=mode))
        for org in (b.target_org, b.candidate.model_org):
            assert {c.comp_id: c.assigns for c in org.components} == {"K_sw": ["sw"], "Relay": ["mid"], "Bulb": ["lamp"]}


def test_t2_no_assignment_declared_is_empty_and_v1_unchanged():
    b = load_compact_spec(c01(mode=V1, assigns=None))
    assert all(c.assigns == [] for c in b.target_org.components)
    assert run(c01(mode=V1, assigns=None))[0].status == "certified"
    assert run(c01(mode=V1))[0].status == "certified"


@pytest.mark.parametrize("assigns", [{"lamp": "Relay"}, {"lamp": "Nobody"}])
def test_t2_assignment_outside_footprint_or_to_unknown_component_is_refused(assigns):
    load_compact_spec(c01(mode=V1, assigns={"lamp": "Bulb"}))
    with pytest.raises((CFSIRError, ValidationError), match="outside its footprint|unknown component"):
        load_compact_spec(c01(mode=V1, assigns=assigns))


def test_t2_two_assigners_of_one_port_are_refused():
    spec = c01(mode=V1, assigns=None)
    spec["target_org"]["components"] = [
        {"comp_id": "Relay", "footprint": ["sw", "mid"], "assigns": ["mid"]},
        {"comp_id": "Bulb", "footprint": ["mid", "lamp"], "assigns": ["mid", "lamp"]},
    ]
    with pytest.raises((CFSIRError, ValidationError), match="assigned by two components"):
        load_compact_spec(spec)


def test_t2_trimmed_copy_carries_assignment(monkeypatch):
    import fable_harness.kernel.f2_a_nc_nv as nc_mod

    made = []

    def spy(**kw):
        made.append(nc_mod_compdecl(**kw))
        return made[-1]

    nc_mod_compdecl = nc_mod.CompDecl
    monkeypatch.setattr(nc_mod, "CompDecl", spy)
    spec = c01(mode=V1, assigns={"sw": "Bulb", "mid": "Relay", "lamp": "Bulb"})
    spec["target_org"]["components"] = {"Relay": ["mid", "sw"], "Bulb": ["lamp", "mid", "sw"]}
    assert run(spec)[0].status == "certified"
    bulb = [c for c in made if c.comp_id == "Bulb"]
    assert [(c.footprint, c.assigns) for c in bulb] == [(["lamp", "mid"], ["lamp"])]


def test_t3_judgment_is_loaded_and_absent_is_empty():
    b = load_compact_spec(with_judgment(c01(mode=V1)))
    assert [j.model_dump(mode="json") for j in b.candidate.restatement_judgment] == [JUDGMENT]
    assert load_compact_spec(c01(mode=V1)).candidate.restatement_judgment == []


@pytest.mark.parametrize("bad", [
    {**JUDGMENT, "judgment": "component_restates"},
    {**JUDGMENT, "restating_components": ["Bulb"]},
    {**RESTATES, "restating_components": ["Nobody"]},
    {**JUDGMENT, "statement": ""},
])
def test_t3_inconsistent_judgment_is_refused(bad):
    load_compact_spec(with_judgment(c01(mode=V1), RESTATES))
    with pytest.raises((CFSIRError, ValidationError)):
        load_compact_spec(with_judgment(c01(mode=V1), bad))


@pytest.mark.parametrize("assigns", [None, {"sw": "K_sw", "mid": "Relay"}])
def test_t4_read_port_without_assigner_is_refused(assigns):
    for entry in ("account", "nc"):
        v, d = run(c01(assigns=assigns), entry)
        assert v.status == "refuted" and nc_clause(v, d) == "NC-1"
        assert d["nc_rule"]["requirement"] == "read_port_assigned"
        assert d["nc_rule"]["unassigned_read_ports"] == ["lamp"]


def test_t4_idle_assignment_is_refused():
    v, d = run(F01(assigns={"x": "Answer", "y": "Answer"}))
    assert v.status == "refuted" and nc_clause(v, d) == "NC-2b"
    assert d["nc_rule"]["idle_assignments"] == {"Answer": ["x"]}


def test_t4_undecided_dependence_is_a_timeout_at_its_stage():  # Review Focus 5 (V3)
    poly = (" and ((a1*a2*a3 - a4*a5*a6 + 1)**2 + (a1*a4 - a2*a5 + a3*a6 - 1)**2"
            " + (a1+a2+a3+a4+a5+a6)**2*(a1*a6-a2*a5)**2 >= 0)")
    spec = F01(assigns=XY)
    spec["target_org"]["ports"].update({f"a{i}": "real" for i in range(1, 7)})
    for k in ("Answer", "Answer@flip"):
        spec["target_org"]["relations"][k] += poly
    v, _ = run(spec, "nc")
    assert v.status == "timeout" and v.counterexample.stage == "nc_rule_constrains"


def test_t5_witness_found_and_unsettled_without_judgment():
    v, d = run(c01())
    assert v.status == "unsettled"
    assert d["nc_rule"]["witness"] == ["toggle", "b0"]
    assert any(r.startswith("restatement_judgment_not_stated") for r in v.unsettled_reasons)


@pytest.mark.parametrize("spec,excluded", [
    (F01(assigns=XY), ["Answer"]),
    (C10(assigns=XY), ["Answer", "Bridge"]),
    (C10(assigns={"x": "Coin", "y": "Bridge"}), ["Answer", "Bridge"]),  # Review Focus 1
])
def test_t5_contrast_replacing_an_assigner_or_constrainer_is_no_witness(spec, excluded):
    for entry in ("account", "nc"):
        v, d = run(with_judgment(spec), entry)
        assert v.status == "refuted" and nc_clause(v, d) == "NC-3"
        assert d["nc_rule"]["excluded_components"] == excluded
        assert d["nc_rule"]["pairs_examined"]["flip,b0"].startswith("replaces_excluded:")


def test_t5_contrast_with_no_solution_is_no_witness():  # Review Focus 3
    spec = {"target_org": {"org_id": "ns", "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
            "edits": [{"edit_id": "cut", "kind": "rel_replace", "repl": ["Relay"]}],
            "relations": {"Src": "sw", "Relay": "mid == sw", "Relay@cut": "mid and not mid", "Bulb": "lamp == mid"},
            "assigns": {"sw": "Src", "mid": "Relay", "lamp": "Bulb"}},
            "question": {"question_id": "q", "query": ["lamp"], "contract_pairs": ["id", "cut"], "cfs_semantics_mode": V2}}
    v, d = run(with_judgment(spec))
    assert v.status == "refuted" and d["nc_rule"]["pairs_examined"] == {"cut,b0": "no_solution"}


def test_t5_contrast_on_background_only_is_no_witness():
    spec = with_judgment(c01(candidate={"active_gamma": ["Relay", "Bulb"], "assembly_background": ["K_sw"],
                                        "subnetwork_background": []}))
    v, d = run(spec)
    assert v.status == "refuted" and d["nc_rule"]["pairs_examined"] == {"toggle,b0": "replaces_no_block_of_gamma"}
