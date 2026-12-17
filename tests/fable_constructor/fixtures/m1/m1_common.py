"""M1 fixture: shared pieces. The checker record (decision 3 of 04_m1_fixture_specification.md), paths, the
counterexample read (decision 8), and the timeout rule (decision 16)."""
from __future__ import annotations

import importlib.metadata
import json
import os
import platform
import subprocess
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURES = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(FIXTURES, "..", "..", ".."))
X008 = os.path.join(FIXTURES, "brought_in", "x008")

for p in (HERE, X008):
    if p not in sys.path:
        sys.path.insert(0, p)


def load_json(name: str) -> dict:
    with open(os.path.join(HERE, name)) as f:
        return json.load(f)


def checker_record() -> dict:
    """The commit of the last change to src/fable_harness, whether that path's tree is clean, and versions."""
    commit = subprocess.run(["git", "-C", REPO, "log", "-1", "--format=%H", "--", "src/fable_harness"],
                            capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "-C", REPO, "status", "--porcelain", "--", "src/fable_harness"],
                           capture_output=True, text=True).stdout.strip()
    versions = {"python": platform.python_version()}
    for pkg in ("z3-solver", "clingo", "pydantic"):
        try:
            versions[pkg] = importlib.metadata.version(pkg)
        except importlib.metadata.PackageNotFoundError:
            versions[pkg] = None
    return {"commit": commit, "tree_clean": not dirty, "versions": versions}


def frac_str(z: dict) -> str:
    val = z.get("value")
    return f"{val['num']}/{val['den']}" if isinstance(val, dict) and "num" in val else str(val)


def read_verdict(v) -> dict:
    """Status, conjunct statuses and details as the checker returns them; the counterexample with both sides."""
    d = json.loads(v.details_json) if v.details_json else {}
    ce = None
    if v.counterexample is not None:
        raw = v.counterexample.model_dump()
        ce = {"kind": type(v.counterexample).__name__, "pair": raw.get("edit_id"), "direction": raw.get("direction"),
              "y": {z["port_id"]: frac_str(z) for z in (raw.get("y_witness") or [])},
              "z": {z["port_id"]: frac_str(z) for z in (raw.get("z_witness") or [])}}
        if ce["kind"] != "F1Counterexample":
            ce["pair"] = None
            ce["raw"] = json.loads(json.dumps(raw, default=str))
    return {"status": v.status, "conjunct_status": d.get("conjunct_status"),
            "nc_failed_clause": d.get("nc_failed_clause"), "nv_defect_kind": d.get("nv_defect_kind"),
            "unsettled_reasons": list(getattr(v, "unsettled_reasons", []) or []), "counterexample": ce}


def with_rerun(call):
    """Decision 16: a call that returns `timeout` is recorded and re-run once; both kept."""
    t0 = time.time()
    try:
        r = call()
    except Exception as e:  # recorded, not hidden
        r = {"status": "error", "error": f"{type(e).__name__}: {e}"[:500]}
    r["secs"] = round(time.time() - t0, 3)
    if r.get("status") == "timeout":
        t1 = time.time()
        try:
            rr = call()
        except Exception as e:
            rr = {"status": "error", "error": f"{type(e).__name__}: {e}"[:500]}
        rr["secs"] = round(time.time() - t1, 3)
        r["rerun"] = rr
    return r





def effective(cell: dict) -> dict:
    """Decision 16 after the review: a timed-out cell is read through its re-run (the cell's record, with the
    re-run's verdict fields). A cell that did not time out is itself."""
    if cell.get("status") == "timeout" and isinstance(cell.get("rerun"), dict):
        rr = cell["rerun"]
        out = dict(cell)
        for k in ("status", "conjunct_status", "nc_failed_clause", "nv_defect_kind", "unsettled_reasons",
                  "counterexample", "error"):
            if k in rr:
                out[k] = rr[k]
        return out
    return cell
