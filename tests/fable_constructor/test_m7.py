"""M7 of the constructor bridge: how much of a claim the present checker can settle
(semantics/spec/06_constructor_bridge/11_m7_checker_share_specification.md, "the M7 specification").

Every asserted value is read from files committed before the run that is tested:
- tests/fable_constructor/fixtures/m7/expected_m7.json holds the expectations.
- compiled_digests_m7.json holds the compile's digests, taken from the code after it was written.
- pinned_from_run_of_record.json holds the pins, taken from run 2.

Expectations (fix round 1, ruling 1). Each cell files the one outcome it must have if it settles (`settles_as`) and
nothing about whether it settles. A cell that times out passes, whichever cell it is. A reading that rests on an
at-state call that timed out is not derived, and passes. The counts are asserted over the settled cells, as ranges
that follow from the per-cell expectations. The counts of timeouts and of cells read through a re-run are reported
and asserted by nothing.

What the run of record showed (run 2, report/) is asserted by static tests over its stored files and its kept
record. Those tests make no checker call.

The live record is built once for the module. It makes about 470 checker calls, with caps of 20 s a call and one
re-run of a timed-out call. Set M7_REPORT_DIR to keep the report, the cells and the record.

Writer: the M7 build agent (LLM-assisted), 2026-12-17; fix round 1 the same day.
"""
from __future__ import annotations

import inspect
import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "fixtures")
M7 = os.path.join(FIX, "m7")
for p in (M7, os.path.join(FIX, "m1"), os.path.join(FIX, "m4"), os.path.join(FIX, "m2")):
    if p not in sys.path:
        sys.path.insert(0, p)

import compile_m7 as C  # noqa: E402
import indep_text_m7 as IT  # noqa: E402
import m7_driver as D  # noqa: E402

from fable_constructor import footprint as FP  # noqa: E402
from fable_constructor.record import Record, file_sha256  # noqa: E402
from tests.fable_constructor.conforms import assert_conforms  # noqa: E402

EXP = D.expected()
REPORT = os.path.join(M7, "report")             # run 2, the run of record of the cells of stage 2
REPORT3 = os.path.join(M7, "report_run3")       # run 3, fix round 1's run, the run of record of the cells it adds
PINNED = D.PINNED
LONGCAP = os.path.join(REPORT, "m7_longcap.json")
EXTRA = D.INPUTS["run"]["value"]["fix_round_1_cells"]


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    path = str(tmp_path_factory.mktemp("m7") / "m7.jsonl")
    b = D.build_record(path)
    b["path"] = path
    b["report"] = D.report(b)
    out = os.environ.get("M7_REPORT_DIR")
    if out:
        D.write_report(b, b["report"], out)
    return b


# ------------------------------------------------------------------------------------------------ the filed rules

def _rule(rules, **cell):
    rr = D.rule_for(rules, **cell)
    assert len(rr) == 1, (cell, len(rr))
    return rr[0]


def wrong_main(cells):
    """Ruling 1: a settled cell must have its filed outcome, and its clause, pair-dependence and vacuity."""
    wrong = []
    for c in cells:
        r = _rule(EXP["cells"], alternative=c["alternative"], variant=c["variant"], bound=c["bound"], world=c["world"])
        if c["outcome"] == "timeout":
            continue
        k = D.cell_key(c)
        if c["outcome"] != r["settles_as"]:
            wrong.append((k, c["outcome"], r["settles_as"]))
            continue
        if r.get("nc") and c["outcome"] in ("F1@id", "F1@e", "NC", "certified") and c["nc"] != r["nc"]:
            wrong.append((k, "nc", c["nc"], r["nc"]))
        if "pair_dependent" in r and c["outcome"].startswith("F1") and c["pair_dependent"] != r["pair_dependent"]:
            wrong.append((k, "pair_dependent", c["pair_dependent"]))
        if r.get("r1p") == "vacuous" and c["outcome"].startswith("F1") and c["r1p"] != "vacuous":
            wrong.append((k, "r1p", c["r1p"]))
    return wrong


def wrong_at(at_cells):
    wrong = []
    for c in at_cells:
        r = _rule(EXP["atstate"], form=c["form"], variant=c["variant"], bound=c["bound"], world=c["world"])
        if c["outcome"] not in ("timeout", r["settles_as"]):
            wrong.append((c["form"], c["variant"], c["world"], c["bound"], c["outcome"], r["settles_as"]))
    return wrong


def wrong_control(control):
    wrong = []
    for c in control:
        r = _rule(EXP["control"], account=c["account"], world=c["world"])
        if c["outcome"] == "timeout":
            continue
        if c["outcome"] != r["settles_as"]:
            wrong.append((c["world"], c["account"], c["outcome"], r["settles_as"]))
        elif c["outcome"] == "F1@id" and (r.get("subset") and c["subset"] != r["subset"] or
                                          r.get("direction") and c["direction"] != r["direction"]):
            wrong.append((c["world"], c["account"], c["subset"], c["direction"]))
        if r.get("nc") and c["outcome"] in ("NC", "certified") and c["nc"] != r["nc"]:
            wrong.append((c["world"], c["account"], c["nc"]))
    return wrong


def wrong_extra(cells, rules):
    out = []
    for c in cells:
        r = _rule(rules, **{k: c.get(k) for k in ("alternative", "variant", "bound", "world", "account") if k in c})
        if c["outcome"] not in ("timeout", r["settles_as"]):
            out.append((c["world"], c["outcome"], r["settles_as"]))
    return out


def wrong_counts(cells, at_cells):
    """Ruling 1: the counts over the settled cells, against the ranges the per-cell expectations give for the cells
    and at-state cells that settled in this run."""
    timed = frozenset(D.cell_key(c) for c in cells if c["outcome"] == "timeout")
    at_timed = frozenset((c["form"], c["variant"], c["world"], c["bound"]) for c in at_cells if c["outcome"] == "timeout")
    want = D.assertable(D.expected_count_table(timed, at_timed))
    got = D.assertable(D.count_groups(D.settled_cells(cells)))
    assert set(got) == set(want)
    return [(g, k, v, want[g][k]) for g, cs in got.items() for k, v in cs.items() if not want[g][k][0] <= v <= want[g][k][1]]


# ------------------------------------------------------------------------------------------------ static (no checker)

def test_brought_in_files_are_x010s():
    assert file_sha256(C.RUN_PY) == EXP["brought_in"]["run.py"]
    assert file_sha256(C.RUN_V4_PY) == EXP["brought_in"]["run_v4.py"]


def test_manifest_names_x010s_files_for_m7():
    files = {f["path"]: f for f in json.load(open(os.path.join(FIX, "MANIFEST.json")))["files"]}
    for path, want in EXP["manifest"].items():
        assert path in files, path
        assert files[path]["for"] == want["for"] and files[path]["sha256"] == want["sha256"], path


def test_runner_verdicts():
    for reading in ("pA", "grain"):
        for acc, holds in EXP["runner"][reading].items():
            got = [t for t in C.TAGS if C.runner_verdicts(t)[reading][acc]]
            assert got == holds, (reading, acc)


def test_run_state_mark_from_x009():
    assert D.x009_run_state() == EXP["run_state"]


def test_writers_and_update_components_as_filed():
    for form, want in EXP["transport_writers"].items():
        assert D.TRANSPORTS[form]["_writer"]["as"] == want["as"], form
    assert D.INPUTS["update_components"] == EXP["update_components"]
    assert {k: v for k, v in C.UPDATE_COMPONENTS.items()} == {k: v for k, v in EXP["update_components"].items()
                                                              if not k.startswith("_")}


def test_operator_parameters_and_readings():
    assert list(inspect.signature(FP.footprint_anchors).parameters) == [
        "target", "model", "target_writes", "model_writes", "port_map", "reading"]
    with pytest.raises(FP.FootprintRefusal):
        FP.footprint_anchors({"components": {}}, {"components": {}}, {}, {}, {}, "c")


def test_operator_on_m1_g_and_o():
    import compile_b as B
    base, worlds = B.states()
    bld = B.Build("strengthened_v2_assigned", "pos", base, worlds)
    tgt, _ = bld.org("", True)
    for pre, reads_t in (("G_", True), ("O_", False)):
        mo, _ = bld.org(pre, reads_t)
        pm = {p: p[len(pre):] for p in mo["ports"]}
        for reading in ("a", "b"):
            lam = FP.footprint_anchors(tgt, mo, tgt["assigns"], mo["assigns"], pm, reading)
            for m, anchors in lam.items():
                if pre == "O_" and m == "O_Gen":
                    assert anchors == EXP["operator_m1"]["O"]["O_Gen"]
                else:
                    assert anchors == [m[len(pre):]], (pre, m, anchors)


def _targets():
    for alt, a in D.ALTS.items():
        for tag in a["targets"]:
            yield alt, a["form"], a["base"], tag, False
    for form in ("spec", "x010"):
        for tag in C.TAGS:
            yield "at", form, "x010", tag, True


def test_operator_maps_and_labels_on_every_target():
    for alt, form, base, tag, at in _targets():
        for kind in D.ACCOUNTS[form]:
            m1 = D.labelled_maps(tag, form, base, kind, at)
            m2 = D.labelled_maps(tag, form, base, kind, at)
            assert m1 == m2   # deterministic
            for lab in D.LABELS:
                assert D.name_of(form, kind, m1[lab]) == EXP["labels"][form][lab][kind], (alt, tag, kind, lab)


def test_every_spec_loads_and_no_receipt_is_as_filed():
    from fable_harness.ir import load_compact_spec
    rs = D.x009_run_state()
    for alt, a in D.ALTS.items():
        for tag in a["targets"]:
            for bound in a["bounds"]:
                for kind in D.ACCOUNTS[a["form"]]:
                    for v in D.variants_of(tag, a["form"], a["base"], kind):
                        spec = C.cell_spec(tag, a["form"], a["base"], a["order"], bound, kind, v["lam"], v["name"])
                        load_compact_spec(json.loads(json.dumps(spec)))
                        nr = D.no_receipt(spec, kind, rs)
                        assert {k: nr[k] for k in ("textual", "run_state")} == EXP["no_receipt"][v["name"]], (alt, tag, v["name"])
    for tag in C.TAGS:
        load_compact_spec(json.loads(json.dumps(C.control_step_spec(tag, EXTRA["control_step"]["Gm_M"]))))


def test_compiled_relations_are_x010s_text_and_decision_6():
    """Ruling 5: every compiled relation against the brought-in scripts' text, decision 6's conjuncts, the at-state
    pins and the knob and edit values, by indep_text_m7.py, which does not import compile_m7."""
    bad, n = [], 0
    for at in (False, True):
        for base in (("x010", "world") if not at else ("x010",)):
            for tag in C.TAGS:
                if base == "world" and tag in ("E0", "N"):
                    continue
                for form in ("spec", "x010"):
                    for kind in (["true", "Gm", "Gl", "Gh"] if form == "spec" else ["true", "Gm4", "Gl", "Gh"]):
                        for bound in ("box", "state"):
                            pre = "" if kind == "true" else ("Gm" if kind == "Gm4" else kind) + "_"
                            org, _ = C.Org(tag, base, bound, form, at).build(pre, kind)
                            n += len(org["relations"])
                            bad += IT.differences(org, tag, form, base, bound, kind, at)
    for tag in C.TAGS:   # Gm4-Bv: the model's Gm_M with the conjuncts of inputs_m7.json
        v = next(x for x in D.variants_of(tag, "x010", "x010", "Gm4") if x["name"] == EXTRA["gm4_bv"]["lam_as"])
        spec = C.cell_spec(tag, "x010", "x010", "ie", "state", "Gm4", v["lam"], "Gm4-Bv", extra_m=EXTRA["gm4_bv"]["conjuncts"])
        bad += IT.differences(spec["candidate"]["model_org"], tag, "x010", "x010", "state", "Gm4", False,
                              extra_m=EXTRA["gm4_bv"]["conjuncts"])
    assert n > 4000
    assert not bad, bad[:10]


def test_compiled_specs_have_their_filed_digests():
    """Ruling 5: each compiled spec with the caps it is called with (the question, mode, contract, query, edits,
    transports, caps) against the digest filed from the code after it was written."""
    filed = json.load(open(D.DIGESTS))["digests"]
    got = D.spec_digests()
    assert set(got) == set(filed)
    assert not [k for k in got if got[k] != filed[k]]


def test_filed_counts_are_those_of_the_filed_cells():
    assert D.expected_count_table() == EXP["counts"]


def test_inputs_are_accepted_by_the_record(tmp_path):
    fl = D.Filer(str(tmp_path / "r.jsonl"), {"commit": None}, C.CAPS)
    fl.file_sources_and_inputs()
    vs = fl.file_variants([("spec", "x010", "H0", False)])
    assert all(v["inputs"] for vv in vs.values() for v in vv)
    Record.load(fl.rec.path)


# ---------------------------------------------- static: what the runs on hand stored (run 2 is the run of record)

def _stored(dir_):
    p = os.path.join(dir_, "m7_cells.json")
    if not os.path.exists(p):
        pytest.skip(f"no stored run in {os.path.relpath(dir_, HERE)}")
    return json.load(open(p))


def test_run_of_record_as_stored():
    """Ruling 1: what run 2 showed, as filed: the counts (section 13.4's table), which cells timed out, the Gm-A line."""
    d = _stored(REPORT)
    ror = EXP["run_of_record"]
    assert d["counts"] == ror["counts"]
    assert {k: v for k, v in D.count_groups(d["cells"]).items() if "|without " not in k} == ror["counts"]
    assert [D.cell_key(c) for c in d["cells"] if c["outcome"] == "timeout"] == ror["timed_out"]["cells"]
    assert ["|".join(c["key"]) for c in d["at_state"] if c["outcome"] == "timeout"] == ror["timed_out"]["at_state"]
    assert [f"{c['world']}|{c['account']}" for c in d["control"] if c["outcome"] == "timeout"] == ror["timed_out"]["control"]
    assert ror["gm_a_line"] in open(os.path.join(REPORT, "m7_report.txt")).read().splitlines()


@pytest.mark.parametrize("dir_", [REPORT, REPORT3], ids=["run 2", "run 3"])
def test_stored_cells_follow_the_filed_rules(dir_):
    d = _stored(dir_)
    assert not wrong_main(d["cells"])
    assert not wrong_at(d["at_state"])
    assert not wrong_control(d["control"])
    assert not wrong_extra(d.get("control_step", []), EXP["control_step"])
    assert not wrong_extra(d.get("gm4_bv", []), EXP["gm4_bv"])
    assert not wrong_counts(d["cells"], d["at_state"])


@pytest.mark.parametrize("dir_", [REPORT, REPORT3], ids=["run 2", "run 3"])
def test_stored_cells_derive_from_their_kept_record(dir_, tmp_path):
    """Ruling 6: the record kept beside the cells, loaded with the stored head as its head file, gives the stored cells
    again with no checker call."""
    d = _stored(dir_)
    rec = D.load_record_xz(os.path.join(dir_, "m7_record.jsonl.xz"), str(tmp_path), d["head"])
    der = json.loads(json.dumps(D.cells_from_record(rec), default=str))
    for part in ("cells", "at_state", "control", "control_step", "gm4_bv"):
        stored = d.get(part, [])
        assert len(der[part]) == len(stored), part
        for x, y in zip(stored, der[part]):
            assert x == {k: y.get(k) for k in x}, (part, x.get("world"), x.get("variant"))


@pytest.mark.parametrize("dir_", [REPORT, REPORT3], ids=["run 2", "run 3"])
def test_stored_files_name_mode_checker_and_caps(dir_, tmp_path):
    """Ruling 6: the stored cells file names the mode, the checker and the caps, and every cell names that block; for
    the files written before fix round 1 (run 2), a sidecar read from the kept record names them."""
    d = _stored(dir_)
    want = {"modes": ["strengthened_v1"], "checkers": [EXP["provenance"]], "caps": [dict(C.CAPS)]}
    rec = D.load_record_xz(os.path.join(dir_, "m7_record.jsonl.xz"), str(tmp_path), d["head"])
    assert json.loads(json.dumps(D.provenance_from_record(rec), sort_keys=True)) == json.loads(json.dumps(want, sort_keys=True))
    if "provenance" in d:
        assert d["provenance"] == D.provenance_block(EXP["provenance"])
        for part in ("cells", "at_state", "control", "control_step", "gm4_bv"):
            assert all(c.get("provenance") == "provenance" for c in d[part]), part
        head = open(os.path.join(dir_, "m7_report.txt")).read().splitlines()[:len(EXP["report_head"])]
        assert head == EXP["report_head"]
    else:
        side = json.load(open(os.path.join(dir_, "provenance.json")))["provenance"]
        assert json.loads(json.dumps(side, sort_keys=True)) == json.loads(json.dumps(want, sort_keys=True))
    if dir_ == REPORT:
        lc = json.load(open(LONGCAP))
        rec = D.load_record_xz(os.path.join(dir_, "m7_longcap_record.jsonl.xz"), str(tmp_path), lc["head"])
        side = json.load(open(os.path.join(dir_, "m7_longcap_provenance.json")))["provenance"]
        assert D.provenance_from_record(rec) == side
        assert side["caps"] == [{k: C.LONG_CAPS[k] for k in ("per_call_timeout_ms", "per_loop_timeout_ms")}]


def test_runs_on_hand_cover_every_cell_of_the_run_of_record():
    """Ruling 2: one small file gives per cell the outcome, stage and seconds of each run on hand."""
    d = json.load(open(D.RUNS_ON_HAND))
    assert {"run 1", "run 2", "the second agent's run"} <= set(d["runs"])
    want = D.run_entries(_stored(REPORT))
    assert all(d["cells"][k]["run 2"] == v for k, v in want.items())
    assert len(json.dumps(d)) < 400_000


def test_long_second_cap_as_filed():
    """Ruling 4: run once (m7_driver.py longcap), kept in report/m7_longcap.json; this reads the stored run."""
    if not os.path.exists(LONGCAP):
        pytest.skip("the long second cap has not been run")
    lc = json.load(open(LONGCAP))
    assert len(lc["cells"]) == 20
    assert lc["checker"] == EXP["provenance"]
    for c in lc["cells"]:
        assert c["variant"] == EXP["longcap"]["variant"]
        assert c["caps"] == {k: D.INPUTS["resource_caps"]["value"]["long_second_cap"][k]
                             for k in ("per_call_timeout_ms", "per_loop_timeout_ms")}
        if c["outcome"] != "timeout":
            r = _rule(EXP["cells"], alternative="A0", variant="Gm-A", bound=c["bound"], world=c["world"])
            assert c["outcome"] == r["settles_as"], c


# ------------------------------------------------------------------------------------------------ the run

def test_checker_provenance(built):
    assert built["checker"] == EXP["provenance"]


def test_record_loads_and_transports_precede_every_check(built):
    rec = Record.load(built["path"])
    checks = rec.of_kind("check")
    first_check = min(e["seq"] for e in checks)
    first_js = min(e["seq"] for e in rec.of_kind("job_set"))
    variants = [e for e in rec.of_kind("input") if e["payload"]["role"] == "variant"]
    assert variants and max(e["seq"] for e in variants) < first_js < first_check
    for e in variants:
        kinds = {rec.get(r)["kind"] for r in e["reads"]}
        assert not kinds & {"check", "runner_cell"}
        if e["writer"]["as"] == "operator":
            assert e["payload"]["value"]["label"] in ("rule a", "rule b")
        else:
            assert e["payload"]["value"]["label"] == "stated" and e["writer"]["as"] == "model"


def test_cells_as_filed(built):
    assert not wrong_main(built["cells"])


def test_exposure_refusals_name_the_component_and_port(built):
    for c in built["cells"]:
        if c["outcome"] == "exposure":
            assert c["exposure"] == EXP["exposure"][c["variant"]]
            assert not c["conjuncts_computed"]


def test_atstate_as_filed(built):
    assert not wrong_at(built["at"].values())
    assert len([k for k in built["at"] if k[0] == "spec"]) == 100


def test_control_as_filed(built):
    assert not wrong_control(built["control"])


def test_like_for_like_control_and_gm4_bv_as_filed(built):
    assert len(built["control_step"]) == 10 and len(built["gm4_bv"]) == 10
    assert not wrong_extra(built["control_step"], EXP["control_step"])
    assert not wrong_extra(built["gm4_bv"], EXP["gm4_bv"])


def test_readings_by_pair(built):
    for c in built["cells"]:
        if not c["outcome"].startswith("F1"):
            assert c["r2"] is None and c["r3"] is None
            continue
        a = D.ALTS[c["alternative"]]
        if c["pair"] == "id" and a["base"] == "x010":
            assert c["r2"] is None
        if c["pair"] != "id":
            assert c["r2"] == c["r3"]
        if c["pair"] == "id" and a["base"] == "world":
            assert c["world_at_pair"] == C.base_of(c["world"], "world")[0]


def test_cells_record_no_receipt_and_runner(built):
    for c in built["cells"]:
        assert {k: c["no_receipt"][k] for k in ("textual", "run_state")} == EXP["no_receipt"][c["variant"]]
        for reading in ("pA", "grain"):
            assert c["runner"][reading] == (c["world"] in EXP["runner"][reading][C.ACCOUNT_KINDS[c["kind"]]])


def test_counts_over_settled_cells_within_filed_ranges(built):
    assert not wrong_counts(built["cells"], list(built["at"].values()))


def test_report_opens_with_the_filed_block(built):
    """Ruling 9: the whole first block (provenance, what the milestone does not show) as filed; then the timeouts of
    this run, the cells that moved in the runs on hand and against the pins, then the two-locus result."""
    lines = built["report"]["lines"]
    n = len(EXP["report_head"])
    assert lines[:n] == EXP["report_head"]
    assert lines[n] == "" and lines[n + 1].startswith("TIMEOUTS IN THIS RUN:")
    assert any(x.startswith("FIRST RESULT ON TWO-LOCUS WORLDS") for x in lines)


def test_reproduces_the_pins_of_run_2(built):
    """Ruling 7: a check of reproduction between two runs, not of correctness. The pins are run 2's choices (subset,
    pair, readings); a cell whose outcome is the pinned one must have them. A cell whose outcome moved against the
    pins is not compared: it is listed in the report and printed here."""
    if not os.path.exists(PINNED):
        pytest.skip("no run of record pinned yet")
    pinned = json.load(open(PINNED))["cells"]
    by = {D.cell_key(c): c for c in built["cells"]}
    moved = [(k, p["outcome"], by[k]["outcome"]) for k, p in pinned.items() if by[k]["outcome"] != p["outcome"]]
    print("cells whose outcome moved against the pins:", moved or "none")
    assert moved == built["report"]["moved_against_pins"]
    wrong = []
    for key, p in pinned.items():
        c = by[key]
        if c["outcome"] != p["outcome"]:
            continue
        for f in ("subset", "pair", "r1", "r1p", "r2", "r3"):
            if c[f] != p[f]:
                wrong.append((key, f, c[f], p[f]))
    assert not wrong, wrong


def test_record_conforms_to_record_schema_1(built) -> None:
    """The 15 specification, 7.1 (a live run only; the kept records are checked in test_record_schema.py)."""
    assert_conforms(built["path"], "M7's live record (test_m7, the long test)")
