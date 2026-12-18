"""Audit 18, leads 47, 49, 54, 56, 62 and 63 to 65: changed copies of M10's filed reports, and which of test_m10's
checks on the filed run notice them.

Each case copies tests/fable_constructor/fixtures/m10/ into a temporary folder outside the repository, changes one
filed value in report/phase_a.json (or rerun/report.json), writes report/phase_a.txt and report/closing.{json,txt}
again from the changed JSON (as a driver that had computed the value wrongly would have written them), and runs
on the copy the checks test_m10 makes of the filed run without reading the code under test again:

- `_check_phase_a_files` (test_filed_phase_a_rebuilds_from_its_record),
- the regeneration of phase_a.txt from phase_a.json (test_phase_a_reports_regenerate),
- the regeneration of closing.json and closing.txt (test_closing_report_regenerates),
- test_outside_arm_phase_a_kept_apart, with its folder pointed at the copy.

A control case (a cell's verdict flipped in phase_a.json) shows the checks notice what they are written for.

Run from the repository root:
    PYTHONPATH=src python3 semantics/audit/18_leads_on_the_measured_run_and_the_text/scripts/unnoticed_changes.py

It writes only in the temporary folder, which it removes. About three minutes. LLM-assisted; 2026-12-18.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
if REPO not in sys.path:
    sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "src"))

import tests.fable_constructor.test_m10 as T  # noqa: E402

M10 = T.M10
DRV, CL = T.DRV, T.CL


def load(p):
    return json.load(open(p, encoding="utf-8"))


def dump(p, x):
    json.dump(x, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False, sort_keys=True)


def rewrite_reports(d: str) -> None:
    rep = load(os.path.join(d, "report", "phase_a.json"))
    open(os.path.join(d, "report", "phase_a.txt"), "w", encoding="utf-8").write(DRV.report_text(rep))
    c = CL.compute(d)
    dump(os.path.join(d, "report", "closing.json"), c)
    open(os.path.join(d, "report", "closing.txt"), "w", encoding="utf-8").write(CL.text(c))


def checks(d: str) -> dict:
    out = {}
    try:
        T._check_phase_a_files(d)
        out["phase_a_rebuilds"] = "passes"
    except Exception as e:  # noqa: BLE001
        out["phase_a_rebuilds"] = f"NOTICES ({type(e).__name__})"
    rep = load(os.path.join(d, "report", "phase_a.json"))
    out["phase_a_txt_regenerates"] = "passes" if DRV.report_text(rep) == open(
        os.path.join(d, "report", "phase_a.txt"), encoding="utf-8").read() else "NOTICES"
    c = CL.compute(d)
    same = json.loads(json.dumps(c, sort_keys=True)) == load(os.path.join(d, "report", "closing.json")) and \
        CL.text(c) == open(os.path.join(d, "report", "closing.txt"), encoding="utf-8").read()
    out["closing_regenerates"] = "passes" if same else "NOTICES"
    old = T.M10
    T.M10 = d
    try:
        T.test_outside_arm_phase_a_kept_apart()
        out["outside_arm_kept_apart"] = "passes"
    except Exception as e:  # noqa: BLE001
        out["outside_arm_kept_apart"] = f"NOTICES ({type(e).__name__})"
    finally:
        T.M10 = old
    return out


def case_control(d):
    p = os.path.join(d, "report", "phase_a.json")
    x = load(p)
    c = x["cells"]["main K3 any"][0]
    c["verdict"] = "fails" if c["verdict"] == "holds" else "holds"
    dump(p, x)


def case_47(d):
    p = os.path.join(d, "report", "phase_a.json")
    x = load(p)
    row = next(r for r in x["relations"]["main K1 any"]["rows"] if r["S"] == ["R1"])
    row["kept"].pop()
    dump(p, x)


def case_49(d):
    p = os.path.join(d, "rerun", "report.json")
    x = load(p)
    k = next(k for k in x["cells"] if k.startswith("main|K3|any|"))
    x["cells"][k] = "fails" if x["cells"][k] == "holds" else "holds"
    json.dump(x, open(p, "w", encoding="utf-8"))


def case_54(d):
    p = os.path.join(d, "report", "phase_a.json")
    x = load(p)
    g = x["first_lines"]["expectations"]
    g["guesses"]["5"]["held"] = True
    g["details"]["5_counts"]["differ"] = 15
    g["missed"] = [m for m in g["missed"] if m != "5"]
    dump(p, x)


def case_56(d):
    p = os.path.join(d, "report", "phase_a.json")
    x = load(p)
    dc = x["beside_kept"]["main K3 any"]["distinct_contents"]
    dc[0] = dc[0] + dc.pop(1)
    dump(p, x)


def case_62(d):
    p = os.path.join(d, "report", "phase_a.json")
    x = load(p)
    x["beside_kept"]["main K3 any"]["no_fill_worlds"].pop()
    dump(p, x)


def case_63_65(d):
    p = os.path.join(d, "report", "phase_a.json")
    x = load(p)
    s = x["operators_on_this_run"]["by_operator"]["shift"]
    s["duplicates"] -= 1
    s["accounts"] += 1
    dump(p, x)


CASES = [("control: a cell's verdict flipped in phase_a.json", case_control),
         ("lead 47: a member dropped from main K1's row on R1 alone", case_47),
         ("lead 49: a main-arm cell flipped in rerun/report.json", case_49),
         ("lead 54: guess 5 marked held", case_54),
         ("lead 56: two distinct contents of main K3 merged", case_56),
         ("lead 62: a no-fill world dropped from main K3's list", case_62),
         ("leads 63 to 65: shift's duplicates one fewer, accounts one more", case_63_65)]

if __name__ == "__main__":
    tmp = tempfile.mkdtemp(prefix="audit18_")
    try:
        for name, f in CASES:
            d = os.path.join(tmp, "m10")
            if os.path.exists(d):
                shutil.rmtree(d)
            shutil.copytree(M10, d, ignore=shutil.ignore_patterns("__pycache__"))
            f(d)
            if f is not case_control:
                rewrite_reports(d)
            print(name)
            for k, v in checks(d).items():
                print(f"   {k}: {v}")
    finally:
        shutil.rmtree(tmp)
