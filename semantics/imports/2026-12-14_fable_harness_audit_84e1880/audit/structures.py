"""LLM-assisted, 2026-12-14. Exhaustive ablation and truth-preserving edits."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from itertools import combinations, product
from pathlib import Path

import htv_fable_check as htv
from fable_harness.ir import load_compact_spec
from fable_harness.kernel import check_account, check_query_fidelity, eval_noncircular
from make_cases import ROOT, canned


def subsets(items):
    for i in range(len(items) + 1):
        yield from map(frozenset, combinations(items, i))


def minimal(groups):
    ordered = sorted(groups, key=lambda s: (len(s), sorted(s)))
    ms = []
    for s in ordered:
        if not any(t <= s for t in ms):
            ms.append(s)
    return [sorted(t) for t in ms]


def routes(k, out):
    spec = json.loads((ROOT / "cases" / (k + ".json")).read_text())
    b = load_compact_spec(spec)
    c = b.candidate
    g = frozenset(c.active_gamma)
    t = spec["target_org"]
    ports = sorted(t["ports"])
    # No formula parser or SMT library in this oracle. These fixtures contain
    # only two-position Boolean equalities, including one deliberate identity.
    edges = {}
    for cid, formula in t["relations"].items():
        a, op, v = formula.split()
        assert op == "==" and a in ports and v in ports
        edges[cid] = (a, v)
    assert g == set(edges) | {"K_sw"} and len(t["knobs"]) == 1
    assert t["knobs"][0]["baseline"] == [False] and t["knobs"][0]["values"] == [True]

    def answers(keep, value):
        possible = set()
        for bits in product([False, True], repeat=len(ports)):
            state = dict(zip(ports, bits))
            if "K_sw" in keep and state["sw"] != value:
                continue
            if all(state[a] == state[b] for name, (a, b) in edges.items() if name in keep):
                possible.add(int(state["lamp"]))
        return "".join(map(str, sorted(possible)))

    passed = set()
    passes_kernel = set()
    full_passed = set()
    rows = []
    for keep in subsets(sorted(g)):
        left, right = answers(keep, False), answers(keep, True)
        a_ok = (left, right) == ("0", "1")
        if a_ok:
            passed.add(keep)
        dropped = g - keep
        er = htv._relax_components(c.model_org, set(dropped))
        cr = c.model_copy(update={"model_org": er})
        a = check_query_fidelity(b.target_org, er, b.question, cr, indices=b.indices).status
        nc, acc = "no active parts", "no active parts"
        if keep:
            ep, cp = htv._prune_components(c.model_org, c, set(dropped))
            nc = eval_noncircular(b.target_org, ep, b.question, cp, indices=b.indices).status
            acc = check_account(b.target_org, ep, b.question, cp, indices=b.indices).status
        if a == nc == "certified":
            passes_kernel.add(keep)
        if acc == "certified":
            full_passed.add(keep)
        rows.append([" ".join(sorted(keep)), " ".join(sorted(dropped)), left, right, a_ok, a, nc, acc])
    with (out / (k + "-subsets.csv")).open("w", newline="") as stream:
        w = csv.writer(stream)
        w.writerow(
            [
                "kept",
                "dropped",
                "baseline_lamp_set",
                "toggle_lamp_set",
                "oracle_fidelity",
                "relaxed_A",
                "pruned_NC",
                "pruned_Account",
            ]
        )
        w.writerows(rows)
    marks = htv.evaluate_spec(spec)["component_marks"]
    supports = minimal(passed)
    used = set().union(*supports)
    all_keeps = set(subsets(sorted(g)))
    return dict(
        subsets=len(rows),
        oracle_success_count=len(passed),
        minimal_oracle_supports=supports,
        minimal_A_NC_supports=minimal(passes_kernel),
        minimal_full_account_supports=minimal(full_passed),
        minimal_oracle_cut_sets=minimal([g - s for s in all_keeps - passed]),
        A_NC_vs_oracle_differences=len(passed ^ passes_kernel),
        full_account_vs_oracle_differences=len(passed ^ full_passed),
        reported_idle_but_in_minimal_support=sorted(x for x in used if marks[x]["mark"] == "idle"),
        reported_as_backup_but_in_no_minimal_support=sorted(
            x for x in g - used if marks[x]["mark"] == "two_routes"
        ),
        impossible_arity=sorted(x for x in g if marks[x].get("route_arity", 2) < 2),
    )


def clamp_sweep(out):
    # The semantic oracle is a Cartesian product of two singleton relations.
    # Reversing the coin's value cannot change the independently preset answer.
    results = []
    for xv, yv, gap, encoding in product(
        [False, True],
        [False, True],
        ["disconnected", "pad_answer", "pad_coin", "always_true_bridge", "wider_footprint", "true_wire"],
        ["formula", "rows"],
    ):
        s = canned()
        org = s["target_org"]
        rel = org["relations"] = {}
        comps = org["components"] = {}

        def add(cid, inputs, expression, fn):
            if encoding == "formula":
                rel[cid] = expression
            else:
                rel[cid] = {
                    "rows": [
                        list(args) for args in product([False, True], repeat=len(inputs)) if fn(*args)
                    ]
                }
            comps[cid.split("@")[0]] = list(inputs)

        for flip, suffix in [(False, ""), (True, "@flip")]:
            x, y = xv ^ flip, yv ^ flip
            xp, yp = ("x" if x else "not x"), ("y" if y else "not y")
            if gap == "pad_coin":
                add("Coin" + suffix, ["x", "y"], xp + " and (y or not y)", lambda a, b: a == x)
            else:
                add("Coin" + suffix, ["x"], xp, lambda a: a == x)
            if gap in ("pad_answer", "wider_footprint"):
                expr = yp + " and (x or not x)" if gap == "pad_answer" else yp
                add("Answer" + suffix, ["x", "y"], expr, lambda a, b: b == y)
            else:
                add("Answer" + suffix, ["y"], yp, lambda a: a == y)
        if gap == "always_true_bridge":
            add("Bridge", ["x", "y"], "x == x and y == y", lambda a, b: True)
        if gap == "true_wire":
            add(
                "Bridge",
                ["x", "y"],
                "x == y" if xv == yv else "x != y",
                lambda a, b: (a == b) == (xv == yv),
            )
        # Serialize every variant for independent replay.
        name = f"{encoding}-{int(xv)}{int(yv)}-{gap}"
        (out / "clamps" / (name + ".json")).write_text(json.dumps(s, indent=2) + "\n")
        o = htv.evaluate_spec(s)
        results.append(
            dict(
                case=name,
                layout=gap,
                encoding=encoding,
                true_wire=gap == "true_wire",
                status=o["account_status"],
                warning=bool(o["warnings"]),
                answer_mark=o["component_marks"]["Answer"]["mark"],
            )
        )
    with (out / "clamps.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=results[0])
        w.writeheader()
        w.writerows(results)
    return dict(
        runs=len(results),
        counts={
            g: dict(Counter(r["status"] for r in results if r["layout"] == g))
            for g in sorted({r["layout"] for r in results})
        },
        certified_presets_without_wire=sum(
            not r["true_wire"] and r["status"] == "certified" for r in results
        ),
        certified_presets_without_wire_or_warning=sum(
            not r["true_wire"] and not r["warning"] and r["status"] == "certified" for r in results
        ),
    )


def execute(out):
    (out / "clamps").mkdir(exist_ok=True, parents=True)
    result = {"clamps": clamp_sweep(out), "routes": {}}
    for k in ["C12", "F08", "F09", "F10"]:
        result["routes"][k] = routes(k, out)
        print(k, result["routes"][k], flush=True)
    print(result["clamps"])
    (out / "structures.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, default=ROOT / "replay")
    execute(p.parse_args().out)
