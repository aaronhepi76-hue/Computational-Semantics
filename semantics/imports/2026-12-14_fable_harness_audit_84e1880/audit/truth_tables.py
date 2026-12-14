"""LLM-assisted, 2026-12-14. Independent small-domain oracles for fable_harness."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path

from fable_harness.ir import (
    QConsistent,
    QProd,
    QPurposeAR,
    QRule,
    bool_val,
    load_compact_organization,
    make_candidate_account,
    make_qid,
    make_question,
    make_transport,
    parse_expr,
)
from fable_harness.kernel import (
    KernelResourceCaps,
    check_f2_and_tau,
    check_identifiability,
    check_query_fidelity,
    ensure_shared_context,
    validate_static_and_algebra,
    verify_f1_portfolio,
)

# Bit 0 = 00, bit 1 = 01, bit 2 = 10, bit 3 = 11, order x then y.
ROWS = tuple(product([False, True], repeat=2))


def rows(mask):
    return [row for i, row in enumerate(ROWS) if mask & (1 << i)]


def make(mask, knob):
    doc = dict(
        org_id=f"r{mask}",
        ports={"x": "bool", "y": "bool"},
        components={"R": ["x", "y"]},
        relations={"R": {"rows": rows(mask)}},
    )
    if knob:
        doc.update(knobs=[dict(comp_id="K", port_id="x", baseline=[False], edit_id="on", values=[True])])
    return load_compact_organization(doc)


def test_operators(org, knob):
    # All expected values below are plain Python sets and Booleans.
    def expr(s):
        return parse_expr(s, port_sorts=org.ports)

    def idq(mode, fixed=None):
        return make_qid(
            ["x"], "y", mode=mode, obs_value=[fixed] if fixed is not None else None, port_sorts=org.ports
        )

    def ident(rs):
        return all(len({y for x, y in rs if x == v}) <= 1 for v in [False, True])

    return {
        "production": (["y"], lambda rs: {y for x, y in rs}),
        "partition": (
            QProd(
                kind="production",
                target_ports=["y"],
                partition_map=[([bool_val(v)], "both") for v in (False, True)],
            ),
            bool,
        ),
        "id": (idq("identified_bool"), ident),
        "fixed_id": (idq("identified_bool", True), lambda rs: len({y for x, y in rs if x}) == 1),
        "fibre": (idq("fibre", False), lambda rs: {(x, y) for x, y in rs if not x}),
        "features": (idq("feature_set"), set),
        "fixed_features": (idq("feature_set", True), lambda rs: {y for x, y in rs if x}),
        "consistency": (
            QConsistent(kind="consistency", axiom_comps=["K", "R"] if knob else ["R"]),
            bool,
        ),
        **(
            {}
            if knob
            else {
                "rule": (
                    QRule(
                        kind="rule_status",
                        rule_comp="R",
                        state_ports=["x"],
                        status_ports=["y"],
                        query_state=[bool_val(False)],
                    ),
                    lambda rs: {y for x, y in rs if not x},
                ),
                "purpose": (
                    QPurposeAR(
                        kind="purpose_achievement",
                        effect_ports=["y"],
                        action_port="x",
                        context_port="y",
                        action_val=bool_val(True),
                        context_val=bool_val(False),
                        goal_pred=expr("not y"),
                    ),
                    lambda rs: (True, False) in rs,
                ),
            }
        ),
    }


def execute(out, forced=False):
    out.mkdir(exist_ok=True, parents=True)
    mode = "fallback" if forced else "default"
    # The finite engine explicitly declines calls below 100ms. A timeout is inconclusive.
    caps = KernelResourceCaps(per_call_timeout_ms=99 if forced else 3000)
    errors = []
    per = Counter()
    status_counts = Counter()
    with (out / f"boolean-{mode}.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(
            ["knob", "target_mask", "model_mask", "check", "expected", "observed", "agreement"]
        )

        def compare(what, expected, actual, extra=None):
            ok = expected == actual
            writer.writerow([int(knob), d, e, what, expected, actual, int(ok)])
            per[what] += 1
            status_counts[actual] += 1
            if not ok:
                errors.append(
                    dict(
                        knob=knob,
                        d=d,
                        e=e,
                        check=what,
                        expected=expected,
                        observed=actual,
                        detail=extra() if extra else None,
                    )
                )

        for knob in [False, True]:
            orgs = [make(i, knob) for i in range(16)]
            # A single shared Z3 context limits the memory footprint.

            first = validate_static_and_algebra(orgs[0])
            cos = [first] + [ensure_shared_context(first, x)[1] for x in orgs[1:]]
            pairs = [("id", "b0")] + ([("on", "b0")] if knob else [])
            gamma = (["K"] if knob else []) + ["R"]
            ops = test_operators(orgs[0], knob)

            def spaces(mask):
                table = rows(mask)
                return [[r for r in table if r[0] == x] for x in [False, True]] if knob else [table]

            for d, cd in enumerate(cos):
                e = "-"
                for edit, rs in zip(pairs, spaces(d)):
                    for obs in [None, False, True]:
                        selected = [r for r in rs if obs is None or r[0] == obs]
                        want = (
                            "obs_infeasible"
                            if not selected
                            else "ambiguous"
                            if any(len({y for x, y in selected if x == v}) > 1 for v in (True, False))
                            else "identified"
                        )
                        r = check_identifiability(
                            cd,
                            ["x"],
                            "y",
                            edit_id=edit[0],
                            obs_values=[obs] if obs is not None else None,
                        )
                        compare("diagnostic." + edit[0] + "." + str(obs), want, r.status)
                        if r.witness_pair is not None:
                            a, b = [
                                {item.port_id: item.value.value for item in w} for w in r.witness_pair
                            ]
                            valid = (
                                all((t["x"], t["y"]) in selected for t in [a, b])
                                and a["x"] == b["x"]
                                and a["y"] != b["y"]
                            )
                            compare("witness", "valid", "valid" if valid else "invalid")
                for e, ce in enumerate(cos):
                    tr = make_transport(orgs[d], orgs[e])

                    def check(name, expected, call):
                        try:
                            v = call()
                        except Exception as exc:
                            compare(
                                name,
                                "certified" if expected else "refuted",
                                type(exc).__name__,
                                lambda err=exc: str(err),
                            )
                        else:
                            compare(
                                name,
                                "certified" if expected else "refuted",
                                v.status,
                                lambda: v.model_dump(mode="json"),
                            )

                    check("F1", d == e, lambda: verify_f1_portfolio(cd, ce, tr, gamma, pairs, caps=caps))
                    check("F2", d == e, lambda: check_f2_and_tau(cd, ce, tr, gamma, pairs, caps=caps))
                    for name, (q, oracle) in ops.items():
                        question = make_question(name, orgs[d], q, contract_pairs=pairs)
                        cand = make_candidate_account(
                            orgs[e], tr, question, gamma, assembly_background=[]
                        )
                        want = all(oracle(a) == oracle(b) for a, b in zip(spaces(d), spaces(e)))
                        check(
                            "A." + name,
                            want,
                            lambda: check_query_fidelity(cd, ce, question, cand, caps=caps),
                        )
    summary = dict(
        mode=mode,
        checks=sum(per.values()),
        counts=per,
        status_counts=status_counts,
        disagreements=len(errors),
        by_check=Counter(x["check"] for x in errors),
    )
    (out / f"boolean-{mode}.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out / f"differences-{mode}.json").write_text(json.dumps(errors, indent=2) + "\n")
    print(summary)
    return len(errors)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, default=Path("replay"))
    p.add_argument("--fallback", action="store_true")
    args = p.parse_args()
    sys.exit(int(bool(execute(args.out, args.fallback))))
