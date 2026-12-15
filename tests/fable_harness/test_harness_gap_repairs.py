"""Tests of plan 2026-12-15-harness-gap-repairs (LLM-assisted). Inputs from the review's sections 3 and 6."""
from __future__ import annotations

import copy
import json

import pytest

import fable_harness.kernel.f2_a_nc_nv as f2_mod
from fable_harness.ir import load_compact_spec
from fable_harness.kernel import KernelResourceCaps, check_account, eval_noncircular

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)

F01 = {"target_org": {"org_id": "two_switches", "ports": {"x": "bool", "y": "bool"},
       "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Coin", "Answer"]}],
       "relations": {"Coin": "not x", "Coin@flip": "x",
                     "Answer": "not y and (x or not x)", "Answer@flip": "y and (x or not x)"}},
       "question": {"query": ["y"]}}


def switch_lamp(edits=None, org_id="switch_lamp_target"):
    """The switch-relay-bulb target (package control C01) in compact form."""
    knob = {"comp_id": "K_sw", "port_id": "sw", "baseline": [False]}
    knob.update({"edits": edits} if edits else {"edit_id": "toggle", "values": [True]})
    return {"org_id": org_id, "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
            "knobs": [knob], "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"}}


def account(spec, caps=CAPS, **kw):
    b = load_compact_spec(spec)
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                      indices=b.indices, ledger=b.ledger, new_ledger_entry=b.new_ledger_entry,
                      caps=caps, **kw)
    return b, v


def details(v):
    return json.loads(v.details_json)


SOS = ("((a1*a2*a3 - a4*a5*a6 + 1)**2 + (a1*a4 - a2*a5 + a3*a6 - 1)**2"
       " + (a1+a2+a3+a4+a5+a6)**2*(a1*a6-a2*a5)**2 >= 0)")


def v3_spec():
    s = copy.deepcopy(F01)
    org = s["target_org"]
    org["ports"].update({f"a{i}": "real" for i in range(1, 7)})
    org["relations"]["Answer"] += f" and {SOS}"
    org["relations"]["Answer@flip"] += f" and {SOS}"
    return s


def test_r1_v3_is_not_certified():
    _, v = account(v3_spec())
    assert v.status != "certified"


def test_r1_undecided_dependence_gives_timeout(monkeypatch):
    real = f2_mod.compute_effective_component_ports

    def fake(co, comp_id, pairs, timeout_ms=3000):
        if comp_id == "Answer":
            return f2_mod.EffectivePortsResult("undecided", frozenset(), False, ())
        return real(co, comp_id, pairs, timeout_ms=timeout_ms)

    monkeypatch.setattr(f2_mod, "compute_effective_component_ports", fake)
    _, v = account(F01)
    assert v.status == "timeout"
    assert v.counterexample.stage == "nc_semantic_recheck"


def test_r1_timeout_names_stage_and_decided_components(monkeypatch):
    # Review Focus 1: Coin is examined before Answer and is decided.
    real = f2_mod.compute_effective_component_ports

    def fake(co, comp_id, pairs, timeout_ms=3000):
        if comp_id == "Answer":
            return f2_mod.EffectivePortsResult("undecided", frozenset(), False, ())
        return real(co, comp_id, pairs, timeout_ms=timeout_ms)

    monkeypatch.setattr(f2_mod, "compute_effective_component_ports", fake)
    b = load_compact_spec(F01)
    v = f2_mod.check_semantic_noncircularity(b.target_org, b.candidate.model_org, b.question,
                                             b.candidate, "strengthened_v1", caps=CAPS)
    assert v.status == "timeout" and v.counterexample.stage == "nc_semantic_recheck"
    assert "Answer" not in v.counterexample.partial_subset_checked


def test_r1_unstated_gives_unsettled(monkeypatch):
    def fake(co, comp_id, pairs, timeout_ms=3000):
        return f2_mod.EffectivePortsResult("unstated", frozenset(), False, ((comp_id, "flip", "b0"),))

    monkeypatch.setattr(f2_mod, "compute_effective_component_ports", fake)
    b = load_compact_spec(F01)
    v = f2_mod.check_semantic_noncircularity(b.target_org, b.candidate.model_org, b.question,
                                             b.candidate, "strengthened_v1", caps=CAPS)
    assert v.status == "unsettled" and v.unsettled_reasons


def v6_spec(co, fp, mode=None):
    q = {"question_id": "qq", "contract_pairs": ["id", "flip_s"],
         "query": {"kind": "identification", "obs_ports": ["o"], "feature": "x"}}
    if mode:
        q["cfs_semantics_mode"] = mode
    return {"target_org": {"org_id": "q", "ports": {"s": "bool", "x": "bool", "o": "bool"},
            "edits": [{"edit_id": "flip_s", "kind": "rel_replace", "repl": ["cs"]}],
            "relations": {"cs": "s", "cs@flip_s": "s or not s", "cx": "x == s", "co": co},
            "components": {"cs": ["s"], "cx": ["x", "s"], "co": fp}}, "question": q}


def test_r1_undecided_identification_comparison_is_timeout(monkeypatch):
    spec = v6_spec("o and (x or not x)", ["o", "x"])
    b = load_compact_spec(spec)
    calls = []

    def fake(co_e, cid, fp, e_pairs, id_e_pair, timeout_ms):
        calls.append(cid)
        return "undecided"

    monkeypatch.setattr(f2_mod, "_qid_relation_invariance", fake)
    v = f2_mod.check_semantic_noncircularity(b.target_org, b.candidate.model_org, b.question,
                                             b.candidate, "strengthened_v1", caps=CAPS)
    assert calls, "the exception's comparison was not reached"
    assert v.status == "timeout" and v.counterexample.stage == "nc_semantic_recheck"


def test_r2_mode_in_details():
    _, v = account(F01)
    assert details(v)["cfs_semantics_mode"] == "strengthened_v1"


def test_r2_strict_baseline_warns_on_f01():
    s = copy.deepcopy(F01)
    s["question"]["cfs_semantics_mode"] = "strict_baseline"
    _, v = account(s)
    assert v.status == "certified"
    d = details(v)
    assert d["cfs_semantics_mode"] == "strict_baseline"
    assert "BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK" in d["warnings"]


from fable_harness.ir import (EditCompDeleteTag, EditCompositeTag, EditDecl, EditNoOpTag,  # noqa: E402
                              EditPortSetTag, EditRelationReplaceTag, EditReportingTag, bool_val)

ALL_TAUT = {"target_org": {"org_id": "taut", "ports": {"x": "bool", "y": "bool"},
            "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["K", "T"]}],
            "relations": {"K": "not x", "K@flip": "x", "T": "y or not y", "T@flip": "y or not y"},
            "components": {"K": ["x"], "T": ["x", "y"]}},
            "question": {"query": ["y"]},
            "candidate": {"active_gamma": ["T"], "subnetwork_background": [], "assembly_background": ["K"]}}


def test_r4_f01_recheck_replaces_verdict():
    _, v = account(F01)
    assert v.status == "refuted" and details(v)["nc_failed_clause"] == "NC-2b"


def test_r4_all_active_tautological_is_refuted():
    b = load_compact_spec(ALL_TAUT)
    v = f2_mod.check_semantic_noncircularity(b.target_org, b.candidate.model_org, b.question,
                                             b.candidate, "strengthened_v1", caps=CAPS)
    assert v.status == "refuted"
    assert v.counterexample.failed_clause == "NC-2b"
    assert v.counterexample.factor_comps == ["T"] and v.counterexample.clamping_comps == ["T"]


def test_r4_adapt_edit_branches():
    adapt = f2_mod._adapt_edit_for_trim
    rep = EditDecl(edit_id="r", repl=["R"], edit_tag=EditReportingTag(
        kind="reporting_edit", reporting_comp_id="R", reported_port_id="p", source_port_id="s"))
    new, noop = adapt(rep, set(), {"R": ["q"]})
    assert not noop and isinstance(new.edit_tag, EditRelationReplaceTag)
    dele = EditDecl(edit_id="d", repl=["A"], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["A"]))
    new, noop = adapt(dele, {"A"}, {})
    assert noop and isinstance(new.edit_tag, EditNoOpTag) and new.repl == []
    ps = EditPortSetTag(kind="port_set", port_id="p", assigned_comp_id="A", target_values=[bool_val(True)])
    comp = EditDecl(edit_id="c", repl=["A", "B"], edit_tag=EditCompositeTag(
        kind="composite", sub_tags=[ps, EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["B"])]))
    new, noop = adapt(comp, {"B"}, {"A": ["q"]})
    assert not noop and new.repl == ["A"] and isinstance(new.edit_tag, EditRelationReplaceTag)


IDX = {"grain_l": "l_default", "boundary_beta": "b0", "continuity_omega": "Omega_default",
       "contract_id": "htv_q_lamp", "standard_or_metric": None}
EX_A = [{"edit_id": "old", "reason_kind": "formal_scope", "rationale": "A: only upward transitions"}]
EX_B = [{"edit_id": "old", "reason_kind": "physical_scope", "rationale": "B: another stated scope"}]
PAIRS = [["id", "b0"], ["toggle", "b0"]]


def entry(eid, pairs, excl, fails, contract_id="htv_q_lamp"):
    return {"entry_id": eid, "timestamp_event": eid, "indices": {**IDX, "contract_id": contract_id},
            "contract_pairs": pairs, "scope_exclusions": excl,
            "normal_conditions_desc": "ordinary operation", "failure_events_preceding": fails}


def ledger_spec(q_excl, ledger, contract_id="htv_q_lamp"):
    return {"target_org": switch_lamp(edits={"toggle": [True], "old": [False]}),
            "question": {"question_id": "q_lamp", "query": ["lamp"], "scope_exclusions": q_excl},
            "indices": {**IDX, "contract_id": contract_id}, "ledger": ledger}


def test_r7_v11_scope_change_after_failure_is_refused():
    _, v = account(ledger_spec(EX_B, {"prior_entries": [entry("e1", PAIRS, EX_A, [])],
                                      "new_entry": entry("e2", PAIRS, EX_B, ["failed_once"])}))
    assert v.status == "refuted" and details(v)["nv_defect_kind"] == "post_failure_narrowing"


def test_r7_v10_disagreeing_history_without_new_entry_is_refused():
    _, v = account(ledger_spec(EX_A, {"prior_entries": [entry("e1", [["id", "b0"], ["old", "b0"]], [], ["failed_old"])]}))
    assert v.status == "refuted" and details(v)["nv_defect_kind"] == "post_failure_narrowing"


def test_r7_rationale_change_needs_new_index():
    # Review Focus 3.
    ex_a2 = [{**EX_A[0], "rationale": "A, reworded"}]
    _, v_same = account(ledger_spec(ex_a2, {"prior_entries": [entry("e1", PAIRS, EX_A, [])],
                                           "new_entry": entry("e2", PAIRS, ex_a2, ["f"])}))
    assert v_same.status == "refuted"
    _, v_new = account(ledger_spec(ex_a2, {"prior_entries": [entry("e1", PAIRS, EX_A, [])],
                                          "new_entry": entry("e2", PAIRS, ex_a2, ["f"], "htv_q_lamp_v2")},
                                   contract_id="htv_q_lamp_v2"))
    assert v_new.status == "certified"


from fractions import Fraction  # noqa: E402

from fable_harness.ir import (CFSIRError, FragmentViolationError, GroundReal, QProd,  # noqa: E402
                              coerce_ground_val_for_sort, real_sort)

C01 = {"target_org": switch_lamp(), "question": {"question_id": "q_lamp", "query": ["lamp"]}}


def test_r8_null_candidate_refused():
    with pytest.raises(CFSIRError):
        load_compact_spec({**C01, "candidate": None})


@pytest.mark.parametrize("key", ["cfs_semantics_mode", "question_id"])
def test_r8_empty_strings_refused(key):
    with pytest.raises(CFSIRError):
        load_compact_spec({**C01, "question": {**C01["question"], key: ""}})


def test_r8_long_float_refused():
    with pytest.raises(FragmentViolationError):
        coerce_ground_val_for_sort(0.1234567890123456789012347, real_sort())


def test_r8_float_digit_boundary():
    # Review Focus 4.
    v = coerce_ground_val_for_sort(0.1, real_sort())
    assert Fraction(v.num, v.den) == Fraction(1, 10)
    v = coerce_ground_val_for_sort(0.25, real_sort())
    assert Fraction(v.num, v.den) == Fraction(1, 4)
    with pytest.raises(FragmentViolationError):
        coerce_ground_val_for_sort(0.30000000000000004, real_sort())


def test_r8_partition_map_normalized():
    with pytest.raises(Exception):
        QProd(kind="production", target_ports=["w"],
              partition_map=[([GroundReal(kind="real", num=1, den=2)], "low"),
                             ([GroundReal(kind="real", num=2, den=4)], "high")])


def test_r9_empty_active_gamma_refused():
    with pytest.raises(CFSIRError):
        load_compact_spec({**C01, "candidate": {"active_gamma": []}})


def test_r9_used_sets_reported():
    b, v = account({**C01, "candidate": {"active_gamma": ["Bulb"]}})
    d = details(v)
    assert d["active_gamma"] == b.candidate.active_gamma
    assert d["assembly_background"] == b.candidate.assembly_background
    assert bool(b.builder_notices) == (b.candidate.active_gamma != ["Bulb"])


from fable_harness.ir import load_compact_organization  # noqa: E402
from fable_harness.kernel import check_dual_metamorphic  # noqa: E402


def test_r11_partial_glossary_is_unsettled():
    canon = {"org_id": "canon", "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
             "knobs": [{"comp_id": "K_sw", "port_id": "sw", "edit_id": "toggle", "values": [True], "baseline": [False]}],
             "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"}}
    obf = copy.deepcopy(canon)
    obf["org_id"] = "obf"
    obf["relations"]["Bulb"] = "lamp != mid"
    oc, oo = load_compact_organization(canon), load_compact_organization(obf)
    pg = {"sw": "sw", "mid": "mid", "lamp": "lamp"}
    v = check_dual_metamorphic(oc, oo, port_glossary=pg, comp_glossary={"K_sw": "K_sw"},
                               contract_pairs=[("id", "b0")], check_both_directions=True)
    assert v.status == "unsettled"
    assert details(v)["uncompared_components"] == ["Bulb", "Relay", "Bulb", "Relay"]


from fable_harness.kernel import CompiledOrg  # noqa: E402


def test_r12_port_cannot_take_selector_name():
    org = load_compact_organization({**switch_lamp(), "ports": {"__f1s1_Relay": "bool", "mid": "bool", "lamp": "bool"},
                                     "knobs": [{"comp_id": "K_sw", "port_id": "__f1s1_Relay", "edit_id": "toggle",
                                                "values": [True], "baseline": [False]}],
                                     "relations": {"Relay": "mid == __f1s1_Relay", "Bulb": "lamp == mid"}})
    name = CompiledOrg(org).port_vars["__f1s1_Relay"][0].decl().name()
    assert not name.startswith("__")


from fable_harness.kernel import check_identifiability, validate_static_and_algebra  # noqa: E402


def test_r15_caller_mutation_does_not_reach_compiled():
    d = load_compact_organization(switch_lamp())
    co = validate_static_and_algebra(d)
    before = check_identifiability(co, ["lamp"], "sw", obs_values=[True]).status
    d.relations[:] = [r for r in d.relations if r.comp_id != "Bulb"]
    assert co.org != d
    assert check_identifiability(co, ["lamp"], "sw", obs_values=[True]).status == before


def test_r15_mutating_compiled_copy_is_refused():
    co = validate_static_and_algebra(load_compact_organization(switch_lamp()))
    co.org.relations.pop()
    with pytest.raises(CFSIRError):
        check_identifiability(co, ["lamp"], "sw", obs_values=[True])


def _strict_f01():
    s = copy.deepcopy(F01)
    s["question"]["cfs_semantics_mode"] = "strict_baseline"
    return s


def _undecided_answer(monkeypatch):
    real = f2_mod.compute_effective_component_ports

    def fake(co, comp_id, pairs, timeout_ms=3000):
        if comp_id == "Answer":
            return f2_mod.EffectivePortsResult("undecided", frozenset(), False, ())
        return real(co, comp_id, pairs, timeout_ms=timeout_ms)

    monkeypatch.setattr(f2_mod, "compute_effective_component_ports", fake)


def test_i1_strict_recheck_timeout_carries_strict_mode(monkeypatch):
    _undecided_answer(monkeypatch)
    b = load_compact_spec(_strict_f01())
    v = eval_noncircular(b.target_org, b.candidate.model_org, b.question, b.candidate, caps=CAPS)
    assert v.status == "timeout"
    assert v.counterexample.stage == "nc_semantic_recheck"
    assert v.cfs_semantics_mode == "strict_baseline"
    assert details(v)["cfs_semantics_mode"] == "strict_baseline"


def test_i1_strict_recheck_timeout_through_check_account(monkeypatch):
    _undecided_answer(monkeypatch)
    _, v = account(_strict_f01())
    assert v.status == "timeout"
    assert "strengthened_v1" not in v.details_json
    assert details(v)["cfs_semantics_mode"] == "strict_baseline"


import z3  # noqa: E402


def test_m5_unknown_inside_comparison_helper_is_undecided_and_timeout(monkeypatch):
    b = load_compact_spec(v6_spec("o and (x or not x)", ["o", "x"]))
    co_e = f2_mod.validate_static_and_algebra(b.candidate.model_org)
    pairs = [("id", "b0"), ("flip_s", "b0")]
    with monkeypatch.context() as m:
        m.setattr(z3.Solver, "check", lambda self, *a: z3.unknown)
        assert f2_mod._qid_relation_invariance(co_e, "co", ["o", "x"], pairs, ("id", "b0"), 1000) == "undecided"
    # the real solver decides the same call
    assert f2_mod._qid_relation_invariance(co_e, "co", ["o", "x"], pairs, ("id", "b0"), 1000) == "invariant"

    real_helper = f2_mod._qid_relation_invariance

    def unknown_only_inside(*a, **k):
        with monkeypatch.context() as m:
            m.setattr(z3.Solver, "check", lambda self, *args: z3.unknown)
            return real_helper(*a, **k)

    monkeypatch.setattr(f2_mod, "_qid_relation_invariance", unknown_only_inside)
    v = f2_mod.check_semantic_noncircularity(b.target_org, b.candidate.model_org, b.question,
                                             b.candidate, "strengthened_v1", caps=CAPS)
    assert v.status == "timeout" and v.counterexample.stage == "nc_semantic_recheck"


def test_r8_empty_transport_id_in_canonical_candidate_is_refused():
    b = load_compact_spec({**C01, "candidate": {}})
    cand = b.candidate.model_dump(mode="json")
    cand["transport"]["transport_id"] = ""
    with pytest.raises(CFSIRError):
        load_compact_spec({**C01, "candidate": cand})
