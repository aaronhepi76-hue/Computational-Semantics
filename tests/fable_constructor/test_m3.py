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

from fable_constructor import Record, RecordError, canonical, content_digest, event_digest, input_payload, statement_digest  # noqa: E402
from fable_constructor import derive as DV  # noqa: E402
from fable_constructor.cells import checker_provenance, effective, versions_string  # noqa: E402
from fable_constructor.replay import NotAReplay, replay  # noqa: E402
from tests.fable_constructor.conforms import assert_conforms  # noqa: E402
from tests.fable_constructor.raw_writer import raw_append  # noqa: E402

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
    b = {(D.facts(rec, c)["variant"], DV.no_receipt(rec, c)) for c in ctx["b_checks"]}
    assert {nr for v, nr in b if v == "G"} == {w["G"]} and {nr for v, nr in b if v != "G"} == {w["every_O_variant"]}
    a = {(D.facts(rec, c)["variant"], D.facts(rec, c)["world"], DV.no_receipt(rec, c)) for c in ctx["a_checks"]}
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
    by_run = Counter(D.facts(rec, rec.get(p["cells"][0]))["run"] for p in pairs)
    log(f"M3 separating pairs by run: {dict(by_run)}")
    assert all(by_run[r] > 0 for r in E["a"]["separation"]["nonempty_in"])
    assert all(by_run[r] == 0 for r in E["a"]["separation"]["empty_in"])
    want = {k: v for k, v in E["a"]["separation"]["pairs"].items() if not k.startswith("_")}
    assert {r: by_run[r] for r in want} == want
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


def test_a_labels_agree_with_reads(m1rec) -> None:
    """Ruling 5: the label the driver writes beside each cell agrees with what the events its compile reads say
    (variant, run, bound, mode, world); the tables and the vary read the latter."""
    rec, ctx = m1rec["rec"], m1rec["ctx"]
    bad = D.labels_against_reads(rec, ctx["b_checks"] + ctx["b_at_state"] + ctx["a_checks"] + ctx["a_at_state"])
    assert (not bad) is E["a"]["labels_agree_with_reads"]["value"], bad[:5]


def test_a_s7_automatic_exclusions(m1rec) -> None:
    """The review's 1.7: S7's last row fires: the loader record lists automatic exclusions on every compile (a)
    compile (compile_down sets auto_exclude_other_edits) and on no compile (b) compile."""
    rec = m1rec["rec"]
    n = Counter(e["payload"]["compiler"]["name"] for e in rec.of_kind("compile")
                if "question.scope_exclusions(automatic)" in e["payload"]["loader_record"]["loader_filled"])
    want = {k: v for k, v in E["a"]["s7_automatic_exclusions"].items() if not k.startswith("_")}
    assert {k: n[k] for k in want} == want


# ------------------------------------------------------------------------------------------------ (b)

def test_b_no_earlier_event_changed(m1rec, varied) -> None:
    rec = m1rec["rec"]
    assert [e["digest"] for e in rec.events[: len(varied["before"])]] == varied["before"]
    # the digests recomputed from the events as they stand in memory, not only the stored digest fields (review 2.6)
    assert [event_digest(e) for e in rec.events[: len(varied["before"])]] == varied["before"]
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
    assert all(not p["fields"] for p in both) is w["no_field_differs_in_pairs"]["value"], dict(other_diff)
    assert varied["vary"]["payload"]["changed"]["role"] == "job_family"
    sup = varied["vary"]["payload"]["supporting"]
    assert (len(sup["at_state_reused"]), len(sup["at_state_new"])) == (w["vary_lists_at_state_cells_read"]["reused"],
                                                                      w["vary_lists_at_state_cells_read"]["new"])
    assert set(sup["at_state_reused"] + sup["at_state_new"]) <= set(varied["vary"]["reads"])


def _cells_by(rec, checks):
    out = {}
    for c in checks:
        f = D.facts(rec, c)
        out[(f["run"], f["bound"], f["variant"], f["world"])] = effective(c["payload"]["result"], c["payload"]["rerun"])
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
    ats = {(f["run"], f["bound"], f["variant"]): effective(c["payload"]["result"], c["payload"]["rerun"])
           for c in varied["new_at"] for f in [D.facts(rec, c)]}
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
    v1pos = lambda c: (D.facts(rec, c)["run"], D.facts(rec, c)["bound"]) == ("strengthened_v1", "pos")  # noqa: E731
    one = [c for c in varied["new_checks"] if v1pos(c)]
    assert DV.relation_cells(rec, one) == one
    old = [c for c in ctx["b_checks"] if v1pos(c)]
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
CHECKER = {"name": "a checker", "as": "checker"}
RUNNER = {"name": "a runner", "as": "runner"}
WORLD_X = {"survive": {"DD": "1"}}


def small_record(tmp_path) -> tuple[Record, dict]:
    """The ground of the refusal tests, written raw (tests/fable_constructor/raw_writer.py): its statement has no id
    and no name, which record schema 1 refuses (G1; test_raw_grounds_break_what_they_say asserts it); the probes
    after it expect record.py's own codes, which `Record.append` applies first."""
    rec = Record(str(tmp_path / "small.jsonl"), clock=lambda: "2026-12-17T00:00:00+00:00")
    w = raw_append(rec, "statement", MODEL, {"text": "world X", "language": "L2", "parser": {}, "block_kind": "world",
                                        "content": WORLD_X, "content_digest": statement_digest("world", WORLD_X)},
                   boundary="inside_beta")
    return rec, w


def _compile_payload(spec: dict) -> dict:
    return {"spec": spec, "compiler": {}, "loader_record": {}, "spec_content_digest": content_digest("spec", spec),
            "target_content_digest": content_digest("target", spec.get("target_org"))}


def small_cells(rec: Record, w: dict) -> dict:
    """A job family, two variants, a family of the first, a job set, a compile of the first variant, and a check
    of it: what record.py's rules accept, as the ground for the refusals after the review. Written raw: the job set
    has no jobs (C9), the compile a bare payload (G1, D3, P3.target, P3.question) and the check one (G1, C2.form),
    which record schema 1 refuses (test_raw_grounds_break_what_they_say asserts it)."""
    ev = {"w": w}
    ev["fam"] = raw_append(rec, "input", MODEL, input_payload("job_family", {}), boundary="inside_beta")
    ev["var"] = raw_append(rec, "input", MODEL, input_payload("variant", {"name": "v"}), boundary="inside_beta")
    ev["var2"] = raw_append(rec, "input", MODEL, input_payload("variant", {"name": "v2"}), boundary="inside_beta")
    ev["family"] = raw_append(rec, "input", MODEL, input_payload("family", {"members": [{"name": "v", "event": ev["var"]["digest"]}]}),
                              reads=[ev["var"]["digest"]], boundary="inside_beta")
    ev["js"] = raw_append(rec, "job_set", SCRIPT, {"form": "one_target", "target_content_digest": "target_sha256:x", "jobs": []},
                          reads=[ev["fam"]["digest"]])
    ev["comp"] = raw_append(rec, "compile", SCRIPT, _compile_payload({}), reads=[ev["js"]["digest"], ev["var"]["digest"]])
    ev["check"] = raw_append(rec, "check", CHECKER, {"result": {}, "call": {}, "checker": {}},
                             reads=[ev["comp"]["digest"], ev["family"]["digest"]])
    return ev


def test_c_refused_on_append(tmp_path) -> None:
    rec, w = small_record(tmp_path)
    q = input_payload("query", 1)
    cases = {
        "writer missing": dict(kind="input", writer=None, payload=q, boundary="inside_beta"),
        "writer without name": dict(kind="input", writer={"as": "model"}, payload=q, boundary="inside_beta"),
        "writer.as not a kind of writer": dict(kind="input", writer={"name": "x", "as": "oracle"}, payload=q, boundary="inside_beta"),
        "boundary missing for a model": dict(kind="input", writer=MODEL, payload=q),
        "boundary missing for a person": dict(kind="input", writer=PERSON, payload=q),
        "boundary not a tag": dict(kind="input", writer=MODEL, payload=q, boundary="inside"),
        "a machine writer stating outside_beta": dict(kind="input", writer=SCRIPT, payload=q, boundary="outside_beta"),
        "admission by a model": dict(kind="admission", writer=MODEL, payload={"world_content_digest": w["payload"]["content_digest"]},
                                     reads=[w["digest"]], boundary="inside_beta"),
        "acceptor not a person": dict(kind="input", writer=MODEL, payload=q, boundary="inside_beta", acceptor=MODEL),
        "reads naming no earlier event": dict(kind="input", writer=MODEL, payload=q, boundary="inside_beta", reads=["ev_sha256:nothing"]),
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
    fam = raw_append(rec, "input", MODEL, input_payload("job_family", {}), boundary="inside_beta")
    var = raw_append(rec, "input", MODEL, input_payload("variant", {"name": "v"}), boundary="inside_beta")
    js = raw_append(rec, "job_set", SCRIPT, {"form": "one_target", "target_content_digest": "target_sha256:x", "jobs": []}, reads=[fam["digest"]])
    comp = raw_append(rec, "compile", SCRIPT, _compile_payload({}), reads=[js["digest"], var["digest"]])
    try:
        rec.append("check", CHECKER, {"result": {}, "call": {}, "checker": {}}, reads=[comp["digest"]])
    except RecordError:
        refused.append("a check of the one_target form without its family")
    assert refused == E["c"]["refused_on_append"]
    # and what the record accepts: a person's admission and acceptance; the world stays a conjecture
    wd = w["payload"]["content_digest"]
    adm = rec.append("admission", PERSON, {"world_content_digest": wd, "read": "nothing"}, reads=[w["digest"]], boundary="outside_beta")
    rec.append("acceptance", PERSON, {"event": comp["digest"]}, reads=[comp["digest"]], boundary="outside_beta")
    st = DV.world_status(rec, wd)
    assert st["admitted"] and st["conjecture"] and adm["digest"] in st["from_events"]
    assert DV.acceptance(rec, comp["digest"])["accepted"] and not DV.acceptance(rec, js["digest"])["accepted"]
    Record.load(rec.path)


# the refusal each case after the review is expected to meet (its code), so that a case refused for another
# reason does not count
AFTER_REVIEW_CODES = {
    "a check filed by a model": "writer_of_kind", "a runner cell filed by a script": "writer_of_kind",
    "a compile filed by a model": "writer_of_kind", "a compile whose only account read is a world statement": "reads",
    "a check over an empty family": "empty_family", "a check whose variant is not in its family": "not_in_family",
    "an admission naming another content digest": "admission_digest",
    "a statement whose content digest is not its content's": "content_digest",
    "an input whose content digest is not its role's and value's": "content_digest",
    "a family naming an event it does not read": "payload_ref"}


def test_c_refused_on_append_after_review(tmp_path) -> None:
    """Rulings 1 and 3 (the review's 1.4 and 1.5): who may file what, S5's refusals, and stored digests."""
    rec, w = small_record(tmp_path)
    ev = small_cells(rec, w)
    d = {k: e["digest"] for k, e in ev.items()}
    empty = raw_append(rec, "input", MODEL, input_payload("family", {"members": []}), boundary="inside_beta")
    other = raw_append(rec, "input", MODEL, input_payload("family", {"members": [{"name": "v2", "event": d["var2"]}]}),
                       reads=[d["var2"]], boundary="inside_beta")
    chk = {"result": {"status": "certified"}, "call": {}, "checker": {}}
    rc = {"verdict": "holds", "runner": {}, "runner_part": {}}
    cases = {
        "a check filed by a model": dict(kind="check", writer=MODEL, payload=chk, reads=[d["comp"], d["family"]], boundary="inside_beta"),
        "a runner cell filed by a script": dict(kind="runner_cell", writer=SCRIPT, payload=rc, reads=[d["w"]]),
        "a compile filed by a model": dict(kind="compile", writer=MODEL, payload=_compile_payload({}), reads=[d["js"], d["var"]],
                                           boundary="inside_beta"),
        "a compile whose only account read is a world statement": dict(kind="compile", writer=SCRIPT, payload=_compile_payload({}),
                                                                       reads=[d["js"], d["w"]]),
        "a check over an empty family": dict(kind="check", writer=CHECKER, payload=chk, reads=[d["comp"], empty["digest"]]),
        "a check whose variant is not in its family": dict(kind="check", writer=CHECKER, payload=chk, reads=[d["comp"], other["digest"]]),
        "an admission naming another content digest": dict(kind="admission", writer=PERSON, payload={"world_content_digest": "stmt_sha256:other"},
                                                           reads=[d["w"]], boundary="outside_beta"),
        "a statement whose content digest is not its content's": dict(
            kind="statement", writer=MODEL, boundary="inside_beta",
            payload={"text": "world Y", "language": "L2", "parser": {}, "block_kind": "world", "content": {"survive": {"DD": "1/2"}},
                     "content_digest": statement_digest("world", WORLD_X)}),
        "an input whose content digest is not its role's and value's": dict(
            kind="input", writer=MODEL, boundary="inside_beta", payload=dict(input_payload("query", 1), value=2)),
        "a family naming an event it does not read": dict(
            kind="input", writer=MODEL, boundary="inside_beta", payload=input_payload("family", {"members": [{"name": "v", "event": d["var"]}]})),
    }
    refused, codes = [], {}
    for name, kw in cases.items():
        n = len(rec.events)
        try:
            rec.append(**kw)
        except RecordError as e:
            refused.append(name)
            codes[name] = e.code
        assert len(rec.events) == n
    assert refused == E["c"]["refused_on_append_after_review"]
    assert codes == {k: AFTER_REVIEW_CODES[k] for k in refused}
    Record.load(rec.path)


def _rewrite(path: str, events: list[dict]) -> None:
    with open(path, "w") as f:
        for e in events:
            f.write(canonical(e).decode("ascii") + "\n")


def rechain(events: list[dict], k: int) -> list[dict]:
    """Every digest and prev from event k on recomputed, and every earlier digest an event names (in its reads
    and inside its payload) replaced by the new one, with the content digest of an input whose value names one
    recomputed: an edit that leaves the chain whole."""
    old_to_new: dict[str, str] = {}
    for i in range(k, len(events)):
        events[i]["reads"] = [old_to_new.get(r, r) for r in events[i]["reads"]]
        if old_to_new:
            t = json.dumps(events[i]["payload"])
            for o, n in old_to_new.items():
                t = t.replace(o, n)
            events[i]["payload"] = json.loads(t)
            p = events[i]["payload"]
            if events[i]["kind"] == "input" and "content_digest" in p:
                p["content_digest"] = input_payload(p["role"], p["value"])["content_digest"]
        if i > 0:
            events[i]["prev"] = events[i - 1]["digest"]
        new = event_digest(events[i])
        old_to_new[events[i]["digest"]] = new
        events[i]["digest"] = new
    return events


def _write_with_head(path: str, events: list[dict]) -> None:
    _rewrite(path, events)
    with open(path + ".head", "w") as f:
        json.dump({"seq": events[-1]["seq"], "digest": events[-1]["digest"]}, f)


def test_c_refused_on_load(tmp_path) -> None:
    rec, _ = small_record(tmp_path)
    rec.append("input", MODEL, input_payload("query", 1), boundary="inside_beta")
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


def test_c_refused_on_load_after_review(tmp_path) -> None:
    """Ruling 1: a stored object is digested again on load; digests named inside payloads are checked. Each copy
    has its chain and head rewritten, so only these checks can refuse it."""
    rec, w = small_record(tmp_path)
    ev = small_cells(rec, w)
    seq = {k: e["seq"] for k, e in ev.items()}
    got = {}

    def edited(name, k, edit):
        evs = json.loads(json.dumps(rec.events))
        edit(evs)
        rechain(evs, k)
        p = str(tmp_path / f"edit_{len(got)}.jsonl")
        _write_with_head(p, evs)
        try:
            Record.load(p)
            got[name] = "loads clean"
        except RecordError as e:
            got[name] = e.code

    edited("a statement's content edited, digest kept, chain and head rewritten", seq["w"],
           lambda evs: evs[seq["w"]]["payload"]["content"]["survive"].update(DD="1/7"))
    edited("a compile's spec edited, digest kept, chain and head rewritten", seq["comp"],
           lambda evs: evs[seq["comp"]]["payload"]["spec"].update(edited=True))
    edited("a payload naming an event that is not earlier (chain and head rewritten)", seq["family"],
           lambda evs: evs[seq["family"]]["payload"]["value"]["members"][0].update(event=evs[seq["comp"]]["digest"]))
    assert got == E["c"]["refused_on_load_after_review"]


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
    rechain(e2, k)  # reads and the digests named inside payloads remapped (review 2.6)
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
    # B8: the same calls with organizations compiled by validate_static_and_algebra, as test_w1_deriv10.py makes
    # them, give the recorded status and details_json (ruling 7)
    same = D.derivation10_compiled_same(cells)
    log(f"M3 (e) compiled organisations against round-tripped IR (status, details): {same}")
    assert all(a and b for a, b in same.values()) is w["compiled_orgs_same"]["value"]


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


# ------------------------------------------------------------------------------------------------ the M2 run (ruling 4)

@pytest.fixture(scope="module")
def m2rec(tmp_path_factory):
    out = os.environ.get("M3_RECORD_DIR") or str(tmp_path_factory.mktemp("m3_m2_record"))
    path = os.path.join(out, "m2_record.jsonl")
    for p in (path, path + ".head"):
        if os.path.exists(p):
            os.remove(p)
    built = D.build_m2_record(path, progress=lambda m: log(f"M3 M2 run: {m}"))
    built["path"] = path
    return built


def test_m2_run_statements_and_family(m2rec) -> None:
    """Decisions 15 and 16 on the L2 account statements: each a statement with its own identity, the family of
    variants listing them, completeness by the account each compile reads, and the family report."""
    rec, ctx, w = m2rec["rec"], m2rec["ctx"], E["m2_run"]
    accs = [e for e in rec.of_kind("statement") if e["payload"]["block_kind"] == "account"]
    assert len(accs) == w["account_statements"]
    assert len({e["payload"]["content_digest"] for e in accs}) == w["distinct_account_identities"]
    assert len(DV.duplicate_filings(rec)) == w["duplicate_filings"]
    assert len(ctx["checks"]) == w["checks"]
    fam = ctx["ev"]["family"]["digest"]
    c = DV.completeness(rec, fam, [ctx["job_set"]["digest"]])
    assert (c["complete"], c["cells"]) == (w["complete"], w["checks"]), c["missing"][:5]
    rep = DV.family_report(rec, fam)
    log(f"M3 M2 run family report: {rep}")
    assert rep["members_not_among_any_rivals"] == w["family_report"]["members_not_among_any_rivals"]
    assert rep["rivals_not_in_family"]["P1t"] == w["family_report"]["P1t_rivals_not_in_family"]
    assert rep["rivals_not_in_family"]["P1"] == w["family_report"]["P1_rivals_not_in_family"]
    assert D.labels_against_reads(rec, ctx["checks"]) == []


def test_m2_run_cells_are_m1s(m2rec) -> None:
    """The 63 cells equal M1's (b) cells of strengthened_v1 and pos, field by field (m2_compare_with_m1 names the
    fields), the candidate's id apart; the boundary tag is the account statement event's."""
    rec, ctx, w = m2rec["rec"], m2rec["ctx"], E["m2_run"]
    bad = D.m2_compare_with_m1(rec, ctx["checks"])
    assert (not bad) is w["every_field_equal"], json.dumps(bad[:5], default=str)[:3000]
    for c in ctx["checks"]:
        comp = DV.compile_of(rec, c)
        acc = rec.get(DV.account_of(rec, c))
        lr = comp["payload"]["loader_record"]
        assert "candidate.author_boundary_tag" not in lr["loader_filled"]
        assert lr["loaded"]["candidate"]["author_boundary_tag"] == acc["boundary"] == w["boundary_tag_from_statement_event"]
        assert lr["loaded"]["candidate"]["candidate_id"] == "cand_" + acc["payload"]["id"]
    nr = {(D.facts(rec, c)["variant"], DV.no_receipt(rec, c)) for c in ctx["checks"]}
    assert {v for a, v in nr if a == "Gu"} == {w["no_receipt"]["Gu"]}
    assert {v for a, v in nr if a != "Gu"} == {w["no_receipt"]["every_O_variant"]}
    assert (DV.relation_cells(rec, ctx["checks"]) == ctx["checks"]) is w["relation_accepts_the_63"]


def test_m2_run_replay(m2rec) -> None:
    rec = m2rec["rec"]
    ev, _ = replay(rec, REPO, parsers=D.parsers(), recompilers=D.recompilers())
    p = ev["payload"]
    log(f"M3 M2 run replay summary: {p['summary']}")
    rows = [r for v in ("statements", "compiles", "checks", "derived") for r in p[v]]
    assert all(r["outcome"] == "same" for r in rows) is E["m2_run"]["replay_every_row_same"], [r for r in rows if r["outcome"] != "same"][:5]
    assert len(p["statements"]) == len(rec.of_kind("statement")) and p["is_replay"] is True
    Record.load(rec.path)


def test_records_conform_to_record_schema_1(m1rec, varied, m2rec) -> None:
    """The 15 specification, 7.1: M1's record with its replay and vary, and the second recorded run."""
    assert_conforms(m1rec["path"], "M1 record (test_m3: m3_driver.build_m1_record, with its replay and vary)")
    assert_conforms(m2rec["path"], "M3's second recorded run (test_m3: m3_driver.build_m2_record)")


def test_raw_grounds_break_what_they_say(tmp_path) -> None:
    """Ruling A1 of the reading and 2.2 of the review: what the checker reports on the two raw grounds, by event."""
    from fable_constructor import logcheck as LC
    rec, w = small_record(tmp_path)
    assert [(b["property"], b["seq"]) for b in LC.check_log(rec.path)["breaks"]] == [("G1", 0)]
    small_cells(rec, w)
    got = {(b["property"], b["seq"]) for b in LC.check_log(rec.path)["breaks"]}
    assert got == {("G1", 0), ("C9", 5), ("G1", 6), ("D3", 6), ("P3.target", 6), ("P3.question", 6), ("G1", 7),
                   ("C2.form", 7)}
