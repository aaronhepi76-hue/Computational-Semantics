"""LLM-assisted, 2026-12-14. Desired behavior. These tests deliberately fail on the audited version."""

import json
import os
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "source/src"), str(ROOT / "hard-to-vary/scripts")]
import htv_fable_check as htv  # noqa: E402
from fable_harness.ir import (  # noqa: E402
    CFSIRError,
    load_compact_organization,
    load_compact_spec,
    make_question,
)
from fable_harness.kernel import (  # noqa: E402
    check_account,
    check_identifiability,
    compute_qrange,
    extract_minimal_unsat_core,
    validate_static_and_algebra,
)
from pydantic import ValidationError  # noqa: E402


def case(k):
    return json.loads((ROOT / "cases" / (k + ".json")).read_text())


def run(k):
    return htv.evaluate_spec(case(k))


def via_cli(k):
    p = subprocess.run(
        [sys.executable, "hard-to-vary/scripts/htv_fable_check.py", "--spec", f"cases/{k}.json"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        timeout=45,
        check=False,
        env=dict(os.environ, PYTHONPATH=str(ROOT / "source/src"), PYTHONDONTWRITEBYTECODE="1"),
    )
    if p.returncode and not p.stdout:
        assert "Traceback" not in p.stderr, p.stderr
        return {"account_status": "invalid"}
    return json.loads(p.stdout)


@pytest.mark.parametrize(
    "k",
    [
        "F01",
        "F02",
        "F03",
        "F06",
        "F13",
        "F14",
        "F15",
        "F16",
        "F17",
        "F18",
        "F19",
        "F20",
        "F21",
        "F22",
        "F23",
        "F24",
        "F25",
        "F26",
        "F27",
        "F28",
        "F29",
        "F30",
        "F38",
    ],
)
def test_must_not_certify(k):
    # A typed validation error is also a legitimate rejection.
    try:
        r = run(k)
    except (CFSIRError, ValidationError):
        return
    assert r["account_status"] != "certified"


@pytest.mark.parametrize("k", ["F37", "F39"])
def test_raw_json_must_not_certify(k):
    assert via_cli(k)["account_status"] != "certified"


@pytest.mark.parametrize("k", ["F11", "F12"])
def test_no_vacuous_dual_certificate(k):
    try:
        r = run(k)
    except (CFSIRError, ValidationError):
        return
    assert r["dual_metamorphic"]["status"] != "certified"


@pytest.mark.parametrize("k,should_warn", [("F04", True), ("F05", False)])
def test_clamp_warning(k, should_warn):
    assert any("direct_output_clamp" in w for w in run(k)["warnings"]) == should_warn


def test_irrational_witness_is_exact_or_marked():
    r = run("F07")["identifiability"][0]
    assert r["status"] == "ambiguous"
    for w in r["witness_pair"]:
        val = next(item["value"] for item in w if item["port_id"] == "x")
        if val["kind"] == "real" and not val.get("approximate", False):
            assert Fraction(val["num"], val["den"]) ** 2 == 2


@pytest.mark.parametrize("k,names", [("F08", ["Relay", "Bulb", "R2", "B2"]), ("F09", ["Relay", "Bulb"])])
def test_complete_routes_are_not_idle(k, names):
    marks = run(k)["component_marks"]
    assert all(marks[n]["mark"] != "idle" for n in names)
    assert all(m.get("route_arity", 2) >= 2 for m in marks.values())


def test_tautology_has_no_backup_credit():
    assert run("F10")["component_marks"]["Idle"]["mark"] == "idle"


def test_bad_question_is_not_a_counterexample():
    try:
        r = run("F31")
    except (CFSIRError, ValidationError):
        return
    assert r["account_status"] not in {"certified", "refuted"}


@pytest.mark.parametrize(
    "k,primary",
    [
        ("F32", "unsettled"),
        ("F33", "certified"),
        ("F34", "certified"),
        ("F35", "certified"),
        ("F36", "not_settled"),
    ],
)
def test_diagnostic_preserves_primary_report(k, primary):
    r = via_cli(k)
    assert r["account_status"] == primary
    if k in ("F33", "F34"):
        assert r["identifiability"][0]["status"] == "identified"


def test_candidate_is_bound_to_model():
    b = load_compact_spec(case("C05"))
    try:
        v = check_account(b.target_org, b.target_org, b.question, b.candidate)
    except (CFSIRError, ValidationError):
        return
    assert v.status != "certified"


def test_duplicate_query_names_cannot_contradict():
    b = load_compact_spec(case("C05"))
    c = b.candidate
    q = make_question("q", b.target_org, ["mid"])
    try:
        r = compute_qrange(
            b.target_org,
            c.model_org,
            c.transport,
            c.active_gamma,
            b.question.contract_pairs,
            [("same", q.query), ("same", b.question.query)],
        )
    except (CFSIRError, ValidationError):
        return
    assert set(r.qrange_ids) == {k for k, v in r.entries.items() if v.passes_a}


def test_satisfiable_core():
    p = "__mus_0_A"
    o = load_compact_organization(
        dict(ports={p: "bool"}, components={"A": [p]}, relations={"A": {"rows": [[False]]}})
    )
    assert extract_minimal_unsat_core(validate_static_and_algebra(o), "id", "b0", ["A"]) == []


def test_ledger_cannot_be_edited_via_reader():
    b = load_compact_spec(case("C15"))
    try:
        b.ledger.entries[0].contract_pairs.remove(("old", "b0"))
    except (AttributeError, TypeError):
        return
    assert ("old", "b0") in b.ledger.entries[0].contract_pairs


@pytest.mark.parametrize(
    "query",
    [
        {"kind": "identification", "obs_ports": ["lamp"], "feature": "sw", "obs_values": [True, False]},
        {
            "kind": "rule_status",
            "rule_comp": "Bulb",
            "state_ports": ["mid"],
            "status_ports": ["lamp"],
            "query_state": [True, False],
        },
    ],
)
def test_rejects_surplus_values(query):
    doc = case("C01")
    doc["question"]["query"] = query
    with pytest.raises((CFSIRError, ValidationError)):
        load_compact_spec(doc)


def test_feature_whitespace():
    d = load_compact_spec(case("C01")).target_org
    assert check_identifiability(d, ["lamp"], " sw ").identified


@pytest.mark.parametrize(
    "k,status",
    [
        ("C01", "certified"),
        ("C02", "certified"),
        ("C03", "not_settled"),
        ("C05", "refuted"),
        ("C06", "refuted"),
        ("C08", "unsettled"),
        ("C09", "refuted"),
        ("C10", "certified"),
        ("C12", "certified"),
        ("C15", "refuted"),
        ("C16", "certified"),
        ("C20", "refuted"),
        ("C21", "refuted"),
    ],
)
def test_controls(k, status):
    assert run(k)["account_status"] == status
