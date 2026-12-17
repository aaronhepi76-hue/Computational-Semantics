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

EXP = json.load(open(os.path.join(M4, "expected_m4.json")))
X9 = D.X9
TOL = float(Fraction(EXP["tolerance"]))


def _load(name: str, path: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


A = _load("x009_run", os.path.join(X009, "run.py"))
B = _load("x009_run_b", os.path.join(X009, "run_b.py"))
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
    got = {bid: [[r.line_no, r.code] for r in b.refusals] for bid, b in blocks["ill_formed_m4.l3"].items()}
    key = lambda x: (-1 if x[0] is None else x[0], x[1])  # noqa: E731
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

def test_origins_asserted(cells) -> None:
    for acc, by in EXP["origins"].items():
        for wid, want in by.items():
            c = cells[(acc, wid)]
            if EXP["origin_asserted"][acc][wid]:
                assert origin(c, "T1") == want["T1"] == origin(c, "T2"), (acc, wid)
            # the others are reported under each reading by test_report, not asserted (ruling 3)


def test_done_when_origins(cells) -> None:
    for r in ("T1", "T2"):
        assert all("run_state" in origin(cells[("Gm", w)], r) for w in X9)
        assert all(origin(cells[("Gh", w)], r) == ["transmitted_unit"] for w in ("L0", "H0"))
        assert origin(cells[("Gl", "E0")], r) == origin(cells[("Gl", "N")], r) == origin(cells[("Gh", "E0")], r) == []


def test_no_receipt(built, cells) -> None:
    rec = built["rec"]
    for acc, by in EXP["no_receipt"].items():
        for wid, want in by.items():
            assert no_receipt(rec, cells[(acc, wid)]) is want, (acc, wid)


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
    for acc, n in (("Gl5", 5), ("Gh5", 5), ("Gl20", 20), ("Gh20", 20)):
        for wid in X9:
            p = cells[(acc, wid)]["payload"]
            assert p["span"] == n and p["counts"] == {"checks": EXP["span"]["checks"][str(n)]}, (acc, wid)
            assert p["verdict"] in ("holds", "fails")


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
