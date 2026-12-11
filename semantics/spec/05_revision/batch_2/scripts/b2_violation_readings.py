"""Batch 2 of the CFS revision: two readings of a violation.

Bears on: findings B-07 and B-14, question R2.3 (option A: a violation is a failure of the
expectation, the query read on the simulation at the translated pair differing from the
target's answer; option B: a violation is a failure of (F1) or (F2) at the pair).

Definitions encoded:
- The grouping example of later line 382: target port u in {0,1,2} with components
  {0,1}, {1,2} and {1}; model port w in {a,b} with components {a,b}, {a,b} and {b}; the
  map sends 0 and 2 to a and 1 to b; each model component anchored to its counterpart.
- (F1) at later line 334 and (F2) at draft line 340, at the single pair; no background.
- The expectation at later line 319 and question fidelity (A) at later line 350, with the
  query read through the map by its per-valuation reading (R2.2 option B).
Runs in well under a second. Standard library only; it does not import the harness.
"""

from __future__ import annotations

import itertools
import sys

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS ' if ok else 'FAILS '} {name}: {text}")


D = {"j1": {0, 1}, "j2": {1, 2}, "j3": {1}}
E = {"k1": {"a", "b"}, "k2": {"a", "b"}, "k3": {"b"}}
anchor = {"k1": "j1", "k2": "j2", "k3": "j3"}
m = {0: "a", 1: "b", 2: "a"}


def sol_D(comps):
    return {u for u in (0, 1, 2) if all(u in D[c] for c in comps)}


def sol_E(comps):
    return {w for w in ("a", "b") if all(w in E[c] for c in comps)}


f1_fail = []
for r in range(1, 4):
    for U in itertools.combinations(sorted(E), r):
        lhs = {m[u] for u in sol_D([anchor[k] for k in U])}
        if lhs != sol_E(U):
            f1_fail.append(U)
f2 = {m[u] for u in sol_D(D)} == sol_E(E)

# Query: is u equal to 1?  Per-valuation reading q(u) = (u == 1); it factors through m on
# the in-scope solutions ({1}), and the answer is the image of the solutions.
q = lambda u: u == 1
in_scope = sol_D(D)
q_ind = {m[u]: q(u) for u in in_scope}
ans_target = {q(u) for u in sol_D(D)}
ans_model = {q_ind[w] for w in sol_E(E)}
expectation_right = ans_target == ans_model

claim("V1", f1_fail == [("k1", "k2")] and f2 and expectation_right,
      "the transport fails (F1) at the grouping of its first two components and nowhere else, "
      "meets (F2), and its expectation for the query 'is u equal to 1' is right")
violation_B = bool(f1_fail) or not f2
violation_A = not expectation_right
claim("V2", violation_B and not violation_A,
      "so at this pair option B of R2.3 records a violation (and, outside the history, a "
      "surprise) while option A records none: the two readings differ in what the theory claims")

# Under option A a violation at a pair is a wrong expectation there; with (F2) holding at the
# pair and the reading factorizing, (A) holds (script b2_query_induction.py, claim C3), so a
# wrong expectation needs (F2) to fail at the pair or the reading not to factorize.
claim("V3", expectation_right and f2,
      "consistent with b2_query_induction.py claim C3: (F2) and a factorizing reading give a "
      "right expectation, so under option A every violation is a failure of (F2) at the pair or "
      "of the reading's factorization")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
