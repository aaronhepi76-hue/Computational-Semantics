"""Experiment 5: sweep single-port production questions over the six original probe encodings.

Run from the repository root: python3 semantics/audit/06_repro/e5_query_sweep.py
For each encoding and each port of D that no port-setting edit sets, the query is replaced by a production query over
that one port (no partition map); contract, Gamma and background are unchanged.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as C  # noqa: E402

import encode_readings as ER  # noqa: E402


def main():
    res = {}
    for cell, builder in ER.ENCODERS.items():
        built = builder()
        draft = built["draft"]
        set_ports = {spec[1] for (_eid, kind, spec) in draft.edits if kind == "port_set"}
        ports = [p for p, _ in draft.ports if p not in set_ports]
        active = [c[2:] for c in built["cand"].active_gamma]
        background = [c[2:] for c in built["cand"].subnetwork_background]
        print("=" * 100)
        print("CELL", cell, "| ports set by a port-setting edit (excluded):", sorted(set_ports),
              "| ports swept:", ports)
        rows = {}
        for p in ports:
            d, e, q, cand = ER.assemble(draft, ER.prod(p), active, background)
            rk = ER.run_kernel(d, e, q, cand)
            rec = C.standard_set(d, e, q, cand)
            rec["run_kernel_check_status"] = rk["check_status"]
            rec["run_kernel_error"] = rk.get("error")
            rec["pairs_that_set_the_queried_port"] = [k for k, f in (rec.get("pair_facts") or {}).items()
                                                      if f["sets_queried_port"]]
            ca = rec.get("check_account") or {}
            n1 = rec.get("nc_strengthened_v1") or {}
            n2 = rec.get("nc_strict_baseline") or {}
            prof = rec.get("answer_profile_D") or {}
            distinct = sorted({str(v) for v in prof.values()})
            print(f"  port {p}: infer_respect={rec.get('infer_respect')} check_account={ca.get('status')} "
                  f"NonCircular={ca.get('NonCircular')} nc_clause={ca.get('nc_failed_clause')} "
                  f"branch={n1.get('branch')} | eval_nc strengthened={n1.get('status')}/{n1.get('failed_clause')} "
                  f"strict={n2.get('status')}/{n2.get('failed_clause')} | run_kernel={rk['check_status']!r}")
            print(f"     answer profile: {prof}")
            print(f"     distinct profile values over pairs: {len(distinct)}")
            if rec.get("errors"):
                for er in rec["errors"]:
                    print("     ERROR", er["stage"], er["type"], er["msg"])
                    print(er["traceback"])
            rows[p] = rec
        n_true = [p for p, r in rows.items() if (r.get("check_account") or {}).get("NonCircular") is True]
        n_true_nc_eval = [p for p, r in rows.items() if (r.get("nc_strengthened_v1") or {}).get("status") == "certified"]
        misposed = [p for p, r in rows.items() if r.get("infer_respect") == "misposed"]
        res[cell] = {"ports_tried": ports, "excluded_ports_set_by_port_set_edit": sorted(set_ports),
                     "n_ports_tried": len(ports), "ports_with_NonCircular_true_in_check_account": n_true,
                     "ports_with_eval_noncircular_strengthened_certified": n_true_nc_eval,
                     "ports_misposed": misposed, "by_port": rows}
        print(f"  => ports tried: {len(ports)}; NonCircular true (check_account): {len(n_true)} {n_true}; "
              f"eval_noncircular strengthened certified: {len(n_true_nc_eval)} {n_true_nc_eval}; misposed: {misposed}")
    C.write_json("e5_query_sweep", res)
    print("=" * 100)
    print("SUMMARY")
    for cell, r in res.items():
        print(f"{cell}: ports tried={r['n_ports_tried']} NonCircular true={len(r['ports_with_NonCircular_true_in_check_account'])} "
              f"{r['ports_with_NonCircular_true_in_check_account']} misposed={r['ports_misposed']}")


if __name__ == "__main__":
    main()
