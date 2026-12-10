"""Experiment 1: reproduce the six probe verdicts and name the NC-2b branch.

Run from the repository root: python3 semantics/audit/06_repro/e1_reproduce.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as C  # noqa: E402

import encode_readings as ER  # noqa: E402  (read-only import of the probe module)


def main():
    probe_lines = {}
    with open(C.PROBE_DATA / "encodings.jsonl", encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                j = json.loads(line)
                probe_lines[j["cell_id"]] = j
    results = {}
    for cell, builder in ER.ENCODERS.items():
        print("=" * 100)
        print("CELL", cell)
        built = builder()
        d, e, q, cand = built["d"], built["e"], built["question"], built["cand"]
        rk = ER.run_kernel(d, e, q, cand)  # exactly as the probe did
        probe_status = probe_lines[cell]["check_status"]
        match = rk["check_status"] == probe_status
        print("run_kernel check_status :", repr(rk["check_status"]))
        print("probe encodings.jsonl   :", repr(probe_status))
        print("character-for-character match:", match)
        if rk.get("error"):
            print("run_kernel error:", rk["error"])
        rec = C.standard_set(d, e, q, cand, with_f1_cex=True)
        rec["run_kernel_check_status"] = rk["check_status"]
        rec["probe_check_status"] = probe_status
        rec["check_status_matches_probe"] = match
        rec["run_kernel_error"] = rk.get("error")
        rec["profile_same_at_all_pairs_that_set_no_queried_port"] = C.profile_constant_at_no_queried_set_pairs(rec)
        print("n components with baseline full_rel in D:", rec["n_full_rel_in_D"], rec["full_rel_components_in_D"])
        print("gamma:", rec["gamma"], "background:", rec["subnetwork_background"])
        print(C.brief(rec))
        print("F1 info:", json.dumps(rec.get("f1_info")))
        print("profile same set at every pair whose edit sets no queried port:",
              rec["profile_same_at_all_pairs_that_set_no_queried_port"])
        results[cell] = rec
    C.write_json("e1_reproduce", results)
    print("=" * 100)
    print("SUMMARY TABLE")
    for cell, rec in results.items():
        nc1 = rec.get("nc_strengthened_v1") or {}
        nc2 = rec.get("nc_strict_baseline") or {}
        print(f"{cell}: match={rec['check_status_matches_probe']} "
              f"strengthened={nc1.get('status')}/{nc1.get('failed_clause')}/{nc1.get('branch')} "
              f"strict_baseline={nc2.get('status')}/{nc2.get('failed_clause')} "
              f"n_full_rel={rec['n_full_rel_in_D']} F1={((rec.get('check_account') or {}).get('F1'))}")


if __name__ == "__main__":
    main()
