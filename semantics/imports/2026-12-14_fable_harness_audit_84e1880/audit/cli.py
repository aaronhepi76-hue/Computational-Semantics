"""LLM-assisted, 2026-12-14. Run frozen inputs in independent real CLI processes."""

import argparse
import csv
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def signature(doc, err):
    if doc is None:
        last = err.strip().splitlines()[-1] if err.strip() else ""
        return {"error": last.split(":")[0].split(".")[-1]}
    marks = doc.get("component_marks", {})
    ans = dict(
        status=doc["account_status"], clamp=any("direct_output_clamp" in w for w in doc["warnings"])
    )
    ans.update({k: v["mark"] for k, v in marks.items()})
    if any("route_arity" in m for m in marks.values()):
        ans["arity"] = max(m.get("route_arity", 0) for m in marks.values())
    if doc.get("identifiability"):
        ans["ident"] = doc["identifiability"][0]["status"]
    if doc.get("dual_metamorphic"):
        ans["dual"] = doc["dual_metamorphic"]["status"]
    if doc.get("counterexample"):
        ans["ce"] = doc["counterexample"]["kind"]
    return ans


def execute(out, only=(), strict=False):
    src = ROOT / "cases"
    cases = json.loads((src / "catalog.json").read_text())
    if only:
        cases = {k: cases[k] for k in only}
    folder = out / "cli"
    folder.mkdir(parents=True, exist_ok=True)
    env = dict(
        os.environ, PYTHONPATH=str(ROOT / "source/src"), PYTHONHASHSEED="0", PYTHONDONTWRITEBYTECODE="1"
    )
    results = {}
    counts = Counter()
    for k, case in cases.items():
        args = [sys.executable, "hard-to-vary/scripts/htv_fable_check.py", "--spec", f"cases/{k}.json"]
        try:
            proc = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, timeout=55, env=env)
            stdout, stderr, rc = proc.stdout, proc.stderr, proc.returncode
        except subprocess.TimeoutExpired:
            stdout, stderr, rc = "", "RunnerTimeout: more than 55 seconds", 124
        try:
            doc = json.loads(stdout)
        except json.JSONDecodeError:
            doc = None
        sig = signature(doc, stderr)
        expected = case["match"]
        same = all(sig.get(key) == val for key, val in expected.items()) and (
            (rc != 0 and doc is None and "Traceback" in stderr)
            if "error" in expected
            else rc == 0 and doc is not None
        )
        key = "confirmed" if same else "changed"
        counts[(case["kind"], key)] += 1
        results[k] = dict(
            kind=case["kind"],
            group=case["group"],
            title=case["title"],
            returncode=rc,
            match=same,
            expected=expected,
            observed=sig,
        )
        if doc is not None:
            (folder / (k + ".json")).write_text(stdout)
        if stderr or doc is None:
            (folder / (k + ".log")).write_text(stderr + "\n" + stdout)
        print(f"{k:4} {key:9} {case['title']}", flush=True)
        if not same:
            print("   expected", expected, "observed", sig, stderr[-260:])
    (out / "cli.json").write_text(json.dumps(results, indent=2) + "\n")
    with (out / "cli.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "id",
                "kind",
                "group",
                "title",
                "exit_code",
                "matched_snapshot",
                "expected_snapshot",
                "observed",
            ]
        )
        for k, row in results.items():
            writer.writerow(
                [
                    k,
                    row["kind"],
                    row["group"],
                    row["title"],
                    row["returncode"],
                    row["match"],
                    json.dumps(row["expected"]),
                    json.dumps(row["observed"]),
                ]
            )
    print(dict(counts))
    return int(any(not r["match"] or (strict and r["kind"] == "finding") for r in results.values()))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("cases", nargs="*")
    p.add_argument("--out", type=Path, default=ROOT / "replay")
    p.add_argument("--strict", action="store_true", help="also exit nonzero for reproduced findings")
    a = p.parse_args()
    sys.exit(execute(a.out, a.cases, a.strict))
