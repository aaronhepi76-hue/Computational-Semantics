"""X005 (S04, LLM-assisted): the family of hidden mechanisms, shared by the generator and the checker.

A mechanism in this family:
  - each individual carries n hidden units, each of one of two sorts (call them X and Y); its hidden
    state is c = number of X units, 0..n;
  - a young gets `a` units from its mother and `b` from its father (n = a + b), drawn without
    replacement from the parent's n units; an X unit is drawn with weight wm (in mothers) or wf (in
    fathers) against weight 1 for a Y unit (wm = wf = 1: no bias);
  - the visible kind is vis[c] (a map from 0..n onto the visible kinds);
  - survival from birth to adulthood depends on the visible kind only (surv[kind]);
  - sex is 1:1 and independent of everything else; adults mate at random.
Written by S04, who also wrote the generator and holds the hidden instances (C002 applies).
"""
from __future__ import annotations

import itertools
import math
from functools import lru_cache


def draw_dist(c, n, k, w):
    """Distribution of the number of X units among k drawn without replacement from n units of
    which c are X, sequential weighted draws (X weight w, Y weight 1)."""
    out = {}

    def rec(cx, cy, left, x_drawn, p):
        if left == 0:
            out[x_drawn] = out.get(x_drawn, 0.0) + p
            return
        tot = cx * w + cy
        if cx:
            rec(cx - 1, cy, left - 1, x_drawn + 1, p * cx * w / tot)
        if cy:
            rec(cx, cy - 1, left - 1, x_drawn, p * cy / tot)

    rec(c, n - c, k, 0, 1.0)
    return out


@lru_cache(maxsize=None)
def young_dist(cm, cf, n, a, b, wm, wf):
    """Distribution of the young's hidden state c given mother cm and father cf."""
    dm = draw_dist(cm, n, a, wm)
    df = draw_dist(cf, n, b, wf)
    out = [0.0] * (n + 1)
    for xm, pm in dm.items():
        for xf, pf in df.items():
            out[xm + xf] += pm * pf
    return tuple(out)


def next_gen(newborn, mech):
    """newborn: list over c of frequencies at birth. Returns the next generation's newborn freqs."""
    n, a, b, wm, wf, vis, surv = (mech[k] for k in ("n", "a", "b", "wm", "wf", "vis", "surv"))
    adult = [newborn[c] * surv[vis[c]] for c in range(n + 1)]
    s = sum(adult)
    adult = [x / s for x in adult]
    out = [0.0] * (n + 1)
    for cm in range(n + 1):
        if adult[cm] == 0:
            continue
        for cf in range(n + 1):
            if adult[cf] == 0:
                continue
            yd = young_dist(cm, cf, n, a, b, wm, wf)
            p = adult[cm] * adult[cf]
            for c in range(n + 1):
                out[c] += p * yd[c]
    return out


def visible(freq, mech):
    out = {}
    for c, f in enumerate(freq):
        k = mech["vis"][c]
        out[k] = out.get(k, 0.0) + f
    return out


def history(start, mech, gens):
    fr = list(start)
    hist = [fr]
    for _ in range(gens):
        fr = next_gen(fr, mech)
        hist.append(fr)
    return hist


def surjections(n, kinds):
    """Every map from 0..n onto the list of kinds (each kind used at least once)."""
    out = []
    for t in itertools.product(kinds, repeat=n + 1):
        if set(t) == set(kinds):
            out.append(list(t))
    return out


def log(x):
    return math.log(x) if x > 0 else -1e9
