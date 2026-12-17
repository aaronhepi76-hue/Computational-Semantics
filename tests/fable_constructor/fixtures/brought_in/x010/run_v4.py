"""X010 v4 (session S08): as v3, and Gm's claim is written in the same ports as PM (x0_1 as pA0 - x0_0), so
Gm is word for word the target's redundant component: a test of whether the checker certifies an identity.

X010 v3 (session S08): the target organisation is given one extra, true, redundant component PM at the
locus grain (pA1 * W == M, with x0_1 written as pA0 - x0_0 so it reads pA0), and Gm and Gl are mapped to
it; argument base0 makes the base world have r = 0 (so the contract's base pair does not by itself refute Gh).

X010 v2 (session S08): one-to-one partial component glossary (the checker requires a bijection) and an
optional raised time cap (argument cap=<ms>).

X010 (session S08): how much of the gene-level theory, as stated in X009, can the repository's present
checker rule on, and does it rule as the S07 runner does?

Two loci, haplotypes AB, Ab, aB, ab (index 0..3), diploid, random union, multiplicative survival, recombination
r. Each world is compiled against a base world (r = 1/4, A neutral, B favoured): parameters that differ
become knobs (edits), the rest constants, as X008's compile_down did for one locus. The target organisation
runs k generations of the true dynamics (unrolled: one relation per haplotype per generation). Three
candidate accounts, each a model organisation:

  Gm  bookkeeping: pA(t+1) from A's marginal survival over the actual genotype state (k = 1 only; for k > 1
      it needs the true state, so it is the target itself)
  Gl  locus grain: pA alone, pA(t+1) from A's own survival at pA(t)
  Gh  haplotype grain: haplotypes as alleles of one locus, no recombination

Query: production of pA(k). Verdicts from fable_harness.kernel.check_account, mode strengthened_v1. The
same predictions are computed exactly (fractions) by a runner here, to compare.

Writes output.json and record.jsonl (append-only) beside this file.
"""
from __future__ import annotations

import json
import os
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
NA = [1, 1, 0, 0]
NB = [1, 0, 1, 0]


def hap(a, b):
    return [[3, 2], [1, 0]][a][b]  # a,b in {0,1}: (0,0)->ab=3, (0,1)->aB=2, (1,0)->Ab=1, (1,1)->AB=0


# ---------------------------------------------------------------- exact runner (my own, for comparison)

def step_exact(x, wA, wB, r):
    nxt = [F(0)] * 4
    wbar = F(0)
    margA = F(0)
    for i in range(4):
        for j in range(4):
            g = x[i] * x[j] * wA[NA[i] + NA[j]] * wB[NB[i] + NB[j]]
            wbar += g
            margA += g * F(NA[i] + NA[j], 2)
            for kk, p in ((i, (1 - r) / 2), (j, (1 - r) / 2), (hap(NA[i], NB[j]), r / 2), (hap(NA[j], NB[i]), r / 2)):
                nxt[kk] += g * p
    return [v / wbar for v in nxt], margA / wbar


def gl_exact(p, wA):
    q = 1 - p
    return (p * p * wA[2] + p * q * wA[1]) / (p * p * wA[2] + 2 * p * q * wA[1] + q * q * wA[0])


def runner_predictions(world, k):
    x = list(world["start"])
    p = x[0] + x[1]
    xh = list(x)
    gm = None
    for t in range(k):
        nx, m = step_exact(x, world["wA"], world["wB"], world["r"])
        if t == 0:
            gm = m
        x = nx
        p = gl_exact(p, world["wA"])
        xh, _ = step_exact(xh, world["wA"], world["wB"], F(0))
    true = x[0] + x[1]
    return {"true": true, "Gm": gm if k == 1 else None, "Gl": p, "Gh": xh[0] + xh[1]}


# ---------------------------------------------------------------- compile to the checker's compact format

def s(v: F) -> str:
    return f"({v.numerator}/{v.denominator})" if v.denominator != 1 else f"({v.numerator})"


def build_spec(world, base, account, k):
    params = {"r": (base["r"], world["r"]), "sA1": (base["wA"][1], world["wA"][1]),
              "sA2": (base["wA"][2], world["wA"][2])}
    knobbed = {n: v for n, v in params.items() if v[0] != v[1]}

    def par(x, n, reads=True):
        if n == "r" and not reads:
            return "(0)"
        return x(n) if n in knobbed else s(params[n][1])

    def wa(x, c):
        return "(1)" if c == 0 else par(x, "sA1" if c == 1 else "sA2")

    def wb(c):
        return s(world["wB"][c])

    def hap_step(x, t, reads_r):
        """Relations for x(t+1) from x(t), haplotype-level. reads_r False: no recombination."""
        X = lambda h: x(f"x{t}_{h}")
        Y = lambda h: x(f"x{t+1}_{h}")
        r = par(x, "r", reads_r)
        terms_w = []
        contrib = {h: [] for h in range(4)}
        for i in range(4):
            for j in range(4):
                g = f"{X(i)}*{X(j)}*{wa(x, NA[i]+NA[j])}*{wb(NB[i]+NB[j])}"
                terms_w.append(g)
                for kk, coef in ((i, f"(1-{r})/2"), (j, f"(1-{r})/2"),
                                 (hap(NA[i], NB[j]), f"{r}/2"), (hap(NA[j], NB[i]), f"{r}/2")):
                    contrib[kk].append(f"{g}*{coef}")
        wbar = " + ".join(terms_w)
        return {f"G{t}_{h}": f"{Y(h)} * ({wbar}) == " + " + ".join(contrib[h]) for h in range(4)}

    def org(prefix, kind):
        x = (lambda n: n) if prefix == "" else (lambda n: prefix + n)
        ports, rel = {}, {}
        for n in knobbed:
            ports[x(n)] = "real"
        for t in range(k + 1):
            ports[x(f"pA{t}")] = "real"
        if kind in ("true", "Gh", "Gm"):
            T = k if kind != "Gm" else 0
            for t in range(T + 1):
                for h in range(4):
                    ports[x(f"x{t}_{h}")] = "real"
            for h in range(4):
                rel[f"{prefix}I_{h}"] = f"{x(f'x0_{h}')} == {s(world['start'][h])}"
            for t in range(T):
                rel.update({f"{prefix}{key}": v for key, v in hap_step(x, t, kind == "true").items()})
            for t in range(T + 1):
                rel[f"{prefix}P{t}"] = f"{x(f'pA{t}')} == {x(f'x{t}_0')} + {x(f'x{t}_1')}"
            if kind == "Gm":
                X = lambda h: f"({x('pA0')} - {x('x0_0')})" if h == 1 else x(f"x0_{h}")
                w_terms, m_terms = [], []
                for i in range(4):
                    for j in range(4):
                        g = f"{X(i)}*{X(j)}*{wa(x, NA[i]+NA[j])}*{wb(NB[i]+NB[j])}"
                        w_terms.append(g)
                        m_terms.append(f"{g}*({NA[i]+NA[j]}/2)")
                rel[f"{prefix}M"] = f"{x('pA1')} * ({' + '.join(w_terms)}) == " + " + ".join(m_terms)
        elif kind == "Gl":
            rel[f"{prefix}I"] = f"{x('pA0')} == {s(world['start'][0] + world['start'][1])}"
            for t in range(k):
                P = x(f"pA{t}")
                num = f"{P}*{P}*{wa(x,2)} + {P}*(1-{P})*{wa(x,1)}"
                den = f"{P}*{P}*{wa(x,2)} + 2*{P}*(1-{P})*{wa(x,1)} + (1-{P})*(1-{P})"
                rel[f"{prefix}L{t}"] = f"{x(f'pA{t+1}')} * ({den}) == {num}"
        if kind == "true" and EXTRA:
            def X0(h):
                return f"({x('pA0')} - {x('x0_0')})" if h == 1 else x(f"x0_{h}")
            w_terms, m_terms = [], []
            for i in range(4):
                for j in range(4):
                    g = f"{X0(i)}*{X0(j)}*{wa(x, NA[i]+NA[j])}*{wb(NB[i]+NB[j])}"
                    w_terms.append(g)
                    m_terms.append(f"{g}*({NA[i]+NA[j]}/2)")
            rel["PM"] = f"{x('pA1')} * ({' + '.join(w_terms)}) == " + " + ".join(m_terms)
        knobs = [{"comp_id": f"K{prefix}{n}", "port_id": x(n), "edit_id": x(f"edit_{n}"),
                  "values": [str(v)], "baseline": [str(b0)]} for n, (b0, v) in knobbed.items()]
        return {"org_id": f"ORG_{prefix or 'W'}", "ports": ports, "knobs": knobs, "relations": rel}, list(ports)

    target, tports = org("", "true")
    prefix = f"{account}_"
    model, mports = org(prefix, account)
    contract = ["id"] + [f"edit_{n}" for n in knobbed]
    port_gl = {n: prefix + n for n in tports if prefix + n in mports}
    comp_gl = {f"K{n}": f"K{prefix}{n}" for n in knobbed}
    # anchors, one to one (the checker refuses a many-to-one glossary): each model component is mapped from
    # one target component; target components with no counterpart in the account are left unmapped
    if account == "Gh":
        for h in range(4):
            comp_gl[f"I_{h}"] = f"{prefix}I_{h}"
        for t in range(k):
            for h in range(4):
                comp_gl[f"G{t}_{h}"] = f"{prefix}G{t}_{h}"
        for t in range(k + 1):
            comp_gl[f"P{t}"] = f"{prefix}P{t}"
    elif account == "Gm":
        for h in range(4):
            comp_gl[f"I_{h}"] = f"{prefix}I_{h}"
        comp_gl["P0"] = f"{prefix}P0"
        comp_gl["PM"] = f"{prefix}M"
    else:  # Gl
        comp_gl["P0"] = f"{prefix}I"
        comp_gl["PM"] = f"{prefix}L0"
    spec = {
        "target_org": target,
        "question": {"question_id": f"q_{world['id']}_{k}", "cfs_semantics_mode": "strengthened_v1",
                     "query": {"kind": "production", "target_ports": [f"pA{k}"]},
                     "contract_pairs": contract, "auto_exclude_other_edits": True},
        "candidate": {
            "candidate_id": f"cand_{account}", "cfs_semantics_mode": "strengthened_v1",
            "model_org": model,
            "transport": {"glossary": {
                "port_glossary": port_gl,
                "comp_glossary": comp_gl,
                "edit_glossary": {"id": "id", **{f"edit_{n}": f"{prefix}edit_{n}" for n in knobbed}},
            }},
            "active_gamma": list(model["relations"]) + [f"K{prefix}{n}" for n in knobbed],
        },
    }
    return spec, knobbed


CAP = None
EXTRA = True
BASE0 = False


def check(world, base, account, k):
    from fable_harness.ir import load_compact_spec
    from fable_harness.kernel import check_account
    from fable_harness.kernel.f1_portfolio import KernelResourceCaps
    spec, knobbed = build_spec(world, base, account, k)
    if not knobbed:
        return {"status": "not compiled", "why": "world equals the base: no edit to ask about"}
    t0 = time.time()
    try:
        b = load_compact_spec(spec)
        caps = KernelResourceCaps(per_call_timeout_ms=CAP, per_loop_timeout_ms=2 * CAP) if CAP else None
        v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices, caps=caps)
        out = {"status": v.status, "seconds": round(time.time() - t0, 2)}
        if v.counterexample is not None:
            out["counterexample"] = json.loads(v.counterexample.model_dump_json())
        if v.unsettled_reasons:
            out["unsettled_reasons"] = v.unsettled_reasons[:3]
        return out
    except Exception as e:  # recorded, not hidden
        return {"status": "error", "error": f"{type(e).__name__}: {e}"[:600], "seconds": round(time.time() - t0, 2)}


def worlds():
    neutral = [F(1), F(1), F(1)]
    good_B = [F(1), F(6, 5), F(36, 25)]
    bad_A = [F(1), F(19, 20), F(361, 400)]
    base = {"id": "base", "start": [F(1, 20), F(9, 20), F(1, 20), F(9, 20)], "wA": neutral, "wB": good_B, "r": F(1, 4)}
    ws = [{"id": "E0 r=1/10", "start": base["start"], "wA": neutral, "wB": good_B, "r": F(1, 10)}]
    for r in (F(0), F(1, 100), F(1, 10), F(1, 2)):
        ws.append({"id": f"L r={r}", "start": [F(1, 10), F(0), F(0), F(9, 10)], "wA": neutral, "wB": good_B, "r": r})
    for r in (F(0), F(1, 100), F(1, 10), F(1, 2)):
        ws.append({"id": f"H r={r}", "start": [F(1, 20), F(0), F(0), F(19, 20)], "wA": bad_A, "wB": good_B, "r": r})
    ws.append({"id": "N r=1/10", "start": [F(1, 10), F(0), F(0), F(9, 10)], "wA": neutral, "wB": neutral, "r": F(1, 10)})
    return base, ws


def main():
    sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..", "src")))
    global CAP, BASE0
    args = sys.argv[1:]
    for a in list(args):
        if a == "base0":
            BASE0 = True; args.remove(a); continue
        if a.startswith("cap="):
            CAP = int(a[4:]); args.remove(a)
    ks = [int(a) for a in args] or [1]
    base, ws = worlds()
    if BASE0:
        base = dict(base, r=F(0))
    out = []
    rec = open(os.path.join(HERE, "record.jsonl"), "a", encoding="utf-8")
    for k in ks:
        for w in ws:
            pred = runner_predictions(w, k)
            row = {"world": w["id"], "k": k, "true_pA": float(pred["true"]), "accounts": {}}
            for acc in ["Gm"]:
                runner_holds = pred[acc] == pred["true"]
                v = check(w, base, acc, k)
                row["accounts"][acc] = {"runner": "holds" if runner_holds else "fails",
                                        "runner_error": float(abs(pred[acc] - pred["true"])), "checker": v}
                print(w["id"], k, acc, row["accounts"][acc]["runner"], v["status"], v.get("seconds"), flush=True)
            out.append(row)
            rec.write(json.dumps({"session": "S08", "experiment": "X010 v4", "base_r0": BASE0, "cap_ms": CAP, **row}, default=str) + "\n")
            rec.flush()
    name = f"output_v4{'_base0' if BASE0 else ''}_k{'_'.join(map(str, ks))}_cap{CAP or 'default'}.json"
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, default=str)


if __name__ == "__main__":
    main()
