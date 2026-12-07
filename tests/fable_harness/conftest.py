"""Pytest fixtures and B118 telemetry hooks for deterministic harness tests."""

from __future__ import annotations

from collections.abc import Iterator
import gc
from pathlib import Path
from typing import Any

import pytest

from tests.fable_harness.sla_telemetry import (
    collect_env_telemetry,
    get_session_recorder,
    maybe_write_perf_report_from_env,
)


@pytest.fixture(autouse=True)
def _collect_cross_test_z3_garbage() -> Iterator[None]:
    """Flush dead Z3 AstRef finalizers from prior tests while keeping GC enabled in-test."""
    gc.collect()
    yield


def pytest_report_header(config: pytest.Config, start_path: Path) -> list[str]:
    """Emit Python, dependency, OS, CPU, and FABLE_SLA_SCALE header metadata (B118)."""
    env = collect_env_telemetry()
    deps_str = ", ".join(
        f"{pkg}={ver}" for pkg, ver in env["dependencies"].items() if ver is not None
    )
    return [
        (
            f"B118 env: Python {env['python_version']} ({env['python_implementation']}) | "
            f"OS {env['os_system']} {env['os_release']} ({env['os_machine']}) | "
            f"CPU {env['cpu_model']} x{env['cpu_count']} | "
            f"FABLE_SLA_SCALE={env['fable_sla_scale']:g}"
        ),
        f"B118 deps: {deps_str}",
    ]


def pytest_terminal_summary(
    terminalreporter: Any,
    exitstatus: Any,
    config: pytest.Config,
) -> None:
    """Summarize SLA measurements and optionally export JSON telemetry (B118)."""
    rec = get_session_recorder()
    results = rec.results()
    summary = rec.summary()
    env = collect_env_telemetry()

    terminalreporter.section("B118 Performance & SLA Telemetry")
    terminalreporter.write_line(
        f"Environment: Python {env['python_version']} | {env['os_system']} {env['os_release']} "
        f"({env['os_machine']}) | {env['cpu_model']} x{env['cpu_count']} | "
        f"FABLE_SLA_SCALE={env['fable_sla_scale']:g}"
    )
    if results:
        terminalreporter.write_line(
            f"SLA checks: {summary['passed']}/{summary['total']} passed "
            f"({summary['failed']} failed)"
        )
        for row in results:
            status_lbl = "PASS" if row["passed"] else "FAIL"
            terminalreporter.write_line(
                f"  [{status_lbl}] {row['test_id']}: {row['elapsed_ms']:.2f} ms "
                f"(limit={row['scaled_limit_ms']:.2f} ms, base={row['base_limit_ms']:.1f} ms, "
                f"scale={row['scale']:g})"
            )
    else:
        terminalreporter.write_line("SLA checks: none executed in this pytest selection")

    written = maybe_write_perf_report_from_env(rec)
    if written is not None:
        terminalreporter.write_line(f"B118 JSON report written to: {written}")
