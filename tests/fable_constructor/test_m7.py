"""M7 of the constructor bridge: how much of a claim the present checker can settle
(semantics/spec/06_constructor_bridge/11_m7_checker_share_specification.md, "the M7 specification").

Every asserted value is read from tests/fable_constructor/fixtures/m7/expected_m7.json, committed before the code of
stage 2 and before any M7 checker call. Values the specification does not predict are filed as sets of allowed
outcomes (ruling 6) and reported; after the run of record, what the solver chose is pinned in
fixtures/m7/pinned_from_run_of_record.json, marked so. The record is built once for the module: about 450 checker
calls with caps of 20 s a call and one re-run of a timed-out call, most of the time being the timeouts.
Set M7_REPORT_DIR to keep the report (the run of record is kept in fixtures/m7/report/).

Writer: the M7 build agent (LLM-assisted), 2026-12-17.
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
import m7_driver as D  # noqa: E402

from fable_constructor import footprint as FP  # noqa: E402
from fable_constructor.record import Record, file_sha256  # noqa: E402

EXP = D.expected()
REPORT = os.path.join(M7, "report")
PINNED = os.path.join(M7, "pinned_from_run_of_record.json")
LONGCAP = os.path.join(REPORT, "m7_longcap.json")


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


# ------------------------------------------------------------------------------------------------ static (no checker)

def test_brought_in_files_are_x010s():
    assert file_sha256(C.RUN_PY) == EXP["brought_in"]["run.py"]
    assert file_sha256(C.RUN_V4_PY) == EXP["brought_in"]["run_v4.py"]


def test_runner_verdicts():
    for reading in ("pA", "grain"):
        for acc, holds in EXP["runner"][reading].items():
            got = [t for t in C.TAGS if C.runner_verdicts(t)[reading][acc]]
            assert got == holds, (reading, acc)


def test_run_state_mark_from_x009():
    assert D.x009_run_state() == EXP["run_state"]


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


def test_filed_counts_are_those_of_the_filed_cells():
    assert D.expected_count_table() == EXP["counts"]


def test_inputs_are_accepted_by_the_record(tmp_path):
    fl = D.Filer(str(tmp_path / "r.jsonl"), {"commit": None}, C.CAPS)
    fl.file_sources_and_inputs()
    vs = fl.file_variants([("spec", "x010", "H0", False)])
    assert all(v["inputs"] for vv in vs.values() for v in vv)
    Record.load(fl.rec.path)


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


def _rule(rules, **cell):
    rr = D.rule_for(rules, **cell)
    assert len(rr) == 1, (cell, len(rr))
    return rr[0]


def test_cells_as_filed(built):
    wrong = []
    for c in built["cells"]:
        r = _rule(EXP["cells"], alternative=c["alternative"], variant=c["variant"], bound=c["bound"], world=c["world"])
        if c["outcome"] not in r["allowed"]:
            wrong.append((c["alternative"], c["world"], c["bound"], c["variant"], c["outcome"], r["allowed"]))
            continue
        if r.get("nc") and c["outcome"] in ("F1@id", "F1@e", "NC"):
            if c["nc"] != r["nc"]:
                wrong.append((c["alternative"], c["world"], c["bound"], c["variant"], "nc", c["nc"], r["nc"]))
        if "pair_dependent" in r and c["outcome"].startswith("F1") and c["pair_dependent"] != r["pair_dependent"]:
            wrong.append((c["alternative"], c["world"], c["bound"], c["variant"], "pair_dependent", c["pair_dependent"]))
        if r.get("r1p") == "vacuous" and c["outcome"].startswith("F1") and c["r1p"] != "vacuous":
            wrong.append((c["alternative"], c["world"], c["bound"], c["variant"], "r1p", c["r1p"]))
    assert not wrong, wrong


def test_exposure_refusals_name_the_component_and_port(built):
    for c in built["cells"]:
        if c["outcome"] == "exposure":
            assert c["exposure"] == EXP["exposure"][c["variant"]]
            assert not c["conjuncts_computed"]


def test_atstate_as_filed(built):
    wrong = []
    for (form, variant, tag, bound), c in built["at"].items():
        r = _rule(EXP["atstate"], form=form, variant=variant, bound=bound, world=tag)
        if c["outcome"] not in r["allowed"]:
            wrong.append((form, variant, tag, bound, c["outcome"], r["allowed"]))
    assert not wrong, wrong
    assert len([k for k in built["at"] if k[0] == "spec"]) == 100


def test_control_as_filed(built):
    wrong = []
    for c in built["control"]:
        r = _rule(EXP["control"], account=c["account"], world=c["world"])
        if c["outcome"] not in r["allowed"]:
            wrong.append((c["world"], c["account"], c["outcome"], r["allowed"]))
        elif c["outcome"] == "F1@id":
            if r.get("subset") and c["subset"] != r["subset"] or r.get("direction") and c["direction"] != r["direction"]:
                wrong.append((c["world"], c["account"], c["subset"], c["direction"]))
        if r.get("nc") and c["outcome"] == "NC" and c["nc"] != r["nc"]:
            wrong.append((c["world"], c["account"], c["nc"]))
    assert not wrong, wrong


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


def test_counts_within_filed_ranges(built):
    got = built["report"]["counts"]
    assert set(got) == set(EXP["counts"])
    wrong = [(g, k, v, EXP["counts"][g][k]) for g, cs in got.items() for k, v in cs.items()
             if not EXP["counts"][g][k][0] <= v <= EXP["counts"][g][k][1]]
    assert not wrong, wrong


def test_report_opens_with_the_two_locus_result(built):
    lines = built["report"]["lines"]
    assert lines[1].startswith("No person took part")
    assert lines[3].startswith("FIRST RESULT ON TWO-LOCUS WORLDS")


def test_pinned_from_run_of_record(built):
    """What the solver chose in the run of record (subsets, (r1), (r1')), compared where the cell's outcome is the
    pinned one; a cell whose outcome moved (a timeout resolved, or the reverse) is reported, not compared."""
    if not os.path.exists(PINNED):
        pytest.skip("no run of record pinned yet")
    pinned = json.load(open(PINNED))["cells"]
    by = {f"{c['alternative']}|{c['world']}|{c['bound']}|{c['variant']}": c for c in built["cells"]}
    wrong = []
    for key, p in pinned.items():
        c = by[key]
        if c["outcome"] != p["outcome"]:
            continue
        for f in ("subset", "pair", "r1", "r1p", "r2", "r3"):
            if c[f] != p[f]:
                wrong.append((key, f, c[f], p[f]))
    assert not wrong, wrong


def test_long_second_cap_as_filed():
    """Ruling 4: run once (m7_driver.py longcap), kept in report/m7_longcap.json; this reads the stored run."""
    if not os.path.exists(LONGCAP):
        pytest.skip("the long second cap has not been run")
    lc = json.load(open(LONGCAP))
    caps = EXP["longcap"]
    assert len(lc["cells"]) == 20
    assert lc["checker"] == EXP["provenance"]
    for c in lc["cells"]:
        assert c["variant"] == caps["variant"]
        assert c["caps"] == {k: D.INPUTS["resource_caps"]["value"]["long_second_cap"][k]
                             for k in ("per_call_timeout_ms", "per_loop_timeout_ms")}
        assert c["outcome"] in caps["allowed"], c
