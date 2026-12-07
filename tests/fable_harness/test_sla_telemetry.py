"""Unit tests for FABLE_SLA_SCALE scaling and B118 environment/performance telemetry."""

from __future__ import annotations

import json
from pathlib import Path
import sys

import pytest

from tests.fable_harness.sla_telemetry import (
    MONITORED_PACKAGES,
    SLARecorder,
    build_perf_report_payload,
    check_sla,
    collect_env_telemetry,
    get_session_recorder,
    get_sla_scale,
    maybe_write_perf_report_from_env,
    write_perf_report,
)


def test_get_sla_scale_valid_and_invalid(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("FABLE_SLA_SCALE", raising=False)
    assert get_sla_scale() == 1.0

    for raw, expected in [("1.0", 1.0), ("2.0", 2.0), ("0.5", 0.5), (" 2.5 ", 2.5)]:
        monkeypatch.setenv("FABLE_SLA_SCALE", raw)
        assert get_sla_scale() == expected

    for bad in ("", "   ", "0", "-1.0", "nan", "NaN", "inf", "-inf", "abc"):
        monkeypatch.setenv("FABLE_SLA_SCALE", bad)
        with pytest.raises(ValueError, match="FABLE_SLA_SCALE"):
            get_sla_scale()


def test_sla_recorder_isolation_and_scaling(monkeypatch: pytest.MonkeyPatch) -> None:
    rec = SLARecorder()
    session_before = len(get_session_recorder().results())

    monkeypatch.setenv("FABLE_SLA_SCALE", "1.0")
    limit_1x = check_sla("synthetic_pass_1x", 100.0, 100.0, recorder=rec)
    assert limit_1x == 100.0

    # 150 ms fails at 1.0x yet passes at 2.0x; failed check is still recorded
    with pytest.raises(AssertionError, match="synthetic_fail_1x.*base=100\\.0 ms.*FABLE_SLA_SCALE=1"):
        check_sla("synthetic_fail_1x", 150.0, 100.0, recorder=rec)

    monkeypatch.setenv("FABLE_SLA_SCALE", "2.0")
    limit_2x = check_sla("synthetic_pass_2x", 150.0, 100.0, recorder=rec)
    assert limit_2x == 200.0

    assert rec.summary() == {"total": 3, "passed": 2, "failed": 1}
    rows = rec.results()
    assert [r["test_id"] for r in rows] == [
        "synthetic_pass_1x",
        "synthetic_fail_1x",
        "synthetic_pass_2x",
    ]
    assert [r["passed"] for r in rows] == [True, False, True]

    # Verify session recorder remained isolated from synthetic checks
    assert len(get_session_recorder().results()) == session_before

    # Input validation
    with pytest.raises(ValueError):
        rec.check_sla("", 10.0, 100.0)
    with pytest.raises(ValueError):
        rec.check_sla("bad_limit", 10.0, 0.0)
    with pytest.raises(ValueError):
        rec.check_sla("bad_elapsed", -1.0, 100.0)
    with pytest.raises(ValueError):
        rec.check_sla("bad_scale", 10.0, 100.0, scale=float("nan"))

    rec.clear()
    assert rec.results() == []


def test_collect_env_telemetry_b118_fields(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("FABLE_SLA_SCALE", "1.5")
    env = collect_env_telemetry()

    assert isinstance(env["python_version"], str) and env["python_version"]
    assert isinstance(env["python_implementation"], str) and env["python_implementation"]
    assert isinstance(env["python_executable"], str) and env["python_executable"]
    assert isinstance(env["os_system"], str) and env["os_system"]
    assert isinstance(env["os_release"], str) and env["os_release"]
    assert isinstance(env["os_machine"], str) and env["os_machine"]
    assert isinstance(env["os_platform"], str) and env["os_platform"]
    assert isinstance(env["cpu_count"], int) and env["cpu_count"] >= 1
    assert isinstance(env["cpu_model"], str) and env["cpu_model"]
    assert env["fable_sla_scale"] == 1.5

    deps = env["dependencies"]
    assert set(deps.keys()) == set(MONITORED_PACKAGES)
    for pkg in MONITORED_PACKAGES:
        assert isinstance(deps[pkg], str) and deps[pkg], f"Missing package metadata for {pkg}"


def test_perf_report_write_and_unset_noop(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    rec = SLARecorder()
    monkeypatch.setenv("FABLE_SLA_SCALE", "2.0")
    check_sla("synthetic_w", 42.5, 100.0, recorder=rec)

    # Unset or empty FABLE_PERF_REPORT writes zero files/dirs
    monkeypatch.delenv("FABLE_PERF_REPORT", raising=False)
    assert maybe_write_perf_report_from_env(rec) is None
    assert list(tmp_path.iterdir()) == []

    monkeypatch.setenv("FABLE_PERF_REPORT", "   ")
    assert maybe_write_perf_report_from_env(rec) is None
    assert list(tmp_path.iterdir()) == []

    # Set FABLE_PERF_REPORT creates parent dirs and writes valid B118 payload
    target = tmp_path / "nested" / "perf_telemetry.json"
    monkeypatch.setenv("FABLE_PERF_REPORT", str(target))
    out_path = maybe_write_perf_report_from_env(rec)
    assert out_path == target
    assert target.is_file()

    data = json.loads(target.read_text(encoding="utf-8"))
    assert data["schema_version"] == "1.0"
    assert isinstance(data["timestamp_utc"], str) and data["timestamp_utc"]
    assert data["sla_scale"] == 2.0
    assert data["sla_summary"] == {"total": 1, "passed": 1, "failed": 0}
    assert len(data["sla_results"]) == 1
    assert data["sla_results"][0]["test_id"] == "synthetic_w"
    assert data["environment"]["fable_sla_scale"] == 2.0

    # Direct write_perf_report + build_perf_report_payload checks
    direct = write_perf_report(tmp_path / "direct.json", recorder=rec, git_head="deadbeef")
    direct_data = json.loads(direct.read_text(encoding="utf-8"))
    assert direct_data["git_head"] == "deadbeef"
    assert build_perf_report_payload(recorder=rec, git_head="abc")["git_head"] == "abc"


def test_anti_split_module_registration() -> None:
    assert "tests.fable_harness.sla_telemetry" in sys.modules
    assert "sla_telemetry" not in sys.modules
