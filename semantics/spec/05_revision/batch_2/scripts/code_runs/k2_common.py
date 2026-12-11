"""Shared helpers for the batch 2 code runs (LLM-assisted). Standard library and the harness only.

Run any script from the repository root with:
    .venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/NAME.py
It changes no file under src/ or tests/.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
for p in (str(ROOT), str(ROOT / "src")):
    if p not in sys.path:
        sys.path.insert(0, p)

MODES = ("strengthened_v1", "strict_baseline")


def show_verdict(label: str, v) -> None:
    """Print a VerdictEnvelope in full: status, details, counterexample, given, unsettled reasons."""
    print(f"--- {label}")
    print(f"status: {v.status}")
    print(f"claim_name: {v.claim_name}; cfs_semantics_mode: {v.cfs_semantics_mode}")
    print(f"unsettled_reasons: {v.unsettled_reasons}")
    print(f"given: {[g.model_dump(mode='json') for g in v.given]}")
    try:
        det = json.loads(v.details_json)
    except Exception:
        det = v.details_json
    print("details: " + json.dumps(det, sort_keys=True, default=str))
    cex = v.counterexample
    print("counterexample: " + (json.dumps(cex.model_dump(mode='json'), sort_keys=True, default=str) if cex is not None else "None"))


def banner(text: str) -> None:
    print("=" * 78)
    print(text)
    print("=" * 78)
