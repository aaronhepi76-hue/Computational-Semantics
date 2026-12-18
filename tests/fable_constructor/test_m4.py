"""M4 of the constructor bridge: grain and span lines, two-locus worlds, and the origin of a runner claim
(semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md, section 6), against
fixtures/m4/expected_m4.json, filed before any M4 code ran. Values the specification says are reported, not
asserted, are written by `test_report` to the test's temporary directory and printed."""
from __future__ import annotations

import importlib.util
import json
import os
import sys
from fractions import Fraction

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "fixtures")
M4 = os.path.join(FIX, "m4")
M2 = os.path.join(FIX, "m2")
X009 = os.path.join(FIX, "brought_in", "x009")
for p in (M4, M2):
    if p not in sys.path:
        sys.path.insert(0, p)

import lang_m2 as L2  # noqa: E402
import lang_m4 as L3  # noqa: E402
import m4_driver as D  # noqa: E402
import runner_m4 as RM  # noqa: E402

from fable_constructor.derive import no_receipt  # noqa: E402
from fable_constructor.origin import origin  # noqa: E402
from fable_constructor.record import Record  # noqa: E402
from tests.fable_constructor.conforms import assert_conforms  # noqa: E402

EXP = json.load(open(os.path.join(M4, "expected_m4.json")))
X9 = D.X9
TOL = float(Fraction(EXP["tolerance"]))


def _load(name: str, path: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _load_x009():
    """X009's run.py and run_b.py, loaded so that nothing of theirs stays on sys.path or in sys.modules and no file
    is written in their folder (ruling 7 of fix round 1): bytecode writing is off around the load, and run_b's own
    `import run` is given the run.py just loaded through sys.modules, then both are restored."""
    path, dwb = list(sys.path), sys.dont_write_bytecode
    had_run, run_before = "run" in sys.modules, sys.modules.get("run")
    sys.dont_write_bytecode = True
    try:
        a = _load("x009_run", os.path.join(X009, "run.py"))
        sys.modules["run"] = a
        b = _load("x009_run_b", os.path.join(X009, "run_b.py"))
    finally:
        sys.path[:] = path
        sys.dont_write_bytecode = dwb
        if had_run:
            sys.modules["run"] = run_before
        else:
            sys.modules.pop("run", None)
    assert b.A is a
    return a, b


A, B = _load_x009()
XW = {wid: w for wid, w in zip(X9, A.worlds())}      # X009's worlds in the order of its worlds() list


@pytest.fixture(scope="module")
def blocks():
    return D.parse_all()


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    path = str(tmp_path_factory.mktemp("m4") / "m4.jsonl")
    b = D.build_record(path)
    b["path"] = path
    return b


@pytest.fixture(scope="module")
def cells(built):
    return D.cells_by(built["rec"])


def content(b) -> dict:
    return L3._plain(L3._content(b))


# ------------------------------------------------------------------------------------------------ parsing (6.4)

def test_dispatch(blocks) -> None:
    for src in ("x009.l3", "one_locus.l3", "ill_formed_m4.l3"):
        got = {bid: b.reader for bid, b in blocks[src].items()}
        assert got == EXP["dispatch"][src], src


def test_parses(blocks) -> None:
    for src in ("x009.l3", "one_locus.l3"):
        bad = {bid: [r.as_dict() for r in b.refusals] for bid, b in blocks[src].items() if b.refusals}
        assert not bad, bad


def test_k_blocks_refused_as_filed(blocks) -> None:
    """Line refusals by (line, code); block-level refusals by (None, code, reason), so that a block refused for
    another cause fails (ruling 5 of fix round 1)."""
    got = {bid: [[r.line_no, r.code] + ([r.reason] if r.line_no is None else []) for r in b.refusals]
           for bid, b in blocks["ill_formed_m4.l3"].items()}
    key = lambda x: (-1 if x[0] is None else x[0], *x[1:])  # noqa: E731
    for bid, want in EXP["refusals"].items():
        assert sorted(got[bid], key=key) == sorted(want, key=key), (bid, got[bid])
    assert set(got) == set(EXP["refusals"])


def test_l3_reads_l2_sources_as_l2() -> None:
    order = [os.path.join(FIX, "brought_in", "x008", "statements.l1"), os.path.join(FIX, "brought_in", "x008", "statements_b.l1"),
             os.path.join(M2, "accounts_m2.l2"), os.path.join(M2, "ill_formed.l2"), os.path.join(M2, "ill_formed_2.l2")]
    for group in (order, [os.path.join(FIX, "m3", "w3prime.l2")]):
        s2 = [(p, L2.parse(open(p).read())) for p in group]
        s3 = [(p, L3.parse(open(p).read())) for p in group]
        L2.resolve(s2)
        L3.resolve(s3)
        n = 0
        for (p, b2s), (_, b3s) in zip(s2, s3):
            assert len(b2s) == len(b3s), p
            for b2, b3 in zip(b2s, b3s):
                assert b3.reader == "L2", (p, b3.id)
                assert [(r.block, r.line_no, r.code) for r in b2.refusals] == [(r.block, r.line_no, r.code) for r in b3.refusals]
                assert L2.identity(b2) == L3.identity(b3), (p, b2.id)
                n += 1
        assert n > 0


def test_identities(blocks) -> None:
    x = blocks["x009.l3"]
    assert L3.identity(x["Gl"]) != L3.identity(x["Gh"])
    assert L3.identity(x["Gl"]) != L3.identity(x["Gl5"])
    assert content(x["Gl"])["quantities"] == content(x["Gh"])["quantities"]


def test_reasons_list_no_forms(blocks) -> None:
    bad = [f"{src} {b.id}: {r.reason}" for src, bs in blocks.items() for b in bs.values() for r in b.refusals
           if b.reader == "L3" and ("<" in r.reason or "[" in r.reason or " are: " in r.reason)]
    assert not bad, bad


def test_worlds_are_x009s(blocks) -> None:
    """3.3: the ten parsed worlds, converted to binary64, are X009's worlds() value for value."""
    for wid in X9:
        name, x0, wA, wB, r = XW[wid]
        w = RM.World(content(blocks["x009.l3"][wid]))
        assert w.x0 == x0, wid
        assert [w.w["A"][g] for g in ("aa", "Aa", "AA")] == wA, wid
        assert [w.w["B"][g] for g in ("bb", "Bb", "BB")] == wB, wid
        assert w.r == r and w.run == 60, wid


def test_state_bit_for_bit(blocks) -> None:
    """3.2 and 6.1: the runner's state equals X009's step iterated from worlds(), bit for bit, t = 0 to 60."""
    for wid in X9:
        name, x0, wA, wB, r = XW[wid]
        xs, stop = RM.World(content(blocks["x009.l3"][wid])).trajectory()
        assert stop is None and len(xs) == 61
        x = list(x0)
        for t in range(61):
            assert xs[t] == x, (wid, t)
            x = A.step(x, wA, wB, r)[0]


# ------------------------------------------------------------------------------------------------ part A (6.1)

def test_part_a_table(cells) -> None:
    for wid in X9:
        ref = A.run_world(*XW[wid])
        for acc in ("Gm", "Gl", "Gh"):
            want = EXP["part_a"][wid][acc]
            p = cells[(acc, wid)]["payload"]
            assert p["verdict"] == want["verdict"], (acc, wid)
            assert p["counts"] == {"checks": want["checks"]}, (acc, wid)
            assert p["failures"] == want["failures"] == ref["fails"][acc], (acc, wid)
            assert p["first_failures"] == want["first_failure"] == ref["first_fail"][acc], (acc, wid)
            if want["failures"]:
                assert float(f"{p['max_error']:.3g}") == want["max_error_3g"] == ref["max_error"][acc], (acc, wid)
            else:
                assert p["max_error"] <= want["max_error_at_most"], (acc, wid)


def test_done_when_figures(cells) -> None:
    assert sum(cells[("Gm", w)]["payload"]["failures"] for w in X9) == 0
    assert sum(cells[("Gm", w)]["payload"]["counts"]["checks"] for w in X9) == 600
    assert (cells[("Gl", "L001")]["payload"]["failures"], cells[("Gh", "L001")]["payload"]["failures"]) == (60, 60)
    assert (cells[("Gl", "L05")]["payload"]["failures"], cells[("Gh", "L05")]["payload"]["failures"]) == (24, 26)


# ------------------------------------------------------------------------------------------------ origin (6.2)

def test_origins_by_reading(cells) -> None:
    """Every cell's origin under each reading against the value filed for that reading (ruling 2 of fix round 1):
    a check of the rule's code, not an answer to which reading is meant."""
    n = 0
    for acc, by in EXP["origins"].items():
        for wid, want in by.items():
            for r in ("T1", "T2"):
                assert origin(cells[(acc, wid)], r) == want[r], (acc, wid, r)
                n += 1
    assert n == 2 * 80


def test_run_state_every_cell(built) -> None:
    """run_state depends on neither the reading nor the world (4.1): asserted for every runner cell."""
    cs = built["rec"].of_kind("runner_cell")
    assert len(cs) == EXP["record"]["runner_cells"]
    for c in cs:
        want = EXP["run_state"][c["payload"]["account"]]
        for r in ("T1", "T2"):
            assert ("run_state" in origin(c, r)) is want, (c["payload"]["account"], c["payload"]["world"], r)


def test_done_when_origins(cells) -> None:
    for r in ("T1", "T2"):
        assert all("run_state" in origin(cells[("Gm", w)], r) for w in X9)
        assert all(origin(cells[("Gh", w)], r) == ["transmitted_unit"] for w in ("L0", "H0"))
        assert origin(cells[("Gl", "E0")], r) == origin(cells[("Gl", "N")], r) == origin(cells[("Gh", "E0")], r) == []


def test_no_receipt(built, cells) -> None:
    rec = built["rec"]
    n = 0
    for acc, by in EXP["no_receipt"].items():
        for wid, want in by.items():
            assert no_receipt(rec, cells[(acc, wid)]) is want, (acc, wid)
            n += 1
    assert n == 80


def test_respelled_accounts_not_marked(blocks) -> None:
    """Ruling 3 of fix round 1: accounts equal in value to Gm and Gh and spelled otherwise hold or fail as they do,
    and carry no `no_receipt`, which is textual (4.3)."""
    x = blocks["x009.l3"]
    rs = {b.id: b for b in L3.parse(open(os.path.join(M4, EXP["respelled"]["source"])).read())}
    for acc in ("Gmo", "Gmx", "Gho"):
        assert rs[acc].reader == "L3" and not rs[acc].refusals, acc
        for wid, want in EXP["respelled"][acc].items():
            out = RM.run_cell(content(x[wid]), content(rs[acc]), 0, EXP["tolerance"])
            p = out["result"]
            assert (p["verdict"], p["failures"], p["counts"]) == (want["verdict"], want["failures"],
                                                                   {"checks": want["checks"]}), (acc, wid)
            for r in ("T1", "T2"):
                assert origin(p, r) == want["origin"][r], (acc, wid, r)
            part = out["runner_part"]
            assert (part["quantity_from"] == part["runner_step"]) is want["no_receipt"], (acc, wid)


def test_gr(cells) -> None:
    for wid in X9:
        p = cells[("Gr", wid)]["payload"]
        assert p["verdict"] == EXP["Gr"]["verdict"][wid], wid
        assert p["first_failures"] == EXP["Gr"]["first_failure"][wid], wid


# ------------------------------------------------------------------------------------------------ span (6.3)

def test_span_agrees_with_part_b(blocks) -> None:
    x = blocks["x009.l3"]
    worst = 0.0
    for wid in X9:
        name, x0, wA, wB, r = XW[wid]
        wc = content(x[wid])
        for acc, n in EXP["span"]["accounts"].items():
            y = RM.predicted_at(wc, content(x[acc]), 0)
            if acc.startswith("Gl"):
                got, want = y["A"], B.iterate_Gl(A.pA(x0), wA, n)
            else:
                got, want = y["A-B"] + y["A-b"], B.iterate_Gh(x0, wA, wB, n)
            worst = max(worst, abs(got - want))
            assert abs(got - want) <= EXP["span"]["agree_with_run_b_within"], (wid, acc)
    assert worst <= 1e-12


def test_span_checks(cells) -> None:
    """The span cells against the 40 counts filed after run 2 (ruling 1 of fix round 1; not part of Done when)."""
    for acc, n in (("Gl5", 5), ("Gh5", 5), ("Gl20", 20), ("Gh20", 20)):
        for wid in X9:
            p = cells[(acc, wid)]["payload"]
            assert p["span"] == n and p["counts"] == {"checks": EXP["span"]["checks"][str(n)]}, (acc, wid)
            want = EXP["span"]["failures"][acc][wid]
            assert p["failures"] == want, (acc, wid)
            assert p["verdict"] == ("fails" if want else "holds"), (acc, wid)


# ------------------------------------------------------------------------------------------------ paths (ruling 4)

@pytest.fixture(scope="module")
def paths():
    bs = {b.id: b for b in L3.parse(open(os.path.join(M4, EXP["paths"]["source"])).read())}
    assert all(b.reader == "L3" and not b.refusals for b in bs.values()), {b.id: b.refusals for b in bs.values()}
    return {k: content(b) for k, b in bs.items()}


def _path_cell(paths, acc: str, wid: str) -> None:
    want = next(c for c in EXP["paths"]["cells"] if (c["account"], c["world"]) == (acc, wid))
    out = RM.run_cell(paths[wid], paths[acc], 0, EXP["tolerance"])
    p = out["result"]
    json.dumps(p, allow_nan=False)
    for k in ("verdict", "not_applicable_reason", "span", "counts", "failures", "first_failures", "max_error",
              "unevaluable_at"):
        assert p[k] == want[k], (acc, wid, k, p[k])
    for r in ("T1", "T2"):
        assert origin(p, r) == want["origin"][r], (acc, wid, r)
    part = out["runner_part"]
    assert (part["quantity_from"] == part["runner_step"]) is want["no_receipt"], (acc, wid)


def test_unevaluable_unit(paths) -> None:
    """A quantity that cannot be evaluated for a unit: the cell records that unit."""
    _path_cell(paths, "Qdiv", "Wabs")


def test_unevaluable_run_stops(paths) -> None:
    """The run itself stops (mean survival 0): the unit is null, and t names the check that cannot be made."""
    _path_cell(paths, "Qstep", "Wdead")
    _path_cell(paths, "Qspan5", "Wdead")


def test_span_longer_than_run(paths) -> None:
    _path_cell(paths, "Qspan5", "Wshort")


def test_brought_in_left_alone() -> None:
    """Ruling 7 of fix round 1: loading X009's files leaves nothing of theirs on sys.path or in sys.modules, and
    writes nothing in their folder."""
    here = os.path.realpath(X009)
    assert all(os.path.realpath(p or os.getcwd()) != here for p in sys.path)
    for name, m in list(sys.modules.items()):
        f = getattr(m, "__file__", None)
        assert not (f and os.path.realpath(os.path.dirname(f)) == here), name
    assert sorted(os.listdir(X009)) == ["run.py", "run_b.py"]


# ------------------------------------------------------------------------------------------------ one locus (6.5)

def test_one_locus(built, cells) -> None:
    rec = built["rec"]
    runs = {w: RM.World(built["ev"]["stmt"][w]["payload"]["content"]).run for w in D.F1}
    for acc, by in EXP["one_locus"].items():
        for wid, want in by.items():
            c = cells[(acc, wid)]
            p = c["payload"]
            assert p["verdict"] == want["verdict"], (acc, wid)
            for r in ("T1", "T2"):
                assert origin(c, r) == want["origin"], (acc, wid, r)
            assert no_receipt(rec, c) is want["no_receipt"], (acc, wid)
            if want["verdict"] == "holds":
                assert p["failures"] == 0 and p["counts"] == {"checks": runs[wid]}, (acc, wid)
                assert p["max_error"] <= want["max_error_at_most"], (acc, wid)
            else:
                assert p["not_applicable_reason"].startswith(want["reason"]), (acc, wid)


# ------------------------------------------------------------------------------------------------ record (6.6)

def test_record(built) -> None:
    rec = built["rec"]
    want = EXP["record"]
    assert len(rec.of_kind("statement")) == want["statements"]
    assert len(rec.of_kind("refusal")) == want["refusals"]
    assert len(rec.of_kind("input")) == want["inputs"]
    assert len(rec.of_kind("runner_cell")) == want["runner_cells"]
    tol = rec.inputs("tolerance")[0]
    assert all(tol["digest"] in c["reads"] and tol["seq"] < c["seq"] for c in rec.of_kind("runner_cell"))
    loaded = Record.load(built["path"])
    assert len(loaded.events) == len(rec.events)
    for w, st in D.worlds_status(rec).items():
        assert st["admitted"] is False and st["conjecture"] is True, w
    fields = {"verdict", "not_applicable_reason", "span", "counts", "failures", "first_failures", "max_error",
              "unevaluable_at", "origin_basis", "runner_part"}
    assert all(fields <= set(c["payload"]) for c in rec.of_kind("runner_cell"))


def test_replay(built) -> None:
    rec = built["rec"]
    out = D.run_replay(rec)
    p = out["replay"]["payload"]
    assert all(r["outcome"] == "same" for r in p["statements"]), [r for r in p["statements"] if r["outcome"] != "same"]
    assert len(p["runner_cells"]) == EXP["record"]["runner_cells"]
    assert all(r["outcome"] == "same" for r in p["runner_cells"]), [r for r in p["runner_cells"] if r["outcome"] != "same"]
    assert all(r["outcome"] == "same" for r in out["driver"]), [r for r in out["driver"] if r["outcome"] != "same"]
    assert len(rec.of_kind("replay")) == EXP["record"]["replay"]
    Record.load(built["path"])


def test_report(built, tmp_path_factory) -> None:
    """Reported, not asserted (6.2, 6.3): written beside the record and printed."""
    rep = D.report(built["rec"])
    path = os.path.join(os.path.dirname(built["path"]), "m4_report.json")
    with open(path, "w") as f:
        json.dump(rep, f, indent=1)
    print(json.dumps(rep, indent=1))
    assert set(rep["origin_by_reading"]) == {f"{a} {w}" for a, w in EXP["origin_reported_not_asserted"]}


def test_record_conforms_to_record_schema_1(built) -> None:
    """The 15 specification, 7.1: the record built here (with its replay, filed above) breaks no property."""
    assert_conforms(built["rec"].path, "M4 (test_m4: m4_driver.build_record, run_replay)")
