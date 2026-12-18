"""Record schema 1 (semantics/spec/06_constructor_bridge/15_record_schema_specification.md): the checker on the
logs on file against the list of their breaks, the logs' anchors, one control per property, and audit 17's record
probes written again (its own scripts stay as filed and were run against the commit the audit names).

Each control builds a ground (written raw where record schema 1 would refuse it, tests/fable_constructor/raw_writer.py),
then one event, and asserts which property the checker reports for it and that `Record.append` refuses it.
"""
from __future__ import annotations

import hashlib
import json
import lzma
import os
import shutil

import pytest

from fable_constructor import logcheck as LC
from fable_constructor import schema as S
from fable_constructor.record import Record, RecordError, canonical, content_digest, event_digest, input_payload, \
    statement_digest
from tests.fable_constructor.raw_writer import raw_append

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
FIX = os.path.join(HERE, "fixtures")
RS = os.path.join(FIX, "record_schema")
BREAKS = json.load(open(os.path.join(RS, "breaks_on_file.json")))
ANCHORS = json.load(open(os.path.join(RS, "logs_on_file.json")))
EXPECTED = json.load(open(os.path.join(RS, "expected_reports.json")))
PHASE_A = "tests/fable_constructor/fixtures/m10/record/phase_a.log"

MODEL = {"name": "a model session", "as": "model"}
PERSON = {"name": "a person", "as": "person"}
SCRIPT = {"name": "a script", "as": "script"}
RUNNER = {"name": "a runner", "as": "runner"}
CHECKER = {"name": "a checker", "as": "checker"}
SEARCH = {"name": "a search", "as": "search"}
OPERATOR = {"name": "an operator", "as": "operator"}
TAG = "inside_beta"


def _abs(p: str) -> str:
    return os.path.join(REPO, p)


def _head(p: str) -> dict | None:
    hf = ANCHORS["logs"][p]["head_from"]
    if hf.endswith(".json"):
        return json.load(open(_abs(hf)))["head"]
    return None


@pytest.fixture(scope="module")
def on_file() -> dict:
    """The checker's report on each log on file, each against its known breaks; phase C with phase A handed in."""
    out = {}
    for p in ANCHORS["logs"]:
        priors = {PHASE_A: out[PHASE_A]} if p.endswith("phase_c.log") else {}
        out[p] = LC.check_log(_abs(p), head=_head(p), priors=priors, known=BREAKS["logs"][p])
    return out


# ------------------------------------------------------------------------------------------------ the logs on file

def test_logs_on_file_have_their_anchors(on_file) -> None:
    """Ruling C: the sha256, the number of events and the head of every log on file, as filed beside the breaks."""
    for p, a in ANCHORS["logs"].items():
        r = on_file[p]["log"]
        assert (r["sha256"], r["events"], {"seq": r["head"]["seq"], "digest": r["head"]["digest"]}) == \
               (a["sha256"], a["events"], a["head"]), p


def test_logs_on_file_break_as_filed(on_file) -> None:
    """Section 7.2: each log's breaks are exactly those listed (no new break, none gone); phase C's L7 holds."""
    for p, r in on_file.items():
        assert r["known"]["new"] == [] and r["known"]["gone"] == [], (p, r["known"])
        assert r["conforms"], p
    assert not any(b["property"] == "L7" for b in on_file["tests/fable_constructor/fixtures/m10/record/phase_c.log"]["breaks"])


def test_logs_on_file_break_as_expected_before_the_run(on_file) -> None:
    """The counts filed in expected_reports.json before the checker's run on the logs written again."""
    for p, want in EXPECTED["on_file"].items():
        assert on_file[p]["counts"] == dict(sorted(want.items())), p


def test_every_left_break_says_why() -> None:
    for p, e in BREAKS["logs"].items():
        assert set(e["why"]) == set(e["breaks"]) and all(e["why"].values()), p


def test_checker_command(tmp_path) -> None:
    """The command (6.1, 6.2): exit 0 against the known list, 1 without it; the text form names the property."""
    p = "tests/fable_constructor/fixtures/m10/record/phase_c.log"
    known = os.path.join(RS, "breaks_on_file.json")
    assert LC.main([_abs(p), "--known", known, "--prior", _abs(PHASE_A)]) == 0
    assert LC.main([_abs(p), "--text"]) == 1
    rep = LC.check_log(_abs(p))
    t = LC.text(rep)
    assert "O4 at seq 5 (source)" in t and "[15, 4.7]" in t
    assert LC.main([str(tmp_path / "none.jsonl")]) == 2


def test_l7_against_a_changed_phase_a(tmp_path) -> None:
    """L7: phase C names phase A's sha256 and head; a copy of phase A with one byte more is not the log it names."""
    d = tmp_path / "m10" / "record"
    d.mkdir(parents=True)
    pa = d / "phase_a.log"
    shutil.copy(_abs(PHASE_A), pa)
    shutil.copy(_abs(PHASE_A) + ".head", str(pa) + ".head")
    with open(pa, "a") as f:
        f.write("\n")
    other = LC.check_log(str(pa), known=BREAKS["logs"][PHASE_A])
    rep = LC.check_log(_abs("tests/fable_constructor/fixtures/m10/record/phase_c.log"), priors={PHASE_A: other})
    assert any(b["property"] == "L7" and b["seq"] == 0 for b in rep["breaks"])


def test_o3_follows_prior_record_only_when_handed_in() -> None:
    """The unsure item of the rulings: O3 and S2 follow prior_record into the other log when it is handed in; not
    handed in, the reach is unknown (a note, not a break)."""
    pc = _abs("tests/fable_constructor/fixtures/m10/record/phase_c.log")
    alone = LC.check_log(pc)
    assert alone["_state"].reach_v[alone["_state"].events[0]["digest"]] == 2
    pa = LC.check_log(_abs(PHASE_A), known=BREAKS["logs"][PHASE_A])
    both = LC.check_log(pc, priors={PHASE_A: pa})
    assert both["_state"].reach_v[both["_state"].events[0]["digest"]] == 1


# ------------------------------------------------------------------------------------------------ helpers

def new(tmp_path, name="log.jsonl") -> Record:
    return Record(str(tmp_path / name), clock=lambda: "2026-12-18T00:00:00+00:00")


def event(rec: Record, kind, writer, payload, reads=(), boundary=None, acceptor=None, **over) -> dict:
    """The event `append` would write (not written), with fields overridden by `over`."""
    if boundary is None and writer.get("as") in ("script", "search", "operator", "checker", "runner"):
        boundary = TAG
    e = {"seq": len(rec.events), "kind": kind, "writer": writer, "acceptor": acceptor, "boundary": boundary,
         "reads": list(reads), "prev": rec.events[-1]["digest"] if rec.events else None, "at": rec.clock(),
         "payload": payload}
    e.update(over)
    e["digest"] = event_digest(e)
    return e


def props(rec: Record, e: dict) -> set[str]:
    st = S.State()
    for x in rec.events:
        st.add(x)
    return {b["property"] for b in S.check_event(e, st)}


def refused(rec: Record, kind, writer, payload, reads=(), boundary=None) -> str | None:
    n = len(rec.events)
    try:
        rec.append(kind, writer, payload, reads=reads, boundary=boundary)
    except RecordError as x:
        assert len(rec.events) == n
        return x.code
    return None


def stmt_payload(kind, content, sid, source=None, **extra) -> dict:
    p = {"id": sid, "name": "", "text": f"{kind} {sid}\nend", "language": "L2", "parser": {"name": "p"},
         "block_kind": kind, "content": content, "content_digest": statement_digest(kind, content), **extra}
    if source is not None:
        p["source"] = source
    return p


def source_payload(text: str) -> dict:
    return {"text": text, "sha256": hashlib.sha256(text.encode()).hexdigest(), "language": "L1"}


def ground(tmp_path) -> tuple[Record, dict]:
    """A small log that conforms: a source, a world, two accounts read from it, a runner input, a tolerance and a
    runner cell."""
    rec = new(tmp_path)
    x: dict = {}
    x["src"] = rec.append("source", MODEL, source_payload("world W\nend\naccount A\nend\naccount B\nend\n"), boundary=TAG)
    s = x["src"]["digest"]
    x["w"] = rec.append("statement", MODEL, stmt_payload("world", {"run": 1}, "W", s), reads=[s], boundary=TAG)
    x["w2"] = rec.append("statement", MODEL, stmt_payload("world", {"run": 2}, "W2", s), reads=[s], boundary=TAG)
    x["a"] = rec.append("statement", MODEL, stmt_payload("account", {"claims": [1]}, "A", s), reads=[s], boundary=TAG)
    x["b"] = rec.append("statement", MODEL, stmt_payload("account", {"claims": [2]}, "B", s), reads=[s], boundary=TAG)
    x["runner"] = rec.append("input", SCRIPT, input_payload("runner", {"name": "r", "file": "r.py", "sha256": "0" * 64}))
    x["cell"] = rec.append("runner_cell", RUNNER, {"verdict": "holds", "runner": {"name": "r", "file": "r.py", "sha256": "0" * 64},
                                                   "runner_part": "x", "args": {}, "account": "A", "world": "W"},
                           reads=[x["runner"]["digest"], x["w"]["digest"], x["a"]["digest"]])
    return rec, x


def test_the_ground_conforms(tmp_path) -> None:
    rec, _ = ground(tmp_path)
    r = LC.check_log(rec.path)
    assert r["conforms"] and r["breaks"] == [] and Record.load(rec.path, schema=1)


# ------------------------------------------------------------------------------------------------ L

def _write(path, lines):
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")


def test_l1_l2_l4_l6(tmp_path) -> None:
    rec, x = ground(tmp_path)
    lines = open(rec.path).read().splitlines()
    p = str(tmp_path / "edited.jsonl")
    _write(p, [lines[0].replace(",", ", ", 1)] + lines[1:])
    shutil.copy(rec.head_path, p + ".head")
    assert {b["property"] for b in LC.check_log(p)["breaks"]} == {"L1"}
    e = json.loads(lines[1])
    e["extra"] = 1
    st = S.State()
    st.add(json.loads(lines[0]))
    assert "L2" in {b["property"] for b in S.check_event(e, st)}
    assert LC.check_log(rec.path, head={"seq": 0, "digest": x["src"]["digest"]})["counts"] == {"L4": 1}
    late = event(rec, "input", MODEL, input_payload("query", 1), boundary=TAG, at="2026-12-17T00:00:00+00:00")
    assert "L6" in props(rec, late)
    assert "L6" in props(rec, event(rec, "input", MODEL, input_payload("query", 1), boundary=TAG,
                                    at="2026-12-18T01:00:00+01:00"))


def test_l3_restarts_at_the_stated_prev(tmp_path) -> None:
    """Ruling A7: two events edited in place, digests kept: each is reported, the first does not hide the second."""
    rec, _ = ground(tmp_path)
    evs = [json.loads(l) for l in open(rec.path)]
    for k in (2, 5):
        evs[k]["payload"]["edited"] = True
    p = str(tmp_path / "two_edits.jsonl")
    _write(p, [canonical(e).decode("ascii") for e in evs])
    shutil.copy(rec.head_path, p + ".head")
    l3 = [b["seq"] for b in LC.check_log(p)["breaks"] if b["property"] == "L3"]
    assert l3 == [2, 5]


def test_l5_reads(tmp_path) -> None:
    rec, x = ground(tmp_path)
    s = x["src"]["digest"]
    e = event(rec, "statement", MODEL, stmt_payload("world", {"run": 9}, "W9", s), reads=[s, s], boundary=TAG)
    assert "L5" in props(rec, e)
    assert refused(rec, "statement", MODEL, stmt_payload("world", {"run": 9}, "W9", s), reads=[s, s], boundary=TAG) == "L5"


# ------------------------------------------------------------------------------------------------ W, G, D

def test_w_writers(tmp_path) -> None:
    rec, x = ground(tmp_path)
    assert "W4" in props(rec, event(rec, "refusal", MODEL, {"code": "x"}, reads=[x["src"]["digest"]], boundary=TAG))
    assert "W4" in props(rec, event(rec, "input", MODEL, input_payload("account_block", {}), boundary=TAG))
    assert "W1" in props(rec, event(rec, "input", {"name": " ", "as": "model"}, input_payload("query", 1), boundary=TAG))
    assert "W2" in props(rec, event(rec, "input", SCRIPT, input_payload("query", 1), boundary="outside_beta"))
    assert "W3" in props(rec, event(rec, "input", MODEL, input_payload("query", 1), boundary=TAG, acceptor=MODEL))


def test_g_grammar(tmp_path) -> None:
    rec, x = ground(tmp_path)
    p = stmt_payload("world", {"run": 9}, "W9", x["src"]["digest"])
    del p["id"]
    assert "G1" in props(rec, event(rec, "statement", MODEL, p, reads=[x["src"]["digest"]], boundary=TAG))
    # a runner cell reading a refusal-kind tag it may not read: a source is allowed, a replay is not
    bad = event(rec, "input", MODEL, input_payload("target", {}), reads=[x["w"]["digest"]], boundary=TAG)
    assert "G2" in props(rec, bad)
    assert refused(rec, "input", MODEL, input_payload("target", {}), reads=[x["w"]["digest"]], boundary=TAG) == "G2"


def test_d_digests(tmp_path) -> None:
    rec, x = ground(tmp_path)
    assert "D1" in props(rec, event(rec, "source", MODEL, {"language": "L1"}, boundary=TAG))           # lead 45
    assert "D1" in props(rec, event(rec, "source", MODEL, {"text": "x", "sha256": "0" * 64, "language": "L1"},
                                    boundary=TAG))
    p = stmt_payload("world", {"run": 9}, "W9", x["src"]["digest"])
    p["content"] = {"run": 10}
    assert "D2" in props(rec, event(rec, "statement", MODEL, p, reads=[x["src"]["digest"]], boundary=TAG))


# ------------------------------------------------------------------------------------------------ P

def test_p1_whole_digests_only(tmp_path) -> None:
    """P1, and ruling A8: a digest held as a whole string must be in the read closure; inside a text it is text."""
    rec, x = ground(tmp_path)
    q = input_payload("query", {"note": x["cell"]["digest"]})
    assert "P1" in props(rec, event(rec, "input", MODEL, q, boundary=TAG))
    q2 = input_payload("query", {"note": f"see {x['cell']['digest']}"})
    assert props(rec, event(rec, "input", MODEL, q2, boundary=TAG)) == set()
    # through the closure: a statement reading the source names it; an input reading the statement may name both
    q3 = input_payload("contrary", {"world": x["w"]["digest"], "its_source": x["src"]["digest"]})
    assert "P1" not in props(rec, event(rec, "input", MODEL, q3, reads=[x["w"]["digest"]], boundary=TAG))
    # a digest of no event of this log: allowed only to an event that reads a prior_record input (M10 phase C's
    # one-part replacements name their survivor in phase A); an event of this log outside the closure still breaks
    foreign = "ev_sha256:" + "ab" * 32
    pr = rec.append("input", SCRIPT, input_payload("prior_record", {"event_digest": foreign, "file": "a.log", "seq": 3,
                                                                    "sha256": "cd" * 32}))
    rp = stmt_payload("world", {"run": 7}, "R7", replaces={"in_phase_a": foreign})
    assert "P1" in props(rec, event(rec, "statement", SCRIPT, rp, reads=[x["w"]["digest"]]))
    assert "P1" not in props(rec, event(rec, "statement", SCRIPT, rp, reads=[x["w"]["digest"], pr["digest"]]))
    rp2 = stmt_payload("world", {"run": 7}, "R7", replaces={"cell": x["cell"]["digest"]})
    assert "P1" in props(rec, event(rec, "statement", SCRIPT, rp2, reads=[x["w"]["digest"], pr["digest"]]))


def test_p2_statement_reads_its_source(tmp_path) -> None:
    """Lead 44, and ruling A10: a refiling names the source of the statement it refiles and reads that statement."""
    rec, x = ground(tmp_path)
    s = x["src"]["digest"]
    assert "P2" in props(rec, event(rec, "statement", MODEL, stmt_payload("world", {"run": 9}, "W9", s), boundary=TAG))
    assert refused(rec, "statement", MODEL, stmt_payload("world", {"run": 9}, "W9", s), boundary=TAG) == "P2"
    ok = stmt_payload("world", {"run": 1}, "X.W", s, refiles=x["w"]["digest"])
    assert props(rec, event(rec, "statement", SCRIPT, ok, reads=[x["w"]["digest"]])) == set()
    other = rec.append("source", MODEL, source_payload("world V\nend\n"), boundary=TAG)
    bad = stmt_payload("world", {"run": 1}, "X.W", other["digest"], refiles=x["w"]["digest"])
    assert "P2" in props(rec, event(rec, "statement", SCRIPT, bad, reads=[x["w"]["digest"]]))


# ------------------------------------------------------------------------------------------------ C

def _cells_ground(tmp_path):
    """A job family, a variant, its family, a one_target job set, written raw (no spec is compiled here)."""
    rec, x = ground(tmp_path)
    x["fam"] = raw_append(rec, "input", MODEL, input_payload("job_family", {"worlds": [{"id": "W", "statement": x["w"]["digest"]}]}),
                          reads=[x["w"]["digest"]], boundary=TAG)
    q = {"question_id": "q"}
    x["js"] = raw_append(rec, "job_set", SCRIPT, {"form": "one_target", "target_content_digest": content_digest("target", {"o": 1}),
                                                  "jobs": [{"job": "q", "question": q}]}, reads=[x["fam"]["digest"]])
    x["jsd"] = raw_append(rec, "job_set", SCRIPT, {"form": "compile_down", "target_content_digest": content_digest("target", {"o": 1}),
                                                   "jobs": [{"job": "q", "question": q}]})
    x["family"] = raw_append(rec, "input", MODEL, input_payload("family", {"members": [{"event": x["a"]["digest"]}]}),
                             reads=[x["a"]["digest"]], boundary=TAG)
    return rec, x


def compile_payload(**over) -> dict:
    spec = {"target_org": {"o": 1}, "question": {"question_id": "q"}, "candidate": {}}
    p = {"spec": spec, "compiler": {"name": "c"}, "args": {}, "update_component": None,
         "loader_record": {"loaded": {"candidate": {"transport": {"t": 1}}, "indices": {"i": 1}}},
         "spec_content_digest": content_digest("spec", spec), "target_content_digest": content_digest("target", {"o": 1}),
         "question_content_digest": content_digest("question", spec["question"]),
         "transport_content_digest": content_digest("transport", {"t": 1})}
    p.update(over)
    return p


def test_c1_compile_accounts(tmp_path) -> None:
    """Leads 24, 42 and 43, and C1's several accounts."""
    rec, x = _cells_ground(tmp_path)
    assert props(rec, event(rec, "compile", SCRIPT, compile_payload(), reads=[x["js"]["digest"], x["a"]["digest"]])) == set()
    assert "C1.account" in props(rec, event(rec, "compile", SCRIPT, compile_payload(), reads=[x["jsd"]["digest"]]))
    assert "C1.source" in props(rec, event(rec, "compile", SCRIPT, compile_payload(),
                                           reads=[x["js"]["digest"], x["src"]["digest"]]))
    assert "C1.source" not in props(rec, event(rec, "compile", SCRIPT, compile_payload(),
                                               reads=[x["jsd"]["digest"], x["src"]["digest"]]))
    assert "C1.several" in props(rec, event(rec, "compile", SCRIPT, compile_payload(),
                                            reads=[x["js"]["digest"], x["a"]["digest"], x["b"]["digest"]]))
    v1 = rec.append("input", MODEL, input_payload("variant", {"lam": 1, "label": "stated"}), boundary=TAG)
    v2 = rec.append("input", MODEL, input_payload("variant", {"lam": 1, "label": "rule a"}), boundary=TAG)
    v3 = rec.append("input", MODEL, input_payload("variant", {"lam": 2, "label": "rule b"}), boundary=TAG)
    assert "C1.several" not in props(rec, event(rec, "compile", SCRIPT, compile_payload(),
                                                reads=[x["jsd"]["digest"], v1["digest"], v2["digest"]]))
    assert "C1.several" in props(rec, event(rec, "compile", SCRIPT, compile_payload(),
                                            reads=[x["jsd"]["digest"], v1["digest"], v3["digest"]]))


def test_d3_and_p3_compile_digests(tmp_path) -> None:
    """Lead 46, and P3: the target is the job set's, the question one of its jobs'."""
    rec, x = _cells_ground(tmp_path)
    r = [x["js"]["digest"], x["a"]["digest"]]
    assert "D3" in props(rec, event(rec, "compile", SCRIPT, compile_payload(transport_content_digest=None), reads=r))
    p = compile_payload()
    del p["question_content_digest"]
    assert {"D3", "G1"} <= props(rec, event(rec, "compile", SCRIPT, p, reads=r))
    spec = {"target_org": {"o": 1}, "question": {"question_id": "other"}, "candidate": {}}
    p = compile_payload(spec=spec, spec_content_digest=content_digest("spec", spec),
                        question_content_digest=content_digest("question", spec["question"]))
    assert "P3.question" in props(rec, event(rec, "compile", SCRIPT, p, reads=r))
    js2 = raw_append(rec, "job_set", SCRIPT, {"form": "one_target", "target_content_digest": "target_sha256:other",
                                              "jobs": [{"job": "q", "question": {"question_id": "q"}}]}, reads=[x["fam"]["digest"]])
    assert "P3.target" in props(rec, event(rec, "compile", SCRIPT, compile_payload(), reads=[js2["digest"], x["a"]["digest"]]))


def _check_payload(**over) -> dict:
    call = {"indices_passed": True, "indices": {"i": 1}, "ledger_passed": False, "new_ledger_entry_passed": False}
    p = {"result": {"status": "certified"}, "rerun": None, "call": call, "checker": {}, "judgment": None, "context": {},
         "form": "one_target", "label": None}
    p.update(over)
    return p


def test_c2_checks(tmp_path) -> None:
    """Ruling A9: C2's rules by sub-identifier."""
    rec, x = _cells_ground(tmp_path)
    comp = raw_append(rec, "compile", SCRIPT, compile_payload(), reads=[x["js"]["digest"], x["a"]["digest"]])
    r = [comp["digest"], x["family"]["digest"]]
    assert props(rec, event(rec, "check", CHECKER, _check_payload(), reads=r)) == set()
    assert "C2.form" in props(rec, event(rec, "check", CHECKER, _check_payload(form=None), reads=r))
    t = {"status": "timeout"}
    assert "C2.rerun" in props(rec, event(rec, "check", CHECKER, _check_payload(result=t), reads=r))
    once = _check_payload(result=t, call={**_check_payload()["call"], "rerun_on_timeout": False})
    assert "C2.rerun" not in props(rec, event(rec, "check", CHECKER, once, reads=r))
    led = _check_payload(call={**_check_payload()["call"], "ledger_passed": True})
    assert "C2.ledger" in props(rec, event(rec, "check", CHECKER, led, reads=r))
    ind = _check_payload(call={**_check_payload()["call"], "indices": {"i": 2}})
    assert "C2.indices" in props(rec, event(rec, "check", CHECKER, ind, reads=r))
    both = _check_payload(form=None, result=t)
    assert {"C2.form", "C2.rerun"} <= props(rec, event(rec, "check", CHECKER, both, reads=r))


def test_c3_runner_cells(tmp_path) -> None:
    rec, x = ground(tmp_path)
    good = dict(rec.events[-1]["payload"])
    r = [x["runner"]["digest"], x["w"]["digest"], x["a"]["digest"]]
    assert props(rec, event(rec, "runner_cell", RUNNER, good, reads=r)) == set()
    assert "C3.runner" in props(rec, event(rec, "runner_cell", RUNNER, good, reads=r[1:]))
    assert "C3.runner" in props(rec, event(rec, "runner_cell", RUNNER, {**good, "runner": {"file": "s.py", "sha256": "1" * 64}}, reads=r))
    assert "C3.world" in props(rec, event(rec, "runner_cell", RUNNER, good, reads=[r[0], r[2]]))
    assert "C3.account" in props(rec, event(rec, "runner_cell", RUNNER, good, reads=r[:2]))
    assert "C3.verdict" in props(rec, event(rec, "runner_cell", RUNNER, {**good, "verdict": "maybe"}, reads=r))


def test_c4_world_side_draw_reads_a_world(tmp_path) -> None:
    """Lead 91."""
    rec, x = ground(tmp_path)
    des = rec.append("input", MODEL, input_payload("draw_design", {"broods": {"per_cross": 1}}), boundary=TAG)
    seeds = rec.append("input", MODEL, input_payload("seeds", {"world": [1], "generator": []}), boundary=TAG)
    pay = lambda st: {"side": "world", "seed": 1, "runner": "r", "runner_part": "x",  # noqa: E731
                      "world": st["payload"]["content_digest"], "design": des["digest"], "record": {"broods": [1]}}
    rd = lambda st: [x["runner"]["digest"], des["digest"], seeds["digest"], st["digest"]]  # noqa: E731
    assert "C4" not in props(rec, event(rec, "draw", RUNNER, pay(x["w"]), reads=rd(x["w"])))
    assert "C4" in props(rec, event(rec, "draw", RUNNER, pay(x["a"]), reads=rd(x["a"])))


def _search_ground(tmp_path):
    rec, x = ground(tmp_path)
    x["set"] = rec.append("input", MODEL, input_payload("set_searched", {"worlds": [{"id": "W", "statement": x["w"]["digest"]}]}),
                          reads=[x["w"]["digest"]], boundary=TAG)
    x["bits"] = rec.append("input", SCRIPT, input_payload("separation_bits", {"set": x["set"]["digest"], "bits": [True]}),
                           reads=[x["set"]["digest"], x["cell"]["digest"]])
    return rec, x


def _search_payload(x, entry) -> dict:
    return {"set": x["set"]["digest"], "bits": x["bits"]["digest"], "handed": [[0, True]], "found": [entry],
            "pair": [{"event": x["a"]["digest"]}, {"event": x["b"]["digest"]}], "claims": None, "reading": None,
            "configuration": None}


def test_c6_and_s_search(tmp_path) -> None:
    """Lead 70, and S2: a search reaches a verdict only through its bits."""
    rec, x = _search_ground(tmp_path)
    r = [x["set"]["digest"], x["bits"]["digest"], x["a"]["digest"], x["b"]["digest"]]
    ok = {"position": 0, "statement": x["w"]["digest"], "admission": None}
    assert props(rec, event(rec, "search", SEARCH, _search_payload(x, ok), reads=r)) == set()
    assert "C6" in props(rec, event(rec, "search", SEARCH, _search_payload(x, {"position": 0, "statement": x["w"]["digest"]}), reads=r))
    assert "S1" in props(rec, event(rec, "search", SEARCH, _search_payload(x, {**ok, "admission": "yes"}), reads=r))
    # an account that read a cell: the search reaches a verdict beside its bits
    acc = raw_append(rec, "statement", MODEL, stmt_payload("account", {"claims": [3]}, "C"), reads=[x["cell"]["digest"]], boundary=TAG)
    r2 = [x["set"]["digest"], x["bits"]["digest"], x["a"]["digest"], acc["digest"]]
    p2 = {**_search_payload(x, ok), "pair": [{"event": x["a"]["digest"]}, {"event": acc["digest"]}]}
    assert "S2" in props(rec, event(rec, "search", SEARCH, p2, reads=r2))


def test_c9_c10_c11(tmp_path) -> None:
    rec, x = _cells_ground(tmp_path)
    assert "C9" in props(rec, event(rec, "job_set", SCRIPT, {"form": "one_target", "target_content_digest": "t", "jobs": []},
                                    reads=[x["fam"]["digest"]]))
    assert "C9" in props(rec, event(rec, "job_set", SCRIPT, {"form": "compile_down", "target_content_digest": "t",
                                                             "jobs": [{"job": "q", "contract_pairs": []}]}))
    # lead 19: two members of one content digest
    a2 = rec.append("statement", MODEL, stmt_payload("account", {"claims": [1]}, "A2", x["src"]["digest"]),
                    reads=[x["src"]["digest"]], boundary=TAG)
    two = input_payload("family", {"members": [{"event": x["a"]["digest"]}, {"event": a2["digest"]}]})
    assert "C10" in props(rec, event(rec, "input", MODEL, two, reads=[x["a"]["digest"], a2["digest"]], boundary=TAG))
    assert "C10" in props(rec, event(rec, "input", MODEL, input_payload("family", {"members": []}), boundary=TAG))
    assert "C11" in props(rec, event(rec, "refusal", SCRIPT, {"code": "x"}))


# ------------------------------------------------------------------------------------------------ O (ruling A5)

def _operator_ground(tmp_path, with_cell_first: bool = False):
    rec = new(tmp_path)
    x: dict = {}
    x["src"] = rec.append("source", MODEL, source_payload("account A\nend\n"), boundary=TAG)
    s = x["src"]["digest"]
    x["a"] = rec.append("statement", MODEL, stmt_payload("account", {"claims": [1]}, "A", s), reads=[s], boundary=TAG)
    x["w"] = rec.append("statement", MODEL, stmt_payload("world", {"run": 1}, "W", s), reads=[s], boundary=TAG)
    x["fam"] = rec.append("input", MODEL, input_payload("operator_family", {"ops": ["drop"]}), boundary=TAG)
    x["runner"] = rec.append("input", SCRIPT, input_payload("runner", {"file": "r.py", "sha256": "0" * 64}))
    return rec, x


def _op_payload(sources) -> dict:
    return stmt_payload("account", {"claims": [9]}, "A.op", operator={"kind": "blind", "name": "drop", "sources": sources})


def test_o_operator_outputs(tmp_path) -> None:
    rec, x = _operator_ground(tmp_path)
    r = [x["fam"]["digest"], x["a"]["digest"]]
    assert props(rec, event(rec, "statement", OPERATOR, _op_payload([x["a"]["digest"]]), reads=r)) == set()
    assert "O1" in props(rec, event(rec, "statement", OPERATOR, _op_payload([x["a"]["digest"]]),
                                    reads=r + [x["w"]["digest"]]))
    # the brief's case 1a: an operator output reaching a cell in two steps (cell, source, account, output)
    cell = rec.append("runner_cell", RUNNER, {"verdict": "fails", "runner": {"file": "r.py", "sha256": "0" * 64}, "runner_part": "x",
                                              "args": {}, "account": "A", "world": "W"},
                      reads=[x["runner"]["digest"], x["w"]["digest"], x["a"]["digest"]])
    report = rec.append("source", SCRIPT, source_payload(json.dumps({"cells": [{"verdict": "fails"}]})), reads=[cell["digest"]])
    acc = rec.append("statement", MODEL, stmt_payload("account", {"claims": [2]}, "B", report["digest"]),
                     reads=[report["digest"]], boundary=TAG)
    got = props(rec, event(rec, "statement", OPERATOR, _op_payload([acc["digest"]]), reads=[x["fam"]["digest"], acc["digest"]]))
    assert {"O2", "O3"} <= got


def test_o4_and_the_cases_that_got_through(tmp_path) -> None:
    """Ruling A5: (1b) a machine's source stating verdicts and reading no cell is refused (O4); (1c) an operator's
    output filed as a script's account written by rule, two steps from a cell, is refused (O2, O3)."""
    rec, x = _operator_ground(tmp_path)
    text = json.dumps({"cells": [{"set": "R1", "verdict": "holds"}]})
    assert "O4" in props(rec, event(rec, "source", SCRIPT, source_payload(text), reads=[x["w"]["digest"]]))
    assert "O4" not in props(rec, event(rec, "source", SCRIPT, source_payload(json.dumps([{"same": True}])),
                                        reads=[x["w"]["digest"]]))
    assert "O4" not in props(rec, event(rec, "source", MODEL, source_payload(text), boundary=TAG))
    cell = rec.append("runner_cell", RUNNER, {"verdict": "fails", "runner": {"file": "r.py", "sha256": "0" * 64}, "runner_part": "x",
                                              "args": {}, "account": "A", "world": "W"},
                      reads=[x["runner"]["digest"], x["w"]["digest"], x["a"]["digest"]])
    w2 = raw_append(rec, "statement", SCRIPT, stmt_payload("world", {"run": 3}, "W3"), reads=[cell["digest"]])
    by_rule = event(rec, "statement", SCRIPT, stmt_payload("account", {"claims": [5]}, "A.W3"), reads=[w2["digest"]])
    assert {"O2", "O3"} <= props(rec, by_rule)


# ------------------------------------------------------------------------------------------------ R (rulings A3, A6)

def _replay_payload(rows: dict, **over) -> dict:
    p = {"checker": {}, "context": {}, "derived": [], "statements": [], "compiles": [], "checks": [], "runner_cells": [],
         "draws": [], "left_out": {}, "is_replay": True}
    p.update(rows)
    allr = [r for k in ("statements", "compiles", "checks", "runner_cells", "draws") for r in p[k]] + p["derived"]
    p["summary"] = {}
    for r in allr:
        p["summary"][r["outcome"]] = p["summary"].get(r["outcome"], 0) + 1
    p.update(over)
    return p


def test_r_replays(tmp_path) -> None:
    rec, x = ground(tmp_path)
    keys = lambda d: sorted(set(rec.get(d)["payload"]) - {"text", "content", "content_digest", "block_kind"})  # noqa: E731
    srows = [{"event": x[k]["digest"], "outcome": "same", "fields": [], "replayed_sha256": "0" * 64} for k in ("w", "w2", "a", "b")]
    crow = [{"event": x["cell"]["digest"], "outcome": "same", "fields": [], "replayed_sha256": "0" * 64}]
    lo = {"statements": {k: "filed beside" for k in keys(x["w"]["digest"])},
          "runner_cells": {k: "meta" for k in ("account", "args", "runner", "runner_part", "world")}}
    reads = [r["event"] for r in srows + crow]
    good = _replay_payload({"statements": srows, "runner_cells": crow, "left_out": lo})
    assert props(rec, event(rec, "replay", SCRIPT, good, reads=reads)) == set()
    # case 3: a replay that compares nothing
    assert "R1" in props(rec, event(rec, "replay", SCRIPT, _replay_payload({}), reads=[]))
    # a kind left out without a reason, and with one (is_replay then false)
    part = _replay_payload({"statements": srows, "left_out": lo})
    assert "R1" in props(rec, event(rec, "replay", SCRIPT, part, reads=reads[:4]))
    part2 = _replay_payload({"statements": srows, "left_out": {**lo, "kinds": {"runner_cells": "not re-run here"}}})
    assert props(rec, event(rec, "replay", SCRIPT, part2, reads=reads[:4])) == {"R4"}
    assert props(rec, event(rec, "replay", SCRIPT, dict(part2, is_replay=False), reads=reads[:4])) == set()
    assert "R2" in props(rec, event(rec, "replay", SCRIPT, _replay_payload(
        {"statements": srows, "runner_cells": [dict(crow[0], outcome="timeout resolved")], "left_out": lo}), reads=reads))
    assert "R3" in props(rec, event(rec, "replay", SCRIPT, dict(good, summary={"same": 1}), reads=reads))
    nosha = [dict(r) for r in srows]
    del nosha[0]["replayed_sha256"]
    assert "R5" in props(rec, event(rec, "replay", SCRIPT, _replay_payload({"statements": nosha, "runner_cells": crow, "left_out": lo}),
                                    reads=reads))
    assert "R6" in props(rec, event(rec, "replay", SCRIPT, _replay_payload({"statements": srows, "runner_cells": crow,
                                                                             "left_out": {"statements": lo["statements"]}}),
                                    reads=reads))


# ------------------------------------------------------------------------------------------------ append and load

def test_append_refuses_and_load_keeps_schema_0(tmp_path) -> None:
    """6.4: append refuses a break with the property as the code; a log written raw with that break still loads
    under schema 0 and is refused under schema 1."""
    rec, x = ground(tmp_path)
    s = x["src"]["digest"]
    assert refused(rec, "statement", MODEL, stmt_payload("world", {"run": 9}, "W9", s), boundary=TAG) == "P2"
    raw_append(rec, "statement", MODEL, stmt_payload("world", {"run": 9}, "W9", s), boundary=TAG)
    Record.load(rec.path)
    with pytest.raises(RecordError) as e:
        Record.load(rec.path, schema=1)
    assert e.value.code == "P2" and e.value.seq == 7


def test_variation_record_check_is_the_schema(tmp_path) -> None:
    """Ruling A4: variation.record_check reports the schema's O1 to O3."""
    from fable_constructor import variation as V
    rec, x = _operator_ground(tmp_path)
    raw_append(rec, "statement", OPERATOR, _op_payload([x["a"]["digest"]]), reads=[x["fam"]["digest"], x["a"]["digest"]])
    assert V.record_check(rec, x["fam"]["digest"]) == []
    raw_append(rec, "statement", OPERATOR, _op_payload([x["a"]["digest"]]),
               reads=[x["fam"]["digest"], x["a"]["digest"], x["w"]["digest"]])
    assert [m.split(": ")[1] for m in V.record_check(rec, x["fam"]["digest"])] == ["O1"]


def test_xz_head_beside_strips_the_suffix(tmp_path) -> None:
    """Reading B4: the head of `m8_record.jsonl.xz` is `m8_record.jsonl.head`."""
    assert LC.head_path("a/m8_record.jsonl.xz") == "a/m8_record.jsonl.head"
    p = tmp_path / "x.jsonl.xz"
    rec, _ = ground(tmp_path)
    with open(rec.path, "rb") as f, lzma.open(p, "wb") as g:
        g.write(f.read())
    shutil.copy(rec.head_path, str(tmp_path / "x.jsonl.head"))
    assert LC.check_log(str(p))["log"]["head_from"] == "file"
