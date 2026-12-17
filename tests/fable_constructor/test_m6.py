"""M6 of the constructor bridge: operators that vary accounts, blind and directed
(semantics/spec/06_constructor_bridge/09_m6_operators_specification.md, "the M6 specification").

Every asserted value is read from tests/fable_constructor/fixtures/m6/expected_m6.json (or, where the specification
says so, from M4's and M1's expected files), filed before any M6 code ran. Values the specification reports and does
not assert are collected by test_report and written where M6_REPORT_OUT names, when it is set.

Writer: the M6 build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

import json
import os
import sys
from fractions import Fraction

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "fixtures")
M6 = os.path.join(FIX, "m6")
for p in (M6, os.path.join(FIX, "m4"), os.path.join(FIX, "m3"), os.path.join(FIX, "m2")):
    if p not in sys.path:
        sys.path.insert(0, p)

import definition_a as DA  # noqa: E402
import lang_m6 as L4  # noqa: E402
import m6_driver as D  # noqa: E402
import runner_m4 as RM  # noqa: E402
import runner_m6 as R6  # noqa: E402

from fable_constructor import derive, retention as RT, variation as V  # noqa: E402
from fable_constructor.origin import origin  # noqa: E402
from fable_constructor.record import Record, input_payload  # noqa: E402

EXP = D.expected()
EXP_M4 = json.load(open(os.path.join(FIX, "m4", "expected_m4.json")))
EXP_M1 = json.load(open(os.path.join(FIX, "m1", "expected_m1.json")))
CHECKER_LISTS = EXP_M1["subset_lists"]["checker_lists"]
CODE = {"holds": "H", "fails": "F", "not comparable": "N"}
REPORT: dict = {}


def say(msg: str) -> None:
    sys.stderr.write(f"[m6] {msg}\n")


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    path = str(tmp_path_factory.mktemp("m6") / "m6_record.jsonl")
    b = D.build_record(path, progress=say)
    rec, ev = b["rec"], b["ev"]
    rt = D.runner_tables(rec, ev["family"]["V_rn"]["digest"])
    ck = D.checker_tables(rec, ev, CHECKER_LISTS)
    rev = D.run_replay(rec)
    b.update(runner=rt, checker=ck, replay=rev, states=D.states_of(rt), path=path)
    return b


def stmts(rec) -> dict:
    out: dict = {}
    for e in rec.of_kind("statement"):
        out.setdefault(e["payload"]["id"], e)
    return out


# ------------------------------------------------------------------------------------------------ the language (2)

def test_ill_formed_blocks_refused_by_name(built) -> None:
    ref = built["ev"]["refusal"]
    assert set(ref) == set(EXP["ill_formed"])
    for bid, code in EXP["ill_formed"].items():
        assert code in [r["code"] for r in ref[bid]["payload"]["refusals"]], bid


def test_readers_and_one_order(built) -> None:
    S = stmts(built["rec"])
    assert S["XD"]["payload"]["language"] == "L4" and S["NS"]["payload"]["language"] == "L4"
    assert S["XD"]["payload"]["content"]["pass"] == {"Dd": ["D", "9/10"]}
    for w in D.X9:
        assert S[w]["payload"]["language"] == "L3"
    a = L4.parse("account Z x\n  replicator: stretch B-A\n  span: 1\nend")[0]
    b = L4.parse("account Z x\n  replicator: stretch A-B\n  span: 1\nend")[0]
    assert a.parsed["replicator"] == b.parsed["replicator"] == {"form": "stretch", "loci": ["A", "B"]}


# ------------------------------------------------------------------------------------------------ the runner (3)

def test_runner_delegates_to_m4_outside_drive(built) -> None:
    rec = built["rec"]
    S = stmts(rec)
    n = 0
    for c in rec.of_kind("runner_cell"):
        p = c["payload"]
        w = S[p["world"]]["payload"]["content"]
        if R6.has_drive(w):
            continue
        want = RM.run_cell(w, S[p["account"]]["payload"]["content"], 0, D.TOLERANCE)
        for k, v in want["result"].items():
            assert p[k] == v, (p["account"], p["world"], k)
        assert p["runner_part"] == want["runner_part"]
        n += 1
    assert n == 40 * 20


def test_exact_step_one_step_ahead(built) -> None:
    xd = stmts(built["rec"])["XD"]["payload"]["content"]
    gap = DA.exact_step_gap(xd, R6.trajectory(xd))
    REPORT["exactness_gap"] = gap
    assert gap <= 1e-12


# ------------------------------------------------------------------------------------------------ operators (7, 8)

def test_outputs_run_or_refused_by_name(built) -> None:
    rec, ev = built["rec"], built["ev"]
    outs = ev["out"]
    o = EXP["outputs"]
    assert len(outs) == o["total"]
    by = {}
    for e in outs:
        meta = e["payload"]["operator"]
        by[meta["name"]] = by.get(meta["name"], 0) + 1
    assert by == o["by_step"]
    dups = [e for e in outs if e["kind"] == "statement" and "same_content_as" in e["payload"]]
    mem = [e for e in outs if e["kind"] == "statement" and "same_content_as" not in e["payload"]]
    refs = [e for e in outs if e["kind"] == "refusal"]
    assert (len(mem), len(dups), len(refs)) == (o["members"], o["duplicates"], o["refusals"])
    for e in refs:
        assert e["payload"]["refusals"] and all(r["code"] for r in e["payload"]["refusals"])
        line = e["payload"]["tag"][len(".drop_"):]
        assert [r["code"] for r in e["payload"]["refusals"]] == EXP["line_drop_codes"][line]
    first = {}
    for x in rec.of_kind("statement"):
        first.setdefault(x["payload"]["content_digest"], x["payload"]["id"])
    assert {e["payload"]["id"]: first[e["payload"]["same_content_as"]] for e in dups} == EXP["duplicates"]
    assert D.members_of(rec, ev["family"]["V_rn"]["digest"]) == EXP["V_rn"]
    assert D.members_of(rec, ev["family"]["V_ck"]["digest"]) == EXP["V_ck"]
    # every member runs: 21 runner cells each, 7 checks per configuration each
    cells = {}
    for c in rec.of_kind("runner_cell"):
        cells.setdefault(c["payload"]["account"], set()).add(c["payload"]["world"])
    assert all(cells.get(m) == set(D.M6W) for m in EXP["V_rn"])
    for conf in built["checker"].values():
        got = {}
        for c in conf["cells"]:
            got.setdefault(c["variant"], set()).add(c["job"])
        assert all(got.get(m) == set(D.JOBS + D.PROBES) for m in EXP["V_ck"])


def test_transport_outputs_by_digest(built) -> None:
    S = stmts(built["rec"])
    m2 = {b.id: b for b in L4.parse(open(os.path.join(FIX, "m2", "accounts_m2.l2")).read()) if b.kind == "account"}
    for out, same in EXP["transport_same_as"].items():
        got = [i for i, b in m2.items() if L4.identity(b) == S[out]["payload"]["content_digest"]]
        assert got == ([same] if same else []), out


def test_neighbourhoods(built) -> None:
    got = D.neighbourhoods(built["rec"])
    assert {k: sorted(v) for k, v in got.items()} == {k: sorted(v) for k, v in EXP["neighbourhoods"].items()}


# ------------------------------------------------------------------------------------------------ the six checks (9.2)

def test_operators_have_no_channel_to_verdicts(built, tmp_path) -> None:
    """B1 to B6. They show that the operator functions have no channel to the record or the cells and that their
    outputs do not vary with them; they do not show that the family is blind (9.1)."""
    rec, ev = built["rec"], built["ev"]
    # B1
    src = open(os.path.join(M6, "operators_m6.py")).read()
    assert V.static_check(src) == []
    # B2
    g = ev["guarded"]
    assert g["forbidden"] == [] and g["error"] is None
    assert all(e["event"] in ("import", "open", "os.listdir", "os.scandir", "compile", "exec", "marshal.loads",
                              "object.__getattr__") for e in g["events"]["import"])
    # B3
    fam = rec.inputs("operator_family")[0]["payload"]["value"]
    step_args = [s["args"] for s in fam["steps"]]
    S = stmts(rec)
    for c in g["calls"]:
        assert c["source"] in S and S[c["source"]]["payload"]["text"] == c["text"], c["source"]
        assert c["args"] in step_args
    # B4
    assert V.record_check(rec, ev["family_ops"]["digest"]) == []
    # B5
    texts = {"NS": S["NS"]["payload"]["text"], "O_anch": S["O_anch"]["payload"]["text"]}
    assert D.guarded(fam["steps"], texts)["outputs"] == g["outputs"]
    # B6
    for bad in ("import json\n", "def f():\n    return open('x')\n", "import ast\nx = ast.sys.modules\n"):
        assert V.static_check(bad), bad
    stand_in = tmp_path / "bad_ops.py"
    stand_in.write_text("def cross(i, t, a):\n    open(__file__).read()\n    return []\nOPERATORS = {'cross': cross}\n")
    got = D.guarded([fam["steps"][0]], texts, module_path=str(stand_in), module="bad_ops")
    assert any(f["phase"] == "apply" and f["event"] == "open" for f in got["forbidden"])
    REPORT["blind"] = "B1 to B6 pass; they show no channel from the record or the cells to the operator functions, " \
                      "not that the family is blind (its writer computed the results before stating it)"


# ------------------------------------------------------------------------------------------------ directed (9.3)

def test_directed_refused(built, tmp_path) -> None:
    assert built["ev"]["directed"]["payload"]["code"] == EXP["directed"]["D1"]

    def rec_with(name: str, writer: dict, accept: bool) -> Record:
        r = Record(str(tmp_path / f"{name}.jsonl"))
        e = r.append("input", writer, input_payload("steering_reading", {"reading": "B"}), boundary="inside_beta")
        if accept:
            r.append("acceptance", {"name": "a person (test)", "as": "person"}, {"event": e["digest"]},
                     reads=[e["digest"]], boundary="outside_beta")
        return r

    model, person = {"name": "a model (test)", "as": "model"}, {"name": "a person (test)", "as": "person"}
    assert V.refuse_directed(rec_with("D2", model, False), "transport_towards")["code"] == EXP["directed"]["D2"]
    assert V.refuse_directed(rec_with("D3", person, False), "transport_towards")["code"] == EXP["directed"]["D3"]
    assert V.refuse_directed(rec_with("D4", model, True), "transport_towards")["code"] == EXP["directed"]["D4"]


# ------------------------------------------------------------------------------------------------ runner verdicts (13.2)

def test_runner_tie_groups(built) -> None:
    st = built["states"]
    vec = {a: "".join(CODE[st[a][w]] for w in D.M6W) for a in st}
    for g in EXP["groups"]:
        for m in g["members"]:
            assert vec[m] == g["vector"], (g["name"], m)
    groups = V.tie_groups(vec)
    assert sorted(sorted(g["members"]) for g in groups) == sorted(sorted(g["members"]) for g in EXP["groups"])
    assert sum(len(g["members"]) for g in groups) == EXP["ties"]["members_in_a_group"]
    assert len(groups) == EXP["ties"]["groups"]


def test_error_bounds_and_files_on_file(built) -> None:
    rec = built["rec"]
    b = EXP["error_bounds"]
    by = {}
    for c in rec.of_kind("runner_cell"):
        p = c["payload"]
        by[(p["account"], p["world"])] = p
        if p["verdict"] == "holds":
            assert p["max_error"] <= b["holds_max_error_at_most"]
        elif p["verdict"] == "fails":
            assert p["failures"] >= b["fails_failures_at_least"] and p["max_error"] >= b["fails_max_error_at_least"]
        else:
            assert p["verdict"] == "not applicable"
    span_of = {"Gl": None, "Gh": None, "Gl5": "Gl5", "Gh5": "Gh5", "Gl20": "Gl20", "Gh20": "Gh20"}
    for m, m4 in EXP["failures_on_file"]["map"].items():
        for w in D.X9:
            want = EXP_M4["part_a"][w][m4]["failures"] if span_of[m4] is None else EXP_M4["span"]["failures"][m4][w]
            assert by[(m, w)]["failures"] == want, (m, w)
    for w in ["W0", "W1", "W2", "W3", "W4", "W5", "W6"]:
        assert by[("NS.locus.transmission.one", w)]["failures"] == EXP_M4["one_locus"]["Gc"][w]["failures"] == 0


def test_no_receipt_and_origin(built) -> None:
    rec = built["rec"]
    nr = sorted(f"{c['payload']['account']}|{c['payload']['world']}" for c in rec.of_kind("runner_cell")
                if c["payload"]["runner_part"]["quantity_from"] == c["payload"]["runner_part"]["runner_step"])
    assert nr == sorted(EXP["no_receipt_cells"])
    for c in rec.of_kind("runner_cell"):
        if c["payload"]["world"] == "XD":
            for t in ("T1", "T2"):
                assert "transmitted_unit" not in (origin(c, t) or [])


def test_runner_relation_counts(built) -> None:
    rows = EXP["runner_counts"]["rows"]
    skip = set(EXP["marked_reported_not_asserted"]["M6_two"])
    REPORT["marked_M6_two"] = {}
    for src, s in built["runner"]["sources"].items():
        rel = s["rel"]
        for a in rel["accounts"]:
            for rd in RT.READINGS:
                for o in RT.ORDERS:
                    rr = rel["readings"][rd]["orders"][o]["rows"]
                    got = [sum(a in r["kept"] for r in rr), sum(a in r["out"] for r in rr),
                           sum(a in r["not_comparable"] for r in rr),
                           sum(a in r["kept_on_marked_cells_only"]["T1"] for r in rr),
                           sum(a in r["kept_on_marked_cells_only"]["T2"] for r in rr)]
                    want = rows[src][a][f"{rd}/{o}"]
                    if src == "M6_two" and a in skip:
                        REPORT["marked_M6_two"][f"{a} {rd}/{o}"] = got[3:]
                        assert got[:3] == want[:3], (src, a, rd, o)
                    else:
                        assert got == want, (src, a, rd, o)


# ------------------------------------------------------------------------------------------------ checker (13.3)

def test_checker_statuses_and_pres(built) -> None:
    ck = built["checker"]
    c = EXP["checker"]
    assert sorted(ck) == sorted(c["configurations"])
    six = EXP["V_ck"][2:]
    for conf, t in ck.items():
        rel = t["families"]["V_ck"]
        for m in EXP["V_ck"]:
            want = c["statuses"]["_the_six"] if m in six else c["statuses"][m]
            for j in D.JOBS + D.PROBES:
                assert rel["cells"][m][j]["effective_status"] == want[j], (conf, m, j)
        for r in rel["rows"]:
            want = ["Gu", "O_anch"] if set(r["F"]) <= {"W1", "W5"} else ["Gu"]
            assert r["pres_F"] == want, (conf, r["F"])
            assert r["pres_on_marked_cells_only"] == ["Gu"], (conf, r["F"])
        assert {j: len(v) for j, v in rel["boundary_pairs"].items()} == c["boundary_pairs_counts"]
        assert len(rel["boundary_pairs_union"]) == c["boundary_pairs_union"]
        assert rel["inclusion"]["pairs"] == c["inclusion_pairs"] and rel["inclusion"]["holds"]
        for name, members in c["pair_families"].items():
            pr = t["families"][name]
            assert pr["members"] == members
            for r in pr["rows"]:
                if name == "Gu+O_anch":
                    want = ["Gu", "O_anch"] if set(r["F"]) <= {"W1", "W5"} else ["Gu"]
                else:
                    want = ["Gu"]
                assert r["pres_F"] == want, (conf, name, r["F"])
        # the judgment each check records (ruling 3)
        for cell in t["cells"]:
            chk = built["rec"].get(cell["event"])
            j = chk["payload"]["judgment"]
            if conf.startswith("strengthened_v2_assigned"):
                assert j["script_stated"] is True and j["stated_by"].startswith("the M1 fixture script")
            else:
                assert j is None
    # checker ties: statuses equal on all seven jobs in both configurations
    vec = {m: tuple(ck[conf]["families"]["V_ck"]["cells"][m][j]["effective_status"] for conf in sorted(ck)
                    for j in D.JOBS + D.PROBES) for m in EXP["V_ck"]}
    assert [g["members"] for g in V.tie_groups(vec)] == c["ties"]


def test_side_by_side(built) -> None:
    ck = built["checker"]
    one = built["runner"]["sources"]["M6_one"]
    sbs = []
    for conf, t in ck.items():
        for fam in t["families"]:
            sbs += RT.side_by_side(conf, fam, CHECKER_LISTS, {"M6_one": one["subsets"]}, D.BASE, D.M6_ONE)
    assert len(sbs) == EXP["side_by_side"]["rows"]
    rows = [e["runner"]["M6_one"]["row"] for e in sbs[:len(CHECKER_LISTS)]]
    for g in EXP["groups"]:
        a = g["members"][0]
        for rd in RT.READINGS:
            for o in RT.ORDERS:
                rr = one["rel"]["readings"][rd]["orders"][o]["rows"]
                got = [sum(a in rr[i]["kept"] for i in rows), sum(a in rr[i]["out"] for i in rows),
                       sum(a in rr[i]["not_comparable"] for i in rows)]
                assert got == EXP["side_by_side"]["counts_per_group_over_the_31_rows"][g["name"]], (g["name"], rd, o)


# ------------------------------------------------------------------------------------------------ report (12)

def test_ties_and_idle_parts(built) -> None:
    st = built["states"]
    nb = D.neighbourhoods(built["rec"])
    vec = {a: [st[a][w] for w in D.M6W] for a in st}
    for start, ns in nb.items():
        if start == "O_anch":
            continue
        prefix = start.rsplit(".", 1)[0] + "."
        for n in ns:
            if ".drop_" in n:
                assert vec[n] != vec[start], (start, n)
            sibling = n.startswith(prefix) and n.count(".") == start.count(".")
            if n.endswith(".span_20") or sibling:
                assert vec[n] == vec[start], (start, n)


def test_accommodation(built) -> None:
    rec = built["rec"]
    st = built["states"]
    nb = D.neighbourhoods(rec)
    starts = EXP["V_rn"][:8]
    contrary = [w for e in rec.inputs("contrary") for w in e["payload"]["value"]["runner"]]
    assert contrary == ["W3", "XD", "L0"]
    assert rec.inputs("contrary")[1]["payload"]["value"]["designated_after_results_known"] is True
    rows = V.accommodation(st, starts, contrary, nb, D.M6W)
    want = [r for w in ("W3", "XD", "L0") for r in EXP["accommodation"]["runner"][w]]
    assert len(rows) == len(want)
    for g, w in zip(rows, want):
        for k, v in w.items():
            assert (sorted(g[k]) if isinstance(v, list) else g[k]) == (sorted(v) if isinstance(v, list) else v), (w["world"], w["start"], k)
    REPORT["accommodation_runner"] = rows
    ck = built["checker"]
    wc = EXP["accommodation"]["checker"]["W3"]
    for conf, t in ck.items():
        rel = t["families"]["V_ck"]
        states = {m: {j: {"certified": "certified", "refuted": "refuted"}.get(rel["cells"][m][j]["effective_status"],
                                                                             "not comparable")
                      for j in D.JOBS + D.PROBES} for m in EXP["V_ck"]}
        crow = V.accommodation(states, ["Gu", "O_anch"], ["W3"], {"Gu": [], "O_anch": nb["O_anch"]},
                               D.JOBS + D.PROBES, hold="certified", fail="refuted")
        assert crow[0]["contrary"] is False and crow[0]["state"] == wc[0]["state"]
        assert crow[1]["contrary"] is True and crow[1]["hold_at_world"] == wc[1]["hold_at_world"]
        assert crow[1]["rest_R2"] == wc[1]["rest"] and crow[1]["accommodated"] is False
        REPORT.setdefault("accommodation_checker", {})[conf] = crow


# ------------------------------------------------------------------------------------------------ definition A (5)

def test_definition_a(built) -> None:
    rec = built["rec"]
    fams = {e["payload"]["value"]["name"]: e["payload"]["value"]["states"] for e in rec.inputs("state_family")}
    xd = stmts(rec)["XD"]["payload"]["content"]
    want = EXP["definition_a"]["XD"]
    for fam in ("S16", "S24"):
        got = DA.flags(xd, fams[fam])
        assert {k: got[k] for k in ("D", "B", "D_neutral", "B_neutral")} == want[fam], fam
    got24 = DA.flags(xd, fams["S24"])
    assert [n for n in range(1, 25) if n not in got24["B_flagged_at"]] == want["B_not_flagged_states"]
    ctrl = {b.id: L4._plain(L4._content(b)) for b in L4.parse(open(os.path.join(M6, "x003_controls.l4")).read())}
    for w, by in EXP["definition_a"]["controls"].items():
        if w.startswith("_"):
            continue
        for fam, cnt in by.items():
            got = DA.flags(ctrl[w], fams[fam])
            assert {"D": got["D"], "S": got["B"], "D_neutral": got["D_neutral"], "S_neutral": got["B_neutral"]} == cnt, (w, fam)
    REPORT["X3b_S24"] = DA.flags(ctrl["X3b"], fams["S24"])


# ------------------------------------------------------------------------------------------------ the record (10)

def test_record_order_and_replay(built) -> None:
    rec = built["rec"]
    kinds = [e["kind"] for e in rec.events]
    first_cell = min(i for i, k in enumerate(kinds) if k in ("compile", "job_set", "check", "runner_cell"))
    fam = rec.inputs("operator_family")[0]
    assert fam["seq"] < first_cell
    for e in rec.inputs("family"):
        if e["writer"]["name"].startswith("the M6 variation script"):
            assert e["seq"] < first_cell
    assert len(rec.of_kind("runner_cell")) == 40 * 21
    assert len(rec.of_kind("check")) == 2 * 8 * 7
    s = built["replay"]["payload"]["summary"]
    assert set(s) == {"same"} and s["same"] == len(rec.of_kind("statement")) + 40 * 21
    Record.load(built["path"])


def test_report(built) -> None:
    """Reported, not asserted: written to M6_REPORT_OUT when set."""
    rec = built["rec"]
    S = stmts(rec)
    xd = S["XD"]["payload"]["content"]
    rep = {"what_m6_does_not_show": "The family of operators, its arguments, the named options, the worlds and the "
                                    "contrary worlds were chosen by an agent that had computed every verdict before "
                                    "stating them. The six checks show that the operator functions have no channel to "
                                    "the record or the cells and that their outputs do not vary with them; they do not "
                                    "show that the family is blind."}
    rep["XD_failures"] = {c["payload"]["account"]: c["payload"]["failures"] for c in rec.of_kind("runner_cell")
                          if c["payload"]["world"] == "XD"}
    rep["stretch_at_XD_under_drive_reading"] = D.drive_reading_at_XD(rec)
    xs = R6.trajectory(xd)
    traj = {}
    for name, conv in (("binary64 exact", lambda v: Fraction(v)), ("12 decimals", lambda v: Fraction(repr(round(v, 12)))),
                       ("6 decimals", lambda v: Fraction(repr(round(v, 6))))):
        states = [[conv(v) for v in x] for x in xs]
        f = DA.flags(xd, states)
        distinct = len({tuple(s) for s in states})
        traj[name] = {"states": len(states), "distinct": distinct, "D_flagged": f["D"], "B_flagged": f["B"],
                      "D_neutral": f["D_neutral"]}
    rep["trajectory_family"] = traj
    rep["no_receipt_package_vs_payload"] = all(
        (c["payload"]["runner_part"]["quantity_from"] == c["payload"]["runner_part"]["runner_step"]) ==
        bool(derive.no_receipt(rec, c)) for c in rec.of_kind("runner_cell"))
    rep.update(REPORT)
    out = os.environ.get("M6_REPORT_OUT")
    if out:
        with open(out, "w") as f:
            json.dump(rep, f, indent=1, default=str)
    assert rep["what_m6_does_not_show"]

