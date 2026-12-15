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


def test_t6_stated_judgment_certifies_and_is_carried():
    for entry in ("account", "nc"):
        v, d = run(with_judgment(c01()), entry)
        assert v.status == "certified" and d["restatement_judgment"] == JUDGMENT
        assert d["nc_rule"]["witness"] == ["toggle", "b0"]


def test_t6_claimant_says_a_component_restates():
    v, d = run(with_judgment(c01(), RESTATES))
    assert v.status == "refuted" and nc_clause(v, d) == "NC-2a"
    assert d["nc_rule"]["requirement"] == "restatement_judgment"


def test_t6_single_answer_becoming_several_is_a_change():  # attack round 1, F1, case 0
    spec = {"target_org": {"org_id": "a1f1c", "ports": {"u": "bool", "y": "bool"},
            "edits": [{"edit_id": "delR", "kind": "comp_delete", "repl": ["R"]},
                      {"edit_id": "flipR", "kind": "rel_replace", "repl": ["R"]}],
            "relations": {"G": "y == u", "R": "u", "R@flipR": "not u"}, "assigns": {"y": "G", "u": "R"}},
            "question": {"contract_pairs": ["id", "delR", "flipR"], "query": ["y"], "cfs_semantics_mode": V2}}
    v, d = run(with_judgment(spec))
    assert v.status == "certified" and d["nc_rule"]["witness"] == ["delR", "b0"]


def test_t6_background_co_replacement_passes_the_rule():  # Review Focus 2
    spec = {"target_org": {"org_id": "f3", "ports": {"a": "bool", "b": "bool", "lamp": "bool"},
            "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Src", "Bg"]}],
            "relations": {"Src": "a", "Src@flip": "a", "Bg": "b", "Bg@flip": "not b", "Bulb": "lamp == b"},
            "assigns": {"a": "Src", "b": "Bg", "lamp": "Bulb"}},
            "question": {"question_id": "q", "query": ["lamp"], "contract_pairs": ["id", "flip"], "cfs_semantics_mode": V2},
            "candidate": {"active_gamma": ["Src"]}}
    v, d = run(spec)
    assert v.status == "unsettled" and d["assembly_background"] == ["Bg"]
    v, d = run(with_judgment(spec))
    assert v.status == "certified" and d["nc_rule"]["witness"] == ["flip", "b0"]


def test_t6_eval_noncircular_alone_applies_the_rule():  # V5
    v, d = run(with_judgment(F01(assigns=XY)), "nc")
    assert v.status == "refuted" and d["failed_clause"] == "NC-3"


@pytest.mark.parametrize("co,fp", [("o and (x or not x)", ["o", "x"]), ("o", ["o"])])
def test_t6_identification_queries_get_no_exception(co, fp):  # V6, padded and unpadded
    spec = {"target_org": {"org_id": "q", "ports": {"s": "bool", "x": "bool", "o": "bool"},
            "edits": [{"edit_id": "flip_s", "kind": "rel_replace", "repl": ["cs"]}],
            "relations": {"cs": "s", "cs@flip_s": "s or not s", "cx": "x == s", "co": co},
            "components": {"cs": ["s"], "cx": ["x", "s"], "co": fp}, "assigns": {"s": "cs", "x": "cx", "o": "co"}},
            "question": {"question_id": "qq", "contract_pairs": ["id", "flip_s"], "cfs_semantics_mode": V2,
                         "query": {"kind": "identification", "obs_ports": ["o"], "feature": "x"}}}
    assert run(spec)[0].status == "unsettled"
    v, d = run(with_judgment(spec))
    assert v.status == "certified" and d["nc_rule"]["witness"] == ["flip_s", "b0"]


def test_t6_glossary_transport_gives_the_same_verdict():  # Review Focus 4
    from fable_harness.ir import load_compact_organization
    from fable_harness.ir.builders import build_glossary_bijection_transport, make_candidate_account

    b = load_compact_spec(c01())
    model = load_compact_organization({
        "org_id": "renamed", "ports": {"S": "bool", "M": "bool", "L": "bool"},
        "knobs": [{"comp_id": "KS", "port_id": "S", "edit_id": "push", "values": [True], "baseline": [False]}],
        "relations": {"R": "M == S", "B": "L == M"}, "assigns": {"S": "KS", "M": "R", "L": "B"}})
    tr = build_glossary_bijection_transport(
        b.target_org, model, port_glossary={"sw": "S", "mid": "M", "lamp": "L"},
        comp_glossary={"K_sw": "KS", "Relay": "R", "Bulb": "B"},
        edit_glossary={"id": "id", "toggle": "push"}, boundary_glossary={"b0": "b0"})
    for judgment, status in ((None, "unsettled"), (JUDGMENT, "certified")):
        cand = make_candidate_account(model, tr, b.question, target_org=b.target_org, restatement_judgment=judgment)
        v = check_account(b.target_org, model, b.question, cand, indices=b.indices, caps=CAPS, claim_name="Account")
        d = json.loads(v.details_json)
        assert v.status == status and d["nc_rule"]["witness"] == ["toggle", "b0"]
        assert d["nc_rule"]["read_ports"] == ["L"]


from tests.fable_harness.nc_rule_reference import random_rule_case, reference_rule, to_compact  # noqa: E402


@pytest.mark.parametrize("assign_rate", [0.8, 1.0])
def test_t7_kernel_agrees_with_the_reference_on_random_organizations(assign_rate):
    seen = set()
    for seed in range(150):
        case = random_rule_case(seed, assign_rate)
        for judgment in (None, "no_component_restates", "component_restates"):
            b = load_compact_spec(to_compact(case, judgment=judgment))
            v = eval_noncircular(b.target_org, b.candidate.model_org, b.question, b.candidate, caps=CAPS)
            got = (v.status, json.loads(v.details_json).get("failed_clause"))
            want = reference_rule(case, list(b.candidate.active_gamma), judgment)
            assert got == want, (seed, judgment)
            seen.add(want)
    assert {("certified", None), ("unsettled", None), ("refuted", "NC-3"), ("refuted", "NC-2b")} <= seen


def test_t7_first_half_of_the_exclusion_changes_no_verdict():
    for rate in (0.8, 1.0):
        for seed in range(300):
            case = random_rule_case(seed, rate)
            gamma = list(load_compact_spec(to_compact(case)).candidate.active_gamma)
            for judgment in (None, "no_component_restates"):
                assert reference_rule(case, gamma, judgment) == reference_rule(case, gamma, judgment, first_half=False)


HONEST = {
    "H1": ({"sw": "bool", "mid": "bool", "lamp": "bool"}, {"Relay": "mid == sw", "Bulb": "lamp == mid"}, None,
           {"sw": "K_sw", "mid": "Relay", "lamp": "Bulb"}),
    "H2": ({"sw": "bool", "en": "bool", "lamp": "bool"}, {"Enable": "en", "Gate": "lamp == (sw and en)"}, None,
           {"sw": "K_sw", "en": "Enable", "lamp": "Gate"}),
    "H3": ({"sw": "bool", "en": "bool", "lamp": "bool", "aux": "bool"},
           {"Enable": "en", "Gate": "lamp == (sw and en)", "Spare": "aux or not aux"}, None,
           {"sw": "K_sw", "en": "Enable", "lamp": "Gate"}),
    "H4": ({"sw": "bool", "m1": "bool", "m2": "bool", "lamp": "bool"},
           {"R1": "m1 == sw", "R2": "m2 == sw", "Bulb": "lamp == (m1 or m2)"}, None,
           {"sw": "K_sw", "m1": "R1", "m2": "R2", "lamp": "Bulb"}),
    "H6": ({"sw": "bool", "mid": "bool", "lamp": "bool"}, {"Relay": "mid == sw", "Bulb": "lamp == mid"},
           {"Relay": ["mid", "sw", "lamp"], "Bulb": ["lamp", "mid"]}, {"sw": "K_sw", "mid": "Relay", "lamp": "Bulb"}),
}


def honest(name, mode=V2):
    ports, rels, comps, asg = HONEST[name]
    org = {"org_id": "h", "ports": ports, "relations": rels, "knobs": KNOB, "assigns": asg}
    if comps:
        org["components"] = comps
    return {"target_org": org, "question": {"question_id": "q", "query": ["lamp"], "cfs_semantics_mode": mode}}


@pytest.mark.parametrize("name", sorted(HONEST))
def test_t8_honest_accounts(name):
    assert run(honest(name, V1))[0].status == "certified"
    assert run(honest(name))[0].status == "unsettled"
    assert run(with_judgment(honest(name)))[0].status == "certified"


def test_t8_known_tricks_are_refused_in_v2_and_still_certified_in_v1():
    v1_redundant = two_switches("not y and not x", "y and x", assigns=XY)
    for spec in (C10(assigns=XY), v1_redundant):
        assert run(with_judgment({**spec, "question": {**spec["question"], "cfs_semantics_mode": V1}}))[0].status == "certified"
        v, d = run(with_judgment(spec))
        assert v.status == "refuted" and nc_clause(v, d) == "NC-3"


@pytest.mark.parametrize("who", ["S", "Dm"])
def test_t8_equilibrium_account_is_refused_finding_for_the_owner(who):
    r04 = {"kind": "int_range", "lo": 0, "hi": 4}
    spec = {"target_org": {"org_id": "a1f5b", "ports": {"p": r04, "q": r04},
            "edits": [{"edit_id": "dshift", "kind": "rel_replace", "repl": ["Dm"]},
                      {"edit_id": "sshift", "kind": "rel_replace", "repl": ["S"]}],
            "relations": {"S": "q == p", "Dm": "q == 4 - p", "Dm@dshift": "q == 2 - p", "S@sshift": "q == p - 2"},
            "assigns": {"p": who, "q": "Dm" if who == "S" else "S"}},
            "question": {"contract_pairs": ["id", "dshift", "sshift"], "query": ["p"], "cfs_semantics_mode": V2}}
    assert run(with_judgment({**spec, "question": {**spec["question"], "cfs_semantics_mode": V1}}))[0].status == "certified"
    v, d = run(with_judgment(spec))
    assert v.status == "refuted" and nc_clause(v, d) == "NC-3"
    assert set(d["nc_rule"]["pairs_examined"].values()) == {"replaces_excluded:Dm", "replaces_excluded:S"}


from pathlib import Path  # noqa: E402

PKG = Path(__file__).resolve().parents[2] / "semantics" / "imports" / "2026-12-14_fable_harness_audit_84e1880" / "cases"


def package_case(name, assigns):
    spec = json.loads((PKG / f"{name}.json").read_text())
    orgs = [spec["target_org"]]
    if isinstance((spec.get("candidate") or {}).get("model_org"), dict):
        orgs.append(spec["candidate"]["model_org"])
    for org in orgs:
        if isinstance(org.get("components"), list) and org["components"] and isinstance(org["components"][0], dict):
            for c in org["components"]:
                c["assigns"] = [p for p, k in assigns.items() if k == c["comp_id"]]
        else:
            org["assigns"] = dict(assigns)
    return spec


def mode_of(spec, mode):
    s = copy.deepcopy(spec)
    s["question"]["cfs_semantics_mode"] = mode
    if "cfs_semantics_mode" in (s.get("candidate") or {}):
        s["candidate"]["cfs_semantics_mode"] = mode
    if isinstance((s.get("candidate") or {}).get("model_org"), dict) and "restatement_judgment" in s["candidate"]:
        s["candidate"]["restatement_judgment"] = [s["candidate"]["restatement_judgment"]]
    return s


def compact(org_id, ports, relations, assigns, query, pairs=None, edits=None, knobs=None, components=None, candidate=None):
    org = {"org_id": org_id, "ports": ports, "relations": relations, "assigns": assigns}
    for k, v in (("edits", edits), ("knobs", knobs), ("components", components)):
        if v is not None:
            org[k] = v
    q = {"question_id": "q", "query": query}
    if pairs is not None:
        q["contract_pairs"] = pairs
    spec = {"target_org": org, "question": q}
    if candidate is not None:
        spec["candidate"] = candidate
    return spec


def rel_edits(*pairs):
    return [{"edit_id": e, "kind": k, "repl": r} for e, k, r in pairs]


def _v2_bridge():
    spec = two_switches("not y", "y", extra={"Bridge": "not (x and y)", "Bridge@flip": "x or not y"}, assigns=XY)
    spec["target_org"]["edits"][0]["repl"] = ["Coin", "Answer", "Bridge"]
    return spec


R01, R02 = {"kind": "int_range", "lo": 0, "hi": 1}, {"kind": "int_range", "lo": 0, "hi": 2}
HONEST_STATUS = ("certified", "unsettled", "certified", "NC-2a")
E1_ROWS = {
    "H5 linear real chain": (compact("h5", {"u": "real", "v": "real", "w": "real"}, {"A": "v == 2*u + 1", "B": "w == v - 3"},
        {"u": "K", "v": "A", "w": "B"}, ["w"],
        knobs=[{"comp_id": "K", "port_id": "u", "edit_id": "push", "values": ["1"], "baseline": ["0"]}]), HONEST_STATUS),
    "H7 deletion of the relay": (compact("h7", {"sw": "bool", "mid": "bool", "lamp": "bool"},
        {"Relay": "mid == sw", "Bulb": "lamp == mid", "Pull": "not mid or sw"}, C01_ASSIGNS, ["lamp"],
        pairs=["id", "toggle", "cut"], knobs=KNOB, edits=rel_edits(("cut", "comp_delete", ["Relay"]))), HONEST_STATUS),
    "H1' knob declared active": ({**c01(), "candidate": {"active_gamma": ["K_sw", "Relay", "Bulb"]}}, HONEST_STATUS),
    **{f"{c} control": (package_case(c, C01_ASSIGNS), HONEST_STATUS) for c in ("C02", "C12", "C13", "C14", "C16", "C19")},
    "F02": (package_case("F02", XY), ("refuted", "NC-3", "NC-3", "NC-3")),
    "F03": (package_case("F03", XY), ("refuted", "NC-3", "NC-3", "NC-3")),
    "V2 bridge": (_v2_bridge(), ("certified", "NC-3", "NC-3", "NC-3")),
    "R6 chain Pin-Copy": (compact("chain", {"z": "bool", "y": "bool"}, {"Pin": "not z", "Pin@flip": "z", "Copy": "y == z"},
        {"z": "Pin", "y": "Copy"}, ["y"], edits=rel_edits(("flip", "rel_replace", ["Pin"]))), HONEST_STATUS),
    "A1-F1 case 1": (compact("a1f1", {"u": "bool", "v": "bool", "y": "bool"}, {"G": "y == (u == v)", "R": "u == v", "R@flipR": "u != v"},
        {"y": "G", "u": "R", "v": "R"}, ["y"], pairs=["id", "delR", "flipR"],
        edits=rel_edits(("delR", "comp_delete", ["R"]), ("flipR", "rel_replace", ["R"]))), HONEST_STATUS),
    "A1-F1 case 2": (compact("a1f1b", {"u": R02, "y": "bool"}, {"G": "y == (u >= 1)", "R": "u >= 1", "R@flipR": "u == 0"},
        {"y": "G", "u": "R"}, ["y"], pairs=["id", "delR", "flipR"],
        edits=rel_edits(("delR", "comp_delete", ["R"]), ("flipR", "rel_replace", ["R"]))), HONEST_STATUS),
    "A1-F4 input in background": (compact("a1f4", {"x": "bool", "y": "bool"}, {"G": "y == x"}, {"x": "Ix", "y": "G"}, ["y"],
        knobs=[{"comp_id": "Ix", "port_id": "x", "edit_id": "setx0", "values": [False], "baseline": [True]}]), HONEST_STATUS),
    "A1-F4b input declared background": (compact("a1f4", {"x": "bool", "y": "bool"}, {"G": "y == x"}, {"x": "Ix", "y": "G"}, ["y"],
        knobs=[{"comp_id": "Ix", "port_id": "x", "edit_id": "setx0", "values": [False], "baseline": [True]}],
        candidate={"active_gamma": ["G"], "assembly_background": ["Ix"], "subnetwork_background": []}),
        ("refuted", "NC-3", "NC-3", "NC-3")),
    "A1-F5 rule edit on the assigner": (compact("a1f5", {"x": "bool", "y": "bool"}, {"Ix": "x", "G": "y == x", "G@rule": "y == (not x)"},
        {"x": "Ix", "y": "G"}, ["y"], pairs=["id", "rule"], edits=rel_edits(("rule", "rel_replace", ["G"])),
        candidate={"active_gamma": ["Ix", "G"]}), ("refuted", "NC-3", "NC-3", "NC-3")),
    "A2-F1 relay restatement": (compact("a2f1", {"q": "bool", "x": "bool", "y": "bool"},
        {"R": "q == x", "X": "x == y", "X@e": "x != y", "Y": "y"}, {"q": "R", "x": "X", "y": "Y"}, ["q"],
        pairs=["id", "e"], edits=rel_edits(("e", "rel_replace", ["X"]))), HONEST_STATUS),
    "A2-F2 OR gate replaced by AND": (compact("a2f2", {"q": "bool", "x": "bool", "y": "bool"},
        {"G": "q == (x or y)", "G@and": "q == (x and y)", "Xb": "x", "Yb": "not y"}, {"q": "G", "x": "Xb", "y": "Yb"}, ["q"],
        pairs=["id", "and"], edits=rel_edits(("and", "rel_replace", ["G"])), candidate={"active_gamma": ["G"]}),
        ("refuted", "NC-3", "NC-3", "NC-3")),
    "d_univ": (compact("D_qid_univ", {"u": R01, "x": R01, "o": R01},
        {"cx": {"rows": [[0, 0], [1, 1]]}, "cx@flip_cx": {"rows": [[0, 0], [0, 1], [1, 1]]}, "co": {"rows": [[0, 1], [1, 1]]}},
        {"u": "cu", "x": "cx", "o": "co"}, {"kind": "identification", "obs_ports": ["o"], "feature": "x", "mode": "identified_bool"},
        pairs=["id", "set_u1", "flip_cx"], edits=rel_edits(("flip_cx", "rel_replace", ["cx"])),
        knobs=[{"comp_id": "cu", "port_id": "u", "edit_id": "set_u1", "values": [1], "baseline": [0]}],
        components={"cx": ["u", "x"], "co": ["x", "o"]}, candidate={"active_gamma": ["cu", "cx", "co"]}),
        ("certified", "NC-3", "NC-3", "NC-3")),
}


@pytest.mark.parametrize("name", sorted(E1_ROWS))
def test_t8_e1_row(name):
    spec, (v1, v2, v2j, v2r) = E1_ROWS[name]
    restating = sorted(set(spec["target_org"].get("assigns", {}).values()) or ["Bulb"])[:1]
    if "assigns" not in spec["target_org"]:
        comps = spec["target_org"]["components"]
        restating = [next(c["comp_id"] for c in comps if c["assigns"])]
    got_v1 = run(mode_of(spec, V1))[0].status
    got = [run(mode_of(s, V2)) for s in (spec, with_judgment(spec), with_judgment(spec, {**RESTATES, "restating_components": restating}))]
    short = [v.status if v.status != "refuted" else nc_clause(v, d) for v, d in got]
    assert got_v1 == v1
    assert short == [v2, v2j, v2r]


def _square_root(org_id, y):
    return {"org_id": org_id, "ports": {"x": "real", "y": "real", "s": "bool"},
            "knobs": [{"comp_id": "K", "port_id": "s", "edit_id": "t", "values": [True], "baseline": [False]}],
            "relations": {"Sq": f"x*x == 2 and y == {y}"}}


@pytest.mark.parametrize("mode", [V1, ST, V2])
def test_t9_approximated_value_is_named_beside_the_verdict(mode):
    spec = {"target_org": _square_root("d", 0), "question": {"query": ["y"], "cfs_semantics_mode": mode},
            "candidate": {"model_org": _square_root("e", 1)}}
    v, d = run(spec)
    assert v.status == "refuted"
    assert d["approximate_values"]["d"]["x"] == "(root-obj (+ (^ x 2) (- 2)) 1)"
    assert "approximate_values" not in run(c01(mode=mode))[1]


def test_t10_strict_path_without_budget_at_the_recheck_times_out(monkeypatch):
    import time as real_time
    import types

    import fable_harness.kernel.f2_a_nc_nv as nc_mod

    jumped = {"now": False}
    real_make = nc_mod._make_verdict

    def spy(claim, status, *a, **k):
        if status == "certified":
            jumped["now"] = True
        return real_make(claim, status, *a, **k)

    clock = types.SimpleNamespace(perf_counter=lambda: real_time.perf_counter() + (1e6 if jumped["now"] else 0.0),
                                  monotonic=real_time.monotonic, time=real_time.time, sleep=real_time.sleep)
    monkeypatch.setattr(nc_mod, "_make_verdict", spy)
    monkeypatch.setattr(nc_mod, "time", clock)
    v, d = run(c01(mode=ST, assigns=None), "nc")
    assert v.status == "timeout" and d["cfs_semantics_mode"] == ST
    assert v.counterexample.stage == "nc_semantic_recheck"


def test_fix_witness_needs_an_answer_at_the_unedited_pair():  # review point M6
    spec = {"target_org": {"org_id": "ns2", "ports": {"sw": "bool", "lamp": "bool"},
            "edits": [{"edit_id": "fix", "kind": "rel_replace", "repl": ["Src"]}],
            "relations": {"Src": "sw and not sw", "Src@fix": "sw", "Bulb": "lamp == sw"},
            "assigns": {"sw": "Src", "lamp": "Bulb"}},
            "question": {"question_id": "q", "query": ["lamp"], "contract_pairs": ["id", "fix"], "cfs_semantics_mode": V2}}
    v, d = run(with_judgment(spec), "nc")
    assert v.status == "refuted" and d["failed_clause"] == "NC-3"
    assert d["nc_rule"]["pairs_examined"]["fix,b0"] == "unedited_pair_no_solution"
