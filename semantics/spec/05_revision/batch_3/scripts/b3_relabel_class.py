#!/usr/bin/env python3
# LLM-assisted. Batch 3 of the CFS revision (transports), analysis file 01_analysis.md.
#
# Bears on: finding B-10 (repair W3.5). Encodes Derivation 8's transport of all data along
# a structure-preserving bijection (later line 824) and the map-class clause (draft line
# 248), which lets a class be restricted by descriptive or resource constraints.
#
# Case (auditor B's): one port valued 0 to 3 on each side, pi the identity, the declared
# class the monotone maps. Relabel the target's values by a non-monotone bijection g.
# Claims: the transported map g o pi is outside the untransported class; it is inside the
# class transported along the same bijection, {g o f : f monotone}; so Derivation 8 holds
# for this case exactly when the declared class is among the transported data.
#
# Prints one line per claim; exits 0 only if every claim holds. Runs in under a second.

import itertools
import sys

DOM = (0, 1, 2, 3)


def monotone(f):
    return all(f[a] <= f[b] for a in DOM for b in DOM if a <= b)


def main():
    maps = [dict(zip(DOM, vals)) for vals in itertools.product(DOM, repeat=4)]
    cls = [f for f in maps if monotone(f)]
    pi = {v: v for v in DOM}
    g = {0: 1, 1: 0, 2: 2, 3: 3}  # a bijection that is not monotone
    moved = {v: g[pi[v]] for v in DOM}
    transported_cls = [{v: g[f[v]] for v in DOM} for f in cls]
    claims = [
        ("pi (the identity) is in the declared monotone class", monotone(pi)),
        ("g is a bijection of the target's values and is not monotone",
         sorted(g.values()) == list(DOM) and not monotone(g)),
        ("the transported map g o pi is outside the untransported monotone class",
         moved not in cls),
        ("the transported map g o pi is inside the class transported along g",
         moved in transported_cls),
        ("the transported class has as many maps as the declared one "
         f"({len(cls)})", len(transported_cls) == len(cls)),
    ]
    ok = True
    for text, holds in claims:
        print(("HOLDS " if holds else "FAILS ") + text)
        ok = ok and holds
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
