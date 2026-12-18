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


# ================================================================================================ the review of the build
# Each control below is a case of the review's probes (.superpowers/bridge/pass2/review_scratch/, kept outside the
# repository), written again here; the ruling it answers is named in its docstring.

def test_malformed_fields_are_breaks_not_errors(tmp_path) -> None:
    """Ruling 1.1: a `source` that is a list, a `refiles` that is a list, a `copied_from` that is not an object and a
    non-ASCII byte are breaks (P2, P2, L7, L1), on the checker and on `append` (a RecordError)."""
    rec, x = ground(tmp_path)
    s = x["src"]["digest"]
    bad = stmt_payload("world", {"run": 8}, "W8", source=[s])
    assert "P2" in props(rec, event(rec, "statement", MODEL, bad, reads=[s], boundary=TAG))
    assert refused(rec, "statement", MODEL, bad, reads=[s], boundary=TAG) is not None
    ref = stmt_payload("world", {"run": 8}, "W8", source=s, refiles=[1])
    assert "P2" in props(rec, event(rec, "statement", SCRIPT, ref, reads=[s]))
    assert refused(rec, "statement", SCRIPT, ref, reads=[s]) is not None      # a RecordError, not a TypeError
    raw_append(rec, "statement", MODEL, bad, reads=[s], boundary=TAG)
    assert "P2" in LC.check_log(rec.path)["counts"]
    cf = dict(input_payload("query", 3), copied_from="seq 0")
    assert "L7" in props(rec, event(rec, "input", MODEL, cf, boundary=TAG))
    assert refused(rec, "input", MODEL, cf, boundary=TAG) == "L7"
    p = str(tmp_path / "nonascii.jsonl")
    lines = open(rec.path, encoding="ascii").read().splitlines()
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(lines[:-1] + [lines[-1].replace('"W8"', '"W\u00e9"', 1)]) + "\n")
    r = LC.check_log(p)
    assert any(b["property"] == "L1" and b["required"] == "each line is ASCII" for b in r["breaks"])


def test_seq_is_an_integer(tmp_path) -> None:
    """The review's unsure item: a seq written 7.0 is an L3 break."""
    rec, _ = ground(tmp_path)
    assert "L3" in props(rec, event(rec, "input", MODEL, input_payload("query", 1), boundary=TAG,
                                    seq=float(len(rec.events))))


def _two_logs(tmp_path):
    """Log A: the ground and a script's report of its cell. Log B: a prior_record naming A's head, a script's world
    statement by rule reading it, and an operator family."""
    ga = tmp_path / "a"
    ga.mkdir()
    ra, xa = ground(ga)
    rep = ra.append("source", SCRIPT, source_payload(json.dumps({"cells": [{"verdict": "holds"}]})),
                    reads=[xa["cell"]["digest"]])
    gb = tmp_path / "b"
    gb.mkdir()
    rb = new(gb, "b.log")
    pr = rb.append("input", SCRIPT, input_payload("prior_record", {"event_digest": rep["digest"], "file": "a/log.jsonl",
                                                                   "seq": rep["seq"], "sha256": LC.file_sha256(ra.path)}))
    w = rb.append("statement", SCRIPT, stmt_payload("world", {"run": 1}, "W"), reads=[pr["digest"]])
    fam = rb.append("input", MODEL, input_payload("operator_family", {"ops": ["drop"]}), boundary=TAG)
    return ra, xa, rb, {"pr": pr, "w": w, "fam": fam, "rep": rep}


def test_across_logs_is_the_checkers_with_the_other_log(tmp_path, monkeypatch) -> None:
    """Ruling 1.2: `append` decides O3 within its own log (the review's probe 1 is accepted); the checker with the
    other log handed in reports O3; without it, a note N2, which fails assert_conforms; with the other log handed in,
    a digest of another log beside a prior_record read must be an event of that log (P1), and a prior_record naming
    a log other than the one handed in is an L7 break."""
    from tests.fable_constructor import conforms
    ra, xa, rb, y = _two_logs(tmp_path)
    op = stmt_payload("world", {"run": 2}, "W.op", operator={"kind": "blind", "name": "drop", "sources": [y["w"]["digest"]]})
    rb.append("statement", OPERATOR, op, reads=[y["fam"]["digest"], y["w"]["digest"]])      # within one log: accepted
    other = LC.check_log(ra.path)
    assert LC.check_log(rb.path, priors={str(ra.path): other})["counts"] == {"O3": 1}
    alone = LC.check_log(rb.path)
    assert alone["counts"] == {} and "N2" in {n["note"] for n in alone["notes"]}
    monkeypatch.setattr(conforms, "expected", lambda entry: {"breaks": {}, "notes": {}})
    with pytest.raises(AssertionError):
        conforms.assert_conforms(rb.path, "a test entry")
    # P1 with the other log handed in
    fake = "ev_sha256:" + "f" * 64
    ok = stmt_payload("world", {"run": 5}, "W5", replaces={"survivor": xa["w"]["digest"]})
    no = stmt_payload("world", {"run": 6}, "W6", replaces={"survivor": fake})
    rb.append("statement", SCRIPT, ok, reads=[y["pr"]["digest"]])
    rb.append("statement", SCRIPT, no, reads=[y["pr"]["digest"]])      # append cannot see log A: accepted
    r = LC.check_log(rb.path, priors={str(ra.path): other})
    assert [b["seq"] for b in r["breaks"] if b["property"] == "P1"] == [rb.events[-1]["seq"]]
    # a log handed in that is not the one the prior_record names
    gc = tmp_path / "c"
    gc.mkdir()
    rc, _ = ground(gc)
    r = LC.check_log(rb.path, priors={str(rc.path) + ".other": LC.check_log(rc.path)})
    assert any(b["property"] == "L7" and b["seq"] == 0 for b in r["breaks"])


def test_a_replay_compares_something(tmp_path) -> None:
    """Ruling 1.3: the review's probe 2 (left_out names every key; is_replay true) breaks R1 and R4; a
    replayed_sha256 that is not 64 hexadecimal characters breaks R5."""
    rec, x = ground(tmp_path)
    srows = [{"event": x[k]["digest"], "outcome": "same", "fields": [], "replayed_sha256": "0" * 64}
             for k in ("w", "w2", "a", "b")]
    crow = [{"event": x["cell"]["digest"], "outcome": "same", "fields": [], "replayed_sha256": "0" * 64}]
    everything = {k: "not compared" for k in rec.get(x["w"]["digest"])["payload"]}
    cell_all = {k: "not compared" for k in rec.get(x["cell"]["digest"])["payload"]}
    pl = _replay_payload({"statements": srows, "runner_cells": crow,
                          "left_out": {"statements": everything, "runner_cells": cell_all}})
    reads = [r["event"] for r in srows + crow]
    assert {"R1", "R4"} <= props(rec, event(rec, "replay", SCRIPT, pl, reads=reads))
    assert refused(rec, "replay", SCRIPT, pl, reads=reads) == "R1"
    # one compared key named as left out: compared otherwise, so no R1, but is_replay must be false
    one = {"statements": {**{k: "x" for k in ("id", "language", "name", "parser", "source")}, "text": "x"},
           "runner_cells": {k: "x" for k in ("account", "args", "runner", "runner_part", "world")}}
    pl1 = _replay_payload({"statements": srows, "runner_cells": crow, "left_out": one})
    assert props(rec, event(rec, "replay", SCRIPT, pl1, reads=reads)) == {"R4"}
    assert props(rec, event(rec, "replay", SCRIPT, dict(pl1, is_replay=False), reads=reads)) == set()
    lo = {"statements": {k: "x" for k in ("id", "language", "name", "parser", "source")},
          "runner_cells": one["runner_cells"]}
    pl2 = _replay_payload({"statements": [dict(r, replayed_sha256="not a digest") for r in srows], "runner_cells": crow,
                           "left_out": lo})
    assert "R5" in props(rec, event(rec, "replay", SCRIPT, pl2, reads=reads))


def _replay_ground(path, mutate: tuple | None = None):
    """A small record replay can run: a statement (a parser handed in by name), a compile and a check (one of M7's
    run 3, settled in a tenth of a second), a runner cell and a draw (runners handed in by name), each written raw.
    `mutate` = (kind, key): that stored value changed when the event is filed. Returns the record and what replay is
    handed."""
    import copy
    from fable_constructor.record import file_sha256
    run3 = os.path.join(FIX, "m7", "report_run3", "m7_record.jsonl.xz")
    evs = {e["seq"]: e for e in (json.loads(l) for l in lzma.open(run3, "rt")) if e["seq"] in (861, 862)}
    comp, chk = copy.deepcopy(evs[861]["payload"]), copy.deepcopy(evs[862]["payload"])
    # the loader record of the spec as stored: the loader's lists follow the spec's key order, and the log stores the
    # spec with its keys sorted, so the filed loader record (made from the spec as built) differs from this one in
    # list order only (section 13 of the 15 specification); this test is about what replay compares, not about that
    from fable_constructor.cells import loader_record
    comp["loader_record"] = loader_record(comp["spec"])
    code = "src/fable_constructor/replay.py"
    ref = {"name": "handed", "file": code, "sha256": file_sha256(os.path.join(REPO, code))}
    rec = new(path)

    def file(kind, writer, payload, reads=(), boundary=None):
        payload = copy.deepcopy(payload)
        if mutate is not None and mutate[0] == kind:
            v = payload.get(mutate[1])
            payload[mutate[1]] = v + "x" if isinstance(v, str) else {"changed": v}
            if mutate == ("check", "rerun"):
                payload["rerun"] = dict(payload["result"])
            if mutate == ("check", "result"):
                payload["result"] = {**chk["result"], "details_sha256": "0" * 64}
            if mutate == ("statement", "block_kind"):
                payload["block_kind"] = "account"
        return raw_append(rec, kind, writer, payload, reads=reads, boundary=boundary)

    src = file("source", MODEL, source_payload("world W\nend\n"), boundary=TAG)
    content = {"run": 1}
    st = file("statement", MODEL, {"text": "world W\nend", "language": "L", "parser": ref, "block_kind": "world",
                                   "content": content, "content_digest": statement_digest("world", content), "id": "W",
                                   "name": "", "source": src["digest"]}, reads=[src["digest"]], boundary=TAG)
    cp = file("compile", SCRIPT, {**comp, "compiler": ref})
    ck = file("check", CHECKER, chk, reads=[cp["digest"]])
    cell_out = {"verdict": "holds", "extra": [1, 2]}
    cell = file("runner_cell", RUNNER, {**cell_out, "runner": ref, "runner_part": "x", "args": {"i": 0}, "account": "A",
                                        "world": "W"}, reads=[st["digest"]])
    draw_out = {"side": "world", "seed": 1, "world": "stmt_sha256:w", "design": "ev_sha256:" + "d" * 64,
                "record": {"broods": [1, 2]}}
    dr = file("draw", RUNNER, {**draw_out, "runner": ref, "runner_part": "draw", "args": {}})
    spec = comp["spec"]
    handed = {"parsers": {"handed": lambda text: statement_digest("world", content) if text == "world W\nend" else "?"},
              "recompilers": {"handed": lambda args, r, e: copy.deepcopy(spec)},
              "runners": {"handed": lambda args, r, e: dict(cell_out if e["kind"] == "runner_cell" else draw_out)},
              "checker_now": chk["checker"]}
    return rec, {"statement": st, "compile": cp, "check": ck, "runner_cell": cell, "draw": dr}, handed


def test_the_compared_keys_are_what_replay_compares(tmp_path) -> None:
    """Ruling 1.4: schema.COMPARED (with the runner cells' and draws' every key but the filer's) is a declaration of
    what replay.py compares; here it is held to the code. On a small record every row replays `same`; for each kind
    and each key the declaration calls compared, a copy with that stored value changed replays with a row for that
    event that is not `same`. `update_component` is not compared and is named in left_out."""
    from fable_constructor.replay import DRAW_META, RUNNER_CELL_META, replay
    d0 = tmp_path / "control"
    d0.mkdir()
    rec, ev, h = _replay_ground(d0)
    rev, _ = replay(rec, REPO, **h)
    p = rev["payload"]
    rows = [r for k in ("statements", "compiles", "checks", "runner_cells", "draws") for r in p[k]]
    assert len(rows) == 5 and {r["outcome"] for r in rows} == {"same"}, rows
    assert "update_component" in p["left_out"]["compiles"] and p["is_replay"] is True
    keys = {k: sorted(S.compared_keys(e, DRAW_META if k == "draw" else RUNNER_CELL_META)) for k, e in ev.items()}
    assert keys["compile"] == ["loader_record", "spec", "spec_content_digest"]
    tried = 0
    for kind, ks in keys.items():
        for key in ks:
            d = tmp_path / f"{kind}.{key}"
            d.mkdir()
            rec, ev2, h = _replay_ground(d, (kind, key))
            if kind == "compile":
                # a check whose compile's spec has lost its digest is refused by run_recorded before it runs; the
                # compile's own row is what this asks about
                h = dict(h, only=lambda e: e["kind"] != "check",
                         left_out_kinds={"checks": "their compile was changed on purpose"})
            rev, _ = replay(rec, REPO, **h)
            row = next(r for k in ("statements", "compiles", "checks", "runner_cells", "draws")
                       for r in rev["payload"][k] if r["event"] == ev2[kind]["digest"])
            assert row["outcome"] != "same", (kind, key, row)
            tried += 1
    assert tried == sum(len(v) for v in keys.values()) >= 14


def test_copies_are_checked_against_their_own_prior_record(tmp_path) -> None:
    """Ruling 1.6: a copied_from in a log with no prior_record input is an L7 break (the review's probe 4); with two
    prior_record inputs, a true copy is checked against the log of the one it reads, and passes (probe 4c')."""
    rec, x = ground(tmp_path)
    fake = "ev_sha256:" + "f" * 64
    q = dict(input_payload("query", 3), copied_from={"seq": 0, "event_digest": fake, "payload_digest": "0" * 64})
    assert "L7" in props(rec, event(rec, "input", MODEL, q, boundary=TAG))
    from fable_constructor.record import sha256 as RS
    ga, gc, gb = tmp_path / "a", tmp_path / "c", tmp_path / "b"
    for g in (ga, gc, gb):
        g.mkdir()
    ra, _ = ground(ga)
    rc = new(gc)                                  # a log of its own, holding no event of A's
    rc.append("source", MODEL, source_payload("world C\nend\n"), boundary=TAG)
    rb = new(gb, "b.log")
    la, lc_ = ra.events[-1], rc.events[-1]
    p1 = rb.append("input", SCRIPT, input_payload("prior_record", {"event_digest": la["digest"], "file": "a/log.jsonl",
                                                                   "seq": la["seq"], "sha256": LC.file_sha256(ra.path)}))
    rb.append("input", SCRIPT, input_payload("prior_record", {"event_digest": lc_["digest"], "file": "c/log.jsonl",
                                                              "seq": lc_["seq"], "sha256": LC.file_sha256(rc.path)}))
    src0 = ra.events[5]                           # A's runner input
    body = dict(src0["payload"])
    raw_append(rb, "input", SCRIPT, dict(body, copied_from={"seq": src0["seq"], "event_digest": src0["digest"],
                                                            "payload_digest": RS(body)}), reads=[p1["digest"]])
    rep = LC.check_log(rb.path, priors={str(ra.path): LC.check_log(ra.path), str(rc.path): LC.check_log(rc.path)})
    assert not any(b["property"] == "L7" for b in rep["breaks"]), rep["breaks"]
    # the same copy said to come from C's event: not C's payload
    raw_append(rb, "input", SCRIPT, dict(body, copied_from={"seq": src0["seq"], "event_digest": src0["digest"],
                                                            "payload_digest": RS(body)}), reads=[rb.events[1]["digest"]])
    rep = LC.check_log(rb.path, priors={str(ra.path): LC.check_log(ra.path), str(rc.path): LC.check_log(rc.path)})
    assert [b["seq"] for b in rep["breaks"] if b["property"] == "L7"] == [rb.events[-1]["seq"]]


def test_o4_as_built(tmp_path) -> None:
    """Ruling 1.7: an outcome source may read another outcome source (probe 6); one cell read is enough (probe 6b:
    O4 does not hold that every outcome the text states is among its reads, since the package does not read the
    text); reading only a world statement is not (O4)."""
    rec, x = ground(tmp_path)
    o1 = rec.append("source", SCRIPT, source_payload(json.dumps({"verdict": "holds"})), reads=[x["cell"]["digest"]])
    assert refused(rec, "source", SCRIPT, source_payload(json.dumps({"summary": {"verdict": "holds"}})),
                   reads=[o1["digest"]]) is None
    assert refused(rec, "source", SCRIPT, source_payload(json.dumps({"other": [{"verdict": "fails"}] * 50})),
                   reads=[x["cell"]["digest"]]) is None
    assert "O4" in props(rec, event(rec, "source", SCRIPT, source_payload(json.dumps({"verdict": "fails"})),
                                    reads=[x["w"]["digest"]]))


def test_a_scripts_variant_and_account_block_are_subjects(tmp_path) -> None:
    """Ruling 1.8: the review's probe 1b (a script's variant reading a report of a cell) breaks O3; a script's
    variant or account_block filed after the first cell breaks O2; a model's variant is no subject."""
    rec, x = ground(tmp_path)
    rep = rec.append("source", SCRIPT, source_payload(json.dumps({"rows": [{"verdict": "fails"}]})),
                     reads=[x["cell"]["digest"]])
    v = input_payload("variant", {"account": "A", "label": "v"})
    assert {"O2", "O3"} <= props(rec, event(rec, "input", SCRIPT, v, reads=[rep["digest"]]))
    assert props(rec, event(rec, "input", SCRIPT, v, reads=[x["src"]["digest"]])) == {"O2"}
    blk = input_payload("account_block", {"account": "A", "source": x["src"]["digest"], "language": "L1",
                                          "text": "account A\nend"})
    assert "O2" in props(rec, event(rec, "input", SCRIPT, blk, reads=[x["src"]["digest"]]))
    assert props(rec, event(rec, "input", MODEL, v, reads=[rep["digest"]], boundary=TAG)) == set()


def test_c5_c7_c8(tmp_path) -> None:
    """Ruling 1.9: a comparison that reads no draws and no summaries (C5); an opening of something other than a
    sealed world, an opening naming another commitment, a statement sealed_by an input it reads no opening of (C7);
    an admission naming another world's digest and an acceptance not reading what it accepts (C8)."""
    rec, x = ground(tmp_path)
    tol = rec.append("input", MODEL, input_payload("tolerance", {"t": 1}), boundary=TAG)
    assert "C5" in props(rec, event(rec, "comparison", SCRIPT, {"match": True}, reads=[tol["digest"]]))
    sw = rec.append("input", SCRIPT, input_payload("sealed_world", {"commitment": "c" * 64, "try": 1}))
    op = {"salt": "00", "file_sha256": "f", "commitment": "c" * 64, "matches": True}
    assert props(rec, event(rec, "opening", SCRIPT, op, reads=[sw["digest"]])) == set()
    assert "C7" in props(rec, event(rec, "opening", SCRIPT, op, reads=[tol["digest"]]))
    assert "C7" in props(rec, event(rec, "opening", SCRIPT, dict(op, commitment="e" * 64), reads=[sw["digest"]]))
    content = {"x": 1}
    pay = {"text": "world H\nend", "language": "L5", "parser": {}, "block_kind": "world", "content": content,
           "content_digest": statement_digest("world", content), "sealed_by": sw["payload"]["content_digest"],
           "id": "H", "name": None}
    assert "C7" in props(rec, event(rec, "statement", MODEL, pay, boundary=TAG))
    adm = {"world_content_digest": x["w2"]["payload"]["content_digest"]}
    assert props(rec, event(rec, "admission", PERSON, {"world_content_digest": x["w"]["payload"]["content_digest"]},
                            reads=[x["w"]["digest"]], boundary=TAG)) == set()
    assert "C8" in props(rec, event(rec, "admission", PERSON, adm, reads=[x["w"]["digest"]], boundary=TAG))
    assert "C8" in props(rec, event(rec, "acceptance", PERSON, {"event": x["w"]["digest"]}, boundary=TAG))


def test_r7_and_p3_vary(tmp_path) -> None:
    """Ruling 1.9, the review's probe_vary: a vary as replay writes it breaks nothing; a whole-payload digest breaks
    P3.vary; a wrong label, a difference left unsaid, a read too many and the two sides swapped each break R7."""
    rec, x = _cells_ground(tmp_path)
    old = rec.append("input", MODEL, input_payload("run", {"cap": 1}), boundary=TAG)
    c_old = raw_append(rec, "compile", SCRIPT, compile_payload(), reads=[x["js"]["digest"], x["a"]["digest"]])
    k_old = raw_append(rec, "check", CHECKER, {"result": {"status": "certified", "verdict": "holds"}, "rerun": None},
                       reads=[c_old["digest"]])
    new_ = rec.append("input", MODEL, input_payload("run", {"cap": 2}), boundary=TAG)
    c_new = raw_append(rec, "compile", SCRIPT, compile_payload(target_content_digest="target_sha256:other"),
                       reads=[x["js"]["digest"], x["a"]["digest"]])
    k_new = raw_append(rec, "check", CHECKER, {"result": {"status": "certified", "verdict": "fails"}, "rerun": None},
                       reads=[c_new["digest"]])

    def vary():
        return {"changed": {"role": "run", "old": {"event": old["digest"], "content_digest": old["payload"]["content_digest"]},
                            "new": {"event": new_["digest"], "content_digest": new_["payload"]["content_digest"]}},
                "pairs": [{"key": ["A"], "old": k_old["digest"], "new": k_new["digest"], "label": "different targets",
                           "fields": ["verdict"], "differ": True}], "supporting": {}}
    reads = [old["digest"], new_["digest"], k_old["digest"], k_new["digest"]]
    assert props(rec, event(rec, "vary", SCRIPT, vary(), reads=reads)) == set()
    bad = vary()
    bad["changed"]["old"]["content_digest"] = content_digest("input", old["payload"])
    assert props(rec, event(rec, "vary", SCRIPT, bad, reads=reads)) == {"P3.vary"}
    bad = vary()
    bad["pairs"][0]["label"] = "same target"
    assert props(rec, event(rec, "vary", SCRIPT, bad, reads=reads)) == {"R7"}
    bad = vary()
    bad["pairs"][0]["fields"], bad["pairs"][0]["differ"] = [], False
    assert props(rec, event(rec, "vary", SCRIPT, bad, reads=reads)) == {"R7"}
    assert props(rec, event(rec, "vary", SCRIPT, vary(), reads=reads + [x["w"]["digest"]])) == {"R7"}
    bad = vary()
    bad["pairs"][0]["old"], bad["pairs"][0]["new"] = k_new["digest"], k_old["digest"]
    assert props(rec, event(rec, "vary", SCRIPT, bad, reads=reads)) == {"R7"}


def test_the_widenings_as_narrowed(tmp_path) -> None:
    """The rulings on the widenings of 7.6: a script filing a judgment's role is refused (W4), but for M1's
    script-stated judgment; a refusal reads what the kind it names may read; an at_state compile may take a source as
    its account only when the source reaches no verdict (the review's probe 7c)."""
    rec, x = ground(tmp_path)
    for r in ("restatement_judgment", "steering_reading", "retention_criterion", "criterion_table", "target",
              "base_world"):
        assert "W4" in props(rec, event(rec, "input", SCRIPT, input_payload(r, {"judged": "by a script"}))), r
    assert "W4" in props(rec, event(rec, "input", SCRIPT, input_payload("contrary", {"w": 1}), reads=[x["w"]["digest"]]))
    stated = input_payload("restatement_judgment", {"judgment": "no_component_restates", "stated_by": SCRIPT["name"],
                                                    "statement": "stated only so that the mode runs; nobody judged it"})
    assert props(rec, event(rec, "input", SCRIPT, stated)) == set()
    for r in S.SCRIPT_ROLES:
        if r not in ("restatement_judgment",):
            assert "W4" not in props(rec, event(rec, "input", SCRIPT, input_payload(r, {"v": 1}))), r
    js = raw_append(rec, "job_set", SCRIPT, {"form": "at_state", "target_content_digest": "t",
                                             "jobs": [{"job": "j", "question": "q"}]})
    assert "G2" in props(rec, event(rec, "refusal", SCRIPT, {"code": "x"}, reads=[js["digest"], x["a"]["digest"]]))
    assert props(rec, event(rec, "refusal", SCRIPT, {"code": "x", "refuses": "compile"},
                            reads=[js["digest"], x["a"]["digest"]])) == set()
    assert "G1" in props(rec, event(rec, "refusal", SCRIPT, {"code": "x", "refuses": "nothing"}, reads=[x["a"]["digest"]]))
    d = tmp_path / "c"
    d.mkdir()
    rec, x = _cells_ground(d)
    jsa = raw_append(rec, "job_set", SCRIPT, {"form": "at_state", "target_content_digest": content_digest("target", {"o": 1}),
                                              "jobs": [{"job": "q", "question": {"question_id": "q"}}]}, reads=[x["w"]["digest"]])
    outsrc = rec.append("source", SCRIPT, source_payload(json.dumps({"verdict": "fails"})), reads=[x["cell"]["digest"]])
    assert "C1.source" in props(rec, event(rec, "compile", SCRIPT, compile_payload(), reads=[jsa["digest"], outsrc["digest"]]))
    assert "C1.source" not in props(rec, event(rec, "compile", SCRIPT, compile_payload(),
                                               reads=[jsa["digest"], x["src"]["digest"]]))


def test_c2_v0(tmp_path) -> None:
    """Ruling 2.5: record.py's own rule on what a check reads, reported as C2.v0: a check reading no compile, or two."""
    rec, x = _cells_ground(tmp_path)
    c1 = raw_append(rec, "compile", SCRIPT, compile_payload(), reads=[x["jsd"]["digest"], x["a"]["digest"]])
    c2 = raw_append(rec, "compile", SCRIPT, compile_payload(), reads=[x["jsd"]["digest"], x["b"]["digest"]])
    chk = {"result": {"status": "certified", "verdict": "holds"}, "rerun": None, "form": "compile_down",
           "call": {"ledger_passed": False, "new_ledger_entry_passed": False}, "checker": {}, "judgment": None,
           "context": None, "label": None}
    assert "C2.v0" in props(rec, event(rec, "check", CHECKER, chk, reads=[x["family"]["digest"]]))
    assert "C2.v0" in props(rec, event(rec, "check", CHECKER, chk, reads=[c1["digest"], c2["digest"]]))
    assert "C2.v0" not in props(rec, event(rec, "check", CHECKER, chk, reads=[c1["digest"]]))
