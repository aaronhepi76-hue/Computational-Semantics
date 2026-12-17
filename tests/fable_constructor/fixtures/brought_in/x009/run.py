"""X009 (session S07): does the grain at which the gene-level claim is stated give it content that can fail
in a copying world?

Two loci A/a, B/b; haplotypes AB, Ab, aB, ab; diploid; random union of gametes; survival multiplicative
over loci; survivors make gametes with recombination fraction r. Three statements of the gene-level claim
are checked generation by generation against the run:

  Gm  bookkeeping: A's next frequency from A's marginal survival over the actual genotype state
  Gl  locus grain: A's next frequency from wA alone at the current p_A, as if A were the only locus
  Gh  haplotype grain: each haplotype's next frequency as an allele of one locus (genotype survival w),
      no recombination

Writes output.json and record.jsonl (append-only) beside this file. Plain floats; tolerance 1e-9.
"""
from __future__ import annotations

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
HAP = ["AB", "Ab", "aB", "ab"]
HAS_A = [1, 1, 0, 0]
HAS_B = [1, 0, 1, 0]
TOL = 1e-9


def hap_of(a: int, b: int) -> int:
    return HAP.index(("A" if a else "a") + ("B" if b else "b"))


def step(x, wA, wB, r):
    """One generation. Returns next haplotype frequencies and the genotype table with survival."""
    nxt = [0.0] * 4
    table = []
    wbar = 0.0
    for i in range(4):
        for j in range(4):
            f = x[i] * x[j]
            w = wA[HAS_A[i] + HAS_A[j]] * wB[HAS_B[i] + HAS_B[j]]
            table.append((i, j, f, w))
            wbar += f * w
            g = f * w
            # gametes: no crossover (1-r): i or j; crossover (r): A of i with B of j, or A of j with B of i
            for k, p in ((i, (1 - r) / 2), (j, (1 - r) / 2),
                         (hap_of(HAS_A[i], HAS_B[j]), r / 2), (hap_of(HAS_A[j], HAS_B[i]), r / 2)):
                nxt[k] += g * p
    return [v / wbar for v in nxt], table, wbar


def pA(x):
    return x[0] + x[1]


def pred_Gm(table, wbar):
    return sum(f * w * ((HAS_A[i] + HAS_A[j]) / 2) for i, j, f, w in table) / wbar


def pred_Gl(p, wA):
    q = 1 - p
    num = p * p * wA[2] + p * q * wA[1]
    den = p * p * wA[2] + 2 * p * q * wA[1] + q * q * wA[0]
    return num / den


def pred_Gh(x, table, wbar):
    marg = [0.0] * 4
    for i, j, f, w in table:
        marg[i] += f * w
    return [m / wbar for m in marg]


def D(x):
    return x[0] * x[3] - x[1] * x[2]


def run_world(name, x0, wA, wB, r, gens=60):
    x = list(x0)
    fails = {"Gm": 0, "Gl": 0, "Gh": 0}
    maxerr = {"Gm": 0.0, "Gl": 0.0, "Gh": 0.0}
    first_fail = {"Gm": None, "Gl": None, "Gh": None}
    series = []
    for t in range(gens):
        nxt, table, wbar = step(x, wA, wB, r)
        errs = {
            "Gm": abs(pred_Gm(table, wbar) - pA(nxt)),
            "Gl": abs(pred_Gl(pA(x), wA) - pA(nxt)),
            "Gh": max(abs(a - b) for a, b in zip(pred_Gh(x, table, wbar), nxt)),
        }
        for k, e in errs.items():
            maxerr[k] = max(maxerr[k], e)
            if e > TOL:
                fails[k] += 1
                if first_fail[k] is None:
                    first_fail[k] = t
        series.append({"t": t, "pA": round(pA(x), 6), "pB": round(x[0] + x[2], 6), "D": round(D(x), 6),
                       "mean_survival": round(wbar, 6)})
        x = nxt
    series.append({"t": gens, "pA": round(pA(x), 6), "pB": round(x[0] + x[2], 6), "D": round(D(x), 6)})
    pAs = [s["pA"] for s in series]
    return {
        "world": name, "start": dict(zip(HAP, x0)), "wA": wA, "wB": wB, "r": r, "generations": gens,
        "fails": fails, "max_error": {k: float(f"{v:.3g}") for k, v in maxerr.items()},
        "first_fail": first_fail,
        "pA_start": pAs[0], "pA_max": max(pAs), "pA_max_at": pAs.index(max(pAs)), "pA_end": pAs[-1],
        "series_every_10": series[::10],
    }


def worlds():
    neutral = [1.0, 1.0, 1.0]
    good_B = [1.0, 1.2, 1.44]
    bad_A = [1.0, 0.95, 0.9025]
    ws = []
    # E0: linkage equilibrium start (pA 0.5, pB 0.1), A neutral, B favoured
    ws.append(("E0 LE start, A neutral", [0.05, 0.45, 0.05, 0.45], neutral, good_B, 0.1))
    # L: A only on B-carrying haplotypes at start (D != 0), A neutral, B favoured
    for r in (0.0, 0.01, 0.1, 0.5):
        ws.append((f"L r={r} A neutral in coupling", [0.1, 0.0, 0.0, 0.9], neutral, good_B, r))
    # H: A harmful to its carriers (0.95 per copy), in coupling with a favoured B
    for r in (0.0, 0.01, 0.1, 0.5):
        ws.append((f"H r={r} A harmful in coupling", [0.05, 0.0, 0.0, 0.95], bad_A, good_B, r))
    # N: no selection at B, D != 0: Gl should hold (A's change is then A's own)
    ws.append(("N r=0.1 B neutral, D != 0", [0.1, 0.0, 0.0, 0.9], bad_A, neutral, 0.1))
    return ws


def main():
    out = [run_world(*w) for w in worlds()]
    with open(os.path.join(HERE, "output.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    with open(os.path.join(HERE, "record.jsonl"), "a") as fh:
        for o in out:
            fh.write(json.dumps({"session": "S07", "experiment": "X009", "event": "run-and-check",
                                 "world": o["world"], "fails": o["fails"], "max_error": o["max_error"],
                                 "unchecked": "the claims beyond these worlds and beyond 60 generations"}) + "\n")
    for o in out:
        print(f'{o["world"]:32s} fails Gm/Gl/Gh {o["fails"]["Gm"]:2d}/{o["fails"]["Gl"]:2d}/{o["fails"]["Gh"]:2d}'
              f'  maxerr Gl {o["max_error"]["Gl"]:<8} Gh {o["max_error"]["Gh"]:<8}'
              f'  pA {o["pA_start"]} -> max {o["pA_max"]} (t={o["pA_max_at"]}) -> {o["pA_end"]}')


if __name__ == "__main__":
    main()
