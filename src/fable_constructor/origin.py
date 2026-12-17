"""The origin of a runner claim (semantics/spec/06_constructor_bridge/07_m4_grain_span_and_origin_specification.md,
section 4). Derived from a runner cell's `origin_basis` alone, under a named reading of "the unit the runner
transmits"; never stored. Knows no language: the basis is what the runner wrote."""
from __future__ import annotations

READINGS = ("T1", "T2")


def origin(cell: dict, reading: str) -> list[str] | None:
    """The marks of a runner cell (an event or its payload) under reading T1 or T2 (section 4.1):
    `run_state` if the claim's quantity reads the run; `transmitted_unit` if the grain is the unit the runner
    transmits in the world (T1: the grain names exactly the world's loci; T2: a non-empty subset of them), which
    needs r = 0 (`r_zero`). None for a cell with no origin_basis (a claim with no grain)."""
    if reading not in READINGS:
        raise ValueError(f"{reading!r} is not a reading of the unit the runner transmits")
    p = cell.get("payload", cell)
    b = p.get("origin_basis")
    if b is None:
        return None
    marks = []
    if b["reads_run"]:
        marks.append("run_state")
    g, loci = b["grain"], b["world_loci"]
    if g and b["r_zero"] and loci:
        if (reading == "T1" and sorted(g) == sorted(loci)) or (reading == "T2" and set(g) <= set(loci)):
            marks.append("transmitted_unit")
    return marks
