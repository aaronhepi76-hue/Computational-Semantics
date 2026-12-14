"""LLM-assisted, 2026-12-14. Cross-check public APIs and retain concrete evidence."""

import argparse
import json
import sys
from collections import Counter
from copy import deepcopy
from fractions import Fraction
from itertools import product
from pathlib import Path

from fable_harness.ir import (
    compute_ir_handle,
    load_compact_organization,
    load_compact_spec,
    make_candidate_account,
    make_question,
    make_transport,
)
from fable_harness.kernel import (
    KernelResourceCaps,
    check_account,
    check_boundary_baseline_closure,
    check_f2_and_tau,
    check_identifiability,
    check_query_fidelity,
    compute_qrange,
    eval_nonvacuous,
    extract_minimal_unsat_core,
    validate_static_and_algebra,
    verify_f1_portfolio,
)
from make_cases import ROOT, faulty, lamp


def load(name):
    return json.loads((ROOT / "cases" / (name + ".json")).read_text())


def attempt(fn):
    try:
        return fn()
    except Exception as exc:
        return {"error": type(exc).__name__, "message": str(exc)}


def execute(out, strict=False):
    out.mkdir(exist_ok=True, parents=True)
    records = {}

    def record(k, kind, title, reason, site, match, obs):
        records[k] = dict(
            kind=kind, title=title, reason=reason, source=site, match=bool(match), evidence=obs
        )
        print(k, "confirmed" if match else "changed", title)

    def cross(k, match, obs):
        records[k] = dict(kind="cross-check", match=bool(match), evidence=obs)
        print(k, "confirmed" if match else "changed")

    def acc(b):
        return check_account(
            b.target_org,
            b.candidate.model_org,
            b.question,
            b.candidate,
            ledger=b.ledger,
            new_ledger_entry=b.new_ledger_entry,
            indices=b.indices,
        )

    def dumped(x):
        return x.model_dump(mode="json")

    # A mismatched call can put the target into the separately supplied model slot.
    b = load_compact_spec(faulty())
    c, d, q = b.candidate, b.target_org, b.question
    proper = acc(b)
    swapped = check_account(d, d, q, c)
    record(
        "A01",
        "finding",
        "A certificate can refer to a different model",
        "The same candidate embeds an inverted bulb. Passing the target as the separate model argument reverses the verdict. The kernel never checks that both model inputs agree.",
        "kernel/f2_a_nc_nv.py, check_account",
        proper.status == "refuted" and swapped.status == "certified",
        dict(
            input_case="C05",
            embedded=compute_ir_handle("org", c.model_org),
            separate=compute_ir_handle("org", d),
            proper=dumped(proper),
            swapped=dumped(swapped),
        ),
    )
    # A single list accepts two different queries under one ID.
    q1 = make_question("mid", d, ["mid"]).query
    qr = compute_qrange(
        d, c.model_org, c.transport, c.active_gamma, q.contract_pairs, [("same", q1), ("same", q.query)]
    )
    record(
        "A02",
        "finding",
        "One query ID is both passing and failing",
        "The first query asks about mid and passes. A failing lamp query overwrites the dictionary entry but leaves the same ID on the passing list.",
        "kernel/f2_a_nc_nv.py, compute_qrange",
        "same" in qr.qrange_ids and not qr.entries["same"].passes_a,
        dict(
            input_case="C05",
            queries=[dumped(q1), dumped(q.query)],
            passing=qr.qrange_ids,
            stored_pass=qr.entries["same"].passes_a,
            stored_verdict=dumped(qr.entries["same"].verdict),
        ),
    )

    cores = {}
    for p in ("ordinary", "__mus_0_A"):
        doc = dict(ports={p: "bool"}, components={"A": [p]}, relations={"A": {"rows": [[False]]}})
        org = load_compact_organization(doc)
        co = validate_static_and_algebra(org)
        cores[p] = dict(
            input=doc,
            core=extract_minimal_unsat_core(co, "id", "b0", ["A"]),
            feasible=check_identifiability(co, [p], p, obs_values=[False]).obs_feasible,
        )
    record(
        "A03",
        "finding",
        "A satisfiable law is reported as an unsatisfiable core",
        "The single permitted row sets the port to false. A solver tracking variable with the same name forces it true. A name change alone turns an empty core into [A].",
        "kernel/algebra_checks.py, extract_minimal_unsat_core",
        cores["ordinary"]["core"] == []
        and cores["__mus_0_A"]["core"] == ["A"]
        and all(x["feasible"] for x in cores.values()),
        cores,
    )

    b = load_compact_spec(load("C15"))
    before = acc(b).status
    old = b.ledger.entries[0]
    old.contract_pairs.remove(("old", "b0"))
    after = acc(b).status
    record(
        "A04",
        "finding",
        "Reading the append-only ledger exposes mutable history",
        "Removing one pair through the entries property changes the stored past without an append. The same post-failure claim changes from refuted to certified.",
        "ir/primitives.py, ScopeAndNormalLedger.entries",
        before == "refuted" and after == "certified",
        dict(input_case="C15", before=before, after=after, stored_after=dumped(b.ledger.entries[0])),
    )
    d = load_compact_spec(lamp()).target_org
    co = validate_static_and_algebra(d)

    def observe(x):
        return check_identifiability(x, ["lamp"], "sw", obs_values=[True]).status

    first = observe(co)
    d.relations[:] = load_compact_spec(faulty()).candidate.model_org.relations
    cached = observe(co)
    fresh = observe(d)
    record(
        "A05",
        "limit",
        "Compiled results go stale after in-place edits",
        "The compiled object still points to the changed organization but retains old component laws. Recompile after mutation. This test deliberately modifies a live object.",
        "kernel/z3_compiler.py, CompiledOrg.__init__",
        first == cached == "obs_infeasible" and fresh == "identified",
        dict(before=first, cached=cached, fresh=fresh, same_object=co.org is d, changed=dumped(d)),
    )

    typed = {}
    for kind in ("identification", "rule_status"):
        s = lamp()
        raw = (
            {"kind": kind, "obs_ports": ["lamp"], "feature": "sw", "obs_values": [True, False]}
            if kind == "identification"
            else {
                "kind": kind,
                "rule_comp": "Bulb",
                "state_ports": ["mid"],
                "status_ports": ["lamp"],
                "query_state": [True, False],
            }
        )
        s["question"]["query"] = raw
        typed[kind] = dict(raw=raw, normalized=dumped(load_compact_spec(s).question.query))
    record(
        "A06",
        "finding",
        "Extra observation and rule-state coordinates vanish",
        "One port is given two Boolean values. The compact loader silently discards the second value in both query families. Compare the production partition case F28.",
        "ir/formula_parser.py, _normalize_query",
        len(typed["identification"]["normalized"]["obs_value"])
        == len(typed["rule_status"]["normalized"]["query_state"])
        == 1,
        typed,
    )

    d = load_compact_spec(lamp()).target_org
    results = {
        x: attempt(lambda: check_identifiability(d, ["lamp"], x).status)
        for x in ("sw", " sw ", "(sw)", "true", "(true)")
    }
    record(
        "A07",
        "finding",
        "Equivalent feature strings take inconsistent parsing paths",
        "A bare feature surrounded by spaces and an unparenthesized Boolean constant are both treated as unknown ports. Parentheses are enough to make the same expressions work.",
        "kernel/f2_a_nc_nv.py, check_identifiability",
        results["sw"] == results["(sw)"] == results["(true)"] == "identified"
        and all(isinstance(results[s], dict) for s in (" sw ", "true")),
        results,
    )

    nochange = {}
    for typ in ("noop", "identical"):
        s = lamp()
        if typ == "noop":
            s["target_org"].pop("knobs")
            s["target_org"]["edits"] = ["change"]
        else:
            s["target_org"]["knobs"][0]["values"] = [False]
        b = load_compact_spec(s)
        nochange[typ] = dict(
            input=s,
            standalone=eval_nonvacuous(b.target_org, None, b.question).status,
            with_candidate=eval_nonvacuous(
                b.target_org, b.candidate.model_org, b.question, b.candidate
            ).status,
            account=acc(b).status,
        )
    record(
        "A08",
        "limit",
        "Non-vacuity by itself can accept a no-change test",
        "Standalone non-vacuity accepts a named no-op. With a candidate it accepts a port set back to the baseline. The full account rejects both, so this is a limit of the individual check.",
        "kernel/f2_a_nc_nv.py, eval_nonvacuous",
        all(e["standalone"] == "certified" and e["account"] == "refuted" for e in nochange.values())
        and nochange["identical"]["with_candidate"] == "certified",
        nochange,
    )

    b = load_compact_spec(faulty())
    c = b.candidate
    empty = {}
    for g, p, key in [(c.active_gamma, [], "no_pairs"), ([], b.question.contract_pairs, "no_parts")]:
        for f in (verify_f1_portfolio, check_f2_and_tau):
            empty[key + "_" + f.__name__] = f(b.target_org, c.model_org, c.transport, g, p).status
    record(
        "A09",
        "limit",
        "Empty scopes at lower-level APIs",
        "Some universally quantified subchecks return certified on an empty scope. They are insufficient by themselves to attest to an account. F11 and F12 expose this in the optional dual check.",
        "kernel/f1_portfolio.py and kernel/f2_a_nc_nv.py",
        sum(x == "certified" for x in empty.values()) == 3,
        empty,
    )

    # Partial-order names, variables and constants can be legal in one layer and reserved in another.
    reserved = {}
    for name in ("v", "true"):
        doc = dict(
            ports={name: "bool", "o": "bool"},
            components={"Set": [name]},
            relations={"Set": name + " == true"},
        )
        d = load_compact_organization(doc)
        reserved[name] = dict(
            input=doc,
            free=sorted(d.relations[0].spec.expr.free_vars()),
            feature_status=check_identifiability(d, ["o"], name).status,
        )
    record(
        "A10",
        "limit",
        "A port named true is interpreted as a literal",
        "The IR permits this port name while the compact formula treats it as a keyword. The resulting formula constrains no variable.",
        "ir/formula_parser.py, parse_primary",
        reserved["true"]["feature_status"] == "ambiguous"
        and reserved["v"]["feature_status"] == "identified",
        reserved,
    )

    # Agreement of a public diagnostic with the actual named coordinates.
    res = {}
    for h in ("hidden", "x\x00free"):
        doc = dict(
            ports={"x": "bool", h: "bool"},
            components={"R": ["x", h]},
            relations={"R": {"rows": list(product((False, True), repeat=2))}},
        )
        mod = deepcopy(doc)
        mod["relations"]["R"]["rows"] = [(False, False), (True, True)]
        d, e = map(load_compact_organization, (doc, mod))
        t = make_transport(d, e)
        q = make_question("q", d, ["x", h])
        c = make_candidate_account(e, t, q, ["R"])
        co = validate_static_and_algebra(d)
        entry = dict(
            target=doc,
            model=mod,
            solver_names={k: str(v[0]) for k, v in co.port_vars.items()},
            diagnostic=check_identifiability(d, ["x"], h).status,
        )
        for limit in (3000, 99):
            caps = KernelResourceCaps(per_call_timeout_ms=limit)
            entry[str(limit)] = [
                verify_f1_portfolio(d, e, t, ["R"], q.contract_pairs, caps=caps).status,
                check_f2_and_tau(d, e, t, ["R"], q.contract_pairs, caps=caps).status,
                check_query_fidelity(d, e, q, c, caps=caps).status,
            ]
        res[h] = entry
    cross(
        "F06",
        res["hidden"]["99"] == res["hidden"]["3000"] == res["x\x00free"]["3000"] == ["refuted"] * 3
        and res["x\x00free"]["99"] == ["certified"] * 3,
        res,
    )

    b = load_compact_spec(load("F07"))
    r = check_identifiability(b.target_org, ["lamp"], "x")
    approx = [Fraction(v.value.num, v.value.den) for w in r.witness_pair for v in w if v.port_id == "x"]
    cross(
        "F07",
        len(approx) == 2 and all(x * x != 2 for x in approx),
        dict(
            status=r.status,
            values=list(map(str, approx)),
            exact_residuals=list(map(str, [x * x - 2 for x in approx])),
        ),
    )

    b = load_compact_spec(load("F13"))
    closure = attempt(
        lambda: check_boundary_baseline_closure(
            validate_static_and_algebra(b.target_org), b.question.contract_pairs, "strengthened_v1"
        )
    )
    verdict = acc(b).status
    cross(
        "F13",
        isinstance(closure, dict)
        and closure["error"] == "BoundaryBaselineClosureError"
        and verdict == "certified",
        dict(closure=closure, account=verdict),
    )

    for k in ("C15", "C16", "F14", "F15", "F16", "F17", "F18"):
        b = load_compact_spec(load(k))
        v = acc(b)
        snap = b.ledger.evaluate_append(b.new_ledger_entry)
        actual = attempt(lambda: b.ledger.append(b.new_ledger_entry))
        obs = dict(
            verdict=v.status,
            claimed_id=v.indices.contract_id,
            ledger_id=b.new_ledger_entry.indices.contract_id,
            actual_pairs=b.question.contract_pairs,
            ledger_pairs=b.new_ledger_entry.contract_pairs,
            preview=snap,
            append=actual,
        )
        cross(
            k,
            (v.status == ("refuted" if k == "C15" else "certified"))
            and (isinstance(actual, dict) == (k in {"C15", "F17", "F18"})),
            obs,
        )

    for k in ("F24", "F25"):
        s = load(k)
        formula = s["target_org"]["relations"]["Bulb"]
        t = deepcopy(s)
        t["target_org"]["relations"]["Bulb"] = formula.replace("**0", "")
        neg = attempt(lambda: acc(load_compact_spec(t)).status)
        cross(
            k,
            acc(load_compact_spec(s)).status == "certified" and isinstance(neg, dict),
            dict(original=formula, without_exponent=neg),
        )

    for k in ("F26", "F27", "F28", "F30", "L04", "F19", "F22"):
        s = load(k)
        b = load_compact_spec(s)
        normal = {n: dumped(getattr(b, n)) for n in ("target_org", "question", "candidate", "indices")}
        cross(k, acc(b).status == "certified", normal)

    s = load("F29")
    v1 = acc(load_compact_spec(s)).status
    rows = s["question"]["query"]["partition_map"]
    rows[0], rows[1] = rows[1], rows[0]
    v2 = acc(load_compact_spec(s)).status
    cross("F29", v1 == "certified" and v2 == "refuted", dict(original=v1, swapped=v2, swapped_rows=rows))
    # Keep the API independent of the solver for the two end-to-end answer checks.
    for k in ("C20", "F38"):
        s = load(k)

        def possible(org):
            # The lamp follows sw via two equalities. Read the supplied rows of R directly.
            assert org["relations"]["Relay"] == "mid == sw" and org["relations"]["Bulb"] == "lamp == mid"
            knob = org["knobs"][0]
            assert knob["baseline"] == [False] and knob["values"] == [True]
            return {
                e: sorted({h for lamp_value, h in org["relations"]["R"]["rows"] if lamp_value == x})
                for e, x in (("id", False), ("toggle", True))
            }

        target = possible(s["target_org"])
        model = possible(s["candidate"]["model_org"])
        b = load_compact_spec(s)
        v = acc(b)
        a = check_query_fidelity(b.target_org, b.candidate.model_org, b.question, b.candidate)
        cross(
            k,
            all(target[e] != model[e] for e in target)
            and v.status == a.status == ("certified" if k == "F38" else "refuted"),
            dict(
                target_answers=target,
                model_answers=model,
                queried_port=s["question"]["query"],
                account=dumped(v),
                query_verdict=dumped(a),
            ),
        )
    for k in ("C21", "F39"):
        text = (ROOT / "cases" / (k + ".json")).read_text()
        exact = json.loads(text, parse_float=str)

        def delta(s):
            return Fraction(str(s["target_org"]["knobs"][0]["values"][0])) - Fraction(
                str(s["candidate"]["model_org"]["knobs"][0]["values"][0])
            )

        original = delta(exact)
        binary = delta(load(k))
        actual = acc(load_compact_spec(load(k))).status
        exact_v = acc(load_compact_spec(exact)).status
        cross(
            k,
            original == Fraction(1, 10**16)
            and exact_v == "refuted"
            and actual == ("certified" if k == "F39" else "refuted"),
            dict(
                exact_difference=str(original),
                difference_after_json_loads=str(binary),
                default=actual,
                parse_float_as_text=exact_v,
            ),
        )
    (out / "api.json").write_text(json.dumps(records, indent=2) + "\n")
    print(Counter(r["kind"] for r in records.values()))
    return int(any(not r["match"] or (strict and r["kind"] == "finding") for r in records.values()))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, default=ROOT / "replay")
    p.add_argument("--strict", action="store_true")
    a = p.parse_args()
    sys.exit(execute(a.out, a.strict))
