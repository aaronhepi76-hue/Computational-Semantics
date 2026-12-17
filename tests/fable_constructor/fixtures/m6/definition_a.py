"""X003's definition A in exact fractions (semantics/spec/06_constructor_bridge/09_m6_operators_specification.md,
section 5), for a two-locus world with first-locus alleles D, d and second-locus alleles B, b; states are haplotype
frequencies in the order D-B, D-b, d-B, d-b.

The actual next state is the world's step (drive at the first locus where the world has a `pass` line for the
heterozygote); the organism-predicted next state is the same step with the share set to 1/2 and r set to 1/2. A
locus is flagged when the signs of the actual and predicted changes of its first allele's frequency are opposite,
and copy-favoured organism-neutral when the actual change is not 0 and the predicted is.

Fixture code. Writer: the M6 build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

from fractions import Fraction

HAPS = (("D", "B"), ("D", "b"), ("d", "B"), ("d", "b"))
HALF = Fraction(1, 2)


def F(x) -> Fraction:
    return x if isinstance(x, Fraction) else Fraction(str(x))


def _gt(a: str, b: str, order: tuple) -> str:
    return "".join(sorted((a, b), key=order.index))


def params(world_content: dict) -> dict:
    """The world's survivals at each locus, r, and the share of D from Dd (1/2 without a pass line)."""
    (l1, a1), (l2, a2) = world_content["loci"]
    assert list(a1) == ["D", "d"] and list(a2) == ["B", "b"], "definition A is written for D/d and B/b"
    s = HALF
    p = world_content.get("pass") or {}
    if "Dd" in p:
        a, v = p["Dd"]
        s = F(v) if a == "D" else 1 - F(v)
    return {"wA": {g: F(v) for g, v in world_content["survive"][l1].items()},
            "wB": {g: F(v) for g, v in world_content["survive"][l2].items()},
            "r": F(world_content["recombine"]["r"]), "s": s}


def step(x: list[Fraction], wA: dict, wB: dict, r: Fraction, s: Fraction) -> list[Fraction]:
    nxt = [Fraction(0)] * 4
    wbar = Fraction(0)
    for i, hi in enumerate(HAPS):
        for j, hj in enumerate(HAPS):
            f = x[i] * x[j]
            w = wA[_gt(hi[0], hj[0], ("D", "d"))] * wB[_gt(hi[1], hj[1], ("B", "b"))]
            g = f * w
            wbar += g
            sp = HALF if hi[0] == hj[0] else (s if hi[0] == "D" else 1 - s)
            ks = (i, j, HAPS.index((hi[0], hj[1])), HAPS.index((hj[0], hi[1])))
            for k, p in zip(ks, (sp * (1 - r), (1 - sp) * (1 - r), sp * r, (1 - sp) * r)):
                nxt[k] += g * p
    return [v / wbar for v in nxt]


def _sign(v: Fraction) -> int:
    return (v > 0) - (v < 0)


def flags(world_content: dict, states: list[list]) -> dict:
    """Counts over the states, and the 1-based numbers of the states at which each locus is flagged. Each state is
    normalised to sum 1 before the step, so that the change compares a normalised next state with a normalised
    current state (a binary64 state can be off 1 by a few units in the last place)."""
    P = params(world_content)
    out = {"D": 0, "B": 0, "D_neutral": 0, "B_neutral": 0, "D_flagged_at": [], "B_flagged_at": []}
    for n, x0 in enumerate(states, 1):
        x = [F(v) for v in x0]
        tot = sum(x)
        x = [v / tot for v in x]        # fix round 1, ruling 8: the current state normalised, as the next states are
        act = step(x, P["wA"], P["wB"], P["r"], P["s"])
        org = step(x, P["wA"], P["wB"], HALF, HALF)
        for loc, idx in (("D", (0, 1)), ("B", (0, 2))):
            p0 = x[idx[0]] + x[idx[1]]
            d = _sign(act[idx[0]] + act[idx[1]] - p0)
            d0 = _sign(org[idx[0]] + org[idx[1]] - p0)
            if d * d0 < 0:
                out[loc] += 1
                out[loc + "_flagged_at"].append(n)
            elif d != 0 and d0 == 0:
                out[loc + "_neutral"] += 1
    return out


def exact_step_gap(world_content: dict, xs: list[list[float]]) -> float:
    """Ruling 4: each binary64 state converted exactly, the exact step applied, compared with the next binary64 state."""
    P = params(world_content)
    gap = 0.0
    for t in range(len(xs) - 1):
        ex = step([Fraction(v) for v in xs[t]], P["wA"], P["wB"], P["r"], P["s"])
        gap = max(gap, max(abs(float(e) - b) for e, b in zip(ex, xs[t + 1])))
    return gap
