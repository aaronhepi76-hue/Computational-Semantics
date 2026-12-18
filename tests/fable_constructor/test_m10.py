"""M10 of the constructor bridge: a measured run on a sealed problem
(semantics/spec/06_constructor_bridge/14_m10_measured_run_specification.md, "the M10 specification"), section 14.1:
what is asserted without a reply and without the opened world. The parts that read replies or the opened world are
skipped, saying so, until their files are on file.

Asserted values are read from tests/fable_constructor/fixtures/m10/expected_m10.json. Which of them are regression
values (fix round 1, ruling 13; review C3): every entry marked `_filed_after` (the seal check's codes, the kind order,
the render, the fill outputs, the operator outputs and the measurements) was written after the code it checks had run
and read by eye, so it holds the code to what it did then and can fail on a later change, not on code that was wrong
from the start. Checked by a second method: `h1` (exact fractions worked by hand, 7.7). Written from the
specification's text before the code ran: the request cases (5.3; those marked `_written_from` were added at fix
round 1 from 5.3's table). The filed run's outputs (report/phase_a.json, record/phase_a.log, seal/commitment.json)
are checked against each other by test_filed_phase_a_rebuilds_from_its_record.

Writer: the M10 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from fractions import Fraction

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
FIX = os.path.join(HERE, "fixtures")
M10 = os.path.join(FIX, "m10")
for p in (M10, os.path.join(FIX, "m9"), os.path.join(FIX, "m8"), os.path.join(FIX, "m6"), os.path.join(FIX, "m4"),
          os.path.join(FIX, "m2")):
    if p not in sys.path:
        sys.path.insert(0, p)

import calibrate_m10 as K  # noqa: E402
import claim_m10 as C  # noqa: E402
import draws_m10 as D  # noqa: E402
import fill_m10 as F  # noqa: E402
import lang_m10 as L6  # noqa: E402
import lang_m9 as L5  # noqa: E402
import m10_driver as DRV  # noqa: E402
import operators_m10 as O  # noqa: E402
import quotes_m8 as Q  # noqa: E402
import requests_m10 as RQ  # noqa: E402
import runner_m9 as R  # noqa: E402
import seal_m10 as S  # noqa: E402
import units_m10 as U  # noqa: E402

from fable_constructor import fit, seal, variation  # noqa: E402
from fable_constructor.record import Record, RecordError, input_payload, statement_digest  # noqa: E402
from tests.fable_constructor.conforms import assert_conforms  # noqa: E402

EXP = json.load(open(os.path.join(M10, "expected_m10.json"), encoding="utf-8"))
SPEC = os.path.join(REPO, "semantics", "spec", "06_constructor_bridge", "14_m10_measured_run_specification.md")
PY = sys.executable


def m9_worlds() -> dict:
    bs = L5.parse(open(os.path.join(FIX, "m9", "m9.l5"), encoding="utf-8").read())
    return {b.id: b for b in bs}


def renamed(wid: str) -> tuple[str, dict]:
    t = K.renamed(m9_worlds()[wid].text)
    return t, F.parse_one(t)


# ------------------------------------------------------------------------------------------------ sheets

def spec_parts() -> list[str]:
    return open(SPEC, encoding="utf-8").read().split("\n=====\n")


def test_sheets_are_the_specification_text():
    parts = spec_parts()
    seal_t = parts[1] + "\n"
    lang = seal_t[seal_t.index("Blocks."):]
    assert open(os.path.join(M10, "sheets", "sealing.txt"), encoding="utf-8").read() == seal_t
    assert open(os.path.join(M10, "sheets", "round1.txt"), encoding="utf-8").read() == parts[3] + "\n"
    assert open(os.path.join(M10, "sheets", "round2.txt"), encoding="utf-8").read() == parts[5] + "\n"
    r1 = open(os.path.join(M10, "sheets", "reader_r1.txt"), encoding="utf-8").read()
    r2 = open(os.path.join(M10, "sheets", "reader_r2.txt"), encoding="utf-8").read()
    assert r1.endswith(lang) and r2.endswith(lang)
    assert "every block has an id of its own" in seal_t and "every block has an id of its own" in r1
    assert "{earlier}" in r2 and "{earlier}" not in r1


def test_sheet_words_absent():
    for name in DRV.SHEETS:
        low = open(os.path.join(M10, "sheets", name), encoding="utf-8").read().lower()
        for w in DRV.SHEET_WORDS:
            if w.startswith("."):
                assert w not in low, (name, w)
            else:
                assert not re.search(r"\b" + re.escape(w.lower()) + r"\b", low), (name, w)


def test_sheet_digests_filed():
    inp = json.load(open(os.path.join(M10, "inputs_m10.json"), encoding="utf-8"))
    sw = next(i["value"] for i in inp["inputs"] if i["role"] == "sheet_words")
    for name, d in sw["sheets"].items():
        assert hashlib.sha256(open(os.path.join(M10, "sheets", name), "rb").read()).hexdigest() == d


# ------------------------------------------------------------------------------------------------ the seal check

def test_seal_check_codes():
    bs = {b.id: b for b in L5.parse(open(os.path.join(M10, "fixture_seal_worlds.l5"), encoding="utf-8").read())}
    exp = EXP["seal_check"]
    for wid, codes in exp["worlds"].items():
        assert S.check_world(bs[wid].text)[0] == codes, wid
    assert S.check_world(S.example_world_text())[0] == exp["Z"]
    assert S.check_world(bs["S_ok"].text + "\n" + bs["S_years16"].text)[0] == ["not_one_world"]
    wc = [b for b in L5.parse(open(os.path.join(FIX, "m2", "accounts_m2.l2"), encoding="utf-8").read()) if b.id == "Wc"][0]
    assert S.check_world(wc.text)[0] == ["not_sexed"]
    assert S.check_world("")[0] == ["no_reply"]


def _run_seal(args: list[str], folder: str, out: str | None, stdin: str | None = None, code: int = 0) -> str:
    """seal_m10.py with `--files out` (fix round 1, ruling 3); out None runs the default, which names no folder."""
    env = {**os.environ, "PYTHONPATH": os.path.join(REPO, "src")}
    env.pop("M10_OUT", None)
    extra = ["--files", out] if out is not None and args[0] in ("check", "draw", "release", "open") else []
    r = subprocess.run([PY, os.path.join(M10, "seal_m10.py"), *args, *extra], input=stdin, capture_output=True,
                       text=True, env=env, cwd=folder, timeout=600)
    assert r.returncode == code, r.stderr
    return r.stdout


def test_seal_pipeline_prints_only_codes(tmp_path):
    folder, out = str(tmp_path / "sealed"), str(tmp_path / "out")
    os.makedirs(out)
    assert _run_seal(["salt", folder], str(tmp_path), out) == ""
    ok = {b.id: b for b in L5.parse(open(os.path.join(M10, "fixture_seal_worlds.l5"), encoding="utf-8").read())}["S_ok"]
    reply = json.dumps({"result": "A world.\n\n```\n" + ok.text + "\n```\n", "usage": {"input_tokens": 5, "output_tokens": 7}})
    assert _run_seal(["capture", folder], str(tmp_path), out, stdin=reply).strip() == "captured tokens_in 5 tokens_out 7"
    line = _run_seal(["check", folder, "--try", "1"], str(tmp_path), out).strip()
    assert re.fullmatch(r"accepted [0-9a-f]{64}", line)
    c = line.split()[1]
    salt = bytes.fromhex(open(os.path.join(folder, "salt.txt")).read().strip())
    wb = open(os.path.join(folder, "world.l5"), "rb").read()
    assert seal.commitment(salt, wb) == c and seal.matches(salt, wb, c)
    assert not seal.matches(salt, wb + b" ", c) and not seal.matches(bytes(32), wb, c)
    printed = _run_seal(["draw", folder, "R1", "T1", "T2", "T3"], str(tmp_path), out)
    assert printed.split("\n")[:4] == ["drawn R1", "drawn T1", "drawn T2", "drawn T3"]
    assert os.path.exists(os.path.join(out, "draws", "R1.json"))
    assert not os.path.exists(os.path.join(out, "draws", "T1.json"))      # held out until release
    assert os.path.exists(os.path.join(folder, "draws", "T1.json"))
    msg = open(os.path.join(out, "messages", "round1.txt"), encoding="utf-8").read()
    assert "{records}" not in msg and "moss" in msg and "OF 1" not in msg
    # no phase-A statements report here: the release refuses (fix round 1, ruling 3; the fixture run releases)
    assert _run_seal(["release", folder, "T1", "T2", "T3"], str(tmp_path), out, code=1).strip() == (
        "refused release no_statements_report")
    assert not os.path.exists(os.path.join(out, "draws", "T3.json"))
    assert _run_seal(["open", folder, "--try", "1"], str(tmp_path), out).strip() == (
        f"opened try1 matches true against seal/commitment.json try1 {c}")
    com = json.load(open(os.path.join(out, "seal", "commitment.json")))
    assert com["tries"][0]["commitment"] == c and com["tries"][0]["sent_bytes"] == len(
        open(os.path.join(M10, "sheets", "sealing.txt"), "rb").read()) - 1


# ------------------------------------------------------------------------------------------------ draws

def test_draws_equal_runner_m9_at_the_base_design():
    for wid in ("G1", "N1"):
        p = m9_worlds()[wid].parsed
        for s in range(1, 6):
            a = D.draw(p, D.BASE_DESIGN, s)["record"]
            b = R.draw(p, D.BASE_DESIGN, s)["record"]
            assert a["broods"] == b["broods"] and a["survival"] == b["survival"] and a["years"] == b["years"]


def test_design_keys_and_refusals():
    p = m9_worlds()["G1"].parsed
    kinds = p["kinds"]
    d = {"broods": {"per_cross": 8, "young": 10, "parents_year": 1, "crosses": [[kinds[2], kinds[0], 3], [kinds[0], kinds[0], 2]]},
         "years": {"form": "census", "counted": 50, "which": [5, 2]}}
    r = D.draw(p, d, 7)["record"]
    assert [(b[0], b[1]) for b in r["broods"]] == [(kinds[2], kinds[0])] * 3 + [(kinds[0], kinds[0])] * 2
    assert r["which"] == [5, 2] and "survival" not in r
    h = m9_worlds()["H1"].parsed
    assert D.draw(h, {"years": {"form": "census", "counted": 10, "which": [4]}}, 1)["refused"] == "series_ended"


def test_kind_renaming_by_year1_share():
    p = m9_worlds()["G1"].parsed
    assert D.kind_order(p) == EXP["kind_order"]["G1"]
    assert D.renaming(p) == dict(zip(EXP["kind_order"]["G1"], D.KIND_NAMES))


def test_render_sections_and_headings():
    t, p = renamed("H1")
    design = {"broods": {"per_cross": 1, "young": 10, "parents_year": 1}, "survival": {"marked": 10, "year": 1},
              "years": {"form": "census", "counted": 10}}
    r = D.draw(p, design, 3)["record"]
    text = D.render([(r, design)], ["moss", "rust"])
    assert text == EXP["render"]["H1_text"]
    two = D.render([(r, design), (r, {"survival": design["survival"]})], ["moss", "rust"])
    assert "(1 OF 2)" in two and "(2 OF 2)" in two and "\n1. Survival." in two


# ------------------------------------------------------------------------------------------------ the claim

def test_h1_worked_figures():
    p = m9_worlds()["H1"].parsed
    laws = C.Laws(p, D.BASE_DESIGN)
    kx, ky = p["kinds"]
    # S: ky survives with chance 1: 999 of 1000 fails, decisively
    assert fit.outcome_exact(laws.S[ky], 999, C.ALPHA)["decisive"] is True
    assert fit.outcome_exact(laws.S[ky], 1000, C.ALPHA)["holds"] is True
    # B: a kx mother and a ky father give kx young only: 80 of 80
    assert laws.B[(kx, ky, kx)].pmf[80] == 1
    # Y, year 3: bounds by fit, checked against the binomial pmf in exact fractions
    lo, hi = laws.Y[(3, kx)].bounds(C.ALPHA)
    assert [lo, hi] == EXP["h1"]["year3_kx_bounds"]
    ser = R.series(p)
    xt = [Fraction(v) for v in ser["states"][2]]
    q = xt[0] / sum(xt, Fraction(0))
    from math import comb
    pm = [comb(1000, k) * q ** k * (1 - q) ** (1000 - k) for k in range(1001)]
    half = Fraction(1, 20000)
    assert sum(pm[:lo + 1]) > half and sum(pm[lo:]) > half
    assert not (sum(pm[:lo]) > half and sum(pm[lo - 1:]) > half)
    assert sum(pm[hi:]) > half and not sum(pm[hi + 1:]) > half


def test_claim_on_g1_draws():
    t, p = renamed("G1")
    laws = C.Laws(p, D.BASE_DESIGN)
    refused = sum(C.cell(laws, D.draw(p, D.BASE_DESIGN, s)["record"])["verdict"] != "holds" for s in range(1, 21))
    rates = json.load(open(os.path.join(M10, "calibration", "rates.json")))
    assert refused <= rates["g1_seeds_1_to_20_bound"]
    c3t = K.renamed(m9_worlds()["C3"].text)
    c3 = C.Laws(F.parse_one(c3t), D.BASE_DESIGN)
    h1 = C.Laws(renamed("H1")[1], D.BASE_DESIGN)
    for s in range(1, 21):
        r = D.draw(p, D.BASE_DESIGN, s)["record"]
        assert C.cell(c3, r)["verdict"] == "fails"
        c = C.cell(h1, r)
        assert c["verdict"] == "not applicable" and c["reason"] == "kinds_differ"


def test_claim_decisive_and_floor():
    t, p = renamed("G1")
    laws = C.Laws(p, D.BASE_DESIGN)
    r = D.draw(p, D.BASE_DESIGN, 1)["record"]
    # a brood with a moss young from two parents that cannot have one (G1: moss is YYY; X-rich parents)
    order = D.kind_order(m9_worlds()["G1"].parsed)
    assert fit.outcome_normal(1, Fraction(4, 100), Fraction(4, 100))["holds"] is True
    assert fit.outcome_normal(5, Fraction(4, 100), Fraction(4, 100))["holds"] is False
    rec = json.loads(json.dumps(r))
    zero = [k for k, v in laws.B.items() if v is not None and v.pmf[0] == 1]
    assert zero, "G1 has a cross and kind with no young of that kind"
    km, kf, k = zero[0]
    for b in rec["broods"]:
        if b[0] == km and b[1] == kf:
            b[2][k] += 1
            other = next(x for x in b[2] if x != k and b[2][x] > 0)
            b[2][other] -= 1
            break
    c = C.cell(laws, rec)
    assert c["verdict"] == "fails" and c["counts"]["B"]["decisive"] >= 1
    del order


def test_laws_against_the_independent_law():
    """22.6: M10's laws at the base design against M9's independent law (indep_law_m9.py, written without reading
    runner_m9): B's and S's means and B's per-cross variance exactly, Y's shares to binary64, each exact tail's mean
    against its moment."""
    import indep_law_m9 as IL
    des = D.BASE_DESIGN
    nb, young = des["broods"]["per_cross"], des["broods"]["young"]
    for wid in ("G1", "G2", "N1", "N2", "H1"):
        _t, p = renamed(wid)
        laws, ml = C.Laws(p, des), IL.MyLaw(p)
        assert laws.na is None, wid
        for km in laws.kinds:
            for kf in laws.kinds:
                mix = ml.cross_mixture(km, kf)
                for k in laws.kinds:
                    mean1 = sum((w * young * pk[k] for w, pk in mix), Fraction(0))
                    ex2 = sum((w * (young * pk[k] * (1 - pk[k]) + (young * pk[k]) ** 2) for w, pk in mix), Fraction(0))
                    assert laws.Bmoments[(km, kf, k)] == (nb * mean1, nb * (ex2 - mean1 ** 2)), (wid, km, kf, k)
                    assert abs(float(laws.B[(km, kf, k)].mean()) - float(nb * mean1)) < 1e-9, (wid, km, kf, k)
        n = des["survival"]["marked"]
        for k in laws.kinds:
            ss = [s for s in ml.states if ml.kind[s] == k]
            sbar = sum(ml.x1[s] * ml.surv[s] for s in ss) / sum(ml.x1[s] for s in ss)
            assert laws.Smoments[k] == (n * sbar, n * sbar * (1 - sbar)), (wid, k)
        ref = ml.series_decimal()
        cnt = des["years"]["counted"]
        for (t, k), (mu, _v) in laws.Ymoments.items():
            tot = sum(ref[t - 1].values())
            assert abs(float(mu) / cnt - float(ref[t - 1][k] / tot)) < 1e-12, (wid, t, k)


# ------------------------------------------------------------------------------------------------ the fill

def test_fill_cases():
    for case in EXP["fill"]["cases"]:
        rec = json.load(open(os.path.join(M10, case["record"])))["record"]
        out = F.fill(case["text"], set(case["from_words"]), rec, D.BASE_DESIGN, new_id=case.get("new_id"))
        assert out is not None
        assert out["text"] == case["out_text"], case["name"]
        assert out["not_kept"] == case["not_kept"] and [m["kind"] for m in out["not_met"]] == case["not_met"]
        q = F.parse_one(out["text"])
        assert q is not None
        # lines from words are kept, word for word
        lines = case["text"].split("\n")
        for n in case["from_words"]:
            assert lines[n - 1] in out["text"].split("\n")


# ------------------------------------------------------------------------------------------------ units, quotations

def test_units_and_the_readings_quotations():
    rep = open(os.path.join(M10, "brought_in_reading", "reply_p1_r1.txt"), encoding="utf-8").read()
    us = U.units(rep)
    texts = [u["text"] for u in us]
    assert any(t.endswith("no dominance.") for t in texts)
    assert any(t.startswith("Moss × moss broods") for t in texts)
    assert us[0] == {"id": "U1", "text": "What the records suggest", "kind": "heading"}
    assert sum(1 for u in us if u["kind"] == "list item") == 5
    st = Q.statements_text(open(os.path.join(M10, "brought_in_reading", "reader_p1_r1_a.txt"), encoding="utf-8").read())[0]
    rows = U.match_reply(st, U.reply_texts(rep))
    by = {r["statement"]: r for r in rows}
    for line in ("locus U: M C", "transmit mother 1", "weight father C 9"):
        assert by[line]["from_words"] == {"any": True, "single": True}, line
    assert U.strip_md("a rust *father* passes **the** `C`") == "a rust father passes the C"
    assert U.strip_md("snake_case and 2*3") == "snake_case and 2*3"


def test_seal_commands_refuse_without_a_files_folder(tmp_path):
    """Fix round 1, ruling 3: run as by default (no --files), no command that writes outside the sealed folder
    writes anything; each prints `refused <command> no_files_folder` and exits 1. The repository's fixture folder is
    unchanged."""
    folder = str(tmp_path / "sealed")
    before = {f: os.path.getmtime(os.path.join(dp, f)) for dp, _, fs in os.walk(M10) for f in fs
              if "__pycache__" not in dp}
    _run_seal(["salt", folder], str(tmp_path), None)
    for args in (["check", folder, "--try", "1"], ["draw", folder, "R1"], ["release", folder, "T1"],
                 ["open", folder, "--try", "1"]):
        assert _run_seal(args, str(tmp_path), None, code=1).strip() == f"refused {args[0]} no_files_folder"
    after = {f: os.path.getmtime(os.path.join(dp, f)) for dp, _, fs in os.walk(M10) for f in fs
             if "__pycache__" not in dp}
    assert before == after
    assert sorted(os.listdir(folder)) == ["salt.txt"]


def test_seal_release_and_open_refuse(tmp_path):
    """Fix round 1, ruling 3: `release` refuses with no phase-A statements report, with a record that does not hold
    the report's head, with a filed commitment other than the record's, and with a folder whose world was replaced;
    `open` refuses a try with no filed commitment and compares with the filed commitment, not the folder's own
    check.json."""
    tmp = str(tmp_path)
    folder, files = _fixture_run(tmp)
    assert _run_seal(["release", folder, "T1"], tmp, files, code=1).strip() == "refused release no_statements_report"
    assert _run_seal(["release", folder, "R1"], tmp, files, code=1).strip() == "refused release not_held_out"
    _driver(["phase-a-statements"], files, tmp)
    com_p = os.path.join(files, "seal", "commitment.json")
    com = open(com_p).read()
    c = [t for t in json.loads(com)["tries"] if t["accepted"]][0]["commitment"]
    open(com_p, "w").write(com.replace(c, "0" * 64))
    assert _run_seal(["release", folder, "T1"], tmp, files, code=1).strip() == "refused release commitment_differs"
    line = _run_seal(["open", folder, "--try", "2"], tmp, files).strip()
    assert line == "opened try2 matches false against seal/commitment.json try2 " + "0" * 64
    assert _run_seal(["open", folder, "--try", "3"], tmp, files, code=1).strip() == "refused open no_filed_commitment"
    open(com_p, "w").write(com)
    wp = os.path.join(folder, "world.l5")
    w = open(wp, "rb").read()
    open(wp, "wb").write(w + b"\n")
    assert _run_seal(["release", folder, "T1"], tmp, files, code=1).strip() == "refused release world_differs"
    open(wp, "wb").write(w)
    lp = os.path.join(files, "record", "phase_a.log")
    log = open(lp, encoding="utf-8").read()
    open(lp, "w", encoding="utf-8").write(log.split("\n", 1)[1])
    assert _run_seal(["release", folder, "T1"], tmp, files, code=1).strip() == "refused release statements_not_in_record"
    open(lp, "w", encoding="utf-8").write(log)
    assert not os.path.exists(os.path.join(files, "draws", "T1.json"))
    assert _run_seal(["release", folder, "T1", "T2", "T3"], tmp, files).split() == [
        "released", "T1", "released", "T2", "released", "T3"]


# ------------------------------------------------------------------------------------------------ requests

def test_request_rule_cases():
    for case in EXP["requests"]:
        assert RQ.rule(case["passage"], case["kinds"]) == case["outcome"], case["passage"]


# ------------------------------------------------------------------------------------------------ operators

def test_operators_static_and_outputs():
    assert variation.static_check(open(os.path.join(M10, "operators_m10.py"), encoding="utf-8").read()) == []
    for wid, exp in EXP["operators"].items():
        text = exp.get("text") or renamed(wid)[0]
        got = []
        for op in ("mirror_sex", "drop", "shift"):
            for o in O.OPERATORS[op](wid, text, []):
                bs = L5.parse(o["text"])
                same = L5.identity(bs[0]) == L5.identity(L5.parse(text)[0]) if not bs[0].refusals else False
                got.append([op, o["tag"], sorted({r.code for r in bs[0].refusals}), same])
        assert got == exp["outputs"], wid


def test_guarded_apply_runs_the_family():
    steps = [{"step": i, "kind": "blind", "operator": op, "sources": ["G1"], "args": []}
             for i, op in enumerate(("mirror_sex", "drop", "shift"))]
    req = {"paths": [M10], "module": "operators_m10", "module_path": os.path.join(M10, "operators_m10.py"),
           "applier_path": os.path.join(REPO, "src", "fable_constructor", "applier.py"), "steps": steps,
           "sources": {"G1": renamed("G1")[0]}}
    r = subprocess.run([PY, "-I", "-B", os.path.join(FIX, "m6", "guarded_apply.py")], input=json.dumps(req),
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr[-2000:]
    outs = json.loads(r.stdout)["outputs"]
    assert [o["id"] for o in outs] == ["G1.mirror_sex", "G1.drop_weight_mother_X", "G1.shift_mother", "G1.shift_father"]


# ------------------------------------------------------------------------------------------------ parts

def test_parts_and_the_worlds_renaming():
    import parts_m10 as P
    w = m9_worlds()
    g = w["G1"].parsed
    assert P.compare(g, w["C1"].parsed)["parts"]["transmit"] == "swapped"
    assert P.compare(g, w["C2"].parsed)["parts"]["weight.mother"] == "swapped"
    assert P.compare(g, w["C4"].parsed)["parts"]["weight.mother"] is None
    pq = F.parse_one(w["G1"].text.replace("X", "P").replace("Y", "Q"))
    c = P.compare(g, pq)["parts"]
    assert all(v in ("itself", "renaming") for v in c.values()) and c["weight.mother"] == "renaming"
    # the weight on the other unit drives the other kind: not equal under the world's renaming, though a renaming
    # chosen for that part alone would make it equal
    y = F.parse_one(w["G1"].text.replace("weight mother X 5", "weight mother Y 5"))
    assert P.compare(g, y)["parts"]["weight.mother"] is None
    assert P.parts(g, {"X": "Y", "Y": "X"})["weight.mother"] == P.parts(y)["weight.mother"]


# ------------------------------------------------------------------------------------------------ L6

def test_l6_accounts():
    src = "\n".join([K.renamed(m9_worlds()["G1"].text).replace("world G1", "world P1R1a.W1"),
                     L6.account_text("P1R1a.W1")])
    bs = L6.parse(src)
    L6.resolve([("one", bs)])
    assert [b.refusals for b in bs] == [[], []]
    assert bs[1].parsed["claims"][0]["world"] == "P1R1a.W1" and bs[1].reader == "L6"
    wc = [b for b in L5.parse(open(os.path.join(FIX, "m2", "accounts_m2.l2"), encoding="utf-8").read()) if b.id == "Wc"][0]
    bs2 = L6.parse(wc.text + "\n" + L6.account_text("Wc"))
    L6.resolve([("two", bs2)])
    assert [r.code for r in bs2[1].refusals] == ["not_a_sexed_world"]
    bs3 = L6.parse(L6.account_text("nowhere"))
    L6.resolve([("three", bs3)])
    assert [r.code for r in bs3[0].refusals] == ["unresolved_reference"]
    two = L6.parse("account A.x two\n  claim drawn from W\n  claim drawn from V\nend\n")
    assert [r.code for r in two[0].refusals] == ["second_line"]


def test_l6_reads_earlier_sources_as_l5():
    for path in (os.path.join(FIX, "m9", "m9.l5"), os.path.join(FIX, "m9", "shapes_m9.l5")):
        a = L5.parse(open(path, encoding="utf-8").read())
        b = L6.parse(open(path, encoding="utf-8").read())
        assert [L5.identity(x) for x in a] == [L5.identity(x) for x in b]
        assert [[r.code for r in x.refusals] for x in a] == [[r.code for r in x.refusals] for x in b]


# ------------------------------------------------------------------------------------------------ the record

def _rec(tmp_path) -> Record:
    return Record(str(tmp_path / "log.jsonl"))


def test_record_sealed_draw_and_opening(tmp_path):
    rec = _rec(tmp_path)
    me = {"name": "the M10 build agent", "as": "model"}
    script = {"name": "seal_m10 check", "as": "script"}
    runner = rec.append("input", me, input_payload("runner", {"name": "draws_m10"}), boundary="inside_beta")
    design = rec.append("input", me, input_payload("draw_design", D.BASE_DESIGN), boundary="inside_beta")
    seeds = rec.append("input", me, input_payload("seeds", {"world": [1001]}), boundary="inside_beta")
    sw = rec.append("input", script, input_payload("sealed_world", {"commitment": "c" * 64, "sheet_sha256": "s", "try": 1}))
    rec.append("input", script, input_payload("seal_check", {"codes": []}), reads=[sw["digest"]])
    with pytest.raises(RecordError):
        rec.append("input", script, input_payload("sealed_world", {"commitment": "c" * 64, "world": "x"}))
    d = rec.append("draw", {"name": "seal_m10 draw", "as": "runner"},
                   {"side": "world", "seed": 1001, "runner": {"name": "draws_m10"}, "runner_part": "draw",
                    "sealed": "c" * 64, "design": design["digest"], "record": {"broods": [["a", "a", {"a": 1}]]}},
                   reads=[runner["digest"], design["digest"], seeds["digest"], sw["digest"]])
    with pytest.raises(RecordError):
        rec.append("draw", {"name": "seal_m10 draw", "as": "runner"},
                   {"side": "world", "seed": 1001, "runner": {"name": "draws_m10"}, "runner_part": "draw",
                    "sealed": "d" * 64, "design": design["digest"], "record": {"broods": [["a", "a", {"a": 1}]]}},
                   reads=[runner["digest"], design["digest"], seeds["digest"], sw["digest"]])
    text = "world H\nend"
    content = {"x": 1}
    pay = {"text": text, "language": "L5", "parser": {"name": "lang_m9"}, "block_kind": "world", "content": content,
           "content_digest": statement_digest("world", content), "sealed_by": sw["payload"]["content_digest"],
           "id": "H", "name": None}      # the 15 specification, G1: a statement holds its id and name
    with pytest.raises(RecordError):
        rec.append("statement", {"name": "the sealing session", "as": "model"}, pay, boundary="inside_beta")
    op = rec.append("opening", {"name": "seal_m10 open", "as": "script"},
                    {"salt": "00", "file_sha256": "f", "commitment": "c" * 64, "matches": True}, reads=[sw["digest"]])
    rec.append("statement", {"name": "the sealing session", "as": "model"}, pay, reads=[op["digest"]], boundary="inside_beta")
    with pytest.raises(RecordError):
        rec.append("opening", {"name": "seal_m10 open", "as": "script"},
                   {"salt": "00", "file_sha256": "f", "commitment": "e" * 64, "matches": True}, reads=[sw["digest"]])
    Record.load(rec.path)
    from fable_constructor.replay import sealed_unopened
    assert sealed_unopened(rec, d) is False     # the opening is on file


def test_every_input_role_is_accepted(tmp_path):
    rec = _rec(tmp_path)
    me = {"name": "the M10 build agent", "as": "model"}
    inp = json.load(open(os.path.join(M10, "inputs_m10.json"), encoding="utf-8"))
    for i in inp["inputs"]:
        rec.append("input", me, input_payload(i["role"], i["value"]), boundary="inside_beta")
    rec.append("input", me, input_payload("code_digests", inp["code_digests"]), boundary="inside_beta")


def test_driver_names_no_sealed_folder():
    import ast
    tree = ast.parse(open(os.path.join(M10, "m10_driver.py"), encoding="utf-8").read())
    names = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)} | {
        n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    assert not names & {"environ", "getenv", "putenv"}
    mods = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names} | {
        n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    assert "seal_m10" not in mods


def test_code_digests_are_those_filed():
    """Every file of the step-0 digests is as filed, or is listed in code_changes.json with the digest filed and its
    digest now (ruling 11: a change is listed with the run that prompted it). A file changed more than once has one
    entry a change, in order: the first names the step-0 digest, each later one names the digest before it
    (`sha256_before`), and the last names the digest now."""
    inp = json.load(open(os.path.join(M10, "inputs_m10.json"), encoding="utf-8"))
    p = os.path.join(M10, "code_changes.json")
    changed: dict[str, list] = {}
    for c in (json.load(open(p, encoding="utf-8"))["changes"] if os.path.exists(p) else []):
        changed.setdefault(c["file"], []).append(c)
    for f, d in inp["code_digests"]["step_0"].items():
        now = hashlib.sha256(open(os.path.join(REPO, f), "rb").read()).hexdigest()
        if f in changed:
            chain = changed[f]
            assert chain[0]["sha256_step_0"] == d, f
            for a, b in zip(chain, chain[1:]):
                assert b["sha256_before"] == a["sha256_now"], f
            assert chain[-1]["sha256_now"] == now, f
        else:
            assert now == d, f


# ------------------------------------------------------------------------------------------------ the measurements

def test_measurements_on_file():
    rates = json.load(open(os.path.join(M10, "calibration", "rates.json")))
    table = json.load(open(os.path.join(M10, "calibration", "table.json")))
    named = json.load(open(os.path.join(M10, "calibration", "named.json")))
    assert set(rates["worlds"]) == {"G1", "G2", "N1", "N2", "H1", "fen", "fen_bykind"}
    assert all(w["sets"] == 2000 for w in rates["worlds"].values())
    assert named == K.name_criterion(table)
    assert EXP["measurements"]["named"] == named["named"]


def test_a_rate_replays_from_its_seeds():
    """G2's verdicts on the first 50 seeds of 7.5's range, drawn twice, are the same: the rates are a function of the
    seeds on file (the full 2000 a world are recomputed by calibrate_m10.py rates)."""
    t, p = renamed("G2")
    laws = C.Laws(p, D.BASE_DESIGN)
    a = [C.cell(laws, D.draw(p, D.BASE_DESIGN, s)["record"])["verdict"] for s in range(100001, 100051)]
    b = [C.cell(laws, D.draw(p, D.BASE_DESIGN, s)["record"])["verdict"] for s in range(100001, 100051)]
    assert a == b


# ------------------------------------------------------------------------------------------------ what waits for replies

HOOKED = """
import os, runpy, sys
_log = open(sys.argv[1], "w")
def _hook(ev, args):
    if ev == "open" and isinstance(args[0], (str, bytes)):
        p = args[0].decode() if isinstance(args[0], bytes) else args[0]
        _log.write(os.path.abspath(p) + "\\n")
        _log.flush()
sys.addaudithook(_hook)
sys.argv = sys.argv[2:]
runpy.run_path(sys.argv[0], run_name="__main__")
"""


def _allowed_open(path: str, scratch: str) -> bool:
    """Fix round 1, ruling 10: a path the driver may open: in the repository, the interpreter's own folders, or the
    test's scratch folder (and the null device)."""
    import sysconfig
    roots = {REPO, scratch, sys.prefix, sys.base_prefix, sys.exec_prefix, sys.base_exec_prefix,
             *(v for v in sysconfig.get_paths().values())}
    real = os.path.realpath(path)
    return path == os.devnull or any(real == os.path.realpath(r) or real.startswith(os.path.realpath(r) + os.sep)
                                     for r in roots if r)


def _driver(args: list[str], files: str, cwd: str, code: int = 0) -> str:
    """The driver with an audit hook on file opens (fix round 1, ruling 10): every path it opens is asserted to be in
    the repository, the interpreter's own folders or the run's files folder in the test's scratch space (not the
    scratch space as a whole, which also holds the sealed folders)."""
    env = {**os.environ, "PYTHONPATH": os.path.join(REPO, "src")}
    env.pop("M10_OUT", None)
    log = os.path.join(cwd, f"opens_{len(os.listdir(cwd))}.txt")
    r = subprocess.run([PY, "-c", HOOKED, log, os.path.join(M10, "m10_driver.py"), *args, "--files", files],
                       capture_output=True, text=True, env=env, cwd=cwd, timeout=1800)
    assert r.returncode == code, r.stderr[-3000:]
    opened = [ln for ln in open(log).read().split("\n") if ln]
    assert opened
    outside = sorted({q for q in opened if not _allowed_open(q, files) and q != log})
    assert outside == [], outside
    return r.stdout


def _fixture_run(tmp: str) -> tuple[str, str]:
    """A whole run on fixture files, never the repository's: the reading's `fen` sealed as a sealing session would
    (kinds renamed by the rule), its trial reply as p1's and as the outside arm's po1's, three passages of it marked,
    a round-2 reply, and readers: the reading's reader's statements (p1r1a, p1r2a, po1r1a, the last with a
    quotation found nowhere), the weight moved to the mother (p1r1b), and `fen` itself, kinds renamed (p1r2b)."""
    folder, files = os.path.join(tmp, "sealed"), os.path.join(tmp, "files")
    os.makedirs(files)
    # try 1, refused (fix round 1, ruling 11: two tries, the first refused)
    f1 = os.path.join(tmp, "sealed1")
    _run_seal(["salt", f1], tmp, files)
    y16 = {b.id: b for b in L5.parse(open(os.path.join(M10, "fixture_seal_worlds.l5"), encoding="utf-8").read())}["S_years16"]
    _run_seal(["capture", f1], tmp, files, stdin=json.dumps({"result": "```\n" + y16.text + "\n```\n"}))
    assert _run_seal(["check", f1, "--try", "1"], tmp, files).startswith("refused years_not_17")
    _run_seal(["salt", folder], tmp, files)
    w = open(os.path.join(M10, "brought_in_reading", "world_by_sheet.l5"), encoding="utf-8").read()
    w = "\n".join(ln for ln in w.split("\n") if not ln.startswith("#"))
    _run_seal(["capture", folder], tmp, files, stdin=json.dumps({"result": "```\n" + w + "```\n"}))
    assert _run_seal(["check", folder, "--try", "2"], tmp, files).startswith("accepted ")
    _run_seal(["draw", folder, "R1", "T1", "T2", "T3"], tmp, files)
    reply = open(os.path.join(M10, "brought_in_reading", "reply_p1_r1.txt"), encoding="utf-8").read()
    os.makedirs(os.path.join(files, "replies"))
    os.makedirs(os.path.join(files, "requests"))
    kinds = json.load(open(os.path.join(files, "records", "kinds.json")))["kinds"]
    marked = ["Broods with rust fathers counted in larger numbers, to pin down the drive strength.",
              "The sex of each young in the broods, in case the drive also skews sex ratio.",
              "Survival of chalk young in later years, to see if the cost changes as chalk becomes common."]
    for arm, t in (("", "1"), ("o", "o1")):
        open(os.path.join(files, "replies", f"p{t}_r1.txt"), "w", encoding="utf-8").write(reply)
        json.dump(RQ.apply(arm, 1, reply, marked, kinds), open(os.path.join(files, "requests", f"p{t}.json"), "w"))
    _run_seal(["draw", folder, "R2_1", "R2_o1"], tmp, files)
    _driver(["round2", "1"], files, tmp)
    open(os.path.join(files, "replies", "p1_r2.txt"), "w", encoding="utf-8").write("The records fit the drive. " + reply)
    _driver(["sheets"], files, tmp)
    rd = open(os.path.join(M10, "brought_in_reading", "reader_p1_r1_a.txt"), encoding="utf-8").read()
    os.makedirs(os.path.join(files, "readers"), exist_ok=True)
    p = F.parse_one(w)
    fen = D.rename_world_text(w, D.renaming(p)).replace("world fen", "world W1")
    for name, text in (("p1_r1_a", rd), ("p1_r1_b", rd.replace("weight father C 9", "weight mother C 9")),
                       ("p1_r2_a", rd), ("p1_r2_b", "```\n" + fen.strip() + "\n```\n"),
                       ("po1_r1_a", rd.replace("transmit mother 1", "transmit mother 1   # \"not in the text\""))):
        open(os.path.join(files, "readers", name + ".txt"), "w", encoding="utf-8").write(text)
    return folder, files


def test_phase_a_and_c_on_fixture_files(tmp_path):
    """The phase commands on a fixture run (section 22.7): the record loads; operator outputs precede every cell;
    each arm's tables hold its own accounts and record sets; the accounts by rule; the cells replay the same and the
    sealed draws are listed, not replayed; the readings and orders agree; `fen` filled is kept under the criterion
    named; in phase C the openings match and every phase-A draw of the sealed world is re-drawn the same from it."""
    tmp = str(tmp_path)
    folder, files = _fixture_run(tmp)
    _driver(["phase-a-statements"], files, tmp)
    st = json.load(open(os.path.join(files, "report", "phase_a_statements.json")))
    assert st["statements"]["sets"]["main"] == ["R1", "R2_1.1", "R2_1.2", "T1", "T2", "T3"]
    assert st["statements"]["sets"]["outside"] == ["R1", "R2_o1.1", "R2_o1.2", "T1", "T2", "T3"]
    assert not os.path.exists(os.path.join(files, "draws", "T1.json"))
    assert _run_seal(["release", folder, "T1", "T2", "T3"], tmp, None, code=1).strip() == "refused release no_files_folder"
    _run_seal(["release", folder, "T1", "T2", "T3"], tmp, files)
    _driver(["phase-a-cells"], files, tmp)
    rec = Record.load(os.path.join(files, "record", "phase_a.log"))
    fam = [e for e in rec.inputs("operator_family") if e["writer"]["as"] == "script"][0]
    assert variation.record_check(rec, fam["digest"]) == []
    accounts = [e for e in rec.of_kind("statement") if e["payload"]["block_kind"] == "account"]
    assert all(e["writer"]["name"] == "m10 accounts by rule" for e in accounts)
    rep = json.load(open(os.path.join(files, "report", "phase_a.json")))
    assert set(rep["replay"]) == {"same", "sealed, not replayed"} and rep["replay"]["sealed, not replayed"] == 8
    for key, cs in rep["cells"].items():
        arm = key.split()[0]
        assert all(c["account"].startswith("PO1" if arm == "outside" else "P1R") for c in cs), key
    assert all(v["readings_orders_agree"] for v in rep["relations"].values())
    named = rep["survivors"]["criterion_named"]
    for rd in ("any", "single"):
        assert rep["survivors"]["arms"]["main"][f"{named} {rd}"]["kept"] == [f"P1R2b.W1.fill.{rd}"]
    tries = json.load(open(os.path.join(files, "seal", "commitment.json")))["tries"]
    c = [t for t in tries if t["try"] == 2][0]["commitment"]
    _run_seal(["open", os.path.join(tmp, "sealed1"), "--try", "1"], tmp, files)
    line = _run_seal(["open", folder, "--try", "2"], tmp, files).strip()
    assert line == f"opened try2 matches true against seal/commitment.json try2 {c}"
    _driver(["phase-c", "--runs", "2", "--rate-sets", "20", "--workers", "1"], files, tmp)
    pc = json.load(open(os.path.join(files, "report", "phase_c.json")))
    assert pc["tries"] == {"1": {"matches": True, "accepted": False}, "2": {"matches": True, "accepted": True}}
    assert pc["draws_replayed"] and all(r["same"] for r in pc["draws_replayed"])
    assert pc["H_own"]["within"] and pc["H_own"]["asserted"]
    Record.load(os.path.join(files, "record", "phase_c.log"))
    # the 15 specification, 7.1: both logs of the fixture run break no property (phase C with phase A handed in)
    assert_conforms(os.path.join(files, "record", "phase_a.log"), "M10's fixture run, phase A (test_m10)")
    assert_conforms(os.path.join(files, "record", "phase_c.log"), "M10's fixture run, phase C, phase A handed in (test_m10)",
                    prior=os.path.join(files, "record", "phase_a.log"))
    txt = open(os.path.join(files, "report", "phase_a.txt"), encoding="utf-8").read()
    assert txt.split("\n")[2].startswith("What M10 does not show, first.")
    assert txt.index("Seal tries:") < txt.index("How each session was started:") < txt.index(
        "The criterion named before any reply") < txt.index("Code changed after a run") < txt.index(
        "Expectations missed") < txt.index("The outside arm's statements will be filed after T1 to T3")
    assert rep["refills"]["refused"] == 0 and rep["refills"]["least"] == rep["refills"]["most"] == 20   # ruling 7
    # phase C stops, before any phase-C output, when the used try's world does not match (ruling 1)
    before = {f: os.path.getmtime(os.path.join(files, "report", f)) for f in ("phase_c.json", "phase_c.txt")}
    before["log"] = os.path.getmtime(os.path.join(files, "record", "phase_c.log"))
    wp = os.path.join(files, "opened", "try2", "world.l5")
    wb = open(wp, "rb").read()
    open(wp, "wb").write(wb + b"\n")
    _driver(["phase-c", "--runs", "2", "--rate-sets", "20", "--workers", "1"], files, tmp, code=4)
    open(wp, "wb").write(wb)
    after = {f: os.path.getmtime(os.path.join(files, "report", f)) for f in ("phase_c.json", "phase_c.txt")}
    after["log"] = os.path.getmtime(os.path.join(files, "record", "phase_c.log"))
    assert before == after


def test_driver_digests_before_replies():
    """22.3: parts_m10.py and m10_driver.py as filed before the first reply was read, or listed in code_changes.json
    with that digest (`sha256_before_replies`) and the digest now (fix round 1: the driver changed; the digests filed
    stay on file as the record of what ran phase A for the main arm)."""
    d = json.load(open(os.path.join(M10, "code_digests_before_replies.json")))
    changed: dict = {}
    for c in json.load(open(os.path.join(M10, "code_changes.json"), encoding="utf-8"))["changes"]:
        changed.setdefault(c["file"], []).append(c)
    for f, h in d["files"].items():
        now = hashlib.sha256(open(os.path.join(REPO, f), "rb").read()).hexdigest()
        if f in changed:
            chain = changed[f]
            assert chain[0]["sha256_before_replies"] == h, f
            for a, b in zip(chain, chain[1:]):
                assert b["sha256_before"] == a["sha256_now"], f
            assert chain[-1]["sha256_now"] == now, f
        else:
            assert now == h, f


def test_request_forms_changed_at_step_6():
    """22.8: the forms added to the request rule at step 6 give the outcomes code_changes.json records."""
    ch = json.load(open(os.path.join(M10, "code_changes.json"), encoding="utf-8"))["changes"]
    kinds = json.load(open(os.path.join(M10, "records", "kinds.json")))["kinds"]
    rows = [r for c in ch if c["file"].endswith("requests_m10.py") for r in c["outcomes_that_changed"]]
    assert rows
    for r in rows:
        assert RQ.rule(r["passage"], kinds) == r["now"]
    assert RQ.rule("broods of a moss mother, year 5 or 10", kinds) == {"drawn": False, "reason": "two_years"}
    assert RQ.rule("counts before year 1", kinds) == {"drawn": False, "reason": "year_out_of_range"}
    assert RQ.rule("broods showing 3:1 ratios", kinds)["part"]["broods"]["per_cross"] == 8


def test_marking_rule_gives_the_marked_passages():
    """22.8: mark_m10's rule gives each main proposer's marked passages, and requests/p<n>.json is the rule's
    outcome on them."""
    import mark_m10 as MK
    kinds = json.load(open(os.path.join(M10, "records", "kinds.json")))["kinds"]
    for n in (1, 2, 3, 4):
        reply = open(os.path.join(M10, "replies", f"p{n}_r1.txt"), encoding="utf-8").read()
        marked = json.load(open(os.path.join(M10, "requests", f"marked_p{n}.json"), encoding="utf-8"))["passages"]
        assert MK.mark(reply) == marked
        got = json.load(open(os.path.join(M10, "requests", f"p{n}.json"), encoding="utf-8"))
        now = RQ.apply("", n, reply, marked, kinds)
        assert got.pop("rule") == "requests_m10 1" and now.pop("rule") == RQ.REQUESTS_VERSION
        assert got == now
    assert MK.mark("No section here.\n\n- broods\n") is None


def test_main_arm_requests_unchanged_by_fix_round_1():
    """Fix round 1, ruling 9: every outcome of the main arm's marked passages (sort, part, reason, set, seed) is the
    same under the rule as corrected (version 2) as under the version that made requests/p<n>.json (version 1)."""
    kinds = json.load(open(os.path.join(M10, "records", "kinds.json")))["kinds"]
    assert RQ.REQUESTS_VERSION == "requests_m10 2"
    n_passages = 0
    for n in (1, 2, 3, 4):
        filed = json.load(open(os.path.join(M10, "requests", f"p{n}.json"), encoding="utf-8"))
        assert filed["rule"] == "requests_m10 1"
        for row in filed["passages"]:
            out = RQ.rule(row["passage"], kinds)
            assert out == {k: row[k] for k in out}, row["passage"]
            assert ("reason" in row) == (not row["drawn"])
            n_passages += 1
    assert n_passages == 18


# ------------------------------------------------------------------------------------------------ fix round 1

def _check_phase_a_files(files: str) -> None:
    """Fix round 1, ruling 4: the filed phase-A outputs agree with each other. The record loads against its head; the
    report's cells, kept lists and replay counts are rebuilt from the record's events; seal/commitment.json's accepted
    commitment is the record's `sealed_world` input of the accepted try."""
    from fable_constructor import retention as RET
    rec = Record.load(os.path.join(files, "record", "phase_a.log"))
    head = json.load(open(os.path.join(files, "record", "phase_a.log.head")))
    assert head == {"seq": rec.events[-1]["seq"], "digest": rec.events[-1]["digest"]}
    rep = json.load(open(os.path.join(files, "report", "phase_a.json"), encoding="utf-8"))
    cells: dict = {}
    for e in rec.of_kind("runner_cell"):
        pl = e["payload"]
        rd = "any" if pl["criterion"] == "K1" else pl["reading"]
        cells.setdefault(f"{pl['arm']} {pl['criterion']} {rd}", []).append(
            {"account": pl["account"][2:], "world": pl["world"], "claim": pl["claim"], "verdict": pl["verdict"],
             "marks": {}, "event": e["digest"]})
    assert {k: [(c["account"], c["world"], c["verdict"]) for c in cs] for k, cs in cells.items()} == {
        k: [(c["account"], c["world"], c["verdict"]) for c in cs] for k, cs in rep["cells"].items()}
    sub = [e for e in rec.inputs("subsets") if e["writer"]["as"] == "script"][-1]["payload"]["value"]
    for k, cs in cells.items():
        arm = k.split()[0]
        accs = list(dict.fromkeys(c["account"] for c in cs))
        rel_ = RET.runner_relation(cs, accs, sub["sets"][arm], sub["subsets"][arm])
        row = next(r for r in rel_["readings"]["i"]["orders"]["failure_first"]["rows"] if r["S"] == ["T1", "T2", "T3"])
        assert row["kept"] == rep["relations"][k]["kept"], k
        arm_, c_, rd_ = k.split()
        assert row["kept"] == rep["survivors"]["arms"][arm_][f"{c_} {rd_}"]["kept"], k
    rp = [e for e in rec.of_kind("replay")][-1]
    assert rp["payload"]["summary"] == rep["replay"]
    acc_tries = {e["payload"]["value"]["try"] for e in rec.inputs("seal_check") if e["payload"]["value"]["accepted"]}
    in_rec = [e["payload"]["value"]["commitment"] for e in rec.inputs("sealed_world")
              if e["payload"]["value"]["try"] in acc_tries]
    com = json.load(open(os.path.join(files, "seal", "commitment.json")))
    assert in_rec == [t["commitment"] for t in com["tries"] if t["accepted"]]


def test_filed_phase_a_rebuilds_from_its_record(tmp_path):
    """Fix round 1, ruling 4: the filed run's outputs pass; each of the reviewer's four unnoticed changes to filed
    outputs (a cell's verdict in the report, a member dropped from a kept list, the replay's count, a runner_cell
    verdict in the log) and a changed filed commitment fails."""
    _check_phase_a_files(M10)
    import shutil

    def copy() -> str:
        d = str(tmp_path / f"c{len(os.listdir(tmp_path))}")
        for sub in ("record", "report", "seal"):
            shutil.copytree(os.path.join(M10, sub), os.path.join(d, sub))
        return d

    def edit_json(path: str, f) -> None:
        x = json.load(open(path, encoding="utf-8"))
        f(x)
        json.dump(x, open(path, "w", encoding="utf-8"))

    def flip_cell(x):
        c = x["cells"]["main K3 any"][0]
        c["verdict"] = "fails" if c["verdict"] == "holds" else "holds"

    def drop_kept(x):
        x["relations"]["main K1 any"]["kept"].pop()
        x["survivors"]["arms"]["main"]["K1 any"]["kept"].pop()

    def lower_replay(x):
        x["replay"]["same"] -= 1

    def bad_commitment(x):
        x["tries"][0]["commitment"] = "0" * 64

    changes = [("report", "phase_a.json", flip_cell), ("report", "phase_a.json", drop_kept),
               ("report", "phase_a.json", lower_replay), ("seal", "commitment.json", bad_commitment)]
    for sub, name, f in changes:
        d = copy()
        edit_json(os.path.join(d, sub, name), f)
        with pytest.raises(AssertionError):
            _check_phase_a_files(d)
    d = copy()
    lp = os.path.join(d, "record", "phase_a.log")
    lines = open(lp, encoding="utf-8").read().split("\n")
    i = next(i for i, ln in enumerate(lines) if '"kind":"runner_cell"' in ln and '"verdict":"holds"' in ln)
    lines[i] = lines[i].replace('"verdict":"holds"', '"verdict":"fails"', 1)
    open(lp, "w", encoding="utf-8").write("\n".join(lines))
    with pytest.raises((AssertionError, RecordError)):
        _check_phase_a_files(d)


def test_design_renaming_copies_agree():
    """Fix round 1, ruling 12 (review B4): the driver's copies of seal_m10's design renaming and example-world
    extraction give what seal_m10's give, compared directly."""
    inv = {"moss": "B", "rust": "G", "chalk": "W"}
    kinds = ["moss", "rust", "chalk"]
    designs = [D.BASE_DESIGN, {"broods": {"per_cross": 24, "young": 10, "parents_year": 1,
                                          "crosses": [["rust", "moss", 24], ["chalk", "rust", 24]]}},
               {"survival": {"marked": 1000, "year": 1}}, {"years": {"form": "census", "counted": 1000, "which": [1]}}]
    for d in designs:
        assert DRV.design_in_world_names(d, inv, kinds) == S.design_in_world_names(d, inv, kinds)
    assert DRV._z_parsed() == F.parse_one(S.example_world_text())


def test_mark_refuses_a_reply_it_cannot_mark(tmp_path):
    """Fix round 1, ruling 11: a reply with no heading naming records: mark_m10 exits 3 and files nothing."""
    files = tmp_path / "files"
    (files / "replies").mkdir(parents=True)
    (files / "replies" / "po9_r1.txt").write_text("I think it is one gene.\n\n- more broods please\n", encoding="utf-8")
    r = subprocess.run([PY, os.path.join(M10, "mark_m10.py"), "o9", "--files", str(files)], capture_output=True,
                       text=True, timeout=60)
    assert r.returncode == 3 and r.stdout.startswith("not marked:")
    assert not (files / "requests").exists()


def test_open_hook_sees_a_path_outside(tmp_path):
    """Fix round 1, ruling 10: the hook used on the driver logs an open outside the allowed folders, and the check
    refuses it."""
    script = tmp_path / "reads_outside.py"
    script.write_text("open('/etc/hostname').read() if __import__('os').path.exists('/etc/hostname') else "
                      "open('/etc/passwd').read()\n")
    log = str(tmp_path / "opens.txt")
    subprocess.run([PY, "-c", HOOKED, log, str(script)], check=True, timeout=60)
    opened = [ln for ln in open(log).read().split("\n") if ln]
    outside = [q for q in opened if not _allowed_open(q, str(tmp_path))]
    assert any(q.startswith("/etc/") for q in outside)


def test_phase_c_stops_on_a_differing_draw_and_runs_one_part_replacements(tmp_path, monkeypatch):
    """Fix round 1, rulings 1 and 11: in phase C, a phase-A draw that re-draws differently from the opened world
    stops the run (4) before any phase-C output; a survivor differing from H in a mechanism part gives H's one-part
    replacement, its statement and account in the phase-C record, run through the table."""
    tmp = str(tmp_path)
    folder, files = _fixture_run(tmp)
    # reader p1r2a: `fen` (kinds renamed) with its weight moved to the mother: H's units, one part differing
    fen = open(os.path.join(files, "readers", "p1_r2_b.txt"), encoding="utf-8").read()
    moved_text = fen.replace("weight father", "weight mother")
    assert moved_text != fen
    open(os.path.join(files, "readers", "p1_r2_a.txt"), "w", encoding="utf-8").write(moved_text)
    _driver(["phase-a-statements"], files, tmp)
    _run_seal(["release", folder, "T1", "T2", "T3"], tmp, files)
    _driver(["phase-a-cells"], files, tmp)
    _run_seal(["open", os.path.join(tmp, "sealed1"), "--try", "1"], tmp, files)
    _run_seal(["open", folder, "--try", "2"], tmp, files)
    monkeypatch.setattr(DRV, "FILES", files)
    real = D.draw

    def perturbed(p, design, seed, *a, **k):
        return {"refused": "series_ended"} if seed == 1001 else real(p, design, seed, *a, **k)

    monkeypatch.setattr(D, "draw", perturbed)
    assert DRV.cmd_phase_c(1, 2, 20) == DRV.PHASE_C_STOPPED
    assert not os.path.exists(os.path.join(files, "record", "phase_c.log"))
    assert not os.path.exists(os.path.join(files, "report", "phase_c.json"))
    monkeypatch.setattr(D, "draw", real)
    A = Record.load(os.path.join(files, "record", "phase_a.log"))
    moved = [e for e in A.of_kind("statement") if e["payload"].get("id", "").startswith("P1R2a.")
             and e["payload"]["block_kind"] == "world"][-1]
    rp = os.path.join(files, "report", "phase_a.json")
    rep = json.load(open(rp))
    rep["survivors"]["arms"]["main"]["K1 any"]["rows"].append({"world": moved["payload"]["id"],
                                                               "statement": moved["digest"]})
    json.dump(rep, open(rp, "w"))
    assert DRV.cmd_phase_c(1, 2, 20) == 0
    pc = json.load(open(os.path.join(files, "report", "phase_c.json")))
    items = pc["one_part_replacements"]["items"]
    mine = [it for it in items if it["survivor"] == moved["payload"]["id"]]
    assert "weight.mother" in {it["part"] for it in mine} and any("statement" in it for it in mine)
    assert pc["one_part_replacements"]["made"]
    C_ = Record.load(os.path.join(files, "record", "phase_c.log"))
    made = [e for e in C_.of_kind("statement") if e["writer"]["name"] == "m10_driver one-part replacement"]
    assert [e["payload"]["id"] for e in made] == pc["one_part_replacements"]["made"]
    assert all(r in pc["H_table"]["criteria"]["K3"]["kept"] for r in pc["one_part_replacements"]["made"])


def test_replay_notices_a_draw_that_differs(tmp_path):
    """Fix round 1 (the reviewer's changed copy of replay.py's draw comparison): replaying a copy of the filed
    phase-A record with a refit runner that returns another record gives `different` for every refit draw."""
    import shutil
    from fable_constructor.replay import replay as REPLAY
    d = str(tmp_path / "record")
    shutil.copytree(os.path.join(M10, "record"), d)
    rec = Record.load(os.path.join(d, "phase_a.log"))
    n_refits = sum(1 for e in rec.of_kind("draw") if e["payload"].get("runner_part") == "refit")

    def other(args, rec_, e):
        out = DRV.refit_runner(args, rec_, e)
        if "record" in out:
            out["record"] = {**out["record"], "_changed": True}
        return out

    def cells_as_filed(args, rec_, e):      # the cells are not what this test is about: given back as filed
        return dict(e["payload"])

    import lang_m10 as L6_
    rev, _ = REPLAY(rec, REPO, parsers={"lang_m10": L6_.parse_identity},
                    runners={"claim_m10": cells_as_filed, "draws_m10": other}, checker_now={})
    assert rev["payload"]["summary"].get("different", 0) >= n_refits > 0


def test_outside_arm_phase_a_kept_apart():
    """Stage 7 (22.13): the filed phase A holds both arms. The main arm's tables are as filed before the outside arm
    (64; 22 and 18; 22 and 18), no account of one arm is in a table of the other, the second agent's re-run differs
    only by the outside arm's cells and kept lists (which it never had), and the survivors under the criterion named
    have one mechanism across both arms."""
    import parts_m10 as P
    rep = json.load(open(os.path.join(M10, "report", "phase_a.json"), encoding="utf-8"))
    sizes = {k: len({c["account"] for c in cs}) for k, cs in rep["cells"].items()}
    assert {k: v for k, v in sizes.items() if k.startswith("main")} == {
        "main K1 any": 64, "main K2 any": 22, "main K2 single": 18, "main K3 any": 22, "main K3 single": 18}
    for k, cs in rep["cells"].items():
        outside = k.startswith("outside")
        assert all(c["account"].startswith("PO") == outside for c in cs), k
    diffs = rep["rerun"]["differences"]
    assert diffs and all((x.get("cell") or x.get("kept")).startswith("outside|") and x["rerun"] is None for x in diffs)
    named = json.load(open(os.path.join(M10, "calibration", "named.json")))["named"]
    kept = [w for arm in ("main", "outside") for rd in ("any", "single")
            for w in rep["survivors"]["arms"][arm][f"{named} {rd}"]["kept"]]
    assert any(w.startswith("PO") for w in kept)
    texts: dict = {}
    for line in open(os.path.join(M10, "record", "phase_a.log"), encoding="utf-8"):
        e = json.loads(line)
        if e.get("kind") == "statement" and e["payload"].get("id") in kept:
            texts.setdefault(e["payload"]["id"], e["payload"]["text"])
    first = L6.parse(texts[kept[0]])[0].parsed
    for w in kept[1:]:
        parts = P.compare(first, L6.parse(texts[w])[0].parsed)["parts"]
        assert all(parts.get(k) in ("itself", "renaming") for k in P.MECHANISM if k in parts), w
    assert "is not claimed for the outside arm" in open(os.path.join(M10, "report", "phase_a.txt"), encoding="utf-8").read()


def _check_phase_c_files(files: str) -> None:
    """Stage 8 (22.14), 12.2 and 11.6 on the filed phase C: the log loads against its head; its `prior_record` names
    phase A's head and log digest; the accepted try's `sealed_world` is copied unchanged from phase A's; the opening
    matches the commitment filed in seal/commitment.json; every draw of the sealed world in phase A is drawn again from
    the opened world, here, and equals its filed payload; H's own claim, run here on those sets, is refused on no more
    than the 99.9% bound of its filed rate; the report says the same."""
    from fable_constructor import seal as SEAL
    from fable_constructor.record import file_sha256, sha256
    A = Record.load(os.path.join(files, "record", "phase_a.log"))
    rec = Record.load(os.path.join(files, "record", "phase_c.log"))
    head = json.load(open(os.path.join(files, "record", "phase_c.log.head")))
    assert head == {"seq": rec.events[-1]["seq"], "digest": rec.events[-1]["digest"]}
    pr = rec.inputs("prior_record")[0]["payload"]["value"]
    assert pr["seq"] == A.events[-1]["seq"] and pr["event_digest"] == A.events[-1]["digest"]
    assert pr["sha256"] == file_sha256(os.path.join(files, "record", "phase_a.log"))
    a_sw = {e["payload"]["value"]["try"]: e for e in A.inputs("sealed_world")}
    for e in rec.inputs("sealed_world"):
        src = a_sw[e["payload"]["value"]["try"]]
        assert e["payload"]["value"] == src["payload"]["value"]
        assert e["payload"]["copied_from"] == {"seq": src["seq"], "event_digest": src["digest"],
                                               "payload_digest": sha256(src["payload"])}
    com = json.load(open(os.path.join(files, "seal", "commitment.json")))
    acc = [t for t in com["tries"] if t["accepted"]]
    assert len(acc) == 1
    d = os.path.join(files, "opened", f"try{acc[0]['try']}")
    wb = open(os.path.join(d, "world.l5"), "rb").read()
    salt = bytes.fromhex(open(os.path.join(d, "salt.txt")).read().strip())
    assert SEAL.matches(salt, wb, acc[0]["commitment"])
    assert [e["payload"]["matches"] for e in rec.of_kind("opening")] == [True]
    p = L6.parse(wb.decode("utf-8"))[0].parsed
    m = D.renaming(p)
    inv = {v: k for k, v in m.items()}
    kinds = [m[k] for k in D.kind_order(p)]
    hp = F.parse_one(D.rename_world_text(wb.decode("utf-8"), m))
    n, refused = 0, 0
    for e in A.of_kind("draw"):
        pl = e["payload"]
        if "sealed" not in pl:
            continue
        dz = next(A.get(x) for x in e["reads"] if A.get(x)["payload"].get("role") == "draw_design")
        design = DRV._design_of(dz["payload"]["value"])
        got = D.draw(p, DRV.design_in_world_names(design, inv, kinds), pl["seed"])
        assert "record" in got and "record" in pl, pl["args"]["set"]
        assert D.rename_record(got["record"], m) == pl["record"], pl["args"]["set"]
        n += 1
        refused += C.cell(C.Laws(hp, design), pl["record"])["verdict"] != "holds"
    rep = json.load(open(os.path.join(files, "report", "phase_c.json"), encoding="utf-8"))
    assert len(rep["draws_replayed"]) == n and all(r["same"] for r in rep["draws_replayed"])
    own = rep["H_own"]
    assert own["refused"] == refused and len(own["cells"]) == n
    assert own["bound_999"] == K.upper_quantile(n, own["rate_refused"] / own["rate_sets"])
    assert refused <= own["bound_999"] and own["within"]


def test_filed_phase_c(tmp_path):
    """Stage 8 (22.14): the filed phase C passes `_check_phase_c_files`; a changed opened world, H's own refusals in the
    report changed, and a phase-A log cut by its last event (so that phase C's prior record names another head) each
    fail."""
    import shutil
    _check_phase_c_files(M10)

    def copy() -> str:
        dd = str(tmp_path / f"c{len(os.listdir(tmp_path))}")
        for sub in ("record", "report", "seal", "opened"):
            shutil.copytree(os.path.join(M10, sub), os.path.join(dd, sub))
        return dd

    dd = copy()
    w = os.path.join(dd, "opened", "try1", "world.l5")
    open(w, "w", encoding="utf-8").write(open(w, encoding="utf-8").read().replace("survive YY 1/2", "survive YY 1/3"))
    with pytest.raises(AssertionError):
        _check_phase_c_files(dd)
    dd = copy()
    rp = os.path.join(dd, "report", "phase_c.json")
    x = json.load(open(rp, encoding="utf-8"))
    x["H_own"]["refused"] += 1
    json.dump(x, open(rp, "w", encoding="utf-8"))
    with pytest.raises(AssertionError):
        _check_phase_c_files(dd)
    dd = copy()
    lp = os.path.join(dd, "record", "phase_a.log")
    lines = open(lp, encoding="utf-8").read().splitlines(keepends=True)
    open(lp, "w", encoding="utf-8").write("".join(lines[:-1]))
    last = json.loads(lines[-2])
    json.dump({"seq": last["seq"], "digest": last["digest"]}, open(lp + ".head", "w"))
    with pytest.raises(AssertionError):
        _check_phase_c_files(dd)


# ------------------------------------------------------------------------------------------------ fix round C (22.15)

import closing_m10 as CL  # noqa: E402


def _opened_h(files: str = M10):
    com = json.load(open(os.path.join(files, "seal", "commitment.json")))
    k = [t["try"] for t in com["tries"] if t["accepted"]][0]
    raw = open(os.path.join(files, "opened", f"try{k}", "world.l5"), encoding="utf-8").read()
    m = D.renaming(L6.parse(raw)[0].parsed)
    ht = D.rename_world_text(raw, m)
    return ht, F.parse_one(ht)


def test_phase_a_reports_regenerate():
    """Ruling 6: report/phase_a.txt and phase_a_statements.txt are report_text of their filed JSON."""
    for name in ("phase_a", "phase_a_statements"):
        rep = json.load(open(os.path.join(M10, "report", name + ".json"), encoding="utf-8"))
        assert DRV.report_text(rep) == open(os.path.join(M10, "report", name + ".txt"), encoding="utf-8").read(), name


def test_closing_report_regenerates():
    """Ruling 2: report/closing.json and closing.txt are closing_m10's output from the filed files."""
    c = CL.compute(M10)
    assert json.loads(json.dumps(c, sort_keys=True)) == json.load(
        open(os.path.join(M10, "report", "closing.json"), encoding="utf-8"))
    assert CL.text(c) == open(os.path.join(M10, "report", "closing.txt"), encoding="utf-8").read()


def test_phase_c_findings_recomputed():
    """Ruling 2: phase_c.json's findings recomputed from what they rest on. The survivors' parts against H, from each
    survivor's statement in the phase-A record (by the event digest the driver files) and the opened world; guess 8,
    by this test's own count and by the driver's guess_8 on the filed inputs; the tries, from the phase-C openings and
    seal/commitment.json; the one-part replacements, none because no survivor's part differs from H's; the table drawn
    from H: its neighbours from H by 10.2's rules, r, f and f's neighbour from its kept counts, and five of its 200
    runs drawn again here, each consistent with the filed counts (the kept counts themselves are held only by the
    filed value)."""
    import parts_m10 as P
    rep = json.load(open(os.path.join(M10, "report", "phase_c.json"), encoding="utf-8"))
    A = json.load(open(os.path.join(M10, "report", "phase_a.json"), encoding="utf-8"))
    ht, hp = _opened_h()
    texts = CL.statement_texts(os.path.join(M10, "record", "phase_a.log"),
                               {r["statement"] for per in A["survivors"]["arms"].values() for v in per.values()
                                for r in v["rows"]})
    every, differing = [], []
    for arm, per in rep["survivor_parts_against_H"]["arms"].items():
        assert per.keys() == A["survivors"]["arms"][arm].keys()
        for key, v in per.items():
            rows_a = A["survivors"]["arms"][arm][key]["rows"]
            assert [r["world"] for r in v["rows"]] == [r["world"] for r in rows_a] == v["kept"]
            for r, ra in zip(v["rows"], rows_a):
                assert {k: x for k, x in r.items() if k != "H_parts"} == ra
                hpart = P.compare(hp, F.parse_one(texts[r["statement"]]))["parts"]
                assert r["H_parts"] == hpart, r["world"]
                if all(x in ("itself", "renaming") for x in hpart.values()):
                    every.append(r["world"])
                sp = P.parts(F.parse_one(texts[r["statement"]]))
                differing += [(r["world"], k) for k in P.MECHANISM if k in sp and hpart.get(k) not in ("itself", "renaming")]
    g = rep["guess_8"]
    assert g["survivors_with_every_part_of_H"] == every and g["first_half_held"] == (not every)
    neigh = K.neighbours(ht, "H")
    assert {n: r for n, r, _t in neigh} == rep["H_table"]["neighbours"]
    ms = [n for n, _r, _t in neigh if n.endswith(".mirror_sex")]
    assert g["mirror_sex_neighbour"] == (ms[0] if ms else None)
    if not ms:
        assert g["second_half_held"] is None
    assert DRV.guess_8(rep["survivor_parts_against_H"], rep["H_table"]) == g
    rec = Record.load(os.path.join(M10, "record", "phase_c.log"))
    com = json.load(open(os.path.join(M10, "seal", "commitment.json")))
    acc = {t["try"]: t["accepted"] for t in com["tries"]}
    assert rep["tries"] == {str(e["payload"]["try"]): {"matches": e["payload"]["matches"], "accepted": acc[e["payload"]["try"]]}
                            for e in rec.of_kind("opening")}
    op = rep["one_part_replacements"]
    assert differing == [] and op["items"] == [] and op["made"] == [] and op["kept_under_each_criterion"] == {}
    tab = rep["H_table"]
    assert op["runs"] == tab["runs_drawn"]
    n = tab["runs_drawn"]
    for c, v in tab["criteria"].items():
        assert v["r"] == v["kept"]["H"] / n, c
        wrong = {k: v["kept"][k] / n for k, _r, _t in neigh}  # the driver's order: the neighbours as 10.2 lists them
        worst = max(wrong, key=lambda k: wrong[k])
        assert (v["f"], v["f_neighbour"]) == (wrong[worst], worst), c
    for j in range(5):
        _w, _j, row = K._table_run(("H", ht, neigh, j))
        assert row is not None
        for c, v in tab["criteria"].items():
            for cid, kept in v["kept"].items():
                if kept == 0:
                    assert not row[cid][c], (j, c, cid)
                if kept == n:
                    assert row[cid][c], (j, c, cid)


def test_first_staters_from_the_quotations(tmp_path, monkeypatch):
    """Ruling 2 (the reader's "not sure"): the first stater, what it was shown and where the part appears, for every
    part of every survivor row in phase_a.json, rebuilt from the replies, the readers' replies and their quotations
    by the driver's statements part on a scratch record."""
    monkeypatch.setattr(DRV, "FILES", M10)
    ph = DRV.PhaseA(str(tmp_path / "phase_a.log"))
    ph.statements_part()
    z = DRV._z_parsed()
    A = json.load(open(os.path.join(M10, "report", "phase_a.json"), encoding="utf-8"))
    n = 0
    for arm, per in A["survivors"]["arms"].items():
        for key, v in per.items():
            rd = key.split()[1]
            for r in v["rows"]:
                got = ph.survivor_row(r["world"], rd, z)
                assert DRV.plain(got["parts"]) == r["parts"], r["world"]
                n += 1
    assert n == 133


def test_refusal_counts_are_the_same_for_either_form() -> None:
    """1.5 of the review of record schema 1: a reader's refused block filed under the reader (`model`, the record on
    file) and filed under the parser with the reader named (since record schema 1) count alike, so the reported
    figure (report/phase_a_statements.json, `refusals`) does not move."""
    reader = {"name": "reader 3", "as": "model"}
    on_file = {"writer": reader, "payload": {"block": "b"}}
    since = {"writer": DRV.W_PARSE, "payload": {"block": "b", "reader": reader}}
    op = {"writer": {"name": "an operator", "as": "operator"}, "payload": {}}
    other = {"writer": DRV.W_PARSE, "payload": {}}
    assert DRV.refusal_counts([on_file]) == DRV.refusal_counts([since]) == {"by_readers": 1, "by_operators": 0, "other": 0}
    assert DRV.refusal_counts([on_file, since, op, other]) == {"by_readers": 2, "by_operators": 1, "other": 1}
    filed = json.load(open(os.path.join(M10, "report", "phase_a_statements.json"), encoding="utf-8"))["statements"]["refusals"]
    with open(os.path.join(M10, "record", "phase_a.log"), encoding="ascii") as f:
        refusals = [e for e in (json.loads(l) for l in f) if e["kind"] == "refusal"]
    assert DRV.refusal_counts(refusals) == filed
