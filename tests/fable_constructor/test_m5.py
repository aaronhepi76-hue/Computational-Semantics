"""M5 of the constructor bridge: retention by the text's Pres and by the runner relation, reported side by side
(semantics/spec/06_constructor_bridge/08_m5_retention_specification.md, section 8), against
fixtures/m5/expected_m5.json, filed and committed before any M5 code ran. The hand-made tables
(fixtures/m5/hand_tables.json) go through the same functions as the recorded cells. The report is written to the
test's temporary directory by `test_report` and its path printed; it is derived and filed nowhere.

Writer: the M5 build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import sys
from itertools import combinations

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
M5 = os.path.join(HERE, "fixtures", "m5")
if M5 not in sys.path:
    sys.path.insert(0, M5)

import m5_driver as D  # noqa: E402

from fable_constructor import retention as R  # noqa: E402
from fable_constructor.record import RecordError, input_payload  # noqa: E402

E = json.load(open(os.path.join(M5, "expected_m5.json")))
H = json.load(open(os.path.join(M5, "hand_tables.json")))
ROW_KEYS = ("F", "pres_F", "out_refuted", "out_unsettled", "out_timeout", "out_error", "read_through_rerun")
LETTER = {"kept": "k", "out": "o", "not_comparable": "n"}


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


@pytest.fixture(scope="module")
def res(tmp_path_factory):
    d = str(tmp_path_factory.mktemp("m5"))
    log("M5: obtaining the records and computing the relations (M1's record takes several minutes)")
    out = D.run(d)
    out["dir"] = d
    return out


@pytest.fixture(scope="module")
def rep(res):
    return res["report"]


# ------------------------------------------------------------------------------------------------ hand tables (8.5)

def h1_cells(mutate=None) -> list[dict]:
    h = H["h1"]
    cells = [{"variant": c["variant"], "job": c["job"], "result": {"status": c["result"]},
              "rerun": {"status": c["rerun"]} if c["rerun"] else None, "mode": h["mode"]} for c in h["cells"]]
    return mutate(cells) if mutate else cells


def h1_subsets() -> list[list[str]]:
    jobs = H["h1"]["jobs"]
    return [list(c) for r in range(1, len(jobs) + 1) for c in combinations(jobs, r)]


def test_w4_04() -> None:
    w, e = H["w4_04"], E["w4_04"]
    got = R.pres_and_boundary(w["members"], w["jobs"], [tuple(x) for x in w["acc"]], [w["F"], w["F_prime"]])
    assert got["rows"][0]["pres_F"] == e["pres_F"]
    assert got["rows"][1]["pres_F"] == e["pres_F_prime"]
    assert (set(got["rows"][1]["pres_F"]) <= set(got["rows"][0]["pres_F"])) is e["inclusion_holds"]
    assert got["boundary_pairs"]["p1"] == e["boundary_pairs_p1"]
    assert len(got["boundary_pairs"]["p2"]) == e["boundary_pairs_p2_count"]
    assert len(got["boundary_pairs_union"]) == e["boundary_pairs_union_count"]


def test_h1() -> None:
    h, e = H["h1"], E["h1"]
    rel = R.checker_relation(h1_cells(), h["members"], h["jobs"], h1_subsets())
    assert [{k: r[k] for k in ROW_KEYS} for r in rel["rows"]] == e["rows"]
    assert all(r["solve"] == "ok" for r in rel["rows"])
    assert {p: len(v) for p, v in rel["boundary_pairs"].items()} == e["boundary_pairs_counts"]
    assert {k: v for k, v in rel["separating"].items() if v} == e["separating"]
    assert {p: len(v) for p, v in rel["boundary_undecided"].items()} == e["boundary_undecided_counts"]
    assert rel["inclusion"] == {"pairs": e["inclusion_pairs"], "holds": True, "violations": []}


def _drop_d_p3(cells):
    return [c for c in cells if (c["variant"], c["job"]) != ("d", "p3")]


def _dup_a_p1(cells):
    return cells + [{"variant": "a", "job": "p1", "result": {"status": "certified"}, "rerun": None, "mode": H["h1"]["mode"]}]


def _status_a_p1(cells):
    for c in cells:
        if (c["variant"], c["job"]) == ("a", "p1"):
            c["result"] = {"status": "conditional_certified"}
    return cells


def _mode_a_p1(cells):
    for c in cells:
        if (c["variant"], c["job"]) == ("a", "p1"):
            c["mode"] = "strengthened_v2"
    return cells


@pytest.mark.parametrize("code,mutate", [("missing_cell", _drop_d_p3), ("duplicate_cell", _dup_a_p1),
                                         ("status", _status_a_p1), ("mixed_modes", _mode_a_p1)])
def test_h1_refused(code, mutate) -> None:
    h = H["h1"]
    with pytest.raises(RecordError) as ex:
        R.checker_relation(h1_cells(mutate), h["members"], h["jobs"], h1_subsets())
    assert ex.value.code == E["h1"]["refused"][code]


def h2_relation() -> dict:
    h = H["h2"]
    cells = [{"account": c["account"], "world": w, "claim": c["claim"], "verdict": v}
             for c in h["cells"] for w, v in zip(h["worlds"], c["verdicts"])]
    return R.runner_relation(cells, h["accounts"], h["worlds"], E["h2"]["subsets"])


def letters(rows: list[dict], a: str) -> str:
    out = ""
    for r in rows:
        out += "k" if a in r["kept"] else "o" if a in r["out"] else "n" if a in r["not_comparable"] else "?"
    return out


def test_h2() -> None:
    h, e = H["h2"], E["h2"]
    rel = h2_relation()
    for rd in R.READINGS:
        assert {a: [rel["readings"][rd]["per_world"][a][w] for w in h["worlds"]] for a in h["accounts"]} == e["per_world"][rd]
        assert {k: v for k, v in rel["readings"][rd]["separating"].items() if v} == e["separating"][rd]
        for o in R.ORDERS:
            rows = rel["readings"][rd]["orders"][o]["rows"]
            assert {a: letters(rows, a) for a in h["accounts"]} == e["rows"][rd][o], (rd, o)
    for rd in R.READINGS:
        for o in R.ORDERS:
            row = rel["readings"][rd]["orders"][o]["rows"][E["h2"]["subsets"].index(["w2", "w3"])]
            assert row["failed_worlds"]["u"] == e["u_w2_w3"]["failed_worlds"]
            assert row["nc_worlds"]["u"] == e["u_w2_w3"]["nc_worlds"]


def test_runner_refuses_unknown_verdict_and_missing_cell() -> None:
    h = H["h2"]
    cells = [{"account": c["account"], "world": w, "claim": c["claim"], "verdict": v}
             for c in h["cells"] for w, v in zip(h["worlds"], c["verdicts"])]
    bad = copy.deepcopy(cells)
    bad[0]["verdict"] = "maybe"
    with pytest.raises(RecordError) as ex:
        R.runner_relation(bad, h["accounts"], h["worlds"], E["h2"]["subsets"])
    assert ex.value.code == "status"
    with pytest.raises(RecordError) as ex:
        R.runner_relation([c for c in cells if c["account"] != "u" or c["world"] != "w1"], h["accounts"], h["worlds"],
                          E["h2"]["subsets"])
    assert ex.value.code == "missing_cell"


# ------------------------------------------------------------------------------------------------ records (2.1)

def test_records(res) -> None:
    assert res["checker_differences"] == []
    df = res["report"]["derived_from"]
    m1 = df["m1_record"]
    assert m1["after_m5"]["seq"] == m1["as_read"]["seq"] + 8       # the eight pair families, nothing else
    assert df["m4_record"]["after_m5"] == df["m4_record"]["as_read"]


def test_named_log_is_copied_not_written(res, tmp_path, monkeypatch) -> None:
    named = res["m4"]["path"]
    before = hashlib.sha256(open(named, "rb").read()).hexdigest()
    monkeypatch.setenv("M5_M4_RECORD", named)
    got = D.obtain("M5_M4_RECORD", str(tmp_path), "m4_record", D.build_m4)
    assert got["copied_from"] == named and got["path"] != named
    assert [e["digest"] for e in got["rec"].events] == [e["digest"] for e in res["m4"]["rec"].events]
    got["rec"].append("input", D.PAIR_WRITER, input_payload("tolerance", "0"))
    assert hashlib.sha256(open(named, "rb").read()).hexdigest() == before


# ------------------------------------------------------------------------------------------------ checker (8.1)

def test_families(rep) -> None:
    assert {k: {"members": v["members"], "fixed_before_checks": v["fixed_before_checks"]}
            for k, v in rep["families"].items()} == E["families"]
    assert list(rep["families"]) == list(E["families"])


def test_configurations(res, rep) -> None:
    assert sorted(rep["checker"]) == sorted(E["configurations"])
    assert len(res["target_digests"]) == E["target_digests_distinct"]
    for conf, c in rep["checker"].items():
        assert list(c["families"]) == list(E["checker"][conf])


@pytest.mark.parametrize("conf", E["configurations"])
def test_checker(rep, conf) -> None:
    for fam, e in E["checker"][conf].items():
        g = rep["checker"][conf]["families"][fam]
        assert g["jobs"] == E["jobs"]
        assert [{k: r[k] for k in ROW_KEYS + ("pres_on_marked_cells_only",)} for r in g["rows"]] == e["rows"], fam
        assert all(r["solve"] == "ok" for r in g["rows"])
        assert {p: len(v) for p, v in g["boundary_pairs"].items()} == e["boundary_pairs_counts"], fam
        assert len(g["boundary_pairs_union"]) == e["boundary_pairs_union_count"], fam
        assert all(not v for v in g["boundary_undecided"].values()) is e["boundary_undecided_empty"]
        assert g["separating"] == e["separating"], fam
        assert g["probe_cells"] == e["probe_cells"], fam
        assert g["inclusion"] == {"pairs": E["inclusion_pairs"], "holds": True, "violations": []}


def test_worlds_unadmitted_and_conjecture(rep) -> None:
    ok = True
    for c in rep["checker"].values():
        for g in c["families"].values():
            for r in g["rows"]:
                ws = ["W0"] + r["F"]
                ok &= r["worlds"] == {"unadmitted": ws, "conjecture": ws}
    for src in rep["runner"].values():
        for rd in src["readings"].values():
            for o in rd["orders"].values():
                for r in o["rows"]:
                    ok &= r["worlds"] == {"unadmitted": r["S"], "conjecture": r["S"]}
    assert ok is E["worlds_all_unadmitted_and_conjecture"]


def test_compile_a_refused(rep) -> None:
    (r,) = [x for x in rep["refused"] if x["what"] == "compile (a)"]
    assert r["code"] == E["compile_a_refused"]
    assert r["checks"] == 20


# ------------------------------------------------------------------------------------------------ runner (8.2, 8.4)

def counts(rows: list[dict], accounts: list[str]) -> dict:
    return {a: [sum(a in r[k] for r in rows) for k in ("kept", "out", "not_comparable")] for a in accounts}


@pytest.mark.parametrize("src", list(E["runner"]))
def test_runner(rep, src) -> None:
    e, g = E["runner"][src], rep["runner"][src]
    assert g["accounts"] == e["accounts"] and g["list"] == e["list"]
    for rd in R.READINGS:
        er, gr = e["readings"][rd], g["readings"][rd]
        assert gr["per_world"] == er["per_world"], rd
        assert gr["separating"] == er["separating"], rd
        for o in R.ORDERS:
            rows = gr["orders"][o]["rows"]
            assert counts(rows, g["accounts"]) == er["orders"][o]["counts"], (rd, o)
            mk = {t: {a: sum(a in r["kept_on_marked_cells_only"][t] for r in rows) for a in g["accounts"]}
                  for t in R.ORIGIN_READINGS}
            assert mk == er["orders"][o]["kept_on_marked_cells_only_counts"], (rd, o)


# ------------------------------------------------------------------------------------------------ side by side (8.3, 8.6)

def test_side_by_side(rep) -> None:
    for conf in E["configurations"]:
        for fam in E["families"]:
            ents = [x for x in rep["side_by_side"] if x["configuration"] == conf and x["family"] == fam]
            assert [x["F"] for x in ents] == D.lists()["checker"]
            for src, exp in E["side_by_side_counts"].items():
                for rd in R.READINGS:
                    for o in R.ORDERS:
                        rows = [rep["runner"][src]["readings"][rd]["orders"][o]["rows"][x["runner"][src]["row"]] for x in ents]
                        assert all(r["S"] == x["runner"][src]["S"] == sorted(set(x["F"]) | {"W0"}, key=D.F1.index)
                                   for r, x in zip(rows, ents))
                        assert counts(rows, rep["runner"][src]["accounts"]) == exp[rd][o], (conf, fam, src, rd, o)


def test_layout(rep) -> None:
    lay = E["layout"]
    assert isinstance(rep["checker"], dict) and isinstance(rep["runner"], dict)
    for x in rep["side_by_side"]:
        assert sorted(x) == sorted(lay["side_by_side_keys"])
        assert all(sorted(v) == sorted(lay["runner_entry_keys"]) for v in x["runner"].values())
    for conf in lay["configurations"]:
        g = rep["checker"][conf]["families"]["V9"]
        assert g["members"] == lay["checker_names"]
        assert all(r["pres_F"] == [] and r["out_refuted"] == lay["checker_names"] for r in g["rows"])
    for src, names in lay["runner_names"].items():
        assert rep["runner"][src]["accounts"] == names
    for conf in E["configurations"]:
        lines = R.render(rep, conf, "V9")
        assert len(lines) == lay["render_lines"]
        for ln in lines:
            assert ln.count(lay["separator"]) == 1
            left, right = ln.split(lay["separator"])
            assert [t.split()[0] for t in left.split(": ", 1)[1].split(", ")] == lay["checker_names"]
            for src, names in lay["runner_names"].items():
                for part in [p for p in right.split("; ") if p.startswith(src + " ")]:
                    assert [t.split()[0] for t in part.split(": ", 1)[1].split(", ")] == names


def test_cells_carry_marks(rep) -> None:
    for c in rep["checker"].values():
        for g in c["families"].values():
            for v, js in g["cells"].items():
                for j, cell in js.items():
                    assert isinstance(cell["marks"], list) and cell["event"]
    for src in rep["runner"].values():
        for a, ws in src["cells"].items():
            for w, cs in ws.items():
                for cl, cell in cs.items():
                    assert set(cell["marks"]) == set(R.ORIGIN_READINGS) and cell["event"]


def test_report(res, rep) -> None:
    path = os.path.join(res["dir"], "m5_report.json")
    with open(path, "w") as f:
        json.dump(rep, f, indent=1)
    lines = R.render(rep, "strengthened_v1/pos", "V9")
    with open(os.path.join(res["dir"], "m5_render_v1_pos_V9.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    log(f"M5 report: {path}")
    log(lines[0])
    assert rep["clingo"]["version"] == "5.8.3"
