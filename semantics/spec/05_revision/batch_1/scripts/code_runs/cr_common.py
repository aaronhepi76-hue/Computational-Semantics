"""Shared helpers for the batch 1 code runs (LLM-assisted; throwaway).

Puts the repository root and src/ on sys.path so that a script runs from the
repository root with .venv/bin/python. Changes nothing in the harness.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
for p in (ROOT, ROOT / "src"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

MODES = ("strengthened_v1", "strict_baseline")


def show_verdict(v, label=""):
    """Print a VerdictEnvelope in full."""
    print(f"  [{label}] status={v.status}")
    try:
        det = json.loads(v.details_json)
    except Exception:
        det = v.details_json
    print(f"  [{label}] details={json.dumps(det, sort_keys=True)}")
    cex = v.counterexample
    print(f"  [{label}] counterexample={cex.model_dump_json() if cex is not None else None}")
    print(f"  [{label}] unsettled_reasons={v.unsettled_reasons}")


def show_f1_single(res, label=""):
    ok, status, cex = res
    print(f"  [{label}] ok={ok} status={status!r}")
    print(f"  [{label}] counterexample={cex.model_dump_json() if cex is not None else None}")


def show_roles(r, label=""):
    print(f"  [{label}] masking_mode={r.masking_mode}")
    print(f"  [{label}] inputs={r.inputs}")
    print(f"  [{label}] downstream={r.downstream}")
    print(f"  [{label}] downstream_clause1_only={r.downstream_clause1_only}")
    print(f"  [{label}] outputs={r.outputs}")
    print(f"  [{label}] observations={r.observations}")
    print(f"  [{label}] warnings={r.warnings}")
