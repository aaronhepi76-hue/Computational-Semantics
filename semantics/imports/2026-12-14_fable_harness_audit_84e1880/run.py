"""LLM-assisted Fable audit runner, 2026-12-14. Execute from an extracted copy."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PY = sys.executable
SRC = ROOT / "source"
AUDIT = ROOT / "audit"
OUT = ROOT / "replay"
ENV = dict(
    os.environ,
    PYTHONHASHSEED="0",
    PYTHONDONTWRITEBYTECODE="1",
    FABLE_SLA_SCALE="2.0",
    PYTHONPATH=os.pathsep.join(map(str, [SRC / "src", ROOT / "hard-to-vary/scripts", AUDIT])),
)


def integrity():
    rows = (ROOT / "SHA256SUMS").read_text().splitlines()
    bad = []
    for row in rows:
        expected, name = row.split("  ", 1)
        p = ROOT / name
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != expected:
            bad.append(name)
    print(f"{len(rows)} archived files checked. {len(bad)} missing or changed.")
    for name in bad:
        print(name)
    return int(bool(bad))


def call(args, cwd=ROOT):
    print("\nRunning", " ".join(map(str, args)), flush=True)
    return subprocess.run(list(map(str, args)), cwd=cwd, env=ENV, check=False).returncode


def main():
    parser = argparse.ArgumentParser(
        description="Replay the audit, verify files or run expected-behavior tests."
    )
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument(
        "--check-files", action="store_true", help="verify all archived files with the standard library"
    )
    choice.add_argument(
        "--case", nargs="+", metavar="ID", help="replay one or more IDs from cases/catalog.json"
    )
    choice.add_argument("--quick", action="store_true", help="a short set of control and failure pairs")
    choice.add_argument(
        "--regressions",
        action="store_true",
        help="run desired-behavior tests, expected to fail on this snapshot",
    )
    choice.add_argument(
        "--upstream",
        action="store_true",
        help="run the original repository suite with its CI timing scale",
    )
    args = parser.parse_args()
    if args.check_files:
        return integrity()
    if sys.version_info < (3, 12):
        parser.error("Use Python 3.12 or newer with the tested dependencies installed.")
    if args.upstream:
        return call([PY, "-m", "pytest", "tests/fable_harness", "-v", "-p", "no:cacheprovider"], cwd=SRC)
    if args.regressions:
        return call(
            [
                PY,
                "-m",
                "pytest",
                "-q",
                "audit/test_regressions.py",
                "--tb=short",
                "-p",
                "no:cacheprovider",
            ]
        )
    ops = [
        ["cli.py"],
        ["api.py"],
        ["structures.py"],
        ["truth_tables.py"],
        ["truth_tables.py", "--fallback"],
        ["projections.py"],
        ["projections.py", "--fallback"],
    ]
    if args.quick or args.case:
        ids = args.case or ["C01", "C09", "F01", "C20", "F38", "C21", "F39", "F08", "C15", "F14"]
        catalog = json.loads((ROOT / "cases/catalog.json").read_text())
        for k in ids:
            if k not in catalog:
                parser.error(
                    "Choose a CLI case in cases/catalog.json. The full run also runs API cases."
                )
        ops = [["cli.py", *ids]]
    failed = []
    for name, *extra in ops:
        if call([PY, AUDIT / name, *extra, "--out", OUT]):
            failed.append([name, *extra])
    if not failed and not (args.quick or args.case):
        now = json.loads((OUT / "structures.json").read_text())
        prior = json.loads((ROOT / "results/structures.json").read_text())
        if now != prior:
            failed.append(["structural results changed"])
    if failed:
        print("Changed results or execution errors", failed)
        return 1
    print("\nRecorded behavior reproduced. This includes the documented failures. See replay/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
