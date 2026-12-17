"""M2, 'Done when' (02_milestones.md), the parse part: the parse script of
semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md (section 6) reads every block of
statements.l1, statements_b.l1 and the M2 fixtures, against the outcomes filed first (fixtures/m2/expected_m2.json),
and the `update:` and `transport:` lines of G and the variants of M1 (b) compile to M1 (b)'s target, relations and
transports (fixtures/m1/compile_b.py). No checker is called.

Run: FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_constructor/test_m2.py -q -p no:cacheprovider
"""
from __future__ import annotations

import copy
import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "fixtures")
M2 = os.path.join(FIX, "m2")
M1 = os.path.join(FIX, "m1")
for p in (M2, M1):
    if p not in sys.path:
        sys.path.insert(0, p)

import compile_m2 as CM  # noqa: E402
import lang_m2 as L2  # noqa: E402

EXPECTED = json.load(open(os.path.join(M2, "expected_m2.json")))
INPUTS = json.load(open(os.path.join(M2, "compile_inputs.json")))
TARGET_UPDATE = L2.read_update(INPUTS["target"]["update"])[0]  # the target's update, read as an update line


def blocks(rel: str) -> dict[str, L2.Block]:
    with open(os.path.join(FIX, rel)) as f:
        bs = L2.parse(f.read())
    ids = [b.id for b in bs]
    assert len(ids) == len(set(ids)), f"{rel}: a block id is used twice"
    return {b.id: b for b in bs}


def outcome(b: L2.Block):
    return "parsed" if not b.refusals else [[r.line_no, r.code] for r in b.refusals]


@pytest.mark.parametrize("rel", sorted(EXPECTED["parse"]))
def test_parse_outcomes(rel: str) -> None:
    """Every block parsed or refused as filed, each refusal at its line with its code."""
    got = {k: outcome(b) for k, b in blocks(rel).items()}
    want = EXPECTED["parse"][rel]
    assert sorted(got) == sorted(want), f"{rel}: blocks {sorted(got)} are not those filed {sorted(want)}"
    diffs = {k: (got[k], want[k]) for k in want if got[k] != want[k]}
    detail = {k: [r.as_dict() for r in blocks(rel)[k].refusals] for k in diffs}
    assert not diffs, f"{rel}: {json.dumps(diffs)}\n{json.dumps(detail, indent=1)}"


def test_refusals_as_m1_records() -> None:
    """T1, W7, M and Xb are refused at the lines and in the numbers M1 records (expected_m1.json, a.refusals)."""
    m1 = json.load(open(os.path.join(M1, "expected_m1.json")))["a"]["refusals"]
    got = {**blocks("brought_in/x008/statements.l1"), **blocks("brought_in/x008/statements_b.l1")}
    assert sorted(EXPECTED["as_m1_records"]["blocks"]) == m1["refused_blocks"]
    for k in m1["refused_blocks"]:
        lines = [r.line_no for r in got[k].refusals]
        if isinstance(m1[k], list):
            assert lines == m1[k], f"{k}: {lines} != M1's {m1[k]}"
        else:
            assert len(lines) == m1[k], f"{k}: {len(lines)} refusals, M1 records {m1[k]}"


def test_refusals_fill_nothing() -> None:
    """A refused line leaves its slot empty: no transport for I1, none for I2, no update for I3."""
    ill = blocks("m2/ill_formed.l2")
    assert ill["I1"].parsed["transport"] is None
    assert ill["I2"].parsed["transport"] is None
    assert ill["I3"].parsed["update"] is None
    assert ill["I5"].parsed["families"] == {}
    g = blocks("brought_in/x008/statements.l1")["G"]
    assert g.parsed["claims"] == [] and g.parsed["quantities"] == {}


# ------------------------------------------------------------------------------------------------ compile

@pytest.fixture(scope="module")
def setting():
    s1 = blocks("brought_in/x008/statements.l1")
    acc = blocks("m2/accounts_m2.l2")
    fam = acc[INPUTS["job_family"]["problem"]].parsed["families"][INPUTS["job_family"]["family"]]
    pool = {**{k: b for k, b in s1.items() if b.kind == "world"}, **{k: b for k, b in acc.items() if b.kind == "world"}}
    base_world = pool[INPUTS["base_world"]["id"]].parsed
    worlds = {w: pool[w].parsed for w in fam}
    CM.same_locus(base_world, worlds)
    base = CM.state(base_world)
    states = {w: CM.state(v) for w, v in worlds.items()}
    target_comp = dict(CM.COMP)
    return {"acc": acc, "base_world": base_world, "base": base, "states": states, "target_comp": target_comp}


@pytest.fixture(scope="module")
def m1b():
    import compile_b  # M1 (b)'s compile, read-only
    return compile_b


def test_states_match_m1(setting, m1b) -> None:
    base, worlds = m1b.states()
    assert setting["base"] == base
    assert setting["states"] == worlds, "the worlds read by the M2 parser have other states than M1 (b)'s"


def test_target_compiles_to_m1(setting, m1b) -> None:
    n = 0
    for run, (mode, assigned) in INPUTS["runs"]["values"].items():
        for bound in INPUTS["bound_settings"]["values"]:
            mine, _, _ = CM.organization(TARGET_UPDATE, "", setting["base_world"], setting["base"],
                                         setting["states"], bound, assigned)
            b = m1b.Build(run, bound, setting["base"], setting["states"])
            theirs, _ = b.org("", True)
            assert mine == theirs, f"target {run}/{bound}:\n{json.dumps(mine, indent=1)}\n!=\n{json.dumps(theirs, indent=1)}"
            n += 1
    assert n == EXPECTED["compile"]["target_equal_to_m1"]


def test_candidates_compile_to_m1(setting, m1b) -> None:
    """Each account's update and transport lines compile to M1 (b)'s candidate for the named variant, in every run
    and bound setting; the boundary tag is stated, and the only other difference is the candidate's id."""
    judgment = m1b.JUDGMENT
    n, diffs = 0, []
    for acc_id, m1_name in EXPECTED["compile"]["accounts"].items():
        account = setting["acc"][acc_id].parsed
        for run, (mode, assigned) in INPUTS["runs"]["values"].items():
            for bound in INPUTS["bound_settings"]["values"]:
                mine = CM.candidate(acc_id, account, INPUTS["prefixes"][acc_id], mode, assigned, judgment,
                                    INPUTS["boundary_tag"]["value"], setting["base_world"], setting["base"],
                                    setting["states"], bound, setting["target_comp"])
                theirs = copy.deepcopy(m1b.Build(run, bound, setting["base"], setting["states"]).candidate(m1_name)[0])
                assert mine.pop("author_boundary_tag") == EXPECTED["compile"]["boundary_tag_stated"]
                assert "author_boundary_tag" not in theirs
                assert mine.pop("candidate_id") == "cand_" + acc_id and theirs.pop("candidate_id") == "cand_" + m1_name
                if mine != theirs:
                    diffs.append(f"{acc_id}/{run}/{bound}:\n{json.dumps(mine, indent=1)}\n!=\n{json.dumps(theirs, indent=1)}")
                n += 1
    assert not diffs, "\n".join(diffs[:2])
    assert n == EXPECTED["compile"]["candidate_equal_to_m1"]


def test_same_update_relation_as_target(setting) -> None:
    """Section 3.4: a candidate whose update compiles to the target's relation is marked no receipt."""
    want = EXPECTED["compile"]["same_update_relation_as_target"]
    tgt, _ = CM.update_relation(TARGET_UPDATE, setting["base_world"], lambda n: n, "pos")
    got = {a: CM.update_relation(setting["acc"][a].parsed["update"], setting["base_world"], lambda n: n, "pos")[0] == tgt
           for a in want}
    assert got == want


def test_identity() -> None:
    acc = blocks("m2/accounts_m2.l2")
    ids = {k: L2.identity(b) for k, b in acc.items() if b.kind == "account"}
    assert len(set(ids.values())) == EXPECTED["identity"]["distinct_account_identities"]
    o = [acc[k].parsed for k in ("O_anch", "S1a", "S1c", "S1d", "S1e", "S1f", "far", "B9")]
    strip = [{k: v for k, v in p.items() if k != "transport"} for p in o]
    assert all(s == strip[0] for s in strip) is EXPECTED["identity"]["o_variants_differ_only_in_transport"]
    # the id, name, comments and line numbers are not part of the identity
    src = open(os.path.join(M2, "accounts_m2.l2")).read()
    moved = "\n\n# a comment\n" + src.replace("account S1a organism-level, update anchored to the target's update alone",
                                              "account S1a_renamed another name")
    again = {b.id: L2.identity(b) for b in L2.parse(moved)}
    assert again["S1a_renamed"] == ids["S1a"]
    assert all(L2.identity(b) is None for b in blocks("m2/ill_formed.l2").values())
