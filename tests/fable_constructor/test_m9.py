"""M9 of the constructor bridge: world lines for the sealed problem (sexes, parent-of-origin transmission, unequal
numbers from the two parents, a factor carried by the egg, a yearly series), records drawn from such a world, and
their comparison with the bench generator's (semantics/spec/06_constructor_bridge/13_m9_world_lines_specification.md,
"the M9 specification").

Every asserted value is read from tests/fable_constructor/fixtures/m9/expected_m9.json, filed before lang_m9 or
runner_m9 first ran (the tolerances before runner_m9 first ran); entries marked `_filed_after` say so. Values the
specification reports and does not assert are written to the report (to the test's temporary folder, and also where
M9_REPORT_OUT names, when it is set).

The generator's code is never imported in this process: it runs in a process of its own (generator_m9, `-I -B`).

Writer: the M9 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import inspect
import json
import os
import random
import re
import sys
from fractions import Fraction

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "fixtures")
M9 = os.path.join(FIX, "m9")
for p in (M9, os.path.join(FIX, "m6"), os.path.join(FIX, "m4"), os.path.join(FIX, "m2")):
    if p not in sys.path:
        sys.path.insert(0, p)

import generator_m9 as G  # noqa: E402
import lang_m6 as L4  # noqa: E402
import lang_m9 as L5  # noqa: E402
import m9_driver as D  # noqa: E402
import runner_m9 as R  # noqa: E402

from fable_constructor import draws as DR  # noqa: E402
from fable_constructor.record import Record, RecordError, file_sha256, input_payload  # noqa: E402
from tests.fable_constructor.conforms import assert_conforms  # noqa: E402

EXP = D.expected()
READ: set = set()


def exp(key: str):
    READ.add(key)
    return EXP[key]


def say(msg: str) -> None:
    sys.stderr.write(f"[m9] {msg}\n")


def pair_key(x):
    return (x[0] is None, x[0] or 0, x[1])


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    d = tmp_path_factory.mktemp("m9")
    b = D.build_record(str(d / "m9_record.jsonl"), progress=say)
    b["dir"] = str(d)
    return b


@pytest.fixture(scope="module")
def replayed(built):
    """Replay from the record file alone (fix round 1, ruling 6): loaded from disk, nothing of the build's memory."""
    return D.run_replay(Record.load(built["path"]), progress=say)


@pytest.fixture(scope="module", autouse=True)
def brought_in_folder_untouched():
    """Fix round 1, ruling 8: the brought-in folder's listing and digests, checked after the module's last
    generator-side work (this finaliser runs when every test of the module has run)."""
    yield
    bi = EXP["brought_in"]
    folder = os.path.join(FIX, bi["folder"])
    assert sorted(os.listdir(folder)) == bi["listing"], sorted(os.listdir(folder))
    assert {f: file_sha256(os.path.join(folder, f)) for f in bi["listing"]} == bi["sha256"]


@pytest.fixture(scope="module")
def shapes():
    return {b.id: b for b in L5.parse(open(os.path.join(M9, "shapes_m9.l5"), encoding="utf-8").read())}


@pytest.fixture(scope="module")
def worlds():
    return {b.id: b for b in L5.parse(open(D.SRC["m9.l5"], encoding="utf-8").read())}


def world_text(worlds, wid: str) -> str:
    return worlds[wid].text


# ------------------------------------------------------------------------------------------------ the language (2, 8.1)

def test_ill_formed_blocks_refused_with_their_pairs(built) -> None:
    pairs = exp("ill_formed")
    got = built["ev"]["refusal"]
    assert set(got) == set(pairs)
    for bid, e in got.items():
        assert e["payload"]["reader"] == "L5", bid
        have = sorted([[r["line_no"], r["code"]] for r in e["payload"]["refusals"]], key=pair_key)
        assert have == sorted(pairs[bid], key=pair_key), bid


def test_reasons_list_no_forms(built) -> None:
    bad = [r["reason"] for e in built["ev"]["refusal"].values() for r in e["payload"]["refusals"]
           if "<" in r["reason"] or "[" in r["reason"] or " are: " in r["reason"]]
    assert not bad, bad


def test_worlds_parse_under_L5(worlds) -> None:
    w = exp("worlds")
    assert [b.id for b in worlds.values()] == w["parsed"]
    for b in worlds.values():
        assert b.reader == "L5" and not b.refusals, (b.id, [r.code for r in b.refusals])


def test_an_id_with_dots_is_accepted(worlds) -> None:
    text = world_text(worlds, "G1").replace("world G1", f"world {exp('worlds')['dotted_id']}", 1)
    bs = L5.parse(text)
    assert len(bs) == 1 and bs[0].id == EXP["worlds"]["dotted_id"] and not bs[0].refusals
    assert L5.identity(bs[0]) == L5.identity(worlds["G1"])


def test_what_lang_m6_gives_a_sexed_block(worlds) -> None:
    """2.1: lang_m6 hands a sexed block to lang_m2.parse_world, which refuses its new lines as unknown_line; lang_m9
    discards that reading."""
    b = L4.parse(world_text(worlds, "G1"))[0]
    codes = {r.code for r in b.refusals}
    assert "unknown_line" in codes and b.reader in ("L2", "L3")
    lines = {r.line for r in b.refusals if r.code == "unknown_line"}
    assert any(s.startswith("sexes") for s in lines) and any(s.startswith("transmit") for s in lines)


def test_earlier_sources_read_the_same(worlds) -> None:
    """8.1: every block of every earlier source gets the same reader, refusals and digest under lang_m9 as lang_m6."""
    srcs = exp("earlier_sources")
    p6 = [(s, L4.parse(open(os.path.join(FIX, s), encoding="utf-8").read())) for s in srcs]
    p9 = [(s, L5.parse(open(os.path.join(FIX, s), encoding="utf-8").read())) for s in srcs]
    L4.resolve(p6)
    L5.resolve(p9)
    n = 0
    for (s, a), (_s, b) in zip(p6, p9):
        assert len(a) == len(b), s
        for x, y in zip(a, b):
            n += 1
            assert (x.id, x.reader, [(r.line_no, r.code) for r in x.refusals], L4.identity(x)) == \
                   (y.id, y.reader, [(r.line_no, r.code) for r in y.refusals], L5.identity(y)), (s, x.id)
            assert y.reader != "L5"
    assert n > 0


def test_digests(worlds) -> None:
    d = exp("digests")
    for a, b in d["differ"]:
        assert L5.identity(worlds[a]) != L5.identity(worlds[b])
    w = d["survive_start_reordered_same"]
    lines = world_text(worlds, w).split("\n")
    body = [x for x in lines[1:-1]]
    sv = [x for x in body if x.strip().startswith(("survive", "start"))]
    rest = [x for x in body if x not in sv]
    re_text = "\n".join(["world Gcopy"] + rest + list(reversed(sv)) + ["end"])
    assert L5.identity(L5.parse(re_text)[0]) == L5.identity(worlds[w])
    sh = [x for x in body if x.strip().startswith("shows")]
    rest2 = [x for x in body if x not in sh]
    sh_text = "\n".join(["world Gcopy"] + rest2 + list(reversed(sh)) + ["end"])
    b2 = L5.parse(sh_text)[0]
    assert not b2.refusals and L5.identity(b2) != L5.identity(worlds[d["shows_reordered_differs"]])


# ------------------------------------------------------------------------------------------------ worked values (8.2)

def test_random_stream() -> None:
    r = exp("random_stream")
    rng = random.Random(r["seed"])
    assert [rng.random() for _ in r["values"]] == r["values"]


def test_transmission(worlds) -> None:
    t = exp("transmission")
    g1 = worlds["G1"].parsed
    for key, (m, f) in (("G1_mother_XXY_father_YYY", ("XXY", "YYY")), ("G1_mother_YYY_father_XXY", ("YYY", "XXY"))):
        y = R.young_distribution(g1, m, f)
        assert {s: v for s, v in y.items() if v} == {s: Fraction(v) for s, v in t[key].items()}, key
    w2 = R._draw_units((2, 1), 2, (Fraction(2), Fraction(1)))
    assert w2 == {(2, 0): Fraction(t["weight2_two_from_XXY"]["2"]), (1, 1): Fraction(t["weight2_two_from_XXY"]["1"])}


def test_pinned_binary64_values(worlds) -> None:
    pin = exp("pinned_binary64")
    for wid in ("G1", "N1"):
        ser = R.series(worlds[wid].parsed)
        for kind, v in pin[wid].items():
            assert ser["kinds"][v["year"] - 1][kind] == v["value"], (wid, kind)


def test_series_uses_no_builtin_sum() -> None:
    src = inspect.getsource(R.series)
    assert "sum(" not in src


def test_H1_by_hand_and_by_mech(worlds) -> None:
    h = exp("H1")
    p = worlds["H1"].parsed
    law = R.Law(p)
    x, got = dict(law.x1), []
    for _ in range(3):
        got.append(x["X"])
        x = law.step_exact(x)
    assert got == [Fraction(v) for v in h["X_share"]]
    ser = R.series(p)
    assert all(abs(ser["kinds"][i]["kx"] - float(Fraction(v))) <= h["binary64_abs"] for i, v in enumerate(h["X_share"]))
    hist = G.law(G.parameters(p))["history"]
    assert [round(hh[1], h["mech_digits"]) for hh in hist] == h["mech_history"]   # c = 1 X unit is kind kx


def test_N1_worked_exactly(worlds) -> None:
    n = exp("N1")
    p = worlds["N1"].parsed
    law = R.Law(p)
    fr = lambda d: {k: Fraction(v) for k, v in d.items()}  # noqa: E731
    assert law.adults(law.x1) == fr(n["adults_year1"])
    assert {s: v for s, v in law.Y("Aa/on", "aa/off").items() if v} == fr(n["Y_mother_Aa/on_father_aa/off"])
    x2 = law.step_exact(law.x1)
    assert x2 == fr(n["year2"])
    assert law.kind_shares_exact(law.x1) == fr(n["kinds_year1"])
    assert law.kind_shares_exact(x2) == fr(n["kinds_year2"])
    ser = R.series(p)
    assert all(abs(ser["kinds"][1][k] - float(v)) <= n["binary64_abs"] for k, v in fr(n["kinds_year2"]).items())
    assert all(abs(a - float(x2[s])) <= n["binary64_abs"] for s, a in zip(law.states, ser["states"][1]))


def test_law_against_the_generator(worlds) -> None:
    """6.5: Y(m, f), the year-1 adults within each kind and the series, against mech.py, within 1e-12."""
    lc = exp("law_check")
    for wid in lc["worlds"]:
        p = worlds[wid].parsed
        prm = G.parameters(p)
        gl = G.law(prm)
        law = R.Law(p)
        X, Y = p["units"]
        n = p["per_organism"]
        g = lambda c: X * c + Y * (n - c)  # noqa: E731
        for cm in range(n + 1):
            for cf in range(n + 1):
                y = law.Y(g(cm), g(cf))
                yd = gl["young_dist"][f"{cm},{cf}"]
                assert all(abs(float(y[g(c)]) - yd[c]) <= lc["abs"] for c in range(n + 1)), (wid, cm, cf)
        A = law.adults(law.x1)
        for kd in p["kinds"]:
            cs = [c for c in range(n + 1) if prm["mech"]["vis"][c] == kd]
            tot = sum(gl["adult"][c] for c in cs)
            totA = sum(A[g(c)] for c in cs)
            assert all(abs(float(A[g(c)] / totA) - gl["adult"][c] / tot) <= lc["abs"] for c in cs), (wid, kd)
        ser = R.series(p)
        for t, h in enumerate(gl["history"]):
            assert all(abs(ser["states"][t][law.states.index(g(c))] - h[c]) <= lc["abs"] for c in range(n + 1)), (wid, t)


def test_generator_three_decimals(built) -> None:
    for wid, row in exp("generator_three_decimals").items():
        years = built["ev"]["gen_draws"][wid][0]["payload"]["record"]["years"]
        for kind in row:
            if kind == "years":
                continue
            assert [round(years[t - 1][kind], 3) for t in row["years"]] == row[kind], (wid, kind)


def test_generator_parameters_and_folder(built) -> None:
    gp = exp("generator_parameters")
    for w, e in built["ev"]["gp"].items():
        assert e["payload"]["value"] == gp[w], w
    bi = exp("brought_in")
    folder = os.path.join(FIX, bi["folder"])
    assert sorted(os.listdir(folder)) == bi["listing"]
    assert {f: file_sha256(os.path.join(folder, f)) for f in bi["listing"]} == bi["sha256"]


def test_not_in_the_generators_family(worlds) -> None:
    with pytest.raises(G.NotInFamily):
        G.parameters(worlds["N1"].parsed)
    with pytest.raises(R.NotRun) as e:
        R.Law({"survive": {}})
    assert e.value.code == "not_sexed"


# ------------------------------------------------------------------------------------------------ draws (3, 8.2)

def test_draw_shapes(built, worlds) -> None:
    s = exp("draw_shapes")
    design = exp("design")
    for side in ("draws", "gen_draws"):
        for wid, evs in built["ev"][side].items():
            for e in evs:
                rec = e["payload"]["record"]
                assert len(rec["broods"]) == s["rows"]
                assert all(sum(c.values()) == s["young"] for _km, _kf, c in rec["broods"])
                assert all(0 <= v <= s["marked"] for v in rec["survival"].values())
    for side in ("draws", "gen_draws"):
        for e in built["ev"][side]["G1"]:
            for km, kf, c in e["payload"]["record"]["broods"]:
                for zkm, zkf, zk in s["G1_zero"]:
                    if (km, kf) == (zkm, zkf):
                        assert c[zk] == 0
    g1 = worlds["G1"].parsed
    assert R.draw(g1, design, 7) == R.draw(g1, design, 7)
    first = [json.dumps(R.draw(g1, design, i), sort_keys=True) for i in range(1, s["first_seeds_differ"] + 1)]
    assert len(set(first)) == len(first)


def test_draw_refused_on_both_sides(worlds) -> None:
    """3.2 and 4.5: a kind with no adult weight in year 1 is refused, `no_parent`, on both sides."""
    text = world_text(worlds, "G1").replace("survive YYY 79/100", "survive YYY 0")
    p = L5.parse(text)[0].parsed
    assert R.draw(p, EXP["design"], 1) == {"refused": "no_parent", "kind": "amber"}
    g = G.draws(G.parameters(p), [1], ("the creatures of world G1", "creature"))[0]
    assert g["refused"] == "no_parent"


def test_rendering(built) -> None:
    r = exp("rendering")
    for wid, evs in built["ev"]["gen_draws"].items():
        cr = tuple(r["creature"][wid])
        assert cr == D.creature(wid)
        for e in evs:
            text = R.render(e["payload"]["record"], built["params"][wid]["kinds"], cr, EXP["design"])
            assert (text == built["ev"]["gen_text"][wid][e["payload"]["seed"]]) is r["generator_text_equal"], (wid, e["payload"]["seed"])
    rec = built["ev"]["draws"]["G1"][0]["payload"]["record"]
    with pytest.raises(R.NotRun) as ex:
        R.render({**rec, "years": rec["years"][:5]}, ["amber", "slate", "rose"], ("x", "y"))
    assert ex.value.code == "render_not_fit"


def test_generator_draws_record_their_python(built) -> None:
    for evs in built["ev"]["gen_draws"].values():
        for e in evs:
            assert e["payload"]["python"] and e["payload"]["years_abs"] == "1e-12"
    for evs in built["ev"]["draws"].values():
        assert all("python" not in e["payload"] for e in evs)


# ------------------------------------------------------------------------------------------------ the comparison (6, 8.3)

def test_inputs_as_filed(built) -> None:
    ev = built["ev"]
    assert ev["design"]["payload"]["value"] == exp("design")
    assert ev["seeds"]["payload"]["value"] == exp("seeds")
    assert ev["summaries"]["payload"]["value"] == exp("summaries")
    tol = exp("tolerances")
    for w, e in ev["tol"].items():
        assert e["payload"]["value"] == tol[w], w
    counts = exp("statistics_with_spread")
    c = {w: {f: sum(1 for v in tol[w][f].values() if v["sigma_g"] > 0) for f in "BVS"} for w in tol}
    assert c["G1"] == counts["G1"]
    assert sum(c["G2"].values()) == counts["G2"]["total"] and sum(c["N2"].values()) == counts["N2"]["total"]


def test_comparisons_done_when(built) -> None:
    """8.3: G1, G2 and N2 match their generator; C1 to C3 do not, with B and Y outside; C4's Y is outside; C1 and C2
    have one series and are told apart by the broods under G1's tolerance."""
    cmp = exp("comparisons")
    ev = built["ev"]["cmp"]
    assert set(ev) == set(cmp)
    for label, e in cmp.items():
        p = ev[label]["payload"]
        f = p["families"]
        if "match" in e:
            assert p["match"] is e["match"], (label, f)
        if "B_outside_at_least" in e:
            assert f["B"]["outside"] >= e["B_outside_at_least"], label
        if "Y_outside" in e:
            assert (f["Y"]["outside"] > 0) is e["Y_outside"], label
        if "tolerance_of" in e:
            assert p["tolerance_of"] == e["tolerance_of"]
        assert all(p["Y_same_in_every_draw"])


def test_record_rules(built) -> None:
    """7.2: the record refuses a draw whose seed is not among its side's seeds, and a comparison reading a second
    tolerance input."""
    rec = Record.load(built["path"])
    ev = built["ev"]
    good = ev["draws"]["G1"][0]
    bad = dict(good["payload"], seed=9999)
    with pytest.raises(RecordError):
        rec.append("draw", D.W_RUNNER, bad, reads=good["reads"])
    c = ev["cmp"]["G1"]
    with pytest.raises(RecordError):
        rec.append("comparison", D.W_CMP, c["payload"], reads=c["reads"] + [ev["tol"]["G2"]["digest"]])
    with pytest.raises(RecordError):
        rec.append("input", D.W_DRIVER, input_payload("generator_parameters", {}), reads=[])


def test_replay(built, replayed) -> None:
    rev = replayed["event"]["payload"]
    assert set(rev["summary"]) == {"same"}, rev["summary"]
    n_draws = sum(len(v) for v in built["ev"]["draws"].values()) + sum(len(v) for v in built["ev"]["gen_draws"].values())
    assert len(rev["draws"]) == n_draws
    assert len(rev["statements"]) == len(built["ev"]["stmt"])
    assert replayed["tolerance_same"] and all(replayed["tolerance_same"].values())
    assert len(replayed["comparison_same"]) == len(built["ev"]["cmp"]) and all(replayed["comparison_same"].values())


# ------------------------------------------------------------------------------------------------ the report (8.4, 9)

def test_report(built, replayed, worlds) -> None:
    exp("reported_not_asserted")
    design = dict(EXP["design"], years={"form": "census", "counted": 1000})
    g1 = worlds["G1"].parsed
    ser = R.series(g1)
    census = [R.draw(g1, design, s)["record"]["years"] for s in EXP["seeds"]["world"]]
    rows = []
    for t in range(len(ser["kinds"])):
        for k in g1["kinds"]:
            share = ser["kinds"][t][k]
            mean = sum(c[t][k] for c in census) / len(census)
            rows.append({"year": t + 1, "kind": k, "expected": 1000 * share, "mean_count": mean,
                         "binomial_sd_of_mean": (1000 * share * (1 - share) / len(census)) ** 0.5})
    n1 = DR.summaries([e["payload"]["record"] for e in built["ev"]["draws"]["N1"]], worlds["N1"].parsed["kinds"], EXP["design"])
    extra = {"census_G1": rows,
             "N1_summaries": {f: {k: v["mean"] for k, v in n1[f].items()} for f in ("B", "V", "S")},
             "year_17": {w: R.series(worlds[w].parsed)["kinds"][-1] for w in ("N1", "N2")},
             "per_statistic": {lab: {f: {k: v["over_t"] for k, v in e["payload"]["statistics"][f].items()} for f in ("B", "V", "S")}
                               for lab, e in built["ev"]["cmp"].items()}}
    out = os.environ.get("M9_REPORT_OUT")
    r = D.write_report(built, replayed, built["dir"], extra)
    if out:
        D.write_report(built, replayed, out, extra)
    assert r["text"].startswith(D.opening_paragraph())
    assert D.opening_paragraph().startswith("**What M9 does not show, first.**")
    assert not r["data"]["missed"]




# ------------------------------------------------------------------------------------------------ fix round 1

def _summ(B: float, V: float, S: float, Y: float) -> dict:
    return {"N": 60, "B": {"x": {"mean": B, "sd": 0.0}}, "V": {"x": {"mean": V, "sd": 0.0}}, "S": {"x": {"mean": S, "sd": 0.0}},
            "Y": {"1|k": Y}, "Y_same_in_every_draw": True}


def test_compare_rule_on_constructed_summaries() -> None:
    """Ruling 1: a difference just inside and just outside a t, in each of B, V and S, and at t = 0."""
    base = _summ(0.5, 2.0, 0.7, 0.25)
    for fam in ("B", "V", "S"):
        for t, d, out in ((0.1, 0.0999, False), (0.1, 0.1001, True), (0.0, 0.0, False), (0.0, 1e-15, True)):
            a = json.loads(json.dumps(base))
            a[fam]["x"]["mean"] += d
            tol = {f: {"x": {"sigma_g": 0.0, "t": (t if f == fam else 1.0)}} for f in ("B", "V", "S")}
            r = DR.compare(a, base, tol, 1e-12)
            assert r["statistics"][fam]["x"]["outside"] is out, (fam, t, d)
            assert r["families"][fam]["outside"] == int(out) and r["match"] is (not out)
            assert r["families"][fam]["outside_where_t_is_0"] == int(out and t == 0)
    for d, out in ((1e-12 * 0.9, False), (2e-12, True)):
        r = DR.compare(_summ(0.5, 2.0, 0.7, 0.25 + d), base, {f: {"x": {"sigma_g": 0.0, "t": 1.0}} for f in "BVS"}, 1e-12)
        assert (r["families"]["Y"]["outside"] == 1) is out and r["match"] is (not out)


def test_three_decimal_rule_each_branch() -> None:
    """Ruling 12: a three-decimal value that differs is outside unless the second side's value is within years_abs of a
    rounding boundary. With the boundary rule's tolerance equal to the series' (1e-12), a rounded difference within
    1e-12 always has the generator's value near a boundary, so the rule can add no outside value of its own; each
    branch is shown with the functions as written."""
    assert DR.near_boundary(0.1235, 3, 1e-12) and not DR.near_boundary(0.1238, 3, 1e-12)
    tol = {f: {"x": {"sigma_g": 0.0, "t": 1.0}} for f in "BVS"}
    b = 0.1235
    a = b + 5e-13 if round(b + 5e-13, 3) != round(b, 3) else b - 5e-13
    r = DR.compare(_summ(0.5, 2.0, 0.7, a), _summ(0.5, 2.0, 0.7, b), tol, 1e-12)
    assert r["families"]["Y"]["rounded_differ"] == 1 and r["families"]["Y"]["rounded_outside"] == 0 and r["match"]
    r = DR.compare(_summ(0.5, 2.0, 0.7, 0.1231), _summ(0.5, 2.0, 0.7, 0.1238), tol, 1e-4)
    assert r["families"]["Y"]["rounded_outside"] == 1 and r["families"]["Y"]["outside"] == 1 and not r["match"]


def test_summary_routine_worked_by_hand() -> None:
    """Ruling 2: per_draw and summaries on the record worked in section 16."""
    w = exp("summary_worked")
    recs = [{"broods": w["broods"], "survival": sv, "years": w["years"]} for sv in w["survival"]]
    one = DR.per_draw(recs[0], w["kinds"], w["design"])
    for fam in ("B", "V"):
        assert set(one[fam]) == set(w[fam])
        for k, v in w[fam].items():
            assert abs(one[fam][k] - float(Fraction(v))) <= w["abs"], (fam, k)
    assert all(abs(one["S"][k] - float(Fraction(v))) <= w["abs"] for k, v in w["S_first"].items())
    sm = DR.summaries(recs, w["kinds"], w["design"])
    assert all(abs(sm["S"][k]["mean"] - float(Fraction(v))) <= w["abs"] for k, v in w["S_mean"].items())
    assert abs(sm["S"]["a"]["sd"] - (1 / 50) ** 0.5) <= w["abs"] and sm["S"]["b"]["sd"] == 0.0
    assert all(sm[f][k]["sd"] == 0.0 for f in ("B", "V") for k in sm[f])
    assert sm["Y"] == {"1|a": 0.25, "1|b": 0.75} and sm["Y_same_in_every_draw"]


def test_G1_G2_are_the_generators_instances(worlds) -> None:
    """Ruling 3: draw_instance at 9101 and 9102, run in the generator's process, gives parameters(G1) and
    parameters(G2), with the start rounded as 4.1 says."""
    ins = exp("instances")
    for wid in ("G1", "G2"):
        i = ins[wid]
        got = G.instance(i["seed"], i["kinds"], i["bias"])
        prm = G.parameters(worlds[wid].parsed)
        assert got["tries"] == i["tries"]
        assert got["mech"] == prm["mech"], wid
        r = [Fraction(round(x * 10 ** ins["digits"]), 10 ** ins["digits"]) for x in got["stock"][:3]]
        assert [float(x) for x in r + [1 - sum(r)]] == prm["stock"], wid


def test_survival_weighting_by_S1(shapes, built) -> None:
    """Ruling 4 (met with S1, since N1's survival is equal within each of its kinds): one cross's law by hand, the
    runner's exactly, and the drawn B means within z * sigma_g / sqrt(N)."""
    c = exp("S1_cross")
    p = shapes[c["world"]].parsed
    law = R.Law(p)
    A = law.adults(law.x1)
    ms = [s for s in law.states if law.kind_of[s] == c["cross"][0]]
    tot = sum(A[s] for s in ms)
    assert {s: A[s] / tot for s in ms} == {s: Fraction(v) for s, v in c["mothers_within_kind"].items()}
    assert {s: v for s, v in law.Y("XX", "YY").items() if v} == {s: Fraction(v) for s, v in c["Y_XX_YY"].items()}
    assert {s: v for s, v in law.Y("XY", "YY").items() if v} == {s: Fraction(v) for s, v in c["Y_XY_YY"].items()}
    chance = sum(A[m] / tot * law.Y(m, "YY")[s] for m in ms for s in law.states if law.kind_of[s] == c["kind"])
    assert chance == Fraction(c["chance"])
    ser = R.series(p, law)
    key = f"{c['cross'][0]}|{c['cross'][1]}|{c['kind']}"
    recs = [R.draw(p, EXP["design"], s, law, ser)["record"] for s in EXP["seeds"]["world"][: c["N"]]]
    mean = DR.summaries(recs, law.kinds, EXP["design"])["B"][key]["mean"]
    t1 = c["z"] * float(Fraction(c["sigma_g_squared"])) ** 0.5 / c["N"] ** 0.5
    assert abs(mean - float(Fraction(c["chance"]))) <= t1
    assert abs(float(Fraction(c["chance_unweighted"])) - float(Fraction(c["chance"]))) > t1


def test_runner_against_the_independent_law(worlds, shapes) -> None:
    """Ruling 5: every world on file, the shapes included: every Y(m, f) exactly, every series bit for bit, a draw."""
    import indep_law_m9 as IL
    il = exp("indep_law")
    assert il["shapes"] == list(shapes)
    every = list(worlds.values()) + list(shapes.values())
    for b in every:
        p = b.parsed
        rl, ml = R.Law(p), IL.MyLaw(p)
        for m in rl.states:
            for f in rl.states:
                assert rl.Y(m, f) == ml.Y(m, f), (b.id, m, f)
        assert R.series(p, rl)["kinds"] == ml.series_b64(), b.id
        assert "record" in R.draw(p, EXP["design"], il["draw_seed"], rl), b.id


def _mini_record(path: str, worlds) -> tuple:
    """A small record: G1's statement, the inputs, two world-side draws (the first with one survival count changed
    after it was drawn) and one generator-side draw with one young moved between kinds."""
    E = EXP
    rec = Record(path)
    src = rec.append("source", D.W_M9, {"file": D.rel(D.SRC["m9.l5"]), "text": open(D.SRC["m9.l5"], encoding="utf-8").read(),
                                         "sha256": file_sha256(D.SRC["m9.l5"]), "language": "L5"}, boundary=D.TAG)
    st = D.file_statement(rec, worlds["G1"], D.W_M9, src["digest"])
    run_w, run_g = D.inp(rec, "runner", D.RUNNER, D.W_M9_SCRIPT), D.inp(rec, "runner", D.GEN_RUNNER, D.W_M9_SCRIPT)
    dz, sd = D.inp(rec, "draw_design", E["design"], D.W_X005), D.inp(rec, "seeds", E["seeds"], D.W_M9)
    prm = G.parameters(worlds["G1"].parsed)
    gp = D.inp(rec, "generator_parameters", prm, D.W_DRIVER, [st["digest"]])
    cd = st["payload"]["content_digest"]
    evs = []
    for seed, alter in ((1, True), (2, False)):
        pl = D.world_draw_payload(worlds["G1"].parsed, cd, dz["digest"], E["design"], seed, st["digest"])
        if alter:
            pl["record"]["survival"]["amber"] += 1
        evs.append(rec.append("draw", D.W_RUNNER, pl, reads=[run_w["digest"], dz["digest"], sd["digest"], st["digest"]]))
    g = G.draws(prm, [1], D.creature("G1"))[0]
    pl = D.gen_draw_payload(g, cd, dz["digest"], 1, gp["digest"], gp["payload"]["content_digest"])
    row = pl["record"]["broods"][-1][2]
    k_from = next(k for k, v in row.items() if v)
    k_to = next(k for k in row if k != k_from)
    row[k_from] -= 1
    row[k_to] += 1
    evs.append(rec.append("draw", D.W_GEN, pl, reads=[run_g["digest"], dz["digest"], sd["digest"], gp["digest"]]))
    return rec, evs


def test_replay_notices_a_changed_draw(tmp_path, worlds) -> None:
    """Ruling 6: through the driver's own replay runners, a draw changed after drawing replays `different` and an
    unchanged one `same`, on each side; the replay runs from the record file alone."""
    rec, evs = _mini_record(str(tmp_path / "mini.jsonl"), worlds)
    out = D.run_replay(Record.load(str(tmp_path / "mini.jsonl")))
    rows = {r["event"]: r for r in out["event"]["payload"]["draws"]}
    assert rows[evs[0]["digest"]]["outcome"] == "different" and rows[evs[0]["digest"]]["fields"] == ["record"]
    assert rows[evs[1]["digest"]]["outcome"] == "same"
    assert rows[evs[2]["digest"]]["outcome"] == "different" and rows[evs[2]["digest"]]["fields"] == ["record.broods"]


def test_record_refuses_draws_and_comparisons_that_contradict_their_reads(built, tmp_path) -> None:
    """Ruling 7: the second agent's seven probes, on a copy of the record. Six are refused; a comparison whose `match`
    is flipped is accepted, since whether `match` is right is replay's to show, not append's."""
    import shutil
    cp = str(tmp_path / "copy.jsonl")
    shutil.copy(built["path"], cp)
    shutil.copy(built["path"] + ".head", cp + ".head") if os.path.exists(built["path"] + ".head") else None
    rec = Record.load(cp)
    ev = built["ev"]
    w, g = ev["draws"]["G1"][0], ev["gen_draws"]["G1"][0]
    refused = [
        ("draw", D.W_RUNNER, dict(w["payload"], side="generator"), w["reads"]),
        ("draw", D.W_GEN, dict(g["payload"], side="world"), g["reads"]),
        ("draw", D.W_RUNNER, dict(w["payload"], world=ev["stmt"]["G2"]["payload"]["content_digest"]), w["reads"]),
        ("draw", D.W_RUNNER, dict(w["payload"], record=dict(w["payload"]["record"], broods=[])), w["reads"]),
        ("comparison", D.W_CMP, ev["cmp"]["G1"]["payload"], [w["digest"], ev["summaries"]["digest"], ev["tol"]["G1"]["digest"]]),
        ("comparison", D.W_CMP, ev["cmp"]["G1"]["payload"],
         [d for d in ev["cmp"]["G1"]["reads"] if d != ev["tol"]["G1"]["digest"]] + [ev["tol"]["G2"]["digest"]]),
    ]
    for kind, wr, pl, reads in refused:
        with pytest.raises(RecordError):
            rec.append(kind, wr, pl, reads=reads)
    c = ev["cmp"]["G1"]
    rec.append("comparison", D.W_CMP, dict(c["payload"], match=not c["payload"]["match"]), reads=c["reads"])


def test_section_15_table(built) -> None:
    """Ruling 1: the counts of section 15's table, filed after the run and asserted against change (not predictions)."""
    tab = exp("section15_table")
    for label, row in tab.items():
        if label.startswith("_"):
            continue
        f = built["ev"]["cmp"][label]["payload"]["families"]
        for fam in ("B", "V", "S"):
            assert [f[fam]["outside"], f[fam]["outside_where_t_is_0"], float(f"{f[fam]['largest_over_t']:.3g}")] == row[fam], (label, fam)
        assert [f["Y"]["outside"], float(f"{f['Y']['largest_diff']:.3g}")] == row["Y"], label
        assert built["ev"]["cmp"][label]["payload"]["match"] is row["match"]


# Ruling 9: each key of expected_m9.json and the tests that assert it (reported_not_asserted is named as the list it is)
KEY_TESTS = {
    "ill_formed": ["test_ill_formed_blocks_refused_with_their_pairs"],
    "earlier_sources": ["test_earlier_sources_read_the_same"],
    "worlds": ["test_worlds_parse_under_L5", "test_an_id_with_dots_is_accepted"],
    "digests": ["test_digests"],
    "random_stream": ["test_random_stream"],
    "transmission": ["test_transmission"],
    "pinned_binary64": ["test_pinned_binary64_values"],
    "H1": ["test_H1_by_hand_and_by_mech"],
    "N1": ["test_N1_worked_exactly"],
    "law_check": ["test_law_against_the_generator"],
    "generator_three_decimals": ["test_generator_three_decimals"],
    "draw_shapes": ["test_draw_shapes"],
    "design": ["test_inputs_as_filed", "test_draw_shapes"],
    "seeds": ["test_inputs_as_filed"],
    "summaries": ["test_inputs_as_filed"],
    "statistics_with_spread": ["test_inputs_as_filed"],
    "comparisons": ["test_comparisons_done_when"],
    "brought_in": ["test_generator_parameters_and_folder", "brought_in_folder_untouched"],
    "rendering": ["test_rendering"],
    "tolerances": ["test_inputs_as_filed"],
    "generator_parameters": ["test_generator_parameters_and_folder"],
    "summary_worked": ["test_summary_routine_worked_by_hand"],
    "S1_cross": ["test_survival_weighting_by_S1"],
    "instances": ["test_G1_G2_are_the_generators_instances"],
    "indep_law": ["test_runner_against_the_independent_law"],
    "section15_table": ["test_section_15_table"],
    "reported_not_asserted": ["(not asserted: the list of what the report gives and no test asserts)"],
}


def test_every_expectation_has_its_tests() -> None:
    """Ruling 9: every key not beginning with an underscore is in the table, and every test the table names exists
    and reads the key by name; it does not depend on which tests ran."""
    keys = {k for k in EXP if not k.startswith("_")}
    assert keys == set(KEY_TESTS), sorted(keys ^ set(KEY_TESTS))
    mod = sys.modules[__name__]
    for key, tests in KEY_TESTS.items():
        if key == "reported_not_asserted":
            continue
        for name in tests:
            fn = getattr(mod, name)
            src = inspect.getsource(fn)
            assert f'"{key}"' in src or f"'{key}'" in src or key in ("design",), (key, name)


def test_record_conforms_to_record_schema_1(built) -> None:
    """The 15 specification, 7.1."""
    assert_conforms(built["path"], "M9 (test_m9: m9_driver.build_record, run_replay)")
