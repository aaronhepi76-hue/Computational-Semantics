"""X003 (S03, LLM-assisted): keep both grains, and find where they come apart.

Reframing 1 of sessions/S03/longitude.md drops A004's rule "the coarsest that fits is kept". Here both
quantities are kept, each fitted to what it is a quantity of:
  - organism quantity v(g): survival per phased two-locus genotype, fitted as one table across all
    states from survival targets (share of each genotype among zygotes and among survivors);
  - copy quantity: X002's parts-respecting copy table, fitted to haplotype-frequency targets.
Then two candidate mechanical definitions of "interests come apart" (see guesses_before_running.md)
are computed at every state:
  (A) sign of the actual change in allele a  vs  sign of the change organism accounting predicts
      (fitted v, fair Mendelian meiosis, r = 1/2);
  (B) a spreads while mean organism quantity (mean viability) falls from this state to the next.
All mechanisms are written by S03 (C002 applies).
"""
from __future__ import annotations

import json
import random
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "X002_grain_operator"))
import run as R  # noqa: E402  (X002's exact fitting and two-locus helpers)
import run_v2 as V  # noqa: E402

HAP, GEN2 = R.HAP, R.GEN2
HALF = F(1, 2)


def make_world(v, share, r=HALF):
    """v: viability per phased genotype index pair; share: D share in A-heterozygotes (else 1/2)."""
    def meiosis(g):
        h1, h2 = HAP[g[0]], HAP[g[1]]
        if h1[0] != h2[0]:
            s = share[g]
            pa = {0: s if h1[0] == "D" else 1 - s, 1: s if h2[0] == "D" else 1 - s}
        else:
            pa = {0: HALF, 1: HALF}
        out = {h: F(0) for h in HAP}
        hs = (h1, h2)
        for src, pr in pa.items():
            for bsrc, pb in ((src, 1 - r), (1 - src, r)):
                out[hs[src][0] + hs[bsrc][1]] += pr * pb
        return out

    def step(x):
        f = R.zyg_freqs(x)
        nxt = {h: F(0) for h in HAP}
        den = F(0)
        for g, fz in f.items():
            den += fz * v[g]
            for h, pr in meiosis(g).items():
                nxt[h] += fz * v[g] * pr
        return [nxt[h] / den for h in HAP], den

    def survival_target(x):
        """Observed: share of each genotype among survivors (organism-level data)."""
        f = R.zyg_freqs(x)
        den = sum(f[g] * v[g] for g in GEN2)
        return {g: f[g] * v[g] / den for g in GEN2}

    return step, survival_target


def fit_organism(survival_target, states):
    """One viability table across all states, from survival shares: unknowns v(g)."""
    def build(x):
        f = R.zyg_freqs(x)
        s = survival_target(x)
        rows = []
        # s(g) * sum_h f(h) v(h) - f(g) v(g) = 0 for each g
        for g in GEN2:
            row = [s[g] * f[h] for h in GEN2]
            row[GEN2.index(g)] -= f[g]
            rows.append(row)
        return rows
    res = R.fit(states, len(GEN2), build)
    v = None
    if res.get("solution"):
        sol = [F(x) for x in res["solution"]]
        mx = max(sol)
        v = {g: sol[i] / mx for i, g in enumerate(GEN2)}
    return res, v


def fit_copy(step, states):
    pairs = [(gi, k) for gi in range(len(GEN2)) for k in range(4) if V.allowed2(gi, HAP[k])]
    idx = {p: n for n, p in enumerate(pairs)}

    def build(x):
        f = R.zyg_freqs(x)
        xn, _ = step(x)
        rows = []
        for k in range(4):
            row = [F(0)] * len(idx)
            for (gi, h), n in idx.items():
                row[n] += xn[k] * f[GEN2[gi]]
                if h == k:
                    row[n] -= f[GEN2[gi]]
            rows.append(row)
        return rows
    return R.fit(states, len(idx), build)


def organism_prediction(v, x):
    f = R.zyg_freqs(x)
    nxt = {h: F(0) for h in HAP}
    den = F(0)
    for g, fz in f.items():
        den += fz * v[g]
        for h, pr in R.meiosis_mendel(HAP[g[0]], HAP[g[1]], HALF).items():
            nxt[h] += fz * v[g] * pr
    return [nxt[h] / den for h in HAP]


def mean_v(v, x):
    f = R.zyg_freqs(x)
    return sum(f[g] * v[g] for g in GEN2)


def sgn(a):
    return (a > 0) - (a < 0)


def analyse(name, v_true, share, states):
    step, surv = make_world(v_true, share)
    org_fit, v = fit_organism(surv, states)
    cop = fit_copy(step, states)
    out = {"world": name, "organism_table_fits_survival": org_fit["fits"],
           "copy_table_fits_allele_change": cop["fits"], "states": len(states),
           "A_flags": {"D": 0, "S": 0}, "A_copy_favoured_organism_neutral": {"D": 0, "S": 0},
           "B_flags_states": 0, "B_blames": {"D": 0, "d": 0, "S": 0, "s": 0}}
    if v is None:
        out["note"] = "organism table not fitted; (A) and (B) not computed"
        return out
    for x in states:
        xn, _ = step(x)
        xo = organism_prediction(v, x)
        for loc, ii in (("D", (0, 1)), ("S", (0, 2))):
            p = x[ii[0]] + x[ii[1]]
            d_act = sgn(xn[ii[0]] + xn[ii[1]] - p)
            d_org = sgn(xo[ii[0]] + xo[ii[1]] - p)
            if d_act * d_org < 0:
                out["A_flags"][loc] += 1
            if d_act != 0 and d_org == 0:
                out["A_copy_favoured_organism_neutral"][loc] += 1
        if mean_v(v, xn) < mean_v(v, x):
            out["B_flags_states"] += 1
            for loc, ii, other in (("D", (0, 1), "d"), ("S", (0, 2), "s")):
                p = x[ii[0]] + x[ii[1]]
                d = sgn(xn[ii[0]] + xn[ii[1]] - p)
                if d > 0:
                    out["B_blames"][loc] += 1
                elif d < 0:
                    out["B_blames"][other] += 1
    return out


def designed(t, w_DD, s_carrier=F(1), suppress=False):
    v, share = {}, {}
    for g in GEN2:
        h1, h2 = HAP[g[0]], HAP[g[1]]
        vv = F(1)
        if h1[0] == "D" and h2[0] == "D":
            vv *= w_DD
        has_S = "S" in (h1[1], h2[1])
        if has_S:
            vv *= s_carrier
        v[g] = vv
        share[g] = HALF if (suppress and has_S) else t
    return v, share


def overdominant():
    v = {}
    for g in GEN2:
        h1, h2 = HAP[g[0]], HAP[g[1]]
        n = (h1[0] == "D") + (h2[0] == "D")
        v[g] = {0: F(7, 10), 1: F(1), 2: F(1, 2)}[n]
    return v, {g: HALF for g in GEN2}


def random_family(rng, kind):
    v = {g: F(rng.randint(1, 20), 20) for g in GEN2}
    share = {g: (F(rng.randint(1, 19), 20) if kind == "COPY" else HALF) for g in GEN2}
    return v, share


if __name__ == "__main__":
    states = R.states2()
    res = {"designed": [], "random": {}}
    for name, (v, sh) in (
        ("1 drive t=9/10, DD 1/2", designed(F(9, 10), HALF)),
        ("2 drive t=9/10, no cost", designed(F(9, 10), F(1))),
        ("3 no drive, DD 1/2", designed(HALF, HALF)),
        ("3b no drive, overdominance at A", overdominant()),
        ("4 weak drive t=11/20, DD 1/2", designed(F(11, 20), HALF)),
        ("5 drive + suppressor (X002)", designed(F(9, 10), HALF, F(19, 20), suppress=True)),
    ):
        res["designed"].append(analyse(name, v, sh, states))
    rng = random.Random(3031216)
    for kind in ("ORG", "COPY"):
        rows = [analyse(f"{kind}{i}", *random_family(rng, kind), states) for i in range(15)]
        res["random"][kind] = {
            "families": len(rows),
            "families_with_A_flag_D": sum(1 for r in rows if r["A_flags"]["D"]),
            "families_with_A_flag_S": sum(1 for r in rows if r["A_flags"]["S"]),
            "families_with_B_flag": sum(1 for r in rows if r["B_flags_states"]),
            "B_flagged_states_total": sum(r["B_flags_states"] for r in rows),
            "copy_fits": sum(1 for r in rows if r["copy_table_fits_allele_change"]),
            "rows": rows,
        }
    json.dump(res, sys.stdout, indent=1, default=str)
    print()
