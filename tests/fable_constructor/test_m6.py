"""M6 of the constructor bridge: operators that vary accounts, blind and directed
(semantics/spec/06_constructor_bridge/09_m6_operators_specification.md, "the M6 specification").

Every asserted value is read from tests/fable_constructor/fixtures/m6/expected_m6.json (or, where the specification
says so, from M4's and M1's expected files), filed before any M6 code ran; every entry of that file whose key does
not begin with an underscore is read by a test here (test_every_expectation_is_read). Values the specification
reports and does not assert are collected by test_report, which always writes the report (to the test's temporary
folder, and also where M6_REPORT_OUT names, when it is set) and compares its ties and idle-part rows.

The guard of B2 is inside the same Python process as the operators: it is not a boundary against an operator
written to get round it. The tests show that the operators as filed cause no event the guard refuses and that the
routes listed in expected_m6.json (blind.routes_stopped) are stopped; nothing more.

Writer: the M6 build agent (LLM-assisted), 2026-12-17; fix round 1 the same day.
"""
from __future__ import annotations

import json
import os
import re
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
import operators_m6 as OPS  # noqa: E402
import runner_m4 as RM  # noqa: E402
import runner_m6 as R6  # noqa: E402

from fable_constructor import derive, retention as RT, variation as V  # noqa: E402
from fable_constructor.origin import origin  # noqa: E402
from fable_constructor.record import Record, input_payload  # noqa: E402
from tests.fable_constructor.conforms import assert_conforms  # noqa: E402

EXP = D.expected()
EXP_M4 = json.load(open(os.path.join(FIX, "m4", "expected_m4.json")))
EXP_M1 = json.load(open(os.path.join(FIX, "m1", "expected_m1.json")))
CHECKER_LISTS = EXP_M1["subset_lists"]["checker_lists"]
CODE = {"holds": "H", "fails": "F", "not comparable": "N"}
GUARD_CONTROLS = os.path.join(M6, "guard_controls")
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
    for bid, codes in EXP["ill_formed"].items():
        assert [r["code"] for r in ref[bid]["payload"]["refusals"]] == codes, bid     # ruling 10: the whole list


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
    assert not g["stopped"] and g["stopped_at"] is None and g["error"] is None and g["returncode"] == 0
    # the modules loaded before the hook: an import of one of them causes no event, so none of these is among them
    assert not set(g["loaded"]) & {"subprocess", "socket", "inspect", "linecache", "ctypes", "pathlib", "shutil",
                                   "dataclasses", "typing", "fable_constructor", "gc", "traceback"}
    REPORT["guard_loaded_before_hook"] = g["loaded"]
    for ph in ("import", "apply"):
        assert all(e["event"] in ("import", "open", "os.listdir", "os.scandir", "compile", "exec", "marshal.loads")
                   for e in g["events"][ph]), ph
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
    # B6: controls the checks must catch (rulings 1 and 2)
    b = EXP["blind"]
    assert b["checks"] == ["B1", "B2", "B3", "B4", "B5", "B6"]
    controls = {"import json": "import json\n", "open": "def f():\n    return open('x')\n",
                "ast.sys.modules": "import ast\nx = ast.sys.modules\n", "dunder": "x = (lambda: 0).__globals__\n",
                "escape_frames": open(os.path.join(GUARD_CONTROLS, "escape_frames.py")).read()}
    assert sorted(controls) == sorted(b["static_controls_flagged"])
    for name, part in b["static_controls_flagged"].items():
        found = V.static_check(controls[name])
        assert any(part in f for f in found), (name, found)
    stopped = {}
    for name, phase in b["routes_stopped"].items():
        got = D.guarded([fam["steps"][0]], texts, module_path=os.path.join(GUARD_CONTROLS, name + ".py"), module=name)
        assert got["stopped"] and got["outputs"] is None and got["returncode"] == D.STOPPED_EXIT, (name, got["error"])
        assert got["phase"] == phase, (name, got["phase"], got["stopped_at"])
        stopped[name] = {"phase": got["phase"], "event": got["stopped_at"]}
    REPORT["blind"] = {"operators_sha256": D.file_sha256(os.path.join(M6, "operators_m6.py")),
                       "events_refused": 0, "routes_stopped": stopped, "note": b["_note"]}


# ------------------------------------------------------------------------------------------------ directed (9.3)

def test_directed_refused(built, tmp_path) -> None:
    ev = built["ev"]
    assert ev["directed"]["payload"]["code"] == EXP["directed"]["D1"]
    # every step apply_family does not apply is refused by name and filed (ruling 5)
    fam = built["rec"].inputs("operator_family")[0]["payload"]["value"]
    not_blind = [st for st in fam["steps"] if st["kind"] != "blind"]
    assert [e["payload"]["operator"] for e in ev["unapplied"]] == [st["operator"] for st in not_blind]
    assert all(e["kind"] == "refusal" and e["payload"]["code"] for e in ev["unapplied"])

    def rec_with(name: str, writer: dict, accept: bool, reading: str = "B") -> Record:
        r = Record(str(tmp_path / f"{name}.jsonl"))
        e = r.append("input", writer, input_payload("steering_reading", {"reading": reading}), boundary="inside_beta")
        if accept:
            r.append("acceptance", {"name": "a person (test)", "as": "person"}, {"event": e["digest"]},
                     reads=[e["digest"]], boundary="outside_beta")
        return r

    model, person = {"name": "a model (test)", "as": "model"}, {"name": "a person (test)", "as": "person"}
    assert V.refuse_directed(rec_with("D2", model, False), "transport_towards")["code"] == EXP["directed"]["D2"]
    assert V.refuse_directed(rec_with("D3", person, False), "transport_towards")["code"] == EXP["directed"]["D3"]
    assert V.refuse_directed(rec_with("D4", model, True), "transport_towards")["code"] == EXP["directed"]["D4"]
    # D5: a person's reading that names no stated reading fixes nothing
    assert V.refuse_directed(rec_with("D5", person, False, "C"), "transport_towards")["code"] == EXP["directed"]["D5"]
    # D6: a name the family does not declare directed
    declared = D.directed_names(fam)
    assert declared == ["transport_towards"]
    assert V.refuse_directed(rec_with("D6", person, False), "no_such_operator", declared)["code"] == EXP["directed"]["D6"]
    # D7: a step whose kind is neither blind nor directed is refused, not skipped
    odd = {"step": 8, "operator": "cross", "kind": "guided", "sources": ["NS"], "args": {}}
    assert V.unapplied_steps(fam["steps"] + [odd])[-1] is odd
    assert V.refuse_step(odd)["code"] == EXP["directed"]["D7"]
    assert V.apply_family([odd], {"NS": "options x\nend"}, {"cross": OPS.cross}) == []


# ------------------------------------------------------------------------------------------------ own refusals (7)

def test_operators_own_refusals(tmp_path) -> None:
    """Ruling 7: each operator's own refusal, on a small fixture, and filed as a refusal with no text."""
    want = EXP["own_refusals"]
    text = open(os.path.join(M6, "own_refusals.l4")).read()
    blocks = {m.group(1): m.group(0) for m in re.finditer(r"^account (\w+).*?^end$", text, re.M | re.S)}
    args = {k: v for k, v in want["_args"].items() if not k.startswith("_")}
    args["transport"] = {"pool": D.POOL}
    assert sorted(k for k in want if not k.startswith("_")) == sorted(OPS.BLIND)
    for op, w in want.items():
        if op.startswith("_"):
            continue
        outs = OPS.BLIND[op](w["block"], blocks[w["block"]], args.get(op, {}))
        refused = [(o["tag"], o["code"]) for o in outs if "code" in o]
        assert refused == [(w["tag"], w["code"])], (op, refused)
    drop_texts = [o["tag"] for o in OPS.drop("Z1", blocks["Z1"], {}) if "text" in o]
    assert drop_texts == want["_drop_Z1_texts"]
    # filed: the driver's filing turns an own refusal into a refusal event with no text
    r = Record(str(tmp_path / "own.jsonl"))
    w = {"name": "own refusals (test)", "as": "model"}
    fx = os.path.join(M6, "own_refusals.l4")
    src = r.append("source", w, {"file": D.rel(fx), "text": text, "sha256": D.file_sha256(fx), "language": "L4"},
                   boundary="inside_beta")
    fam = r.append("input", w, input_payload("operator_family", {"name": "own"}), boundary="inside_beta")
    outs = V.apply_family([{"step": 1, "operator": "span", "kind": "blind", "sources": ["Z1"], "args": {"spans": [1]}}],
                          {"Z1": blocks["Z1"]}, OPS.BLIND)
    filed = D.file_outputs(r, outs, {"Z1": src["digest"]}, fam["digest"], [])
    assert [(e["kind"], e["payload"]["text"], [x["code"] for x in e["payload"]["refusals"]]) for e in filed] == \
        [("refusal", None, [want["span"]["code"]])]


def test_reading_fixtures() -> None:
    """Ruling 7: a fixture where readings (i) and (ii) of a world that cannot be compared give different answers,
    and one where the two readings of the rest do."""
    for name, f in EXP["reading_fixtures"].items():
        rows = V.accommodation(f["states"], [f["start"]], f["contrary"], {f["start"]: f["neighbours"]}, f["domain"])
        assert rows == [f["row"]], name
    nc, rest = EXP["reading_fixtures"]["not_comparable"]["row"], EXP["reading_fixtures"]["rest"]["row"]
    assert nc["fits_R1_i"] != nc["fits_R1_ii"] and rest["fits_R1_i"] != rest["fits_R2_i"]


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
    assert (c["jobs"], c["probes"]) == (D.JOBS, D.PROBES)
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
    assert (EXP["side_by_side"]["runner_source"], EXP["side_by_side"]["base"]) == ("M6_one", D.BASE)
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

def idle_rows(built) -> dict:
    """12.2: for each start, whether each neighbour's states equal the start's (the edited part idle). Runner
    starts by their verdicts over M6W; O_anch by its checker statuses over both configurations."""
    st = built["states"]
    ck = built["checker"]
    vec = {a: tuple(st[a][w] for w in D.M6W) for a in st}
    cvec = {m: tuple(ck[conf]["families"]["V_ck"]["cells"][m][j]["effective_status"] for conf in sorted(ck)
                     for j in D.JOBS + D.PROBES) for m in EXP["V_ck"]}
    out = {}
    for start, ns in D.neighbourhoods(built["rec"]).items():
        v = cvec if start == "O_anch" else vec
        out[start] = {n: v[n] == v[start] for n in ns}
    return out


def test_ties_and_idle_parts(built) -> None:
    rows = idle_rows(built)
    assert rows == EXP["idle_rows"]
    REPORT["idle_rows"] = rows


def test_accommodation(built) -> None:
    rec = built["rec"]
    st = built["states"]
    nb = D.neighbourhoods(rec)
    starts = EXP["V_rn"][:8]
    contrary = [w for e in rec.inputs("contrary") for w in e["payload"]["value"]["runner"]]
    assert contrary == ["W3", "XD", "L0"]
    assert rec.inputs("contrary")[1]["payload"]["value"]["designated_after_results_known"] is True
    rows = V.accommodation(st, starts, contrary, nb, D.M6W)
    assert rec.inputs("contrary")[1]["payload"]["value"]["designated_after_results_known"] is \
        EXP["accommodation"]["L0_designated_after_results"]
    want = [r for w in ("W3", "XD", "L0") for r in EXP["accommodation"]["runner"][w]]
    assert rows == want                                     # ruling 11: rows compared whole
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
        assert crow == wc[conf], conf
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


def test_expectation_constants(built) -> None:
    """Ruling 11: the tolerance, the worlds and the subset lists are read, as filed and as run."""
    rec = built["rec"]
    assert EXP["tolerance"] == D.TOLERANCE == rec.inputs("tolerance")[0]["payload"]["value"]
    assert EXP["worlds"] == {"M6W": D.M6W, "M6_one": D.M6_ONE, "M6_two": D.M6_TWO}
    assert {k: len(v["subsets"]) for k, v in built["runner"]["sources"].items()} == \
        {k: v for k, v in EXP["subset_lists"].items() if k != "rule"}
    assert all(len(v["subsets"]) == 2 ** len(EXP["worlds"][k]) - 1 for k, v in built["runner"]["sources"].items())


READ_KEYS = {"tolerance", "worlds", "subset_lists", "ill_formed", "outputs", "line_drop_codes", "V_rn", "V_ck",
             "transport_same_as", "duplicates", "neighbourhoods", "groups", "runner_counts",
             "marked_reported_not_asserted", "no_receipt_cells", "failures_on_file", "error_bounds", "checker",
             "side_by_side", "accommodation", "ties", "definition_a", "directed", "blind", "idle_rows", "own_refusals",
             "reading_fixtures"}


def test_every_expectation_is_read() -> None:
    """Ruling 11: every top-level entry not beginning with an underscore is one a test above reads."""
    assert {k for k in EXP if not k.startswith("_")} == READ_KEYS


def test_report(built, tmp_path) -> None:
    """Reported, not asserted, apart from the ties and the idle-part rows (12.1, 12.2), which are compared. The
    report is always written: to the test's temporary folder, and to M6_REPORT_OUT when it is set."""
    rec = built["rec"]
    S = stmts(rec)
    xd = S["XD"]["payload"]["content"]
    rep = {"guard": "The guard of B2 runs inside the same Python process as the operators. It is not a boundary "
                    "against an operator written to get round it; this matters once an operator is written by "
                    "something other than this build. Shown: the operators as filed (operators_sha256 under blind) "
                    "cause no event the guard refuses, and the routes listed under blind are stopped.",
           "what_m6_does_not_show": "The family of operators, its arguments, the named options, the worlds and the "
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
    rep["trajectory_note"] = ("definition_a.flags normalises each state before the step (fix round 1, ruling 8); "
                              "binary64 states are off sum 1 by a few units in the last place")
    st = built["states"]
    vec = {a: "".join(CODE[st[a][w]] for w in D.M6W) for a in st}
    groups = V.tie_groups(vec)
    ck = built["checker"]
    cvec = {m: tuple(ck[conf]["families"]["V_ck"]["cells"][m][j]["effective_status"] for conf in sorted(ck)
                     for j in D.JOBS + D.PROBES) for m in EXP["V_ck"]}
    rep["ties"] = {"runner_groups": groups, "members_in_a_group": sum(len(g["members"]) for g in groups),
                   "groups": len(groups), "checker": [g["members"] for g in V.tie_groups(cvec)]}
    rep["idle_rows"] = idle_rows(built)
    rep["no_receipt_package_vs_payload"] = all(
        (c["payload"]["runner_part"]["quantity_from"] == c["payload"]["runner_part"]["runner_step"]) ==
        bool(derive.no_receipt(rec, c)) for c in rec.of_kind("runner_cell"))
    rep.update({k: v for k, v in REPORT.items() if k not in rep})
    outs = [str(tmp_path / "m6_report.json")] + ([os.environ["M6_REPORT_OUT"]] if os.environ.get("M6_REPORT_OUT") else [])
    for out in outs:
        with open(out, "w") as f:
            json.dump(rep, f, indent=1, default=str)
    back = json.load(open(outs[0]))
    assert sorted(sorted(g["members"]) for g in back["ties"]["runner_groups"]) == \
        sorted(sorted(g["members"]) for g in EXP["groups"])
    assert [back["ties"]["members_in_a_group"], back["ties"]["groups"]] == \
        [EXP["ties"]["members_in_a_group"], EXP["ties"]["groups"]]
    assert back["ties"]["checker"] == EXP["checker"]["ties"]
    assert back["idle_rows"] == EXP["idle_rows"]
    assert back["guard"] and back["what_m6_does_not_show"]


def test_record_conforms_to_record_schema_1(built) -> None:
    """The 15 specification, 7.1."""
    assert_conforms(built["rec"].path, "M6 (test_m6: m6_driver.build_record, run_replay)")
