"""Batch 2 of the CFS revision, repair round: the expectation read on the simulation
organization as a whole, and the limited claim of amendment 2.15 as corrected (ruling 4).

Bears on: finding B-14, question R2.3 (option A, the answer recorded, left to the
recommendation) and the new question R2.11 (option A drafted), amendments 2.14 and 2.15;
the sceptic's claims E1 to E4 (sk_b2_expectation_outside_gamma.py); Derivation 4.

Definitions encoded:
- Later line 319 (unchanged): the expectation is Ans_S(tau(a), sigma(b)), read on the
  simulation organization S as a whole, every component of S included.
- Draft line 320 (2.14): a violation is a wrong expectation, against the answer at the pair
  of the same query on the organization t maps from, of which S's query is the induced one.
- Later line 321: surprise is a violation at a pair outside H.
- Draft line 340 ((F2)): proj onto V_<Gamma> of pi[Sol_D] equals Sol of E|<Gamma>, the
  assembled organization (Gamma and both background sets).
- Draft line 348 (2.16, 2.17): the query is a reading of each solution with an operation on
  the set of readings; the induced reading on the candidate is well defined when two in-scope
  target solutions with one projected image have one reading; the operation is carried over
  unchanged.
- Draft line 323 (2.15 as corrected): when S has no component outside its active set and its
  background, a transport faithful at a pair with its query induced through it has the right
  expectation there.

Universe (claim X1, exhaustive): D has one port u in {0, 1} and one component with a nonempty
relation (3 cases); S has the port w in {0, 1}, an active component k on w (3 nonempty
relations), a background component on w or none (4 cases), and a component outside Gamma and
the background on w or on a second port z, or none (1 + 3 + 2 = 6 cases); pi is one of the 4
maps {0,1} -> {0,1}; the reading is one of the 4 maps {0,1} -> {0,1}; the operation is one of
four (the set, whether 1 is in it, its size, whether it is empty).  One pair, the unedited one.
13,824 cases.  Runs in about a second.  Standard library only; it does not import the
harness.  Prints one line per claim; exits 0 only if every claim holds.
"""

from __future__ import annotations

import itertools
import sys

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS' if ok else 'FAILS'} {name}: {text}")


B = (0, 1)
SUBSETS = [frozenset({0}), frozenset({1}), frozenset({0, 1})]
OPS = {"set": lambda s: frozenset(s), "has1": lambda s: 1 in s, "size": len,
       "empty": lambda s: len(s) == 0}

checked = 0
limited_wrong = 0
outside_wrong = 0
outside_faithful = 0
for rd in SUBSETS:
    sol_D = set(rd)
    for rk in SUBSETS:
        for rb in [None, *SUBSETS]:
            for outside in [None, *[("w", s) for s in SUBSETS], ("z", frozenset()),
                            ("z", frozenset({0}))]:
                for pi in itertools.product(B, repeat=2):
                    for nu in itertools.product(B, repeat=2):
                        # assembled organization E|<Gamma>: k and the background, on w
                        assembled = set(rk) & (set(rb) if rb is not None else set(B))
                        # S as a whole: also the outside component; z is a port of S
                        sol_S = []
                        for w in B:
                            for z in B:
                                if w not in assembled:
                                    continue
                                if outside and outside[0] == "w" and w not in outside[1]:
                                    continue
                                if outside and outside[0] == "z" and z not in outside[1]:
                                    continue
                                sol_S.append((w, z))
                        f2 = {pi[u] for u in sol_D} == assembled
                        induced = {}
                        well = True
                        for u in sol_D:
                            if induced.setdefault(pi[u], nu[u]) != nu[u]:
                                well = False
                        if not (f2 and well):
                            continue
                        for op_name, op in OPS.items():
                            checked += 1
                            target = op({nu[u] for u in sol_D})
                            expect = op({induced[w] for w, _ in sol_S})
                            if outside is None:
                                if expect != target:
                                    limited_wrong += 1
                            else:
                                outside_faithful += 1
                                if expect != target:
                                    outside_wrong += 1

claim("X1", limited_wrong == 0 and checked - outside_faithful > 0,
      f"over {checked - outside_faithful} faithful cases with a well-defined induced reading, whenever S has no "
      "component outside its active set and its background, the expectation read on S as a "
      "whole equals the target's answer (exhaustive on the universe; evidence, not a proof)")
claim("X2", outside_wrong > 0,
      f"in {outside_wrong} of {outside_faithful} faithful cases where S has a component outside "
      "its active set and its background, the expectation is wrong: the limit stated in draft "
      "line 323 is needed, as the sceptic's case E2 shows")

# The sceptic's case E2 exactly: D one free port u; S has an active free component k on w and
# a component outside Gamma and the background fixing w at 0; identity maps; one pair.
sol_D = {0, 1}
assembled = {0, 1}
sol_S = assembled & {0}
claim("X3", {u for u in sol_D} == assembled and frozenset(sol_S) != frozenset(sol_D),
      "the sceptic's case E2: (F2) holds and the query is induced, yet the expectation read on "
      "S as a whole is {0} against the target's {0, 1}; the corrected sentence of draft line "
      "323 claims nothing for such an S")

# Surprise needs a pair outside H: a violation inside H is never surprise, for every H.
pairs = ["p1", "p2", "p3"]


def surprise(violated_pair, H):
    """Later line 321: surprise is a violation at a pair not in H."""
    return violated_pair not in H


ok = True
for r in range(len(pairs) + 1):
    for H in itertools.combinations(pairs, r):
        for viol in H:
            if surprise(viol, H):
                ok = False
claim("X4", ok,
      "over every history of up to three pairs, a violation at a pair of H is not surprise, "
      "since surprise is a violation at a pair outside H (later line 321): this holds for "
      "every S and stays unconditional in draft line 323")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
