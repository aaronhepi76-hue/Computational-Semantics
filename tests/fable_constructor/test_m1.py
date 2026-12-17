"""M1, 'Done when' (02_milestones.md), asserted on one run of both compiles against the expectations filed
first (fixtures/m1/expected_m1.json). The cell report is written to $M1_REPORT_DIR, else to a temporary
directory. Decisions referred to are those of semantics/spec/06_constructor_bridge/04_m1_fixture_specification.md.

Run: FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_constructor -q -p no:cacheprovider
"""
from __future__ import annotations

import ast
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
M1 = os.path.join(HERE, "fixtures", "m1")
sys.path.insert(0, M1)


@pytest.fixture(scope="module")
def m1(tmp_path_factory):
    import run_m1
    out = os.environ.get("M1_REPORT_DIR") or str(tmp_path_factory.mktemp("m1_report"))
    R, checks = run_m1.main(out)
    print(f"\nM1 cell report written to {out}")
    return R, checks


def failures(checks: list[dict], clause: str) -> list[str]:
    return [f"{c['name']}: got {c['got']}, expected {c['want']}" for c in checks if c["clause"] == clause and not c["ok"]]


def test_copy_changes_compile_down_only() -> None:
    """Decision 2: every top-level definition of the copy but compile_down (and the added _m1_cell) is X008's."""
    def parts(path: str) -> list[tuple[str, str]]:
        src = open(path).read()
        return [(getattr(n, "name", type(n).__name__), ast.get_source_segment(src, n)) for n in ast.parse(src).body]
    orig = parts(os.path.join(HERE, "fixtures", "brought_in", "x008", "lang1.py"))
    copy = parts(os.path.join(M1, "lang1_m1.py"))
    assert [p for p in copy if p[0] not in ("compile_down", "_m1_cell")] == [p for p in orig if p[0] != "compile_down"]
    assert [p[0] for p in copy].count("_m1_cell") == 1
    cd = dict(copy)["compile_down"]
    assert "mode: str" in cd and "cfs_semantics_mode\": mode" in cd


def test_checker_record(m1) -> None:
    """Rules: the commit of the last change to src/fable_harness, a clean tree, and the versions filed."""
    assert not failures(m1[1], "checker"), failures(m1[1], "checker")


def test_done_when_a(m1) -> None:
    """(a) reproduces X008's figures as filed, NonCircular in v2 read from the details (nc_failed_clause)."""
    assert not failures(m1[1], "a"), "\n".join(failures(m1[1], "a"))


def test_done_when_b(m1) -> None:
    """(b) every cell in both modes and both bound settings against the expectations; the three world-state
    counts; timeouts recorded and re-run once."""
    assert not failures(m1[1], "b"), "\n".join(failures(m1[1], "b"))


def test_subset_lists(m1) -> None:
    assert not failures(m1[1], "lists"), failures(m1[1], "lists")


def test_timeouts_rerun_once(m1) -> None:
    """Decision 16: every timed-out call is re-run once; a re-run that gives a verdict is compared, not failed."""
    assert not failures(m1[1], "timeouts"), failures(m1[1], "timeouts")


def test_pinned_from_run_of_record(m1) -> None:
    """Decision 18 after the review: every field of every checker cell equals the run of record's (run 2)."""
    assert not failures(m1[1], "pinned"), "\n".join(failures(m1[1], "pinned")[:40])


def test_every_cell_carries_what_m1_puts_out(m1) -> None:
    """'Puts out': status, conjunct statuses, pair, witness (both sides for a forward failure), origin, the three
    readings; and per checker cell the mode, commit and versions, and a script-stated judgment marked so."""
    R = m1[0]
    cells = list(R["b"]["cells"]) + list(R["a"]["compile"].values())
    missing = []
    for c in cells:
        name = f"{c.get('compile')} {c.get('run', c.get('mode'))} {c.get('bound', '')} {c['variant']} {c['world']}"
        for k in ("status", "conjunct_status", "nc_failed_clause", "origin", "r1", "r1_model_side", "r2", "r3", "checker", "mode"):
            if k not in c:
                missing.append(f"{name}: {k}")
        if "no_receipt" not in c.get("origin", {}) or "target_writer" not in c.get("origin", {}):
            missing.append(f"{name}: origin incomplete")
        for k in ("commit", "tree_clean", "versions"):
            if k not in c.get("checker", {}):
                missing.append(f"{name}: checker {k}")
        ce = c.get("counterexample")
        if c.get("status") == "refuted":
            if not ce:
                missing.append(f"{name}: no counterexample")
            elif ce.get("kind") == "F1Counterexample":
                if not ce.get("pair") or not ce.get("y"):
                    missing.append(f"{name}: pair or model side")
                if ce.get("direction") == "forward" and not ce.get("z"):
                    missing.append(f"{name}: target side of a forward failure")
        if c.get("run") == "strengthened_v2_assigned" and not (c.get("judgment") or {}).get("script_stated"):
            missing.append(f"{name}: judgment not marked script-stated")
    for c in R["a"]["runner_A"].values():
        if "runner_part" not in c.get("origin", {}):
            missing.append(f"runner {c['account']} {c['world']}: origin")
    assert not missing, "\n".join(missing[:40])
