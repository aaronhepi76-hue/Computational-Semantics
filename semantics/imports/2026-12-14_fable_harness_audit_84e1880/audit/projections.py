"""LLM-assisted, 2026-12-14. Test all binary Boolean relations and all total maps to one bit."""

import argparse
import csv
import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path

from fable_harness.ir import (
    load_compact_organization,
    make_candidate_account,
    make_question,
    make_transport,
    port_map,
)
from fable_harness.kernel import (
    KernelResourceCaps,
    check_f2_and_tau,
    check_query_fidelity,
    ensure_shared_context,
    validate_static_and_algebra,
    verify_f1_portfolio,
)
from truth_tables import ROWS, make, rows


def execute(out, forced=False):
    out.mkdir(exist_ok=True, parents=True)
    tag = "project-" + ("fallback" if forced else "default")
    caps = KernelResourceCaps(per_call_timeout_ms=99 if forced else 3000)
    ds = [make(i, False) for i in range(16)]
    es = [
        load_compact_organization(
            dict(
                org_id=f"e{j}",
                ports={"z": "bool"},
                components={"S": ["z"]},
                relations={"S": {"rows": [[v] for v in [False, True] if j & (1 << int(v))]}},
            )
        )
        for j in range(4)
    ]
    base = validate_static_and_algebra(ds[0])
    cds = [base] + [ensure_shared_context(base, d)[1] for d in ds[1:]]
    ces = [ensure_shared_context(base, e)[1] for e in es]
    diffs = []
    counts = Counter()
    with (out / (tag + ".csv")).open("w", newline="") as stream:
        w = csv.writer(stream)
        w.writerow(
            ["map_mask", "target_mask", "model_mask", "check", "expected", "observed", "agreement"]
        )
        for mask in range(16):
            mapping = {r: bool(mask & (1 << i)) for i, r in enumerate(ROWS)}
            # A function of the compressed bit can recover y iff y is constant on every fibre.
            recover = all(a[1] == b[1] for a, b in product(ROWS, repeat=2) if mapping[a] == mapping[b])
            pi = port_map("z", ["x", "y"], value_map=list(mapping.items()))
            for i, d in enumerate(ds):
                q = make_question("qy", d, ["y"])
                image = {mapping[r] for r in rows(i)}
                for j, e in enumerate(es):
                    target = {v for v in [False, True] if j & (1 << int(v))}
                    tr = make_transport(d, e, lam={"S": ["R"]}, pi=[pi])
                    cand = make_candidate_account(e, tr, q, ["S"], assembly_background=[])
                    args = (cds[i], ces[j], tr, ["S"], q.contract_pairs)
                    for name, call, want in (
                        ("F1", lambda: verify_f1_portfolio(*args, caps=caps), image == target),
                        ("F2", lambda: check_f2_and_tau(*args, caps=caps), image == target),
                        (
                            "A",
                            lambda: check_query_fidelity(cds[i], ces[j], q, cand, caps=caps),
                            recover and image == target,
                        ),
                    ):
                        expected = "certified" if want else "refuted"
                        try:
                            v = call()
                            actual = v.status
                            extra = v.details_json
                        except Exception as exc:
                            actual = type(exc).__name__
                            extra = str(exc)
                        w.writerow([mask, i, j, name, expected, actual, int(expected == actual)])
                        counts[name + "." + actual] += 1
                        if actual != expected:
                            diffs.append(
                                dict(
                                    mask=mask,
                                    d=i,
                                    e=j,
                                    check=name,
                                    expected=expected,
                                    observed=actual,
                                    details=extra,
                                )
                            )
    summary = dict(
        checks=sum(counts.values()),
        counts=counts,
        disagreements=len(diffs),
        by_check=Counter(d["check"] for d in diffs),
    )
    (out / (tag + ".json")).write_text(json.dumps(summary, indent=2) + "\n")
    (out / (tag + "-differences.json")).write_text(json.dumps(diffs, indent=2) + "\n")
    print(tag, summary)
    return len(diffs)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, default=Path("replay"))
    p.add_argument("--fallback", action="store_true")
    a = p.parse_args()
    sys.exit(int(bool(execute(a.out, a.fallback))))
