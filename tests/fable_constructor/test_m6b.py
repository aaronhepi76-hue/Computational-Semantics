"""M6b of the constructor bridge: a search for a world that separates two accounts
(semantics/spec/06_constructor_bridge/10_m6b_separating_world_search_specification.md, "the M6b specification").

Every asserted value is read from tests/fable_constructor/fixtures/m6b/expected_m6b.json: the stage 2 values were
committed before the code of stage 2 was committed, and those of fix round 1 (its `fix_round_1` key) before the code
of the round. The record is built once for the module (about ten minutes, nearly all of it the 1060 checker calls).
Every sweep whose result is filed runs in the guarded process of fixtures/m6b/guarded_sweep.py.

Writer: the M6b build agent (LLM-assisted), 2026-12-17; fix round 1 the same day.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from fractions import Fraction

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "fixtures")
M6B = os.path.join(FIX, "m6b")
for p in (M6B, os.path.join(FIX, "m6"), os.path.join(FIX, "m4"), os.path.join(FIX, "m3"), os.path.join(FIX, "m2")):
    if p not in sys.path:
        sys.path.insert(0, p)

import kinds_m6b as K  # noqa: E402
import lang_m2 as L2  # noqa: E402
import lang_m6 as L4  # noqa: E402
import m6b_driver as D  # noqa: E402
import make_set  # noqa: E402

from fable_constructor import derive, retention as RT, separation as SEP  # noqa: E402
from fable_constructor.cells import effective  # noqa: E402
from fable_constructor.record import Record, RecordError, input_payload, statement_digest  # noqa: E402
from fable_constructor.search import Differ, sweep  # noqa: E402
from tests.fable_constructor.conforms import assert_conforms  # noqa: E402
from tests.fable_constructor.raw_writer import raw_append  # noqa: E402

EXP = D.expected()
FR = EXP["fix_round_1"]
CONFS = ["strengthened_v1/pos", "strengthened_v2_assigned/pos"]
SEARCH_OF_CONF = {"strengthened_v1/pos": "C1", "strengthened_v2_assigned/pos": "C2"}


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    path = str(tmp_path_factory.mktemp("m6b") / "m6b.jsonl")
    b = D.build_record(path)
    rec = b["rec"]
    b["searches"] = D.run_searches(rec)
    b["report"] = D.report(rec)
    b["index"] = D.checker_index(rec)
    b["table"] = D.runner_table(rec)
    out = os.environ.get("M6B_REPORT_OUT")
    if out:
        with open(out, "w") as f:
            json.dump(b["report"], f, indent=1, default=str)
    return b


def _stmts(rec: Record) -> dict[str, dict]:
    return {e["payload"]["id"]: e for e in rec.of_kind("statement") if "found_by" not in e["payload"]}


# ------------------------------------------------------------------------------------------------ the set (section 2)

def test_set_file_is_make_set_output():
    assert open(make_set.OUT, encoding="utf-8").read() == make_set.text()


def test_set_parses_as_filed():
    text = open(make_set.OUT).read()
    for P in (L2, L4):
        bs = P.parse(text)
        P.resolve([("set_m6b.l2", bs)])
        worlds = [b for b in bs if b.kind == "world"]
        assert len(worlds) == EXP["set"]["blocks"]
        assert len([b for b in worlds if not b.refusals]) == EXP["set"]["parsed"]
        refused = {b.id: [r.code for r in b.refusals] for b in bs if b.refusals}
        assert refused == {k: [v] for k, v in EXP["set"]["refused"].items()}
        fams = P._plain(P._content(next(b for b in bs if b.id == "P6b")))["families"]
        assert fams == EXP["set"]["orders"]
    assert {k: len(v) for k, v in EXP["set"]["orders"].items()} == EXP["set"]["sizes"]


# The definition of the set (specification 2.1 to 2.3), written here from the text and not from make_set.py
# (fix round 1, ruling 4)
GRID_VALUES = {"DD": ["1/2", "7/10", "1"], "Dd": ["1/2", "7/10", "1"], "dd": ["1/2", "7/10", "1"],
               "pass": [None, "11/20", "9/10"], "start": ["1/20", "1/10", "1/2"]}
LINES = ["DD", "Dd", "dd", "pass", "start"]


def _value(content: dict, line: str):
    if line == "pass":
        p = content["pass"].get("Dd")
        return None if p is None else str(Fraction(p[1]))
    if line == "start":
        return str(Fraction(content["start"]["D"]))
    return str(Fraction(content["survive"][line]))


def _with(content: dict, line: str, value) -> dict:
    c = json.loads(json.dumps(content))
    if line == "pass":
        c["pass"] = {} if value is None else {"Dd": ["D", value]}
    elif line == "start":
        c["start"]["D"] = value
    else:
        c["survive"][line] = value
    return c


def test_every_world_of_the_set_against_the_definition(built):
    S = _stmts(built["rec"])
    w0 = S["W0"]["payload"]["content"]
    grid = {}
    for n in range(243):
        digits = [(n // 3 ** k) % 3 for k in (4, 3, 2, 1, 0)]
        c = w0
        for line, d in zip(LINES, digits):
            c = _with(c, line, GRID_VALUES[line][d])
        grid[f"g{n + 1:03d}"] = c
    for gid, c in grid.items():
        assert S[gid]["payload"]["content"] == c, gid
    grid_contents = [json.dumps(c, sort_keys=True) for c in grid.values()]
    changes, refused = {}, []
    for tie in ("W5", "Wc", "W6"):
        tc = S[tie]["payload"]["content"]
        changes[tie] = []
        for line in LINES:
            for v in GRID_VALUES[line]:
                if v == _value(tc, line):
                    continue
                c = _with(tc, line, v)
                if json.dumps(c, sort_keys=True) in grid_contents:
                    continue
                wid = f"{tie}_{line}_{'absent' if v is None else v.replace('/', '_')}"
                if wid in S:
                    assert S[wid]["payload"]["content"] == c, wid
                    changes[tie].append(wid)
                else:
                    refused.append(wid)
    assert refused == list(EXP["set"]["refused"])
    assert len(changes["W5"]) == len(changes["Wc"]) == 8 and len(changes["W6"]) == 9
    g = list(grid)
    w0_copy = g[list(grid.values()).index(w0)]
    want = {"S_GO": g + changes["W5"], "S_ck": [x for x in g if x != w0_copy] + changes["W5"] + changes["Wc"],
            "S_OOb": g + changes["W5"] + changes["W6"], "S_gl1": g}
    for name, order in want.items():
        assert [w["id"] for w in D.set_of(built["rec"], name)["payload"]["value"]["worlds"]] == order, name
    for f1, gid in EXP["set"]["grid_copies"].items():
        assert S[f1]["payload"]["content_digest"] == S[gid]["payload"]["content_digest"]
    assert w0_copy == EXP["set"]["grid_copies"]["W0"]


# ------------------------------------------------------------------------------------------------ the record

def test_record_counts_and_reload(built):
    rec = built["rec"]
    r = EXP["record"]
    set_src = next(e for e in rec.of_kind("source") if e["payload"]["file"].endswith("set_m6b.l2"))
    set_stmts = [e for e in rec.of_kind("statement") if e["payload"].get("source") == set_src["digest"]]
    assert len(set_stmts) == r["set_statements"]
    assert all(e["writer"] == D.W_SET for e in set_stmts)
    assert len(rec.of_kind("refusal")) == r["set_refusals"]
    assert len(rec.inputs("set_searched")) == r["set_inputs"]
    assert len(rec.inputs("stated_worlds")) == r["stated_worlds_inputs"]
    assert len(rec.of_kind("runner_cell")) == r["runner_cells"]
    assert len(rec.of_kind("check")) == r["checks"] and len(rec.of_kind("compile")) == r["compiles"]
    assert len(rec.inputs("separation_bits")) == r["bits_inputs"]
    assert len(rec.of_kind("search")) == r["search_events"]
    assert len(rec.of_kind("admission")) == r["admissions"]
    assert len(rec.inputs("account_block")) == FR["record"]["account_block_inputs"]
    blocks = {e["payload"]["value"]["account"]: e for e in rec.inputs("account_block")}
    for acc, src in FR["account_blocks"].items():
        assert rec.get(blocks[acc]["payload"]["value"]["source"])["payload"]["file"].endswith(src)
    read = [r_ for e in rec.of_kind("search") for r_ in e["reads"] if rec.get(r_)["kind"] == "source"]
    assert len(read) == FR["record"]["sources_read_by_searches"]
    Record.load(rec.path)


def test_sets_and_stated_worlds_filed_before_any_cell(built):
    rec = built["rec"]
    first_cell = min(e["seq"] for e in rec.events if e["kind"] in ("runner_cell", "compile", "check"))
    for e in rec.inputs("set_searched") + rec.inputs("stated_worlds"):
        assert e["seq"] < first_cell
    S = {e["digest"]: e["payload"]["id"] for e in rec.of_kind("statement")}
    for name, exp in EXP["stated_worlds"].items():
        v = D.stated_of(rec, name)["payload"]["value"]
        assert (v["pair"], v["side"]) == (exp["pair"], exp["side"])
        # the list's name, or the name followed by a gloss the driver adds in brackets
        assert v["list"] == exp["list"] or v["list"].startswith(exp["list"] + " ("), (name, v["list"])
        assert [S[w["statement"]] for w in v["worlds"]] == exp["worlds"]
        assert [S[w["statement"]] for w in v["left_out"]] == exp["left_out"]
        assert v["left_out_known_to_separate"] == bool(exp["left_out"])
    for name, order in EXP["set"]["orders"].items():
        v = D.set_of(rec, name)["payload"]["value"]
        assert [S[w["statement"]] for w in v["worlds"]] == order and v["swept"] is True


def test_cells_read_their_sets(built):
    rec = built["rec"]
    sets = {e["digest"]: set(w["id"] for w in e["payload"]["value"]["worlds"]) for e in rec.inputs("set_searched")}
    names = {e["digest"]: e["payload"]["value"]["name"] for e in rec.inputs("set_searched")}
    for c in rec.of_kind("runner_cell"):
        read = {names[r] for r in c["reads"] if r in sets}
        want = {n for n in D.CELL_SETS[c["payload"]["account"]] if c["payload"]["world"] in sets[D.set_of(rec, n)["digest"]]}
        assert read == want, (c["payload"]["account"], c["payload"]["world"])
    ck = D.set_of(rec, "S_ck")["digest"]
    for c in rec.of_kind("check"):
        job = c["payload"]["label"]["job"]
        assert (ck in c["reads"]) == (job in sets[ck]), job


def test_checker_route_records_the_judgment(built):
    rec = built["rec"]
    jd = rec.inputs("restatement_judgment")[0]["digest"]
    for c in rec.of_kind("check"):
        comp = derive.compile_of(rec, c)
        assert jd in comp["reads"]
        if c["payload"]["label"]["run"] == "strengthened_v2_assigned":
            j = c["payload"]["judgment"]
            assert j["judgment"] == "no_component_restates" and j["script_stated"] is True
            assert comp["payload"]["spec"]["candidate"]["restatement_judgment"][0]["judgment"] == "no_component_restates"
        else:
            assert c["payload"]["judgment"] is None


# ------------------------------------------------------------------------------------------------ verdicts

def test_f1_runner_verdicts(built):
    t = built["table"]
    for acc, ws in EXP["f1_runner"].items():
        for w, verdicts in ws.items():
            got = [c["verdict"] for c in sorted((c for c in t if c["account"] == acc and c["world"] == w),
                                                key=lambda c: built["rec"].get(c["event"])["payload"]["args"]["claim_index"])]
            assert got == verdicts, (acc, w)
    for f1, g in EXP["set"]["grid_copies"].items():
        for acc in ("G", "O", "Ob", "Gl", "Gh"):
            a = sorted((c["claim"], c["verdict"]) for c in t if c["account"] == acc and c["world"] == f1)
            b = sorted((c["claim"], c["verdict"]) for c in t if c["account"] == acc and c["world"] == g)
            assert a == b, (acc, f1, g)


def test_runner_verdicts_over_the_sets(built):
    """9.1 and 9.4's runner values (the expected file's `runner`), asserted (fix round 1, ruling 4)."""
    rec, t, e = built["rec"], built["table"], EXP["runner"]

    def order(name):
        return [w["id"] for w in D.set_of(rec, name)["payload"]["value"]["worlds"]]

    def by_index(acc, w):
        return [c["verdict"] for c in sorted((c for c in t if c["account"] == acc and c["world"] == w),
                                             key=lambda c: rec.get(c["event"])["payload"]["args"]["claim_index"])]

    for w in order("S_GO"):
        assert by_index("G", w) == e["G_on_S_GO"], w
    o = [by_index("O", w) for w in order("S_GO")]
    assert all(len(v) == 1 for v in o)
    assert {k: sum(v == [k] for v in o) for k in e["O_on_S_GO"]} == e["O_on_S_GO"] and len(o) == sum(e["O_on_S_GO"].values())
    pairs = [(by_index("O", w), by_index("Ob", w)) for w in order("S_OOb")]
    assert all(a == b and len(a) == 1 for a, b in pairs)
    assert {k: sum(a == [k] for a, _ in pairs) for k in e["O_Ob_on_S_OOb"]} == e["O_Ob_on_S_OOb"]
    assert len(pairs) == sum(e["O_Ob_on_S_OOb"].values())
    grid = order("S_gl1")
    assert all(by_index("Gl", w) == [e["Gl_on_grid"]] for w in grid)
    assert all(by_index("Gh", w) == [e["Gh_on_grid"]] for w in grid)
    errs = [rec.get(c["event"])["payload"]["max_error"] for c in t if c["account"] == "Gl" and c["world"] in set(grid)]
    assert len(errs) == len(grid) and max(errs) == e["Gl_max_error_on_grid"]


def test_x9(built):
    t = built["table"]
    for acc, ws in EXP["x9"].items():
        for w, v in ws.items():
            assert [c["verdict"] for c in t if c["account"] == acc and c["world"] == w] == [v]


def test_ties(built):
    ties = built["report"]["ties"]
    for name, by in EXP["ties"].items():
        for key, exp in by.items():
            got = ties[name]["by"][key]
            assert {k: got[k] for k in exp} == exp, (name, key)


def test_checker_controls_one_edit(built):
    idx = built["index"]
    for conf, ws in EXP["controls"].items():
        for w, st in ws.items():
            assert {a: SEP.checker_verdict(idx[(w, conf)][a]) for a in st} == st, (conf, w)
    copies = {"W1": "g074", "W2": "g242", "W3": "g080", "W4": "g076"}
    for conf in CONFS:
        for w, g in copies.items():
            for a in ("Gu", "O_anch"):
                assert SEP.checker_verdict(idx[(w, conf)][a]) == SEP.checker_verdict(idx[(g, conf)][a])


def test_checker_statuses_that_are_not_verdicts():
    """A checker cell whose status is not a verdict gives no verdict and a bit False (fix round 1, ruling 4)."""
    for name, want in FR["checker_statuses"].items():
        first, _, then = name.partition(" then ")
        cell = {"result": {"status": first}, "rerun": {"status": then} if then else None}
        assert SEP.checker_verdict(cell) == want, name
        assert SEP.bit(SEP.checker_verdict(cell), "certified") is (want == "refuted")
    cells = {w: {"result": {"status": s}, "rerun": None} for w, s in (("a", "certified"), ("b", "unsettled"), ("c", "error"))}
    vs = {w: (SEP.checker_verdict(c), "refuted") for w, c in cells.items()}
    cl = SEP.classes(vs, list(cells))
    assert cl["differ"] == ["a"] and cl["no_verdict"] == ["b", "c"]


def test_refused_search_on_the_full_list(built):
    idx = built["index"]
    exp = EXP["refused_search"]
    vs = D.checker_verdicts(idx, exp["pair"], D.CK_JOBS, CONFS[0])
    t = SEP.tie(vs, D.CK_JOBS)
    assert t["tie"] == exp["tie"] and t["separating"] == exp["separating"]
    with pytest.raises(D.RefusedSearch):
        D.searchable(t, control=False)


# ------------------------------------------------------------------------------------------------ the searches

def _counts(classes: dict) -> dict:
    return {"differ": len(classes["differ"]), "same": {k: len(v) for k, v in classes["same"].items()},
            "no_verdict": len(classes["no_verdict"])}


@pytest.mark.parametrize("sid", ["R1", "R2", "R3", "R4"])
def test_runner_searches(built, sid):
    row = built["report"]["searches"][sid]
    exp = EXP["searches"][sid]
    assert row["pair"] == exp["pair"] and row["set"]["name"] == exp["set"]
    assert row["found"] == exp["found"] and row["first"] == exp["first"]
    assert _counts(row["classes"]) == exp["classes"]
    assert row["outcome"] == exp["outcome"]
    assert row["background"]["kinds"] == exp["background"]
    assert row["control"] == exp["control"] and row["set"]["swept"] is True
    assert row["set"]["size"] == EXP["set"]["sizes"][exp["set"]]
    assert row["fixed_before_run"] == FR["fixed_before_run"][sid]
    if "added" in exp:
        assert all(v == exp["added"] for v in row["found_adding"].values()) and row["found_within"] == []
        assert row["outside_language"] == exp["outside_language"]
    if row["outcome"] == "none_found_in_set":
        assert "(3) and (4) open" in row["says"]


@pytest.mark.parametrize("conf", CONFS)
def test_checker_searches(built, conf):
    sid = SEARCH_OF_CONF[conf]
    row = built["report"]["searches"][sid]
    exp, ck = EXP["searches"][sid], EXP["checker"][conf]
    assert row["configuration"] == conf == exp["configuration"]
    assert row["pair"] == exp["pair"] and row["set"]["name"] == exp["set"]
    assert row["found"] == ck["found"] and len(row["found"]) == exp["found_count"] and row["first"] == exp["first"]
    assert row["first"] == ck["first"]
    assert _counts(row["classes"]) == exp["classes"]
    assert row["classes"]["same"]["certified"] == ck["same_certified"]
    assert row["classes"]["same"]["refuted"] == ck["same_refuted"]
    assert row["classes"]["no_verdict"] == ck["no_verdict"]
    assert row["outcome"] == exp["outcome"] and row["background"]["components"] == exp["background"]
    assert row["control"] == exp["control"]
    assert row["fixed_before_run"] == FR["fixed_before_run"][sid]
    assert row["found_within"] == row["found"]
    assert row["refutations"] == ck["refutations"]
    fo = EXP["checker_found_O_anch"]
    at_own = 0
    for w in row["found"]:
        r = row["refutations"][w]
        assert set(r) == {"O_anch"}
        assert (r["O_anch"]["kind"], r["O_anch"]["pair"]) == (fo["kind"], "e" + w)
        at_own += 1
    assert at_own == fo["at_own_edit"]
    nc = {w: r["O_anch"]["nc_failed_clause"] for w, r in row["refutations"].items() if w in row["found"]
          and r["O_anch"]["nc_failed_clause"]}
    assert nc == EXP["checker_found_with_nc"][conf]


def test_found_O_anch_direction(built):
    """Read through the re-run, as every other checker reading is: a first call that timed out has no
    counterexample (fix round 1; the failure of a combined run)."""
    idx = built["index"]
    for conf in CONFS:
        for w in built["report"]["searches"][SEARCH_OF_CONF[conf]]["found"]:
            c = idx[(w, conf)]["O_anch"]
            ce = effective(c["result"], c.get("rerun"))["counterexample"]
            assert ce["direction"] == EXP["checker_found_O_anch"]["direction"], (w, conf, RT.read_through_rerun(c))
    for x in built["report"]["read_through_rerun"]:
        assert x["status"] == SEP.checker_verdict(idx[(x["world"], x["configuration"])][x["variant"]])


def test_not_searched(built):
    assert built["report"]["not_searched"] == EXP["not_searched"]
    assert "R5" not in built["report"]["searches"]


def test_gl_gh_by_language(built):
    g = built["report"]["gl_gh"]["by_language"]
    e = EXP["gl_gh"]
    assert {k: g["L2"][k] for k in e["L2"]} == e["L2"]
    assert (g["L3"]["stated"], g["L3"]["tie"], g["L3"]["separating"]) == (e["L3"]["stated"], e["L3"]["tie"], e["L3"]["separating"])
    for w in e["L3"]["separating"]:
        assert g["L3"]["kinds_added"][w] == e["L3"]["kinds_added"]
        assert g["L3"]["outside_L2"][w] == e["L3"]["outside_L2"]
    assert built["report"]["gl_gh"]["asserted"] is None


def test_notice_says_what_the_test_does_not_show(built):
    n = built["report"]["notice"]
    for x in FR["notice_says"]:
        assert any(x in line for line in n), x
    code = {e["payload"]["code"]["sha256"] for e in built["rec"].of_kind("search")}
    assert len(code) == 1
    sha = code.pop()
    assert any(sha in line for line in n)


def test_kinds():
    rec_free = {"W0": "brought_in/x008/statements.l1", "W2": "brought_in/x008/statements.l1",
                "B1": "brought_in/x008/statements.l1", "L0": "m4/x009.l3"}
    for w, f in rec_free.items():
        b = next(b for b in L4.parse(open(os.path.join(FIX, f)).read()) if b.id == w)
        assert sorted(K.kinds(L4._plain(L4._content(b)))) == EXP["kinds"][w]
    assert sorted(K.L2) == EXP["kinds"]["L2_language"] and sorted(K.L3_ADDS) == EXP["kinds"]["L3_adds"]


# ------------------------------------------------------------------------------------------------ found worlds (section 7)

def test_found_worlds_filed_by_the_search(built):
    rec = built["rec"]
    sevs = {e["payload"]["search"]: e for e in rec.of_kind("search")}
    total = 0
    for sid, n in EXP["record"]["found_statements"].items():
        sev = sevs[sid]
        filed = [e for e in rec.of_kind("statement") if e["payload"].get("found_by") == sev["digest"]]
        assert len(filed) == n == len(sev["payload"]["found"])
        for e, f in zip(filed, sev["payload"]["found"]):
            assert e["writer"] == D.W_SEARCH(sid) and e["reads"] == [sev["digest"], f["statement"]]
            assert e["payload"]["content_digest"] == rec.get(f["statement"])["payload"]["content_digest"]
            assert f["admission"] is None
            st = derive.world_status(rec, e["payload"]["content_digest"])
            assert st["admitted"] is False and st["conjecture"] is True
        total += n
    assert total == EXP["record"]["found_total"]


# ------------------------------------------------------------------------------------------------ the guard (ruling 1)

def test_every_filed_sweep_ran_in_the_guarded_process(built):
    rec, g = built["rec"], FR["guard"]
    for sev in rec.of_kind("search"):
        p = sev["payload"]
        assert p["guard"]["process"] == g["process"] and p["guard"]["sha256"] == hashlib.sha256(open(D.GUARD, "rb").read()).hexdigest()
        assert p["guard"]["returncode"] == 0 and p["guard"]["flags"] == "-I -B"
        assert p["guard"]["events"] and all(st == "ok" and ev in g["allowed_events"] for st, ev in p["guard"]["events"])
        assert p["code"]["sha256"] == hashlib.sha256(open(D.SEARCH_PY, "rb").read()).hexdigest()
        res = built["searches"][p["search"]]["sweep"]
        assert [f["position"] for f in p["found"]] == res["found"] and p["handed"] == res["handed"]
        assert built["searches"][p["search"]]["guard"]["result"] == res


GUARD_CASES = [(f, sid) for f in FR["guard"]["controls"] for sid in ("R1", "R2", "C1", "C2", "R3", "R4")]


@pytest.mark.parametrize("ctl,sid", GUARD_CASES)
def test_guard_controls_are_stopped(built, ctl, sid):
    """Each route tried against the guard, on each filed search's own bits: stopped (exit 97, no result) at the
    expected event, but where the control behaves on that input (the reviewer's search on R1's and R2's 251)."""
    exp = FR["guard"]["controls"][ctl]
    bits = built["searches"][sid]["bits"]["payload"]["value"]["bits"]
    r = D.guarded_run(list(range(len(bits))), bits, search_path=os.path.join(D.GUARD_CONTROLS, ctl))
    if sid in exp["runs_through"]:
        assert r["returncode"] == 0 and r["stopped"] is None and r["result"] == built["searches"][sid]["sweep"]
    else:
        assert r["returncode"] == FR["guard"]["stopped_exit"] and r["result"] is None, r["stderr"]
        assert r["stopped"] == exp["stopped_at"], r["stderr"]


# ------------------------------------------------------------------------------------------------ N1 to N6 (section 6.5)

def test_n1_static_check_of_the_search():
    assert D.static_check(open(D.SEARCH_PY).read()) == []


def test_n6_negative_controls_of_n1():
    bad = {
        "import json": "import json\n",
        "from os import path": "from os import path\n",
        "__globals__": "def f(x):\n    return x.__globals__\n",
        "__builtins__": "def f(p):\n    return __builtins__['open'](p)\n",
        "__loader__": "def f():\n    return __loader__.get_data(__file__)\n",
        "string": "def f(b):\n    return b['open']\n",
        "private attribute": "def f(x):\n    return x._secret\n",
        "private name": "def _f():\n    return 1\n",
        "frame walk": "def f():\n    g = (i for i in ())\n    return g.gi_frame.f_back.f_locals\n",
    }
    for what, code in bad.items():
        assert D.static_check(code), what
    for name in D.N1_BANNED:              # every listed name has a control, as a name, an attribute and a string
        assert D.static_check(f"def f(x):\n    return x.{name}\n"), name
        if name.isidentifier():
            assert D.static_check(f"def f():\n    return {name}\n"), name
        assert D.static_check(f"def f(b):\n    return b[{name!r}]\n"), name
    assert D.static_check(open(os.path.join(D.GUARD_CONTROLS, "search_frames.py")).read())


def test_n3_what_the_search_is_handed(built):
    for sid, s in built["searches"].items():
        positions, bits = s["handed_args"]
        assert bits == s["bits"]["payload"]["value"]["bits"] and all(type(b) is bool for b in bits)
        assert positions == list(range(len(bits)))
        assert s["search"]["payload"]["handed"] == [[p, bits[p]] for p in positions]
    for bad in ({0: 1}, {"g001": True}, {True: True}, {0: "True"}):
        with pytest.raises(TypeError):
            Differ(bad)
    with pytest.raises(KeyError):
        Differ({0: True})(1)
    calls = []

    class Counting(Differ):
        __slots__ = ("calls",)

        def __call__(self, position):
            calls.append(position)
            return super().__call__(position)

    bits = built["searches"]["R1"]["bits"]["payload"]["value"]["bits"]
    pos = list(range(len(bits)))
    res = sweep(pos, Counting({p: bits[p] for p in pos}))
    assert calls == pos and res == built["searches"]["R1"]["sweep"]


def test_n4_the_bit_is_blind_to_which_account_holds(built):
    swap = {"holds": "fails", "fails": "holds", "certified": "refuted", "refuted": "certified"}
    t = built["table"]
    swapped = [dict(c, verdict=swap.get(c["verdict"], c["verdict"])) for c in t]
    rec = built["rec"]
    for s in D.SEARCHES:
        order = [w["id"] for w in D.set_of(rec, s["set"])["payload"]["value"]["worlds"]]
        if s["side"] == "runner":
            a = D.runner_verdicts(rec, t, s["pair"], order, s["reading"], s["claims"])
            b = D.runner_verdicts(rec, swapped, s["pair"], order, s["reading"], s["claims"])
            c = D.runner_verdicts(rec, t, s["pair"][::-1], order, s["reading"], s["claims"])
        else:
            a = D.checker_verdicts(built["index"], s["pair"], order, s["configuration"])
            b = {w: tuple(None if v is None else swap[v] for v in a[w]) for w in order}
            c = {w: a[w][::-1] for w in order}
        bits = [SEP.bit(*a[w]) for w in order]
        assert bits == [SEP.bit(*b[w]) for w in order] == [SEP.bit(*c[w]) for w in order]
        assert sweep(list(range(len(order))), Differ(dict(enumerate(bits)))) == built["searches"][s["id"]]["sweep"]


def _claims_of(table: list[dict], acc: str) -> set[str]:
    return {c["claim"] for c in table if c["account"] == acc}


def test_n5_the_bits_from_the_cells_they_read(built):
    """The bits recomputed from the cells the bits input reads and from nothing else; those cells are exactly the
    set's worlds for the pair, the claims named and, on the checker, the configuration named (ruling 3)."""
    rec = built["rec"]
    for sev in rec.of_kind("search"):
        p = sev["payload"]
        s = next(x for x in D.SEARCHES if x["id"] == p["search"])
        bits_ev = rec.get(p["bits"])
        v = bits_ev["payload"]["value"]
        assert bits_ev["reads"][0] == p["set"] and v["set"] == p["set"]
        assert (v["pair"], v["side"], v["claims"], v["reading"], v["configuration"]) == (
            s["pair"], s["side"], s.get("claims"), s.get("reading"), s.get("configuration"))
        order = [w["id"] for w in rec.get(p["set"])["payload"]["value"]["worlds"]]
        cells = [rec.get(r) for r in bits_ev["reads"][1:]]
        if s["side"] == "runner":
            assert all(c["kind"] == "runner_cell" for c in cells)
            own = RT.runner_cells_of(rec, cells)
            keys = {a: D.claim_keys(rec, a, s["claims"]) for a in s["pair"]}
            want = {(a, w, k) for w in order for a in s["pair"]
                    for k in (keys[a] if keys[a] is not None else _claims_of(built["table"], a))}
            assert sorted((c["account"], c["world"], c["claim"]) for c in own) == sorted(want)
            vs = {w: tuple(SEP.runner_verdict(own, a, w, s["reading"], keys[a]) for a in s["pair"]) for w in order}
        else:
            assert all(c["kind"] == "check" for c in cells)
            got, vs = [], {}
            by_js: dict[str, list] = {}
            for c in cells:
                by_js.setdefault(derive.job_set_of(rec, c)["digest"], []).append(c)
            for d, cs in by_js.items():
                own, meta = RT.checker_cells_of_checks(rec, cs, "n5", d)
                assert meta["configuration"] == s["configuration"]
                for c in own:
                    got.append((c["variant"], c["job"]))
                w = own[0]["job"]
                vs[w] = tuple(SEP.checker_verdict(next(c for c in own if c["variant"] == a)) for a in s["pair"])
            assert sorted(got) == sorted((a, w) for w in order for a in s["pair"])
        assert v["bits"] == [SEP.bit(*vs[w]) for w in order]
        assert p["handed"] == [[i, b] for i, b in enumerate(v["bits"])]


def test_n5_the_record_says_what_the_search_read(built):
    rec = built["rec"]
    for sev in rec.of_kind("search"):
        p = sev["payload"]
        s = next(x for x in D.SEARCHES if x["id"] == p["search"])
        assert sev["writer"]["as"] == "search"
        accs = [e["digest"] for e in D.account_events(rec, s["pair"])]
        assert sev["reads"] == [p["bits"], p["set"], *accs]
        named = []
        for d in accs:
            e = rec.get(d)
            named.append(f"account_block {e['payload']['value']['account']}" if e["kind"] == "input"
                         else f"statement {e['payload']['id']}")
        assert named == FR["search_reads"][p["search"]]


# ------------------------------------------------------------------------------------------------ the record's rules (ruling 2)

M = {"name": "a model", "as": "model"}
SCRIPT = D.W_BITS
TAG = "inside_beta"


def _small(tmp_path) -> tuple[Record, dict]:
    """A small record with two world statements, three account statements, a source holding an account block, a
    variant input, two sets, a cell on each world, bits over the first set and two account blocks.

    The ground is written by the raw writer (the 15 specification, ruling A1): its cells hold no args, account or
    world and read no runner input and no account (G1, C3.runner, C3.account), and its two account_block inputs, a
    script's, are filed after the first cell (O2); test_small_ground_breaks_what_it_says asserts it. The tests below
    append only the events under test with `Record.append`, and expect record.py's search rules (reported by schema
    1 as S1, C6 and P2) to refuse the probes and to accept the searches as their rule states."""
    r = Record(str(tmp_path / "small.jsonl"))
    x: dict = {}

    def stmt(i, kind, content):
        return raw_append(r, "statement", M, {"text": i, "language": "L2", "parser": {}, "id": i, "name": None,
                                         "block_kind": kind, "content": content,
                                         "content_digest": statement_digest(kind, content)}, boundary=TAG)

    x["w1"], x["w2"] = stmt("w1", "world", {"a": 1}), stmt("w2", "world", {"a": 2})
    x["a1"], x["a2"], x["a3"] = (stmt(i, "account", {"id": i}) for i in ("A1", "A2", "A3"))
    text = "world w0\n  a 1\nend\naccount G gene\n  kind x\nend\naccount O org\n  kind y\nend\n"
    x["src"] = raw_append(r, "source", M, {"file": "s", "text": text, "sha256": hashlib.sha256(text.encode()).hexdigest(),
                                      "language": "L1"}, boundary=TAG)
    x["var"] = raw_append(r, "input", M, input_payload("variant", {"table": {"w1": "holds"}}), boundary=TAG)

    def setin(ws):
        return raw_append(r, "input", M, input_payload("set_searched", {"worlds": [{"id": w["payload"]["id"], "statement": w["digest"]} for w in ws]}),
                        reads=[w["digest"] for w in ws], boundary=TAG)

    x["set1"], x["set2"] = setin([x["w1"]]), setin([x["w2"]])
    x["cell1"] = raw_append(r, "runner_cell", {"name": "r", "as": "runner"}, {"verdict": "holds", "runner": {}, "runner_part": {}},
                          reads=[x["w1"]["digest"]])
    x["cell2"] = raw_append(r, "runner_cell", {"name": "r", "as": "runner"}, {"verdict": "holds", "runner": {}, "runner_part": {}},
                          reads=[x["w2"]["digest"]])
    x["bits1"] = raw_append(r, "input", SCRIPT, input_payload("separation_bits", {"set": x["set1"]["digest"], "bits": [True]}),
                          reads=[x["set1"]["digest"], x["cell1"]["digest"]])
    x["bG"] = raw_append(r, "input", SCRIPT, input_payload("account_block", {"account": "G", "source": x["src"]["digest"],
                       "language": "L1", "text": "account G gene\n  kind x\nend"}), reads=[x["src"]["digest"]])
    x["bO"] = raw_append(r, "input", SCRIPT, input_payload("account_block", {"account": "O", "source": x["src"]["digest"],
                       "language": "L1", "text": "account O org\n  kind y\nend"}), reads=[x["src"]["digest"]])
    return r, x


def _payload(x, accs, **over) -> dict:
    p = {"search": "t", "pair": [{"name": "a", "event": accs[0]["digest"]}, {"name": "b", "event": accs[1]["digest"]}],
         "set": x["set1"]["digest"], "bits": x["bits1"]["digest"], "swept": True, "handed": [[0, True]],
         "found": [{"position": 0, "world": "w1", "statement": x["w1"]["digest"], "admission": None}]}
    p.update(over)
    return p


def test_small_ground_breaks_what_it_says(tmp_path):
    """Ruling A1 of the reading and 2.2 of the review: what the checker reports on the raw ground, by property and
    tag."""
    from fable_constructor import logcheck as LC
    r, _ = _small(tmp_path)
    got = {(b["property"], b["tag"]) for b in LC.check_log(r.path)["breaks"]}
    assert got == {("G1", "runner_cell"), ("C3.runner", "runner_cell"), ("C3.account", "runner_cell"),
                   ("O2", "input:account_block")}


def test_the_record_accepts_a_search_as_its_rule_states(tmp_path):
    r, x = _small(tmp_path)
    w = D.W_SEARCH("t")
    for accs in ((x["a1"], x["a2"]), (x["bG"], x["bO"])):
        sev = r.append("search", w, _payload(x, accs), reads=[x["bits1"]["digest"], x["set1"]["digest"],
                                                               *[a["digest"] for a in accs]])
    p = dict(x["w1"]["payload"], found_by=sev["digest"])
    r.append("statement", w, p, reads=[sev["digest"], x["w1"]["digest"]])
    Record.load(r.path)


def test_the_record_refuses_what_the_review_found_accepted(tmp_path):
    """The review's ten events (1.2) and the controls ruling 4 asks for, each refused (expected_m6b.json,
    fix_round_1.record_controls)."""
    r, x = _small(tmp_path)
    w = D.W_SEARCH("t")
    d = {k: v["digest"] for k, v in x.items()}
    std = [d["bits1"], d["set1"]]

    def search(accs, reads=None, **over):
        return lambda: r.append("search", w, _payload(x, accs, **over),
                                reads=reads if reads is not None else std + [a["digest"] for a in accs])

    tried = {
        "probe 1: a search reading a source": search((x["a1"], x["src"])),
        "probe 2: a search reading a variant input": search((x["a1"], x["var"])),
        "probe 3: a search reading one set and bits taken over another":
            search((x["a1"], x["a2"]), reads=[d["bits1"], d["set2"], d["a1"], d["a2"]], set=d["set2"]),
        "probe 4: bits filed by a model, reading no cell, more bits than worlds": None,
        "probe 5: bits reading a cell on a world outside the set":
            lambda: r.append("input", SCRIPT, input_payload("separation_bits", {"bits": [True]}),
                             reads=[d["set1"], d["cell2"]]),
        "probe 6a: a search payload naming another set": search((x["a1"], x["a2"]), set=d["set2"]),
        "probe 6b: a search payload naming other bits": search((x["a1"], x["a2"]), bits=d["cell1"]),
        "probe 6c: handed disagreeing with the bits": search((x["a1"], x["a2"]), handed=[[0, False]]),
        "probe 6d: a found world not in the set": search((x["a1"], x["a2"]), found=[
            {"position": 0, "world": "w2", "statement": d["w2"], "admission": None}]),
        "probe 6e: a found world at a position whose bit is False": None,
        "probe 6f: a found world admitted": search((x["a1"], x["a2"]), found=[
            {"position": 0, "world": "w1", "statement": d["w1"], "admission": "admitted"}]),
        "probe 7: a search reading more than two accounts":
            search((x["a1"], x["a2"]), reads=std + [d["a1"], d["a2"], d["a3"]]),
        "probe 8: a set naming an account statement as a world":
            lambda: r.append("input", M, input_payload("set_searched", {"worlds": [{"id": "A1", "statement": d["a1"]}]}),
                             reads=[d["a1"]], boundary=TAG),
        "probe 9: a statement by a search reading no search event":
            lambda: r.append("statement", w, dict(x["w1"]["payload"], found_by="nothing"), reads=[d["w1"]]),
        "probe 10: a set whose value is a list":
            lambda: r.append("input", M, input_payload("set_searched", [d["w1"]]), reads=[d["w1"]], boundary=TAG),
        "a stated_worlds input that does not read a world it names":
            lambda: r.append("input", M, input_payload("stated_worlds", {"worlds": [{"id": "w1", "statement": d["w1"]}],
                             "left_out": [{"id": "w2", "statement": d["w2"]}]}), reads=[d["w1"]], boundary=TAG),
        "a stated_worlds input naming a non-world statement":
            lambda: r.append("input", M, input_payload("stated_worlds", {"worlds": [{"id": "A1", "statement": d["a1"]}]}),
                             reads=[d["a1"]], boundary=TAG),
        "a search with no set input": search((x["a1"], x["a2"]), reads=[d["bits1"], d["a1"], d["a2"]]),
        "an account_block whose text is not in its source":
            lambda: r.append("input", SCRIPT, input_payload("account_block", {"account": "G", "source": d["src"],
                             "language": "L1", "text": "account G gene\n  kind z\nend"}), reads=[d["src"]]),
        "an account_block naming another account":
            lambda: r.append("input", SCRIPT, input_payload("account_block", {"account": "O", "source": d["src"],
                             "language": "L1", "text": "account G gene\n  kind x\nend"}), reads=[d["src"]]),
    }
    assert list(tried) == FR["record_controls"]
    for name, f in tried.items():
        if f is None:
            continue
        with pytest.raises(RecordError):
            f()
    # probe 4, each fault alone: filed by a model; reading no cell; more bits than worlds
    for writer, reads, bits in ((M, [d["set1"], d["cell1"]], [True]), (SCRIPT, [d["set1"]], [True]),
                                (SCRIPT, [d["set1"], d["cell1"]], [True, False, True])):
        with pytest.raises(RecordError):
            r.append("input", writer, input_payload("separation_bits", {"bits": bits}), reads=reads,
                     boundary=TAG if writer is M else None)
    # probe 6e: bits [False] over set1, and a search that says it found position 0
    b0 = r.append("input", SCRIPT, input_payload("separation_bits", {"bits": [False]}), reads=[d["set1"], d["cell1"]])
    with pytest.raises(RecordError):
        r.append("search", w, _payload(x, (x["a1"], x["a2"]), bits=b0["digest"], handed=[[0, False]]),
                 reads=[b0["digest"], d["set1"], d["a1"], d["a2"]])
    # a statement written by a search, reading its search but a world it did not find
    sev = r.append("search", w, _payload(x, (x["a1"], x["a2"])), reads=std + [d["a1"], d["a2"]])
    with pytest.raises(RecordError):
        r.append("statement", w, dict(x["w2"]["payload"], found_by=sev["digest"]), reads=[sev["digest"], d["w2"]])
    Record.load(r.path)


# ------------------------------------------------------------------------------------------------ replay

def test_replay_of_statements_and_runner_cells(built):
    rev = D.run_replay(built["rec"])
    p = rev["payload"]
    # the 15 specification, R1 and R4, and 1.10 of the review: the record built here holds the checker route's
    # compiles and checks (build_record with checks), which M6b's replay leaves out as M6's does, saying why; it is
    # then not a replay
    assert built["rec"].of_kind("compile") and built["rec"].of_kind("check")
    kinds = p["left_out"]["kinds"]
    assert set(kinds) == {"compiles", "checks"} and all(kinds.values()), kinds
    assert p["is_replay"] is False
    assert set(p["summary"]) == {"same"}, p["summary"]
    assert len(p["runner_cells"]) == EXP["record"]["runner_cells"]


def test_record_conforms_to_record_schema_1(built) -> None:
    """The 15 specification, 7.1: after the searches and the replay filed above."""
    assert_conforms(built["rec"].path, "M6b (test_m6b: m6b_driver.build_record, run_searches, run_replay)")
