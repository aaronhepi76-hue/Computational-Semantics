"""M6b of the constructor bridge: a search for a world that separates two accounts
(semantics/spec/06_constructor_bridge/10_m6b_separating_world_search_specification.md, "the M6b specification").

Every asserted value is read from tests/fable_constructor/fixtures/m6b/expected_m6b.json, filed before any M6b code
ran. The record is built once for the module (about ten minutes, nearly all of it the 1060 checker calls).

Writer: the M6b build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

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

from fable_constructor import derive, separation as SEP  # noqa: E402
from fable_constructor.record import Record, RecordError, input_payload, statement_digest  # noqa: E402
from fable_constructor.search import Differ, sweep  # noqa: E402

EXP = D.expected()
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
        refused = {b.id: [r.code for r in b.refusals] for b in bs if b.refusals}
        assert refused == {k: [v] for k, v in EXP["set"]["refused"].items()}
        fams = P._plain(P._content(next(b for b in bs if b.id == "P6b")))["families"]
        assert fams == EXP["set"]["orders"]
    assert {k: len(v) for k, v in EXP["set"]["orders"].items()} == EXP["set"]["sizes"]
    assert make_set.sets()["S_GO"] == EXP["set"]["orders"]["S_GO"]


def test_grid_copies_of_f1_worlds(built):
    S = {e["payload"]["id"]: e for e in built["rec"].of_kind("statement") if "found_by" not in e["payload"]}
    for f1, g in EXP["set"]["grid_copies"].items():
        assert S[f1]["payload"]["content_digest"] == S[g]["payload"]["content_digest"]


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


# ------------------------------------------------------------------------------------------------ verdicts on stated lists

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
    assert row["found"] == exp["found"] and row["first"] == exp["first"]
    assert _counts(row["classes"]) == exp["classes"]
    assert row["outcome"] == exp["outcome"]
    assert row["background"]["kinds"] == exp["background"]
    assert row["control"] == exp["control"] and row["set"]["swept"] is True
    assert row["set"]["size"] == EXP["set"]["sizes"][exp["set"]]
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
    assert row["configuration"] == conf
    assert row["found"] == ck["found"] and len(row["found"]) == exp["found_count"] and row["first"] == exp["first"]
    assert _counts(row["classes"]) == exp["classes"]
    assert row["classes"]["same"]["certified"] == ck["same_certified"]
    assert row["classes"]["same"]["refuted"] == ck["same_refuted"]
    assert row["classes"]["no_verdict"] == ck["no_verdict"]
    assert row["outcome"] == exp["outcome"] and row["background"]["components"] == exp["background"]
    assert row["found_within"] == row["found"]
    assert row["refutations"] == ck["refutations"]
    fo = EXP["checker_found_O_anch"]
    for w in row["found"]:
        r = row["refutations"][w]
        assert set(r) == {"O_anch"}
        assert (r["O_anch"]["kind"], r["O_anch"]["pair"]) == (fo["kind"], "e" + w)
    nc = {w: r["O_anch"]["nc_failed_clause"] for w, r in row["refutations"].items() if w in row["found"]
          and r["O_anch"]["nc_failed_clause"]}
    assert nc == EXP["checker_found_with_nc"][conf]


def test_found_O_anch_direction(built):
    idx = built["index"]
    for conf in CONFS:
        for w in built["report"]["searches"][SEARCH_OF_CONF[conf]]["found"]:
            ce = idx[(w, conf)]["O_anch"]["result"]["counterexample"]
            assert ce["direction"] == EXP["checker_found_O_anch"]["direction"]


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


def test_notice_says_ties_were_made_by_leaving_out(built):
    n = built["report"]["notice"]
    assert any("G and O" in x and "W2, W3, W4, W6" in x for x in n)
    assert any("Gu and O_anch" in x and "W2, W3, W4, Wt" in x for x in n)
    assert any("not by the search" in x for x in n)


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


# ------------------------------------------------------------------------------------------------ N1 to N6 (section 6.5)

def test_n1_static_check_of_the_search():
    assert D.static_check(open(D.SEARCH_PY).read()) == []


def test_n6_negative_controls_of_n1():
    bad = {
        "import json": "import json\n",
        "open": "def f(p):\n    return open(p)\n",
        "__globals__": "def f(x):\n    return x.__globals__\n",
        "__builtins__": "def f(p):\n    return __builtins__['open'](p)\n",
        "__loader__": "def f():\n    return __loader__.get_data(__file__)\n",
        "string": "def f(b):\n    return b['open']\n",
    }
    for what, code in bad.items():
        assert D.static_check(code), what


def test_n2_sweep_under_audit_hook(built, tmp_path):
    sev = next(e for e in built["rec"].of_kind("search") if e["payload"]["search"] == "R1")
    bits = built["rec"].get(sev["payload"]["bits"])["payload"]["value"]["bits"]
    pos = list(range(len(bits)))
    r = D.n2_run(pos, bits)
    assert r["returncode"] == 0, r["stderr"]
    out = json.loads(r["stdout"])
    assert out["result"] == built["searches"]["R1"]["sweep"]
    assert not [e for e in out["events"] if e.startswith(("open", "import", "os.", "exec", "compile"))]
    # negative control: a sweep that opens a file is refused
    bad = tmp_path / "bad_search.py"
    bad.write_text(open(D.SEARCH_PY).read().replace("    handed = []\n", "    handed = []\n    open(__file__).close()\n"))
    r = D.n2_run(pos, bits, search_path=str(bad))
    assert r["returncode"] == 3 and "open" in r["stderr"]


def test_n3_what_the_search_is_handed(built):
    rec = built["rec"]
    for sid, s in built["searches"].items():
        positions, differ = s["handed_args"]
        bits = s["bits"]["payload"]["value"]["bits"]
        assert positions == list(range(len(bits)))
        assert type(differ) is Differ and all(differ(p) is bits[p] for p in positions)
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
    del rec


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


def test_n5_the_record_says_what_the_search_read(built):
    rec = built["rec"]
    for sev in rec.of_kind("search"):
        p = sev["payload"]
        s = next(x for x in D.SEARCHES if x["id"] == p["search"])
        assert sev["writer"]["as"] == "search"
        accs = list(dict.fromkeys(e["digest"] for e in D.account_events(rec, s["pair"])))
        assert sev["reads"] == [p["bits"], p["set"], *accs]
        bits_ev = rec.get(p["bits"])
        bits = bits_ev["payload"]["value"]["bits"]
        assert p["handed"] == [[i, b] for i, b in enumerate(bits)]
        assert bits_ev["reads"][0] == p["set"]
        set_worlds = {w["id"] for w in rec.get(p["set"])["payload"]["value"]["worlds"]}
        cells = [rec.get(r) for r in bits_ev["reads"][1:]]
        for c in cells:
            w = c["payload"]["world"] if c["kind"] == "runner_cell" else c["payload"]["label"]["job"]
            assert w in set_worlds
        order = [w["id"] for w in rec.get(p["set"])["payload"]["value"]["worlds"]]
        vs = D.verdicts_for(rec, s, order, built["table"], built["index"])
        assert bits == [SEP.bit(*vs[w]) for w in order]


def test_the_record_refuses_a_search_that_reads_more(tmp_path):
    """Decision 2, on a small record of its own."""
    r = Record(str(tmp_path / "small.jsonl"))
    m = {"name": "a model", "as": "model"}
    st = r.append("statement", m, {"text": "t", "language": "L2", "parser": {}, "id": "w", "name": None,
                                   "block_kind": "world", "content": {"a": 1},
                                   "content_digest": statement_digest("world", {"a": 1})},
                  boundary="inside_beta")
    acc = r.append("source", m, {"file": "x", "text": "x", "sha256": hashlib.sha256(b"x").hexdigest(),
                                 "language": "L1"}, boundary="inside_beta")
    with pytest.raises(RecordError):     # a set that does not read the statement it names
        r.append("input", m, input_payload("set_searched", {"worlds": [{"id": "w", "statement": st["digest"]}]}),
                 boundary="inside_beta")
    setin = r.append("input", m, input_payload("set_searched", {"worlds": [{"id": "w", "statement": st["digest"]}]}),
                     reads=[st["digest"]], boundary="inside_beta")
    cell = r.append("runner_cell", {"name": "r", "as": "runner"}, {"verdict": "holds", "runner": {}, "runner_part": {}},
                    reads=[st["digest"]])
    with pytest.raises(RecordError):     # bits that read no set
        r.append("input", D.W_BITS, input_payload("separation_bits", {"bits": [True]}), reads=[cell["digest"]])
    bits = r.append("input", D.W_BITS, input_payload("separation_bits", {"bits": [True]}),
                    reads=[setin["digest"], cell["digest"]])
    w = D.W_SEARCH("t")
    with pytest.raises(RecordError):     # filed by a model
        r.append("search", m, {}, reads=[bits["digest"], setin["digest"], acc["digest"]], boundary="inside_beta")
    with pytest.raises(RecordError):     # reads a cell
        r.append("search", w, {}, reads=[bits["digest"], setin["digest"], acc["digest"], cell["digest"]])
    with pytest.raises(RecordError):     # reads no bits
        r.append("search", w, {}, reads=[setin["digest"], acc["digest"]])
    r.append("search", w, {}, reads=[bits["digest"], setin["digest"], acc["digest"]])


# ------------------------------------------------------------------------------------------------ replay

def test_replay_of_statements_and_runner_cells(built):
    rev = D.run_replay(built["rec"])
    p = rev["payload"]
    assert p["is_replay"] is True
    assert set(p["summary"]) == {"same"}, p["summary"]
    assert len(p["runner_cells"]) == EXP["record"]["runner_cells"]
