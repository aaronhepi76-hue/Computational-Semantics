"""M3, 'Done when' (a) to (e) (02_milestones.md), as the M2 specification
(semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md) settles them, against the
expectations filed first (fixtures/m3/expected_m3.json). The record is src/fable_constructor; the case is
fixtures/m3/m3_driver.py. Choices are those of 06_m3_record_as_built.md.

Run: FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_constructor/test_m3.py -q -p no:cacheprovider
"""
from __future__ import annotations

import json
import os
import shutil
import sys
from collections import Counter

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
M3 = os.path.join(HERE, "fixtures", "m3")
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
if REPO not in sys.path:
    sys.path.insert(0, REPO)
sys.path.insert(0, M3)

import m3_driver as D  # noqa: E402

from fable_constructor import Record, RecordError, canonical, event_digest  # noqa: E402
from fable_constructor import derive as DV  # noqa: E402
from fable_constructor.cells import checker_provenance, effective, versions_string  # noqa: E402
from fable_constructor.replay import NotAReplay, replay  # noqa: E402

E = json.load(open(os.path.join(M3, "expected_m3.json")))


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


# ------------------------------------------------------------------------------------------------ fixtures

@pytest.fixture(scope="module")
def m1rec(tmp_path_factory):
    out = os.environ.get("M3_RECORD_DIR") or str(tmp_path_factory.mktemp("m3_record"))
    path = os.path.join(out, "m1_record.jsonl")
    if os.path.exists(path):
        os.remove(path)
    built = D.build_m1_record(path, progress=lambda m: log(f"M3 record: {m}"))
    built["path"] = path
    return built


@pytest.fixture(scope="module")
def replayed(m1rec):
    rec, ctx = m1rec["rec"], m1rec["ctx"]
    n = len(rec.events)
    ev, results = replay(rec, REPO, parsers=D.parsers(), recompilers=D.recompilers(), runners=D.runners(),
                         derive=D.derive_readings(rec, ctx))
    return {"event": ev, "results": results, "n_before": n}


@pytest.fixture(scope="module")
def varied(m1rec, replayed):
    rec = m1rec["rec"]
    before = [e["digest"] for e in rec.events]
    v = D.run_vary_w3p(rec, m1rec["ctx"], progress=lambda m: log(f"M3 vary: {m}"))
    v["before"] = before
    return v


# ------------------------------------------------------------------------------------------------ checker

def test_checker_as_m1(m1rec) -> None:
    """Rules: the commit of the last change to src/fable_harness, a clean tree and the versions are M1's."""
    ck = m1rec["ctx"]["checker"]
    want = {k: v for k, v in E["checker"].items() if not k.startswith("_")}
    assert ck == want, f"the checker is {ck}, M1's run of record was {want}"
    assert versions_string(ck["versions"]) == "python=3.12.3;z3-solver=5.5.0.0;clingo=5.8.3;pydantic=2.14.4"


# ------------------------------------------------------------------------------------------------ (a)

def test_a_record(m1rec) -> None:
    rec, ctx, want = m1rec["rec"], m1rec["ctx"], E["a"]["record"]
    got = {"b_one_target_checks": len(ctx["b_checks"]), "b_at_state_checks": len(ctx["b_at_state"]),
           "a_compile_down_checks": len(ctx["a_checks"]), "a_at_state_checks": len(ctx["a_at_state"]),
           "runner_cells_part_A": sum(1 for e in ctx["runner"] if e["payload"]["part"] == "A"),
           "runner_cells_part_B": sum(1 for e in ctx["runner"] if e["payload"]["part"] == "B"),
           "refused_blocks": sorted(ctx["ev"]["refusals"]),
           "job_set_forms": sorted({e["payload"]["form"] for e in rec.of_kind("job_set")})}
    assert got == {k: want[k] for k in got}
    again = Record.load(m1rec["path"])
    assert (len(again.events) == len(rec.events)) is want["loads_clean"]
    seq = {e["digest"]: e["seq"] for e in rec.events}
    assert all(seq[r] < e["seq"] for e in rec.events for r in e["reads"]) is want["every_reads_earlier"]
    log(f"M3 record: {len(rec.events)} events, {os.path.getsize(m1rec['path']) / 1e6:.1f} MB; kinds "
        f"{dict(Counter(e['kind'] for e in rec.events))}")


def test_a_replay_same(m1rec, replayed) -> None:
    """Section 4.1: every statement re-parsed, every spec recompiled, every check and runner cell re-run, and the
    derived values recomputed, all the same; a timed-out cell would be compared through its re-run (S2)."""
    p = replayed["event"]["payload"]
    log(f"M3 replay summary: {p['summary']}; timeouts recorded "
        f"{sum(1 for r in p['checks'] if r['timeouts']['recorded'])}, on replay {sum(1 for r in p['checks'] if r['timeouts']['replay'])}")
    w = E["a"]["replay"]
    diff = [r for r in p["checks"] + p["runner_cells"] if r["outcome"] != "same"]
    assert (not diff) is w["every_cell_same"], json.dumps(diff[:5], indent=1)[:3000]
    assert all(r["outcome"] == "same" for r in p["statements"]) is w["statements_same"]
    assert all(r["outcome"] == "same" for r in p["compiles"]) is w["compiles_same"], \
        [r for r in p["compiles"] if r["outcome"] != "same"][:3]
    dd = [r for r in p["derived"] if r["outcome"] != "same"]
    assert (not dd) is w["derived_same"], dd[:5]
    assert len(p["checks"]) == sum(E["a"]["record"][k] for k in ("b_one_target_checks", "b_at_state_checks",
                                                                  "a_compile_down_checks", "a_at_state_checks"))
    assert p["is_replay"] is True


def test_a_replay_gives_m1_tables(m1rec, replayed) -> None:
    """Replay of the record compared with M1's run of record and the pinned values, field by field (4.1)."""
    rec, ctx = m1rec["rec"], m1rec["ctx"]
    eff = {d: effective(r["result"], r["rerun"]) for d, r in replayed["results"].items() if "result" in r}
    runner_res = {d: r for d, r in replayed["results"].items() if "result" not in r}
    t = D.tables(rec, ctx["b_checks"], ctx["b_at_state"], ctx["a_checks"], ctx["a_at_state"], ctx["all_states"],
                 ctx["worlds"], eff=eff)
    want = E["a"]["compare_with_m1_cells"]
    for label, tt, rt in (("replay", t, runner_res), ("record as filed", None, None)):
        if tt is None:  # the record as filed gives the same comparison
            tt = D.tables(rec, ctx["b_checks"], ctx["b_at_state"], ctx["a_checks"], ctx["a_at_state"], ctx["all_states"], ctx["worlds"])
        bad = D.compare_with_m1(tt, D.runner_table(rec, ctx["runner"], rt), rec, ctx)
        lines = [f"{d['name']}: got {json.dumps(d['got'], default=str)[:300]}, M1 {json.dumps(d['m1'], default=str)[:300]}" for d in bad]
        assert (not bad) is want["every_field_equal"], label
        assert sorted(d["name"] for d in bad) == sorted(want["differences"]), f"{label}:\n" + "\n".join(lines[:40])
        for d in bad:  # each named difference is the origin's no_receipt alone, the derived rule against M1's stored value
            assert {k for k in d["m1"] if d["m1"][k] != d["got"].get(k)} == {"no_receipt"}, lines
            assert (d["got"]["no_receipt"], d["m1"]["no_receipt"]) == tuple(want["difference_values"]["derived_vs_m1"])
    assert (len(t["a"]), len(t["b"])) == (E["a"]["compare_with_pinned"]["a_cells"], E["a"]["compare_with_pinned"]["b_cells"])


def test_a_boundary_tag_through_loader_record(m1rec) -> None:
    rec = m1rec["rec"]
    want = E["a"]["boundary_tag"]["candidate.author_boundary_tag"]
    vals = {e["payload"]["loader_record"]["loader_filled"].get("candidate.author_boundary_tag") for e in rec.of_kind("compile")}
    assert vals == {want}


def test_a_no_receipt(m1rec) -> None:
    rec, ctx, w = m1rec["rec"], m1rec["ctx"], E["a"]["no_receipt"]
    b = {(c["payload"]["label"]["variant"], DV.no_receipt(rec, c)) for c in ctx["b_checks"]}
    assert {nr for v, nr in b if v == "G"} == {w["G"]} and {nr for v, nr in b if v != "G"} == {w["every_O_variant"]}
    a = {(c["payload"]["label"]["variant"], c["payload"]["label"]["job"], DV.no_receipt(rec, c)) for c in ctx["a_checks"]}
    assert {nr for v, j, nr in a if v == "G"} == {w["a_G"]}
    assert {j: nr for v, j, nr in a if v == "O"} == w["a_O"]
    r = {e["payload"]["key"]: DV.no_receipt(rec, e) for e in ctx["runner"]}
    assert {v for k, v in r.items() if k.startswith("G/follows/")} == {w["runner_G_follows"]}
    assert {v for k, v in r.items() if not k.startswith("G/follows/")} == {w["every_other_runner_cell"]}


def test_a_worlds_unadmitted_conjectures(m1rec) -> None:
    rec, ctx, w = m1rec["rec"], m1rec["ctx"], E["a"]["worlds"]
    seen = [x for c in ctx["b_checks"] for x in DV.cell_worlds(rec, c)["contract"]]
    assert all(not x["admitted"] for x in seen) is w["every_contract_world_unadmitted"]
    assert all(x["conjecture"] for x in seen) is w["every_contract_world_conjecture"]
    assert DV.cell_worlds(rec, ctx["a_checks"][0]) is None


def test_a_completeness_and_separation(m1rec) -> None:
    rec, ctx = m1rec["rec"], m1rec["ctx"]
    c = DV.completeness(rec, ctx["ev"]["family"]["digest"], ctx["b_job_sets"])
    assert (c["cells"], c["complete"]) == (E["a"]["completeness"]["one_target_cells"], E["a"]["completeness"]["complete"])
    pairs = DV.separating_pairs(rec, ctx["b_checks"])
    by_run = Counter(rec.get(p["cells"][0])["payload"]["label"]["run"] for p in pairs)
    log(f"M3 separating pairs by run: {dict(by_run)}")
    assert all(by_run[r] > 0 for r in E["a"]["separation"]["nonempty_in"])
    assert all(by_run[r] == 0 for r in E["a"]["separation"]["empty_in"])
    assert DV.duplicate_filings(rec) == []
    log(f"M3 narrowing after refutation (derived, reported): {len(DV.narrowing_after_refutation(rec))}")


def test_a_replay_refused_for_another_checker(m1rec, replayed) -> None:
    rec = m1rec["rec"]
    n = len(rec.events)
    other = json.loads(json.dumps(m1rec["ctx"]["checker"]))
    other["versions"]["z3-solver"] = "0.0"
    with pytest.raises(NotAReplay):
        replay(rec, REPO, checker_now=other, only=lambda e: e["kind"] == "check" and e["seq"] < 10)
    assert len(rec.events) == n, "a refused replay filed an event"


# ------------------------------------------------------------------------------------------------ (b)

def test_b_no_earlier_event_changed(m1rec, varied) -> None:
    rec = m1rec["rec"]
    assert [e["digest"] for e in rec.events[: len(varied["before"])]] == varied["before"]
    again = Record.load(m1rec["path"])
    assert [e["digest"] for e in again.events[: len(varied["before"])]] == varied["before"]


def test_b_vary_as_s3(m1rec, varied) -> None:
    rec, ctx, w = m1rec["rec"], m1rec["ctx"], E["b"]
    assert len(varied["new_checks"]) == w["new_one_target_checks"]
    assert len(varied["new_at"]) == w["new_at_state_checks"]
    assert len(varied["reused_at"]) == w["at_state_reused"]
    comp = lambda c: DV.reads_of(rec, c, "compile")[0]["payload"]  # noqa: E731
    old_t = {comp(c)["target_content_digest"] for c in ctx["b_checks"]}
    new_t = {comp(c)["target_content_digest"] for c in varied["new_checks"]}
    assert (not (old_t & new_t)) is w["target_digest_changed"]
    old_q = {comp(c)["question_content_digest"] for c in ctx["b_checks"]}
    new_q = {comp(c)["question_content_digest"] for c in varied["new_checks"]}
    assert (not (old_q & new_q)) is w["every_question_digest_changed"]
    old_tr = {comp(c)["transport_content_digest"] for c in ctx["b_checks"]}
    new_tr = {comp(c)["transport_content_digest"] for c in varied["new_checks"]}
    assert (not (old_tr & new_tr)) is w["every_transport_digest_changed"]
    pairs = varied["vary"]["payload"]["pairs"]
    both = [p for p in pairs if p["old"] and p["new"]]
    assert len(both) == w["pairs"]["paired_old_and_new"]
    assert sum(1 for p in pairs if p["new"] and not p["old"]) == w["pairs"]["new_only"]
    assert {p["label"] for p in both} == {w["pairs"]["label"]}
    status_diff = [p for p in both if {"status", "conjunct_status"} & set(p["fields"])]
    other_diff = Counter(f for p in both for f in p["fields"])
    log(f"M3 vary: fields that differ between old and new cells of the same job: {dict(other_diff)}")
    assert (not status_diff) is w["old_jobs_status_and_conjuncts_as_on_the_old_target"], status_diff[:5]
    assert varied["vary"]["payload"]["changed"]["role"] == "job_family"


def _cells_by(rec, checks):
    out = {}
    for c in checks:
        lab = c["payload"]["label"]
        out[(lab["run"], lab["bound"], lab["variant"], lab["job"])] = effective(c["payload"]["result"], c["payload"]["rerun"])
    return out


def test_b_w3p_cells(m1rec, varied) -> None:
    rec, w = m1rec["rec"], E["b"]["W3p"]
    cells = _cells_by(rec, varied["new_checks"])
    bad = []
    for (run, bound, v, job), e in cells.items():
        if job != "W3p":
            continue
        if run == "strengthened_v2_unassigned":
            want = (w["unassigned"]["status"], w["unassigned"]["NonCircular"], w["unassigned"]["nc_failed_clause"])
            got = (e["status"], (e["conjunct_status"] or {}).get("NonCircular"), e["nc_failed_clause"])
        elif v == "G":
            want, got = "certified", e["status"]
        elif v == "O_anch":
            want, got = ("refuted", "eW3p"), (e["status"], (e["counterexample"] or {}).get("pair"))
        else:
            want, got = ("refuted", "id"), (e["status"], (e["counterexample"] or {}).get("pair"))
        if got != want:
            bad.append(f"{run}/{bound}/{v}/W3p: {got} != {want}")
    ats = {(c["payload"]["label"]["run"], c["payload"]["label"]["bound"], c["payload"]["label"]["variant"]):
           effective(c["payload"]["result"], c["payload"]["rerun"]) for c in varied["new_at"]}
    for (run, bound, v), e in ats.items():
        f1 = (e["conjunct_status"] or {}).get("F1")
        if v == "G":
            if f1 != w["at_state"]["G_F1"]:
                bad.append(f"at-state {run}/{bound}/G W3p F1 {f1}")
        else:
            ce = e.get("counterexample") or {}
            got = (f1, ce.get("direction"), (ce.get("z") or {}).get("p1"))
            want = (w["at_state"]["every_O_variant_F1"], w["at_state"]["direction"], w["at_state"]["target_side_p1"])
            if got != want:
                bad.append(f"at-state {run}/{bound}/{v} W3p {got} != {want}")
    assert not bad, "\n".join(bad)


def test_b_counts_and_readings(m1rec, varied) -> None:
    rec, ctx, w = m1rec["rec"], m1rec["ctx"], E["b"]
    t = D.tables(rec, varied["new_checks"], varied["reused_at"] + varied["new_at"], [], [], varied["all_states"], varied["worlds"])
    bad = []
    for run in ("strengthened_v1", "strengthened_v2_assigned"):
        for bound in ("pos", "nopos"):
            cs = {k: c for k, c in t["b"].items() if k.startswith(f"{run}/{bound}/")}
            n = {"cells": len(cs), "certified": sum(c["status"] == "certified" for c in cs.values()),
                 "refuted": sum(c["status"] == "refuted" for c in cs.values())}
            if n != w["counts_per_configuration_with_assignment_or_v1"]:
                bad.append(f"{run}/{bound} counts {n}")
            r = {"asked_with_assignment_or_v1": sum(c["r1"]["value"] is not None for c in cs.values()),
                 **{k: sum(c[k]["value"] is True for c in cs.values()) for k in ("r1", "r1_model_side", "r2", "r3")}}
            if r != w["readings_per_configuration"]:
                bad.append(f"{run}/{bound} readings {r}")
            und = [k for k, c in cs.items() if c["r1"]["value"] is not None and None in (c["r2"]["value"], c["r3"]["value"])]
            if und:
                bad.append(f"{run}/{bound} undecided readings {und}")
    assert not bad, "\n".join(bad)


def test_b_relation_refuses_mixed_digests(m1rec, varied) -> None:
    rec, ctx = m1rec["rec"], m1rec["ctx"]
    one = [c for c in varied["new_checks"] if c["payload"]["label"]["run"] == "strengthened_v1" and c["payload"]["label"]["bound"] == "pos"]
    assert DV.relation_cells(rec, one) == one
    old = [c for c in ctx["b_checks"] if c["payload"]["label"]["run"] == "strengthened_v1" and c["payload"]["label"]["bound"] == "pos"]
    with pytest.raises(RecordError) as e:
        DV.relation_cells(rec, old[:3] + one[:3])
    assert (e.value.code == "mixed_digests") is E["b"]["mixing_refused"]


def test_b_w3p_unadmitted_conjecture(m1rec, varied) -> None:
    rec = m1rec["rec"]
    st = DV.world_status(rec, varied["w3p"]["payload"]["content_digest"])
    assert (not st["admitted"] and st["conjecture"]) is E["b"]["W3p_unadmitted_conjecture"]


# ------------------------------------------------------------------------------------------------ (c)

PERSON = {"name": "a person", "as": "person"}
MODEL = {"name": "a model session", "as": "model"}
SCRIPT = {"name": "a script", "as": "script"}


def small_record(tmp_path) -> tuple[Record, dict]:
    rec = Record(str(tmp_path / "small.jsonl"), clock=lambda: "2026-12-17T00:00:00+00:00")
    w = rec.append("statement", MODEL, {"text": "world X", "language": "L2", "parser": {}, "content": {}, "content_digest": "stmt_sha256:x"},
                   boundary="inside_beta")
    return rec, w


def test_c_refused_on_append(tmp_path) -> None:
    rec, w = small_record(tmp_path)
    cases = {
        "writer missing": dict(kind="input", writer=None, payload={"role": "query", "value": 1}, boundary="inside_beta"),
        "writer without name": dict(kind="input", writer={"as": "model"}, payload={"role": "query", "value": 1}, boundary="inside_beta"),
        "writer.as not a kind of writer": dict(kind="input", writer={"name": "x", "as": "oracle"}, payload={"role": "query", "value": 1}, boundary="inside_beta"),
        "boundary missing for a model": dict(kind="input", writer=MODEL, payload={"role": "query", "value": 1}),
        "boundary missing for a person": dict(kind="input", writer=PERSON, payload={"role": "query", "value": 1}),
        "boundary not a tag": dict(kind="input", writer=MODEL, payload={"role": "query", "value": 1}, boundary="inside"),
        "a machine writer stating outside_beta": dict(kind="input", writer=SCRIPT, payload={"role": "query", "value": 1}, boundary="outside_beta"),
        "admission by a model": dict(kind="admission", writer=MODEL, payload={"world_content_digest": "stmt_sha256:x"}, reads=[w["digest"]], boundary="inside_beta"),
        "acceptor not a person": dict(kind="input", writer=MODEL, payload={"role": "query", "value": 1}, boundary="inside_beta", acceptor=MODEL),
        "reads naming no earlier event": dict(kind="input", writer=MODEL, payload={"role": "query", "value": 1}, boundary="inside_beta", reads=["ev_sha256:nothing"]),
    }
    refused = []
    for name, kw in cases.items():
        n = len(rec.events)
        try:
            rec.append(**kw)
        except RecordError:
            refused.append(name)
        assert len(rec.events) == n
    # a check of the one_target form without its family
    fam = rec.append("input", MODEL, {"role": "job_family", "value": {}}, boundary="inside_beta")
    var = rec.append("input", MODEL, {"role": "variant", "value": {}}, boundary="inside_beta")
    js = rec.append("job_set", SCRIPT, {"form": "one_target", "target_content_digest": "target_sha256:x", "jobs": []}, reads=[fam["digest"]])
    comp = rec.append("compile", SCRIPT, {"spec": {}, "compiler": {}, "loader_record": {}, "spec_content_digest": "", "target_content_digest": ""},
                      reads=[js["digest"], var["digest"]])
    try:
        rec.append("check", {"name": "checker", "as": "checker"}, {"result": {}, "call": {}, "checker": {}}, reads=[comp["digest"]])
    except RecordError:
        refused.append("a check of the one_target form without its family")
    assert refused == E["c"]["refused_on_append"]
    # and what the record accepts: a person's admission and acceptance; the world stays a conjecture
    adm = rec.append("admission", PERSON, {"world_content_digest": "stmt_sha256:x", "read": "nothing"}, reads=[w["digest"]], boundary="outside_beta")
    rec.append("acceptance", PERSON, {"event": comp["digest"]}, reads=[comp["digest"]], boundary="outside_beta")
    st = DV.world_status(rec, "stmt_sha256:x")
    assert st["admitted"] and st["conjecture"] and adm["digest"] in st["from_events"]
    assert DV.acceptance(rec, comp["digest"])["accepted"] and not DV.acceptance(rec, js["digest"])["accepted"]
    Record.load(rec.path)


def _rewrite(path: str, events: list[dict]) -> None:
    with open(path, "w") as f:
        for e in events:
            f.write(canonical(e).decode("ascii") + "\n")


def test_c_refused_on_load(tmp_path) -> None:
    rec, _ = small_record(tmp_path)
    rec.append("input", MODEL, {"role": "query", "value": 1}, boundary="inside_beta")
    refused = []
    for name, field in (("an event line without writer", "writer"), ("an event line without boundary", "boundary")):
        evs = json.loads(json.dumps(rec.events))
        del evs[1][field]
        evs[1]["digest"] = event_digest(evs[1])
        p = str(tmp_path / f"no_{field}.jsonl")
        _rewrite(p, evs)
        shutil.copy(rec.head_path, p + ".head")
        with open(p + ".head", "w") as f:
            json.dump({"seq": 1, "digest": evs[1]["digest"]}, f)
        try:
            Record.load(p)
        except RecordError as e:
            if e.code == "missing_field" and e.seq == 1:
                refused.append(name)
    assert refused == E["c"]["refused_on_load"]


# ------------------------------------------------------------------------------------------------ (d)

def test_d_edit_of_an_earlier_event(m1rec, varied, tmp_path) -> None:
    """Decision 13b, on a copy of the M1 record: an edit leaving the chain broken is refused at the edited event;
    an edit with every later digest and prev recomputed is refused at the head."""
    src = m1rec["path"]
    evs = [json.loads(x) for x in open(src)]
    k = 40
    assert evs[k]["kind"] in ("statement", "input", "job_set", "compile", "check")
    w = E["d"]
    # chain left broken
    a = str(tmp_path / "edited_broken.jsonl")
    e1 = json.loads(json.dumps(evs))
    e1[k]["payload"]["edited"] = True
    _rewrite(a, e1)
    shutil.copy(src + ".head", a + ".head")
    with pytest.raises(RecordError) as x:
        Record.load(a)
    assert (x.value.code, x.value.seq) == (w["edit_chain_left_broken"]["code"], k)
    # chain recomputed
    b = str(tmp_path / "edited_rechained.jsonl")
    e2 = json.loads(json.dumps(evs))
    e2[k]["payload"]["edited"] = True
    old_to_new = {}
    for i in range(k, len(e2)):
        e2[i]["reads"] = [old_to_new.get(r, r) for r in e2[i]["reads"]]
        if i > 0:
            e2[i]["prev"] = e2[i - 1]["digest"]
        new = event_digest(e2[i])
        old_to_new[e2[i]["digest"]] = new
        e2[i]["digest"] = new
    _rewrite(b, e2)
    shutil.copy(src + ".head", b + ".head")
    with pytest.raises(RecordError) as y:
        Record.load(b)
    assert y.value.code == w["edit_chain_recomputed"]["code"]


# ------------------------------------------------------------------------------------------------ (e)

def test_e_derivation10(tmp_path) -> None:
    rec = Record(str(tmp_path / "d10.jsonl"))
    checker = checker_provenance(REPO)
    cells = D.record_derivation10(rec, checker)
    w = E["e"]
    bad = []
    for name, want in w["calls"].items():
        r = effective(cells[name]["payload"]["result"], cells[name]["payload"]["rerun"])
        got = {"status": r["status"], **{k: (r["conjunct_status"] or {}).get(k) for k in want if k != "status"}}
        if got != want:
            bad.append(f"{name}: {got} != {want}")
    assert not bad, "\n".join(bad)
    ev, _ = replay(rec, REPO)
    p = ev["payload"]
    assert all(r["outcome"] == "same" for r in p["checks"]) is w["replay_every_cell_same"], p["checks"]
    assert len(p["checks"]) == len(w["calls"])
    assert {DV.no_receipt(rec, c) for c in cells.values()} == {w["no_receipt"]}
    with pytest.raises(RecordError) as e:
        DV.relation_cells(rec, list(cells.values()))
    assert (e.value.code == "no_family") is w["enters_no_relation"]
    assert all(DV.cell_worlds(rec, c) is None for c in cells.values())
    Record.load(rec.path)


# ------------------------------------------------------------------------------------------------ S2

def test_s2_timeout_comparison() -> None:
    """S2 on hand-written results: compared through the effective result; a timeout is never a verdict."""
    from fable_constructor.replay import compare_check
    ok = {"status": "refuted", "conjunct_status": {"F1": "false"}, "nc_failed_clause": None, "counterexample": None,
          "details_sha256": "x"}
    to = {"status": "timeout", "conjunct_status": None, "nc_failed_clause": None, "counterexample": None, "details_sha256": "y"}
    cases = {
        "both decided, same": (ok, None, ok, None),
        "recorded timeout, re-run decided, replay decided the same": (to, ok, ok, None),
        "recorded timeout with a timed-out re-run, replay decided": (to, to, ok, None),
        "recorded decided, replay timed out twice": (ok, None, to, to),
        "recorded decided, replay timed out once then decided the same": (ok, None, to, ok),
    }
    got = {k: compare_check(*v)["outcome"] for k, v in cases.items()}
    assert got == {k: v for k, v in E["s2"].items() if not k.startswith("_")}
