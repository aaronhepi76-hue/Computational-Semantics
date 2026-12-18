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


_POOL: dict[str, list[L2.Block]] = {}


def pool() -> dict[str, list[L2.Block]]:
    """Every source, parsed and filed in the order of expected_m2.json (pool_order), references resolved (section
    2.8)."""
    if not _POOL:
        sources = []
        for rel in EXPECTED["_after_the_audit"]["pool_order"]:
            with open(os.path.join(FIX, rel)) as f:
                sources.append((rel, L2.parse(f.read())))
        L2.resolve(sources)
        _POOL.update(dict(sources))
    return _POOL


def blocks(rel: str) -> dict[str, L2.Block]:
    bs = pool()[rel]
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
    """A refused line leaves its slot empty: no transport and no update for I1, no transport for I2 and I4, no
    update for I3."""
    ill = blocks("m2/ill_formed.l2")
    want = EXPECTED["_after_the_audit"]["refused_slots_empty"]
    for k, slot in want.items():
        assert ill[k].parsed[slot] is None, f"{k}: the refused {slot} line left {ill[k].parsed[slot]!r}"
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
    o = [L2._content(acc[k]) for k in ("O_anch", "S1a", "S1c", "S1d", "S1e", "S1f", "far", "B9")]
    strip = [{k: v for k, v in p.items() if k != "transport"} for p in o]
    assert all(s == strip[0] for s in strip) is EXPECTED["identity"]["o_variants_differ_only_in_transport"]
    # the id, name, comments and line numbers are not part of the identity
    src = open(os.path.join(M2, "accounts_m2.l2")).read()
    moved = "\n\n# a comment\n" + src.replace("account S1a organism-level, update anchored to the target's update alone",
                                              "account S1a_renamed another name")
    again = {b.id: L2.identity(b) for b in L2.parse(moved)}
    assert again["S1a_renamed"] == ids["S1a"]
    assert all(L2.identity(b) is None for b in blocks("m2/ill_formed.l2").values())


# ---------------------------------------------------------------------------------------- after the audit

def test_reasons_list_no_forms() -> None:
    """Decision 8: no refusal reason lists the language's forms (no `<placeholder>`, no list of names)."""
    bad = []
    for rel, bs in pool().items():
        for b in bs:
            for r in b.refusals:
                if "<" in r.reason or "[" in r.reason or " are: " in r.reason:
                    bad.append(f"{rel} {b.id} {r.line_no}: {r.reason}")
    assert (not bad) is EXPECTED["_after_the_audit"]["reasons_list_no_forms"], "\n".join(bad)


@pytest.fixture(scope="module")
def m1_specs(m1b):
    """M1 (b)'s whole specs, captured where compile_b calls the loader, without calling the checker."""
    class Captured(Exception):
        pass

    def capture(spec):
        raise Captured(copy.deepcopy(spec))

    real = m1b.load_compact_spec
    m1b.load_compact_spec = capture
    try:
        base, worlds = m1b.states()
        out = {}
        for run in m1b.RUNS:
            for bound in m1b.BOUNDS:
                main = m1b.Build(run, bound, base, worlds)
                for v in m1b.VARIANTS:
                    for job in worlds:
                        try:
                            main.check(v, job)
                        except Captured as c:
                            out[(run, bound, v, job)] = c.args[0]
                    for X, st in {"W0": base, **worlds}.items():
                        try:
                            m1b.Build(run, bound, st, {}, pins=st).check(v, None)
                        except Captured as c:
                            out[(run, bound, v, "at:" + X)] = c.args[0]
    finally:
        m1b.load_compact_spec = real
    return out


def _m2_spec(setting, m1b, acc_id, run, bound, job):
    mode, assigned = INPUTS["runs"]["values"][run]
    m1_inputs = json.load(open(os.path.join(M1, "inputs.json")))
    if job.startswith("at:"):
        X = job[3:]
        st = setting["base"] if X == "W0" else setting["states"][X]
        base, j = st, None
    else:
        base, j = setting["base"], job
    return CM.compile_spec(TARGET_UPDATE, acc_id, setting["acc"][acc_id].parsed, INPUTS["prefixes"][acc_id], mode,
                           assigned, m1b.JUDGMENT, INPUTS["boundary_tag"]["value"], setting["base_world"], base,
                           setting["states"], bound, j, m1_inputs["scope_exclusions"])


def test_full_spec_matches_m1(setting, m1b, m1_specs) -> None:
    """Section 2.9: target, question and candidate, for every one-target cell and every at-state call of M1 (b)."""
    back = {v: k for k, v in EXPECTED["compile"]["accounts"].items()}
    n_job = n_at = 0
    diffs = []
    for (run, bound, v, job), theirs0 in m1_specs.items():
        theirs = copy.deepcopy(theirs0)
        acc = back[v]
        mine = _m2_spec(setting, m1b, acc, run, bound, job)
        assert mine["candidate"].pop("author_boundary_tag") == INPUTS["boundary_tag"]["value"]
        assert mine["candidate"].pop("candidate_id") == "cand_" + acc
        assert theirs["candidate"].pop("candidate_id") == "cand_" + v
        if mine != theirs:
            diffs.append(f"{run}/{bound}/{v}/{job}")
        if job.startswith("at:"):
            n_at += 1
        else:
            n_job += 1
    assert not diffs, f"{len(diffs)} differ, first: {diffs[:3]}"
    want = EXPECTED["_after_the_audit"]["full_spec"]
    assert (n_job, n_at) == (want["one_target_equal_to_m1"], want["at_state_equal_to_m1"])


def test_loader_filled(setting, m1b, m1_specs) -> None:
    """S7: every value the loader fills is written down by path, and M2's compile states the boundary tag."""
    want = EXPECTED["_after_the_audit"]["loader_filled"]
    for acc in ("Gu", "O_anch"):
        rec = CM.loader_record(_m2_spec(setting, m1b, acc, "strengthened_v1", "pos", "W1"))
        assert sorted(rec["loader_filled"]) == want[acc], sorted(rec["loader_filled"])
        again = CM.loader_record(_m2_spec(setting, m1b, acc, "strengthened_v1", "pos", "W1"))
        assert L2.canonical(again) == L2.canonical(rec), "loading the same spec twice gave other objects"
    m1g = CM.loader_record(copy.deepcopy(m1_specs[("strengthened_v1", "pos", "G", "W1")]))
    assert sorted(set(m1g["loader_filled"]) - set(want["Gu"])) == want["m1_G_adds"]
    assert m1g["loader_filled"]["candidate.author_boundary_tag"] == "inside_beta"


def test_compile_refusals(setting) -> None:
    for line, code in EXPECTED["_after_the_audit"]["compile_refusals"].items():
        if line.startswith("_"):
            continue
        upd, _ = L2.read_update(line)
        with pytest.raises(CM.CompileRefusal) as e:
            CM.update_relation(upd, setting["base_world"], lambda n: n, "pos")
        assert e.value.code == code


def test_family_restated_in_one_source() -> None:
    """M8 ruling 4 (12_m8 specification, section 12, A4): within one source, a second problem that states a family
    id already stated with other worlds is refused (`duplicate_id`), as decision 9 says; the first stands, and a
    claim over the family resolves to it. Restated with the same worlds, it is a duplicate filing and parses."""
    src = """world W1
  heredity copying
  locus A: D d
  per-organism 2
  survive DD 1
  survive Dd 1
  survive dd 1
  start D 1/2
  run 5
end
world W2
  heredity copying
  locus A: D d
  per-organism 2
  survive DD 1/2
  survive Dd 1
  survive dd 1
  start D 1/2
  run 5
end
problem P1
  text: one
  family F1: W1
  rivals: G
end
problem P1b
  text: two
  family F1: W2
  rivals: G
end
problem P1c
  text: three
  family F1: W1
  rivals: G
end
account G g
  quantity q(R) = p(R)
  claim follows change q over F1
end
"""
    bs = L2.parse(src)
    L2.resolve([("one", bs)])
    by = {b.id: b for b in bs}
    assert [r.code for r in by["P1b"].refusals] == ["duplicate_id"]
    assert not by["P1"].refusals and not by["P1c"].refusals and not by["G"].refusals


# ------------------------------------------------------------------------------- a divisor with a primitive

_NESTED_SRC = """world Nb
  heredity copying
  locus A: D d
  per-organism 2
  survive DD 1
  survive Dd 1
  survive dd 1
  pass Dd D 1/2
  start D 1/2
  run 5
end
world Ne
  heredity copying
  locus A: D d
  per-organism 2
  survive DD 1
  survive Dd 1
  survive dd 1
  pass Dd D 3/4
  start D 1/2
  run 5
end
problem PN
  text: a base and an edit that differ in one passing share
  family FN: Ne
  rivals: N
end
account N nested division
  kind replicator: something of which copies are made
  quantity copies(R) = p(R)
  claim follows change copies over FN
  update: next(R) = sum(freq(g)*survive(g)/(1/share(g,R))) / sum(freq(g)*survive(g))
  transport: glossary
end
"""


def _nested_setting():
    bs = L2.parse(_NESTED_SRC)
    L2.resolve([("nested", bs)])
    by = {b.id: b for b in bs}
    assert not any(b.refusals for b in bs), {b.id: [r.as_dict() for r in b.refusals] for b in bs}
    base_world, edit = by["Nb"].parsed, by["Ne"].parsed
    CM.same_locus(base_world, {"Ne": edit})
    return by["N"].parsed, base_world, CM.state(base_world), {"Ne": CM.state(edit)}


@pytest.mark.parametrize("run", ["strengthened_v1", "strengthened_v2_assigned"])
@pytest.mark.parametrize("bound", ["pos", "nopos"])
def test_nested_division_by_a_primitive_refused(run, bound) -> None:
    """Section 2 ("The update"): the compile divides by integer subexpressions only. A primitive in the divisor of
    a divisor (`/(1/share(g,R))`) is refused with `update_not_compiled`, as a single division by it is; before the
    correction of 2026-12-18 it compiled as a product by `share(g,R)`."""
    account, base_world, base, worlds = _nested_setting()
    mode, assigned = INPUTS["runs"]["values"][run]
    with pytest.raises(CM.CompileRefusal) as e:
        CM.compile_spec(TARGET_UPDATE, "N", account, "N_", mode, assigned, {"judgment": "j", "stated_by": "s",
                        "statement": "t"}, "inside_beta", base_world, base, worlds, bound, "Ne",
                        {"reason_kind": "k", "rationale_template": "{edit}"})
    assert e.value.code == "update_not_compiled"


@pytest.mark.parametrize("body", [
    "freq(g)*survive(g)/share(g,R)",                       # a single division by a primitive
    "freq(g)*survive(g)/(1/share(g,R))",                   # the nested case: two divisions, the power back to +1
    "freq(g)*survive(g)/(2*(1/share(g,R)))",
    "freq(g)*survive(g)/(1/(1/share(g,R)))",               # three divisions
    "freq(g)/(survive(g)/(1/share(g,R)))",
    "freq(g)*survive(g)/(1/(2/(1/share(g,R))))",           # four divisions: the power back to +1
    "freq(g)*survive(g)/(1/p(R))",
])
def test_primitive_in_any_divisor_refused(setting, body) -> None:
    upd, _ = L2.read_update(f"next(R) = sum({body}) / sum(freq(g)*survive(g))")
    with pytest.raises(CM.CompileRefusal) as e:
        CM.update_relation(upd, setting["base_world"], lambda n: n, "pos")
    assert e.value.code == "update_not_compiled"


@pytest.mark.parametrize("divided, multiplied", [
    ("freq(g)*survive(g)*count(g,R)/2", "freq(g)*survive(g)*count(g,R)*(1/2)"),     # division by an integer
    ("freq(g)*survive(g)*count(g,R)/(1+1)", "freq(g)*survive(g)*count(g,R)*(1/2)"),
    ("freq(g)*survive(g)*share(g,R)/(1/2)", "freq(g)*survive(g)*share(g,R)*2"),     # integers only, nested
    ("freq(g)*survive(g)*share(g,R)/(1/(1/2))", "freq(g)*survive(g)*share(g,R)*(1/2)"),
])
def test_division_by_integers_compiles(setting, divided, multiplied) -> None:
    rel = {}
    for k, body in (("div", divided), ("mul", multiplied)):
        upd, _ = L2.read_update(f"next(R) = sum({body}) / sum(freq(g)*survive(g))")
        rel[k] = CM.update_relation(upd, setting["base_world"], lambda n: n, "pos")
    assert rel["div"] == rel["mul"]


def test_division_by_two_compiles_as_filed(setting) -> None:
    """O's update, `.../2`, compiles as before (the filed comparisons with M1 (b) above hold it in full)."""
    upd = setting["acc"]["O_anch"].parsed["update"]
    rel, reads = CM.update_relation(upd, setting["base_world"], lambda n: n, "pos")
    assert reads == ["p0", "sAA", "sAa", "saa"] and "(1/2)" in rel
