"""SLA scaling and B118 environment/performance telemetry helpers for harness tests."""

from __future__ import annotations

from datetime import datetime, timezone
import importlib.metadata
import json
import math
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]

MONITORED_PACKAGES: tuple[str, ...] = (
    "fable-harness",
    "pydantic",
    "pydantic-core",
    "jsonschema",
    "z3-solver",
    "clingo",
    "pytest",
    "hypothesis",
)


def get_sla_scale() -> float:
    """Read and validate FABLE_SLA_SCALE (defaults to 1.0)."""
    raw = os.environ.get("FABLE_SLA_SCALE")
    if raw is None:
        return 1.0
    stripped = raw.strip()
    if not stripped:
        raise ValueError(f"Invalid FABLE_SLA_SCALE={raw!r}: must be a finite float > 0")
    try:
        scale = float(stripped)
    except ValueError as exc:
        raise ValueError(f"Invalid FABLE_SLA_SCALE={raw!r}: must be a finite float > 0") from exc
    if not math.isfinite(scale) or scale <= 0.0:
        raise ValueError(f"Invalid FABLE_SLA_SCALE={raw!r}: must be a finite float > 0")
    return scale


class SLARecorder:
    """Thread-local/session recorder for scaled runtime SLA assertions."""

    def __init__(self) -> None:
        self._records: list[dict[str, Any]] = []

    def check_sla(
        self,
        test_id: str,
        elapsed_ms: float,
        base_limit_ms: float,
        *,
        scale: float | None = None,
    ) -> float:
        if not isinstance(test_id, str) or not test_id.strip():
            raise ValueError(f"Invalid test_id={test_id!r}")
        if not math.isfinite(base_limit_ms) or base_limit_ms <= 0.0:
            raise ValueError(
                f"Invalid base_limit_ms={base_limit_ms!r} for {test_id}: must be finite > 0"
            )
        if not math.isfinite(elapsed_ms) or elapsed_ms < 0.0:
            raise ValueError(
                f"Invalid elapsed_ms={elapsed_ms!r} for {test_id}: must be finite >= 0"
            )

        if scale is None:
            active_scale = get_sla_scale()
        else:
            active_scale = float(scale)
            if not math.isfinite(active_scale) or active_scale <= 0.0:
                raise ValueError(
                    f"Invalid scale={scale!r} for {test_id}: must be a finite float > 0"
                )

        scaled_limit = float(base_limit_ms) * active_scale
        passed = elapsed_ms <= scaled_limit
        self._records.append(
            {
                "test_id": test_id,
                "elapsed_ms": round(float(elapsed_ms), 3),
                "base_limit_ms": float(base_limit_ms),
                "scaled_limit_ms": scaled_limit,
                "scale": active_scale,
                "passed": bool(passed),
            }
        )
        assert passed, (
            f"{test_id} took {elapsed_ms:.2f} ms > {scaled_limit:.2f} ms "
            f"(base={base_limit_ms:.1f} ms, FABLE_SLA_SCALE={active_scale:g})"
        )
        return scaled_limit

    def results(self) -> list[dict[str, Any]]:
        return [dict(item) for item in self._records]

    def summary(self) -> dict[str, int]:
        total = len(self._records)
        passed = sum(1 for item in self._records if item["passed"])
        return {"total": total, "passed": passed, "failed": total - passed}

    def clear(self) -> None:
        self._records.clear()


_SESSION_RECORDER = SLARecorder()


def get_session_recorder() -> SLARecorder:
    return _SESSION_RECORDER


def check_sla(
    test_id: str,
    elapsed_ms: float,
    base_limit_ms: float,
    *,
    recorder: SLARecorder | None = None,
    scale: float | None = None,
) -> float:
    """Record and assert a runtime SLA scaled by FABLE_SLA_SCALE."""
    target = _SESSION_RECORDER if recorder is None else recorder
    return target.check_sla(test_id, elapsed_ms, base_limit_ms, scale=scale)


def _read_cpu_model() -> str:
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.is_file():
        try:
            for line in cpuinfo.read_text(encoding="utf-8", errors="replace").splitlines():
                m = re.match(r"^model name\s*:\s*(.+)$", line)
                if m and m.group(1).strip():
                    return m.group(1).strip()
        except OSError:
            pass
    return platform.processor() or platform.machine() or "unknown"


def collect_env_telemetry() -> dict[str, Any]:
    """Collect Python, dependency, OS, CPU, and FABLE_SLA_SCALE metadata (B118)."""
    deps: dict[str, str | None] = {}
    for pkg in MONITORED_PACKAGES:
        try:
            deps[pkg] = importlib.metadata.version(pkg)
        except importlib.metadata.PackageNotFoundError:
            deps[pkg] = None

    return {
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "python_executable": sys.executable,
        "os_system": platform.system(),
        "os_release": platform.release(),
        "os_version": platform.version(),
        "os_machine": platform.machine(),
        "os_platform": platform.platform(),
        "cpu_count": os.cpu_count(),
        "cpu_model": _read_cpu_model(),
        "dependencies": deps,
        "fable_sla_scale": get_sla_scale(),
    }


def _resolve_git_head() -> str | None:
    if not (REPO_ROOT / ".git").exists():
        return None
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode == 0 and proc.stdout.strip():
        return proc.stdout.strip()
    return None


def build_perf_report_payload(
    recorder: SLARecorder | None = None,
    *,
    git_head: str | None = None,
) -> dict[str, Any]:
    rec = _SESSION_RECORDER if recorder is None else recorder
    env = collect_env_telemetry()
    resolved_head = _resolve_git_head() if git_head is None else git_head
    return {
        "schema_version": "1.0",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_head": resolved_head,
        "environment": env,
        "sla_scale": env["fable_sla_scale"],
        "sla_summary": rec.summary(),
        "sla_results": rec.results(),
    }


def write_perf_report(
    path: str | Path,
    recorder: SLARecorder | None = None,
    *,
    git_head: str | None = None,
) -> Path:
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = build_perf_report_payload(recorder, git_head=git_head)
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return out_path


def maybe_write_perf_report_from_env(recorder: SLARecorder | None = None) -> Path | None:
    raw = os.environ.get("FABLE_PERF_REPORT", "").strip()
    if not raw:
        return None
    return write_perf_report(raw, recorder=recorder)
