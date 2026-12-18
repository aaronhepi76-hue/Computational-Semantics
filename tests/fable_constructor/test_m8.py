"""M8 of the constructor bridge: the parser sheet, the quoting script and the route a reply takes
(semantics/spec/06_constructor_bridge/12_m8_parser_sheet_specification.md, section 6), against
fixtures/m8/expected_m8.json. The parts that need no reply run always: the sheet, the units, the quoting rule on the
reference reply, the quoting cases and the trial reply, the driver on the reference reply and on the trial reply,
and the checker case at one configuration. The parts that read the two readers' replies are skipped, saying so,
until both are on file.

Checker cells (the checker case): a cell is read through one re-run; each cell is filed with the one outcome it must
have if it settles; a cell that times out on both calls passes and is listed (stage 2, the convention of M6b and M7).

Writer: the M8 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "fixtures")
M8 = os.path.join(FIX, "m8")
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
for p in (M8, os.path.join(FIX, "m4"), os.path.join(FIX, "m2")):
    if p not in sys.path:
        sys.path.insert(0, p)

import lang_m4 as L3  # noqa: E402
import m8_driver as D  # noqa: E402
import quotes_m8 as Q  # noqa: E402

from fable_constructor import derive  # noqa: E402
from fable_constructor.record import Record  # noqa: E402
from tests.fable_constructor.conforms import assert_conforms  # noqa: E402

EXP = json.load(open(os.path.join(M8, "expected_m8.json"), encoding="utf-8"))
BEFORE, AFTER, ROUND1 = EXP["filed_before_runs"], EXP["filed_after_run"], EXP["filed_fix_round_1"]
MARKED = AFTER["checker_case"]
CASES_DIR = os.path.join(M8, "cases")
SPEC = os.path.join(REPO, "semantics", "spec", "06_constructor_bridge", "12_m8_parser_sheet_specification.md")
REF = os.path.join(M8, "reference_reply.txt")
CASES = os.path.join(M8, "quote_cases.txt")
TRIAL = os.path.join(FIX, "brought_in", "m8_audit", "my_reply.txt")
CHECKER_CASE = os.path.join(M8, "checker_case.txt")
READERS = [os.path.join(M8, "replies", f"reader_{n}.txt") for n in (1, 2)]
STARTED = os.path.join(M8, "replies", "started_with.json")
X_SRC = D.X_SRC


def read(p: str) -> str:
    return open(p, encoding="utf-8").read()


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


# ================================================================================================ the sheet (6.1)

def spec_sheet() -> str:
    lines = read(SPEC).split("\n")
    i = [k for k, l in enumerate(lines) if l == "====="]
    assert len(i) == 2, "the specification has one sheet between two lines of five equals signs"
    return "\n".join(lines[i[0] + 1:i[1]]) + "\n"


def test_sheet_is_the_specification_s() -> None:
    assert read(os.path.join(M8, "sheet.txt")) == spec_sheet()
    assert open(os.path.join(M8, "sheet.txt"), "rb").read().endswith(b"\n") and not \
        open(os.path.join(M8, "sheet.txt"), "rb").read().endswith(b"\n\n")


def test_sheet_has_none_of_decision_5_s_words() -> None:
    s = read(os.path.join(M8, "sheet.txt"))
    low = s.lower()
    hits = [w for w in BEFORE["sheet"]["banned_words"] if re.search(r"(?<![a-z0-9])" + re.escape(w.lower()) + r"(?![a-z0-9])", low)]
    hits += [w for w in BEFORE["sheet"]["banned_strings"] if w in low]
    assert hits == []


def _source_line(path: str, line: int, commit: str | None = None) -> str:
    if commit is None:
        return open(os.path.join(REPO, path), encoding="utf-8").read().split("\n")[line - 1]
    out = subprocess.run(["git", "-C", REPO, "show", f"{commit}:{path}"], capture_output=True, text=True, check=True).stdout
    return out.split("\n")[line - 1]


def test_handed_lines_are_their_source_lines() -> None:
    """C1: each line's sha256 is of the source line without its newline; each handed line is on the sheet."""
    u = json.load(open(os.path.join(M8, "units.json"), encoding="utf-8"))
    sheet = read(os.path.join(M8, "sheet.txt"))
    for t in u["texts"]:
        for ln in t["lines"]:
            src = _source_line(ln["source"], ln["line"], ln.get("source_commit"))
            assert sha(src.encode("utf-8")) == ln["line_sha256"], (t["text"], ln["line"])
            assert ln["words"] in src
            assert ln["words"] in sheet
    for k, h in u["headings"].items():
        src = _source_line(h["from"], h["line"])
        assert sha(src.encode("utf-8")) == h["line_sha256"], k
        assert h["words"] in sheet
    passage = open(os.path.join(M8, "passage.txt"), "rb").read()
    assert sha(passage) == BEFORE["sheet"]["passage_sha256"] == u["passage_sha256"]
    assert passage.decode("utf-8") == u["texts"][3]["lines"][0]["words"]


def test_units_are_the_specification_s() -> None:
    rows = re.findall(r"^\| (T\d\.\d) \| (\d) \| (.+?) \|$", read(SPEC), flags=re.M)
    texts, units, _sheet = Q.sheet_texts()
    assert [r[0] for r in rows] == [u["id"] for u in units] == BEFORE["units"]
    assert [(int(r[1]), r[2]) for r in rows] == [(u["text"], u["words"]) for u in units]
    Q.quote_listing(texts, units, "")      # every unit is found once in its text, or this raises


# ================================================================================================ quoting (6.2, 6.3)

@pytest.fixture(scope="module")
def ref_listing() -> dict:
    return Q.listing(read(REF))


@pytest.fixture(scope="module")
def cases_listing() -> dict:
    return Q.listing(read(CASES))


@pytest.fixture(scope="module")
def trial_listing() -> dict:
    return Q.listing(read(TRIAL))


def test_reference_reply_quoting(ref_listing: dict) -> None:
    e, a = BEFORE["reference_reply"], AFTER["reference_reply"]
    assert ref_listing["unquoted_units"]["any_place"] == e["unquoted_units"]
    assert ref_listing["unquoted_units"]["single_place"] == a["unquoted_units_single_place"]
    assert ref_listing["quotations_not_found"] == e["quotations_not_found"]
    assert ref_listing["quotations_found_more_than_once"] == e["quotations_found_more_than_once"]
    t31 = next(u for u in ref_listing["units"] if u["id"] == "T3.1")
    assert len({r["line"] for r in t31["quoted_by"]}) == e["T3.1_quoted_by_lines"]
    assert ref_listing["statement_lines"] == a["statement_lines"]
    assert len(ref_listing["lines_without_quotation"]) == a["lines_without_quotation"]


CASE_QUOTES = {"Q1": "the peacock's tail is believed harmful", "Q2": "survive less often than others and some variants",
               "Q4": "evolution optimizes neither species", "Q5a": "what gets copied more",
               "Q5b": "an adaptation is for the organism that carries it", "Q6": "what spreads is what",
               "Q7a": "an optimal nesting date", "Q7b": "displaced", "Q9": "something a replicator is carried in",
               "Q12": "do not spread"}


def _units_of(listing: dict, q: str) -> list[str]:
    return [u["id"] for u in listing["units"] if any(r["quotation"] == q for r in u["quoted_by"])]


def test_quote_cases(cases_listing: dict) -> None:
    e, a = BEFORE["quote_cases"], AFTER["quote_cases"]
    L = cases_listing
    got = {k: _units_of(L, q) for k, q in CASE_QUOTES.items()}
    assert got["Q1"] == e["cases"]["Q1"] and got["Q2"] == e["cases"]["Q2"] and got["Q4"] == e["cases"]["Q4"]
    assert got["Q5a"] + got["Q5b"] == e["cases"]["Q5"]
    assert got["Q6"] == e["cases"]["Q6"]
    assert got["Q7a"] == got["Q7b"] == e["cases"]["Q7"]
    assert got["Q9"] == e["cases"]["Q9"] and got["Q12"] == e["cases"]["Q12"]
    assert "what is counted" not in [r["quotation"] for u in L["units"] for r in u["quoted_by"]]          # Q10
    assert "leaves young that resemble it" not in [r["quotation"] for u in L["units"] for r in u["quoted_by"]]  # Q11
    assert L["unquoted_units"]["any_place"] == e["unquoted_units_any_place"]
    assert L["only_refused"]["any_place"] == e["only_refused_any_place"]
    assert [x["quotation"] for x in L["quotations_not_found"]] == e["quotations_not_found"]
    assert [x["quotation"] for x in L["quotations_found_more_than_once"]] == e["quotations_found_more_than_once"]
    assert len(L["outside_blocks"]["lines"]) == e["outside_block_lines"]
    # filed after the first run was seen (stage 2)
    assert L["unquoted_units"]["single_place"] == a["unquoted_units_single_place"]
    assert L["only_refused"]["single_place"] == a["only_refused_single_place"]
    assert [x["quotation"] for x in L["quotations_found_elsewhere_on_sheet"]] == a["quotations_found_elsewhere_on_sheet"]
    assert L["statement_lines"] == a["statement_lines"]
    assert len(L["lines_without_quotation"]) == a["lines_without_quotation"]
    assert L["outside_blocks"]["lines_outside_fences"] == a["lines_outside_fences"]


def test_trial_reply_quoting(trial_listing: dict) -> None:
    a = AFTER["trial_reply"]
    L = trial_listing
    assert L["unquoted_units"] == a["unquoted_units"]
    assert [x["quotation"] for x in L["quotations_found_elsewhere_on_sheet"]] == a["quotations_found_elsewhere_on_sheet"]
    assert {x["quotation"]: x["places"] for x in L["quotations_found_more_than_once"]} == a["quotations_found_more_than_once"]
    assert L["statement_lines"] == a["statement_lines"]
    assert len(L["lines_without_quotation"]) == a["lines_without_quotation"]


def test_listing_is_the_same_twice_and_units_in_order(ref_listing, cases_listing, trial_listing) -> None:
    for p, L in ((REF, ref_listing), (CASES, cases_listing), (TRIAL, trial_listing)):
        assert Q.listing(read(p)) == L
        for rd in Q.READINGS:
            assert L["unquoted_units"][rd] == [u for u in BEFORE["units"] if u in L["unquoted_units"][rd]]


def test_quote_listing_takes_any_texts_and_units() -> None:
    """Ruling 11: the rule is a function of any texts, any units and a reply."""
    texts = {"a": ["the cat sat on the mat", "the dog ran"], "b": ["the dog ran far"]}
    units = [{"id": "u1", "text": "a", "words": "the cat sat on the mat"}, {"id": "u2", "text": "a", "words": "the dog ran"},
             {"id": "u3", "text": "b", "words": "the dog ran far"}]
    reply = "```\nworld W1   # \"the dog ran\"\n  heredity copying   # \"cat sat\"\nend\n```\n"
    L = Q.quote_listing(texts, units, reply)
    assert L["unquoted_units"] == {"any_place": [], "single_place": ["u2", "u3"]}


# ================================================================================================ the parse (6.2, 6.6)

def _strip_comments(text: str) -> str:
    return "\n".join(l.split("#", 1)[0].rstrip() for l in text.split("\n"))


@pytest.mark.parametrize("path", [REF, CASES, TRIAL, CHECKER_CASE], ids=["ref", "cases", "trial", "checker_case"])
def test_parse_again_and_without_comments(path: str) -> None:
    a = D.parse_reply(read(path))
    b = D.parse_reply(read(path))
    ident = lambda bs: [(x.id, x.kind, [r.code for r in x.refusals], None if x.refusals else L3.identity(x)) for x in bs]  # noqa: E731
    assert ident(a["blocks"]) == ident(b["blocks"])
    st = a["statements_text"]
    c = L3.parse(_strip_comments(st))
    L3.resolve([("reply", c)])
    assert [(x.id, None if x.refusals else L3.identity(x)) for x in c if x.kind != "?"] == \
        [(x.id, None if x.refusals else L3.identity(x)) for x in a["blocks"] if x.kind != "?"]


def test_reference_blocks_have_the_brought_in_digests() -> None:
    blocks = {b.id: b for b in D.parse_reply(read(REF))["blocks"]}
    e = BEFORE["reference_reply"]
    assert [b.id for b in blocks.values() if not b.refusals] == e["parsed"]
    xs = D.parse_x()
    for bid, src in e["same_content_digests_as"].items():
        assert L3.identity(blocks[bid]) == L3.identity(xs[src][bid]), bid


def test_refusal_origins() -> None:
    """Ruling 3: a refusal is the block's own or follows from a named refused block; a block whose refusals all follow
    is said to parse taken by itself or not."""
    text = ("```\nworld W1\n  heredity copying\n  locus A: D d\n  per-organism 2\n  survive DD 1\n  survive Dd 1\n"
            "  survive dd 1\n  start D 1/2\n  run 10\n  colour blue\nend\n"
            "problem P1\n  text: words\n  family F1: W1\n  rivals: G\nend\n"
            "account G a reading\n  quantity q(R) = p(R)\n  claim follows change q over F1\nend\n```\n")
    bs = D.parse_reply(text)["blocks"]
    o = {r["block"]: r for r in D.refusal_origins(bs)}
    assert set(o) == {"W1", "P1", "G"}
    assert o["W1"]["own"] and not o["W1"]["following"] and o["W1"]["parses_by_itself"] is None
    assert [x["follows_from"] for x in o["P1"]["following"]] == [["W1"]] and o["P1"]["parses_by_itself"] is True
    assert [x["follows_from"] for x in o["G"]["following"]] == [["P1"]] and o["G"]["parses_by_itself"] is True


# ================================================================================================ the driver (6.4)

def _common_record_checks(rec: Record, ev: dict, prefixes: list[str]) -> None:
    again = Record.load(rec.path)
    assert again.events[-1]["digest"] == rec.events[-1]["digest"]
    assert not rec.of_kind("admission")
    for p in prefixes:
        r = ev["replies"][p]
        assert r["source"]["writer"] == D.WRITERS[p] and r["source"]["acceptor"] is None
        assert r["source"]["payload"]["boundary_stated_by"] == D.BOUNDARY_STATED_BY
        bs = [b for b in r["parse"]["blocks"]]
        assert len(r["stmt"]) + len(r["refusals"]) == len(bs)
        for n in r["stmt"]:
            e = ev["stmt"][n]
            assert e["writer"] == D.WRITERS[p] and e["writer"]["as"] == "model" and e["acceptor"] is None
    for n in ev["pool_worlds"]:
        s = derive.world_status(rec, ev["stmt"][n]["payload"]["content_digest"])
        assert not s["admitted"] and s["conjecture"], n
    cells = ev["cells"]
    assert {c["payload"]["verdict"] for c in cells} <= {"holds", "fails", "not applicable", "unevaluable"}
    want = {(a, i, w) for a in ev["pool_accounts"] for i in range(len(ev["stmt"][a]["payload"]["content"]["claims"]))
            for w in ev["pool_worlds"]}
    got = [(c["payload"]["account"], c["payload"]["args"]["claim_index"], c["payload"]["world"]) for c in cells]
    assert len(got) == len(set(got)) and set(got) == want


@pytest.fixture(scope="module")
def ref_run(tmp_path_factory) -> dict:
    b = D.build(str(tmp_path_factory.mktemp("m8") / "ref.jsonl"), [("REF", REF)])
    return {**b, "report": D.report(b)}


def _replay_as_ruled(rp: dict, checks: bool) -> bool:
    """The 15 specification, R1 and R4 (and 1.10 of the review): a run whose checker route ran leaves its checks out
    of the replay (decision 23), says so with its reason, and is then not a replay; a run with no checks leaves
    nothing out and is one."""
    kinds = rp["left_out_kinds"]
    if checks:
        return set(kinds) == {"checks"} and bool(kinds["checks"]) and rp["is_replay"] is False
    return kinds == {} and rp["is_replay"] is True


@pytest.fixture(scope="module")
def trial_run(tmp_path_factory) -> dict:
    b = D.build(str(tmp_path_factory.mktemp("m8") / "trial.jsonl"), [("TRIAL", TRIAL)])
    return {**b, "report": D.report(b)}


def test_ref_record(ref_run: dict) -> None:
    _common_record_checks(ref_run["rec"], ref_run["ev"], ["REF"])
    rp = ref_run["report"]["replay"]
    # the reference run's checker route does not run (no account of a reply has a route), so its replay leaves nothing out
    assert ref_run["report"]["checker_route"]["run"] is False
    assert _replay_as_ruled(rp, checks=False) and rp["not_same"] == [] and set(rp["summary"]) == {"same"}


def test_x_cells_are_part_b_s(ref_run: dict) -> None:
    want = json.load(open(os.path.join(FIX, "m1", "expected_m1.json")))["a"]["runner_B"]
    for c in ref_run["ev"]["cells"]:
        p = c["payload"]
        a, w = p["account"], p["world"]
        if not (a.startswith("X.") and w.startswith("X.")):
            continue
        exp = want[a[2:]][w[2:]]
        if isinstance(exp, list):
            assert (p["verdict"], p["failures"], p["counts"]["checks"]) == ("fails", exp[0], exp[1]), (a, w)
        else:
            assert p["verdict"] == exp, (a, w)


def test_x_on_f1(ref_run: dict) -> None:
    t = ref_run["report"]["runner"]["tables"]["X on F1"]
    e = BEFORE["x_on_f1"]
    for rd in ("i", "ii"):
        for a, by in e["counts_kept_out_nc"].items():
            for o, v in by.items():
                assert D.counts(t, a)[f"{rd}/{o}"] == v, (rd, a, o)
        for pair, ws in e["separating"].items():
            assert t["readings"][rd]["separating"][pair] == ws
    for a, ws in e["no_receipt"].items():
        marked = [w for w, cl in t["cells"][a].items() if "no_receipt" in next(iter(cl.values()))["marks"]["T1"]]
        assert marked == ws, a


def test_pool_with_ref(ref_run: dict) -> None:
    S = ref_run["ev"]["stmt"]
    for w in D.F1:
        assert S[f"REF.{w}"]["payload"]["content_digest"] == S[f"X.{w}"]["payload"]["content_digest"]
    rep = ref_run["report"]
    pool = rep["runner"]["tables"]["pool"]
    for a in D.X_ACCOUNTS:
        assert rep["comparisons"]["content_keys"][f"REF.{a}"] == rep["comparisons"]["content_keys"][f"X.{a}"]
        for rd in ("i", "ii"):
            pw = pool["readings"][rd]["per_world"]
            assert pw[f"REF.{a}"] == pw[f"X.{a}"]
            for b in D.X_ACCOUNTS:
                assert [pw[f"X.{b}"][f"REF.{w}"] for w in D.F1] == [pw[f"X.{b}"][f"X.{w}"] for w in D.F1]
    for name, v in rep["comparisons"]["c4"]["REF|X"].items():
        assert v == {"REF unmatched": [], "X unmatched": []}, name
    assert rep["checker_route"]["run"] is False and rep["checker"] == {}


def test_trial_through_the_route(trial_run: dict) -> None:
    a = AFTER["trial_reply"]
    rep = trial_run["report"]
    _common_record_checks(trial_run["rec"], trial_run["ev"], ["TRIAL"])
    r = rep["replies"]["TRIAL"]
    assert r["parsed"] == a["parsed"] and r["refused"] == a["refused"]
    got = rep["comparisons"]["against_X"]
    assert {n: {k: row[k] for k in a["against_X"][n]} for n, row in got.items()} == a["against_X"]
    for n, row in got.items():          # filed in fix round 1: one claim per account, so both rules agree
        for k in ("c1b expressions", "c2 value", "c2 sign"):
            assert row[f"{k}, first rule"] == row[k], (n, k)
    pool = rep["runner"]["tables"]["pool"]
    for acc in ("TRIAL.G", "TRIAL.T4"):
        marked = [w for w, cl in pool["cells"][acc].items() if "no_receipt" in next(iter(cl.values()))["marks"]["T1"]]
        assert marked == [w for w in pool["worlds"] if w != "X.B1"], acc
    assert not any("no_receipt" in next(iter(cl.values()))["marks"]["T1"] for cl in pool["cells"]["TRIAL.O"].values())
    assert rep["checker_route"]["run"] is False
    assert _replay_as_ruled(rep["replay"], checks=False) and rep["replay"]["not_same"] == []


# ================================================================================================ the checker case (6.5)

@pytest.fixture(scope="module")
def case_run(tmp_path_factory) -> dict:
    b = D.build(str(tmp_path_factory.mktemp("m8") / "case.jsonl"), [("CASE", CHECKER_CASE)],
                checker_configs=[("strengthened_v1", "pos")])
    return {**b, "report": D.report(b)}


def test_checker_case_route(case_run: dict) -> None:
    e = BEFORE["checker_case"]
    rep = case_run["report"]
    assert rep["replies"]["CASE"]["parsed"] == e["parse"]["parsed"] and rep["replies"]["CASE"]["refused"] == []
    cr = rep["checker_route"]
    assert {x["account"]: x["code"] for x in cr["compile_refusals"]} == e["compile_refused"]
    assert cr["compiled"] == e["compiled"] and cr["run"] is True
    assert _replay_as_ruled(rep["replay"], checks=True) and rep["replay"]["not_same"] == []


def test_checker_case_nine(case_run: dict) -> None:
    """Each of the nine's cells must have M1's status if it settles; a cell that times out on both calls passes and
    is listed. The relation over the nine is M5's where no cell timed out twice."""
    c = case_run["report"]["checker"]["strengthened_v1/pos"]
    m1 = json.load(open(os.path.join(FIX, "m1", "report", "m1_cells.json")))
    want = {f"{x['variant']}/{x['world']}": x["status"] for x in m1["b"]["cells"]
            if (x["run"], x["bound"]) == ("strengthened_v1", "pos")}
    got = {k: v["effective"] for k, v in c["_cells"].items() if not k.startswith("CASE.")}
    assert set(got) == set(want)
    twice = sorted(k for k, v in got.items() if v == "timeout")
    if twice:
        print("cells that timed out on both calls:", twice)
    assert {k: v for k, v in got.items() if v != "timeout"} == {k: v for k, v in want.items() if got[k] != "timeout"}
    if twice:
        return
    v9 = json.load(open(os.path.join(FIX, "m5", "expected_m5.json")))["checker"]["strengthened_v1/pos"]["V9"]
    nine = c["nine"]
    for a, b in zip(v9["rows"], nine["rows"]):
        for k in ("F", "pres_F", "out_refuted", "out_unsettled", "out_timeout", "out_error"):
            assert a[k] == b[k], (a["F"], k)
        if a["F"] in MARKED["nine_marked_rows"]:      # filed after the first run was seen: M5's stated mark
            assert a["pres_on_marked_cells_only"] == MARKED["nine_marked_m5"]
            assert b["pres_on_marked_cells_only"] == MARKED["nine_marked_m8"]
        else:
            assert a["pres_on_marked_cells_only"] == b["pres_on_marked_cells_only"], a["F"]
    assert len(v9["rows"]) == len(nine["rows"]) == 31
    assert v9["separating"] == nine["separating"] and v9["probe_cells"] == nine["probe_cells"]


# ================================================================================================ the readers' replies (6.6)

def _replies_on_file() -> bool:
    return all(os.path.exists(p) for p in READERS) and os.path.exists(STARTED)


needs_replies = pytest.mark.skipif(not _replies_on_file(), reason="the two readers' replies are not on file yet "
                                   "(fixtures/m8/replies/reader_1.txt, reader_2.txt, started_with.json)")


@needs_replies
def test_replies_listing() -> None:
    for p in READERS:
        L = Q.listing(read(p))
        assert Q.listing(read(p)) == L
        for rd in Q.READINGS:
            assert L["unquoted_units"][rd] == [u for u in BEFORE["units"] if u in L["unquoted_units"][rd]]


@needs_replies
@pytest.mark.parametrize("path", READERS, ids=["reader_1", "reader_2"])
def test_replies_parse_again_and_without_comments(path: str) -> None:
    test_parse_again_and_without_comments(path)


REPORT_DIR = os.path.join(M8, "report")


def _stored() -> dict:
    return json.load(open(os.path.join(REPORT_DIR, "report.json"), encoding="utf-8"))


def _stored_on_file() -> bool:
    return all(os.path.exists(os.path.join(REPORT_DIR, f)) for f in ("report.json", "report.txt", "cells.json",
                                                                       "m8_record.jsonl.xz", "m8_record.jsonl.head"))


needs_run = pytest.mark.skipif(not (_replies_on_file() and _stored_on_file()),
                               reason="the run of record on the readers' replies is not on file (fixtures/m8/report/)")


@pytest.fixture(scope="module")
def stored_record(tmp_path_factory) -> Record:
    import lzma
    import shutil
    d = tmp_path_factory.mktemp("m8rec")
    path = str(d / "m8_record.jsonl")
    with lzma.open(os.path.join(REPORT_DIR, "m8_record.jsonl.xz"), "rb") as a, open(path, "wb") as b:
        shutil.copyfileobj(a, b)
    shutil.copyfile(os.path.join(REPORT_DIR, "m8_record.jsonl.head"), path + ".head")
    return Record.load(path)


@needs_run
def test_run_of_record_record(stored_record: Record) -> None:
    """6.6, static over the stored record: it loads with its chain and head; the replies are the files on file; every
    block is a statement or a refusal; reader events are the reader's, as model, acceptor null; no admission."""
    rec = stored_record
    rep = _stored()
    assert rec.events[-1]["kind"] == "replay"          # the report's head is the record's before the replay event
    assert rep["head"] == {"seq": rec.events[-2]["seq"], "digest": rec.events[-2]["digest"]}
    assert not rec.of_kind("admission")
    srcs = {e["payload"]["file"]: e for e in rec.of_kind("source") if e["payload"]["language"] == "reply"}
    for n, p in enumerate(READERS, 1):
        e = srcs[os.path.relpath(p, REPO)]
        assert e["payload"]["text"] == read(p) and e["writer"] == D.reader_writer(n) and e["acceptor"] is None
        blocks = D.parse_reply(read(p))["blocks"]
        stmts = [x for x in rec.of_kind("statement") if x["payload"]["source"] == e["digest"]]
        refs = [x for x in rec.of_kind("refusal") if x["reads"] == [e["digest"]]]
        assert len(stmts) + len(refs) == len(blocks)
        assert {x["payload"]["id"]: x["payload"]["content_digest"] for x in stmts} == \
            {b.id: L3.identity(b) for b in blocks if not b.refusals}
        for x in stmts:
            assert x["writer"] == D.reader_writer(n) and x["acceptor"] is None and x["boundary"] == "inside_beta"


@needs_run
def test_run_of_record_cells(stored_record: Record) -> None:
    """6.6: every pool cell exists once, every verdict is one of four, every world is unadmitted and a conjecture;
    every statement, compile and runner cell replayed as the same."""
    rec = stored_record
    rep = _stored()
    S = {e["digest"]: e for e in rec.of_kind("statement")}
    cells = rec.of_kind("runner_cell")
    assert {c["payload"]["verdict"] for c in cells} <= {"holds", "fails", "not applicable", "unevaluable"}
    accs = rep["runner"]["tables"]["pool"]["accounts"]
    worlds = rep["runner"]["tables"]["pool"]["worlds"]
    got = [(c["payload"]["account"], c["payload"]["args"]["claim_index"], c["payload"]["world"]) for c in cells]
    nclaims = {}
    for c in cells:
        a = [S[r] for r in c["reads"] if r in S and S[r]["payload"]["block_kind"] == "account"][0]
        nclaims[c["payload"]["account"]] = len(a["payload"]["content"]["claims"])
    assert len(got) == len(set(got))
    assert set(got) == {(a, i, w) for a in accs for i in range(nclaims[a]) for w in worlds}
    assert all(not v["admitted"] and v["conjecture"] for v in rep["worlds"].values())
    assert rep["replay"]["is_replay"] and rep["replay"]["not_same"] == [] and set(rep["replay"]["summary"]) == {"same"}
    rp = rec.of_kind("replay")[-1]["payload"]
    assert rp["summary"] == rep["replay"]["summary"]
    stored = json.load(open(os.path.join(REPORT_DIR, "cells.json")))["runner"]
    assert sorted((c["account"], c["world"], c["claim_index"], c["verdict"]) for c in stored) == \
        sorted((c["payload"]["account"], c["payload"]["world"], c["payload"]["args"]["claim_index"], c["payload"]["verdict"])
               for c in cells)


@needs_run
def test_run_of_record_runner_again(tmp_path) -> None:
    """The runner cells of the run of record come out the same when the replies are run again (no checker)."""
    b = D.build(str(tmp_path / "again.jsonl"), [("R1", READERS[0]), ("R2", READERS[1])], checker_configs=[])
    stored = json.load(open(os.path.join(REPORT_DIR, "cells.json")))["runner"]
    want = {(c["account"], c["world"], c["claim_index"]): (c["verdict"], c["failures"], c["checks"], c["runner_step"])
            for c in stored}
    got = {(c["payload"]["account"], c["payload"]["world"], c["payload"]["args"]["claim_index"]):
           (c["payload"]["verdict"], c["payload"].get("failures"), (c["payload"].get("counts") or {}).get("checks"),
            c["payload"]["runner_part"]["runner_step"]) for c in b["ev"]["cells"]}
    assert got == want
    # the marks too (fix round 1): derived again from the new cells' runner parts
    from fable_constructor import retention as R
    marks = {(c["account"], c["world"], b["rec"].get(c["event"])["payload"]["args"]["claim_index"]): c["marks"]
             for c in R.runner_cells_of(b["rec"], b["ev"]["cells"])}
    assert marks == {(c["account"], c["world"], c["claim_index"]): c["marks"] for c in stored}


@needs_run
def test_run_of_record_checker() -> None:
    """Decisions 18 and 20, static over the stored cells: the nine's statuses are M1 (b)'s in all six configurations
    (a cell that timed out twice passes and is printed); the nine's relation is M5's V9 but for the marked column of
    the rows W1, W5, W1+W5 (M5's stated mark); a reply's account is in no configuration that needs a judgment."""
    rep = _stored()
    cr = rep["checker_route"]
    m1 = json.load(open(os.path.join(FIX, "m1", "report", "m1_cells.json")))
    v9s = json.load(open(os.path.join(FIX, "m5", "expected_m5.json")))["checker"]
    nine = set(D.NINE_NAME.values())
    if not cr["run"]:
        assert not cr["compiled"] if "compiled" in cr else True
        return
    assert sorted(rep["checker"]) == sorted(f"{r}/{b}" for r, b in D.CONFIGS)
    for cfg, g in rep["checker"].items():
        run, bound = cfg.split("/")
        want = {f"{x['variant']}/{x['world']}": x["status"] for x in m1["b"]["cells"] if (x["run"], x["bound"]) == (run, bound)}
        got = {k: v["effective"] for k, v in g["_cells"].items() if k.split("/")[0] in nine}
        assert set(got) == set(want)
        twice = sorted(k for k, v in got.items() if v == "timeout")
        if twice:
            print(cfg, "cells that timed out on both calls:", twice)
        assert {k: v for k, v in got.items() if v != "timeout"} == {k: v for k, v in want.items() if got[k] != "timeout"}
        readers = {k.split("/")[0] for k in g["_cells"] if k.split("/")[0] not in nine}
        if run in D.NEEDS_JUDGMENT:
            assert readers == set()
        else:
            assert readers == set(cr["compiled"])
        if twice:
            continue
        v9, mine = v9s[cfg]["V9"], g["nine"]
        for a, b in zip(v9["rows"], mine["rows"]):
            for k in ("F", "pres_F", "out_refuted", "out_unsettled", "out_timeout", "out_error"):
                assert a[k] == b[k], (cfg, a["F"], k)
            if "pres_on_marked_cells_only" in a and a["F"] not in MARKED["nine_marked_rows"]:
                assert a["pres_on_marked_cells_only"] == b["pres_on_marked_cells_only"], (cfg, a["F"])
        assert v9["separating"] == mine["separating"] and v9["probe_cells"] == mine["probe_cells"]


def test_opening_is_the_specification_s_paragraph() -> None:
    """Fix round 1, ruling 4: the opening is read from the specification; it says that no one has judged restatement
    and that the sheet's example is the run length of X008's worlds (added after the review)."""
    op = "\n".join(D.opening())
    assert op.startswith("**What M8 does not show, first.**") and op.endswith("[Marr:A]")
    assert "(Added after the review of the build, fix round 1:)" in op
    assert "No one has judged whether a reader's account restates X008's or\nthe other reader's" in op
    assert "`run 40`" in op


@needs_replies
def test_started_with_digests() -> None:
    """Fix round 1, ruling 3 (review 2.5): started_with.json names the digest of sheet.txt and of what was sent, the
    sheet's bytes without the last."""
    sw = json.load(open(STARTED, encoding="utf-8"))
    raw = open(os.path.join(M8, "sheet.txt"), "rb").read()
    assert sw["sheet_sha256"] == sha(raw)
    assert sw["sent_sha256"] == sha(raw[:-1]) and sw["sent_bytes"] == len(raw) - 1 == ROUND1["started_with"]["sent_bytes"]


@needs_run
def test_run_of_record_report_opens_as_decision_26() -> None:
    txt = read(os.path.join(REPORT_DIR, "report.txt"))
    assert txt.startswith("\n".join(D.opening()) + "\n")
    rep = _stored()
    assert rep["opening"] == D.opening()
    assert rep["run"]["FABLE_SLA_SCALE"] == ["2.0"]
    assert rep["run"]["checks"] == sum(len(g["_cells"]) for g in rep["checker"].values())
    assert rep["started_with"] == json.load(open(STARTED, encoding="utf-8"))
    assert rep["description"] == json.load(open(os.path.join(REPORT_DIR, "description.json"), encoding="utf-8"))
    assert rep["sheet_sha256"] == sha(open(os.path.join(M8, "sheet.txt"), "rb").read())
    assert rep["guesses"]["filed"] == BEFORE["guesses"]
    assert set(rep["replies"]) == {"R1", "R2"} and "TRIAL" not in rep["comparisons"]["c4"]


# ================================================================================================ the runner (ruling 5)

def test_runner_dead_world_is_unevaluable_and_not_applicable_is_not_run() -> None:
    import runner_m8 as RN
    text = ("```\nproblem P\n  text: t\n  family F: Wd\n  rivals: G\nend\n"
            "world Wd\n  heredity copying\n  locus A: D d\n  per-organism 2\n  survive DD 0\n  survive Dd 0\n"
            "  survive dd 0\n  start D 1/2\n  run 5\nend\n"
            "world Wb\n  heredity copying\n  locus A: D d\n  locus B: E e\n  per-organism 2\n"
            "  survive DD 1\n  survive Dd 1\n  survive dd 1\n  survive EE 1\n  survive Ee 1\n  survive ee 1\n"
            "  survive-across-loci product\n  recombine A B 1/2\n"
            "  start D-E 1/4\n  start D-e 1/4\n  start d-E 1/4\n  start d-e 1/4\n  run 5\nend\n"
            "account G g\n  quantity q(R) = sum(freq(g)*survive(g)*share(g,R)) / (p(R)*sum(freq(g)*survive(g)))\n"
            "  claim follows change q over F\nend\n```\n")
    bs = {b.id: b for b in D.parse_reply(text)["blocks"]}
    assert not bs["Wd"].refusals and not bs["G"].refusals
    acc = L3._plain(L3._content(bs["G"]))
    out = RN.run_cell(bs["Wd"].text, L3._plain(L3._content(bs["Wd"])), acc, 0, D.TOLERANCE)
    assert out["result"]["verdict"] == "unevaluable" and out["result"]["unevaluable_at"]["t"] == 0
    assert not bs["Wb"].refusals
    out = RN.run_cell(bs["Wb"].text, L3._plain(L3._content(bs["Wb"])), acc, 0, D.TOLERANCE)
    assert out["result"]["verdict"] == "not applicable" and out["runner_part"]["runner_step"] == "not run"
    gb = D.parse_x()["statements_b.l1"]["Gb"]
    b1 = D.parse_x()["statements.l1"]["B1"]
    out = RN.run_cell(b1.text, L3._plain(L3._content(b1)), L3._plain(L3._content(gb)), 0, D.TOLERANCE)
    assert out["result"]["verdict"] == "not applicable" and out["runner_part"]["runner_step"] == "not run"


# ================================================================================================ fix round 1 (ruling 3)

@needs_run
def test_run_of_record_derived_again(stored_record: Record) -> None:
    """Ruling 3: every part of report.json that the specification's section 13 quotes, made again from the stored
    record and the rules with no checker call (each reply's parse and refused list, the quoting listing under both
    readings and the unquoted units, the as-written and pool tables under each rule and reading, the marks, (c1) to
    (c4) under each rule, the checker statuses of the reader's account and of the nine, the cells read through a
    re-run, the guesses' outcomes), against the stored report."""
    rep = _stored()
    again = D._canon(D.derived_again(stored_record))
    for k in D.DERIVED_PARTS:
        assert again[k] == rep[k], k
    assert again["guesses_what_happened"] == rep["guesses"]["what_happened"]
    assert rep["guesses"]["filed"] == BEFORE["guesses"]


@needs_run
def test_run_of_record_cells_json_is_the_record_s(stored_record: Record) -> None:
    """cells.json against the record: each runner cell's fields and marks, and each checker cell's statuses."""
    from fable_constructor import retention as R
    rec = stored_record
    stored = json.load(open(os.path.join(REPORT_DIR, "cells.json")))
    plain = {c["event"]: c for c in R.runner_cells_of(rec, rec.of_kind("runner_cell"))}
    for c in stored["runner"]:
        p = rec.get(c["event"])["payload"]
        assert (c["account"], c["world"], c["claim_index"], c["verdict"], c["failures"], c["checks"],
                c["not_applicable_reason"], c["runner_step"]) == \
            (p["account"], p["world"], p["args"]["claim_index"], p["verdict"], p.get("failures"),
             (p.get("counts") or {}).get("checks"), p.get("not_applicable_reason"), p["runner_part"]["runner_step"])
        assert c["marks"] == plain[c["event"]]["marks"]
    assert len(stored["runner"]) == len(rec.of_kind("runner_cell"))
    assert stored["checker"] == {cfg: g["_cells"] for cfg, g in _stored()["checker"].items()}


@needs_run
def test_run_of_record_names_the_quoting_files(stored_record: Record) -> None:
    """Ruling 6: each reply's source event names the quoting script, units.json and the sheet by digest, the parser's
    ref names the quoting script, and the listing in the report names the same files: M8's list can be made again
    from the record."""
    rep = _stored()
    for e in stored_record.of_kind("source"):
        if e["payload"]["language"] != "reply":
            continue
        q = e["payload"]["quoting"]
        assert q["file"] == "tests/fable_constructor/fixtures/m8/quotes_m8.py" and q["sha256"] == D.file_sha256(D.QUOTES)
        assert [(f["file"], f["sha256"]) for f in q["data_files"]] == \
            [(os.path.relpath(p, REPO), D.file_sha256(p)) for p in (D.UNITS, D.SHEET)]
        rf = rep["replies"][e["payload"]["table_prefix"]]["quoting"]["read_from"]
        assert (rf["script"]["sha256"], rf["units"]["sha256"], rf["sheet"]["sha256"]) == \
            (q["sha256"], q["data_files"][0]["sha256"], q["data_files"][1]["sha256"])
        assert Q.listing(e["payload"]["text"]) == rep["replies"][e["payload"]["table_prefix"]]["quoting"]
    for s in stored_record.of_kind("statement"):
        assert "tests/fable_constructor/fixtures/m8/quotes_m8.py" in [f["file"] for f in s["payload"]["parser"]["data_files"]]


def test_quote_case_apostrophe() -> None:
    """Ruling 3: a quotation that ends where the sheet's word goes on after an apostrophe quotes nothing."""
    e = ROUND1["apostrophe"]
    L = Q.listing(read(os.path.join(REPO, "tests", "fable_constructor", e["file"])))
    for q, units in e["quoting"].items():
        assert _units_of(L, q) == units, q
    assert [x["quotation"] for x in L["quotations_not_found"]] == e["quotations_not_found"]


@pytest.fixture(scope="module")
def several_run(tmp_path_factory) -> dict:
    e = ROUND1["several_claims"]
    b = D.build(str(tmp_path_factory.mktemp("m8") / "several.jsonl"),
                [(e["prefix"], os.path.join(REPO, "tests", "fable_constructor", e["file"]))], checker_configs=[])
    return {**b, "report": D.report(b, do_replay=False)}


def test_several_claims_case(several_run: dict) -> None:
    """Ruling 3: accounts with several claims, (c1b) and (c2) under each rule."""
    e = ROUND1["several_claims"]
    cmp_ = several_run["report"]["comparisons"]
    got = cmp_["against_X"]
    assert {n: {k: got[n][k] for k in row} for n, row in e["against_X"].items()} == e["against_X"]
    for name, pairs in e["within"].items():
        joined = [sorted(c for c in cl if c.startswith("CASES.")) for cl in cmp_["classes"][name]]
        assert [c for c in joined if len(c) > 1] == pairs, name


def test_marks_case(tmp_path) -> None:
    """Ruling 3 (review 2.10): no_receipt is decided by the quantity's text, for predicts next and follows change."""
    e = ROUND1["marks"]
    b = D.build(str(tmp_path / "marks.jsonl"), [(e["prefix"], os.path.join(REPO, "tests", "fable_constructor", e["file"]))],
                checker_configs=[])
    pool = D.report(b, do_replay=False)["runner"]["tables"]["pool"]
    for a in e["no_receipt_on_every_holding_cell_T1_and_T2"] + e["no_receipt_on_no_cell"]:
        cl = {w: next(iter(v.values())) for w, v in pool["cells"][a].items()}
        assert [w for w, c in cl.items() if c["verdict"] == "holds"] == [w for w in pool["worlds"] if w != "X.B1"], a
        assert cl["X.B1"]["verdict"] == "not applicable", a
        marked = {t: [w for w, c in cl.items() if "no_receipt" in c["marks"][t]] for t in ("T1", "T2")}
        if a in e["no_receipt_on_no_cell"]:
            assert marked == {"T1": [], "T2": []}, a
        else:
            assert marked["T1"] == marked["T2"] == [w for w in pool["worlds"] if w != "X.B1"], a


def test_records_conform_to_record_schema_1(ref_run: dict, trial_run: dict) -> None:
    """The 15 specification, 7.1 (live runs; the run of record is checked in test_record_schema.py)."""
    for run, entry in ((ref_run, "M8's reference run (test_m8)"), (trial_run, "M8's trial run (test_m8)")):
        assert_conforms(run["rec"].path, entry)
