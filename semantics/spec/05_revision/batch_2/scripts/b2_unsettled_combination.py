"""Batch 2 of the CFS revision: how an unsettled part combines with the other parts.

Bears on: finding A-08 and carried item 2 (question R2.1, options A, B and C); finding
A-03 (question R2.5); finding A-05 (question R2.6); finding B-12 (repair W2.3); finding
D-11 (question R2.7).

Definitions encoded:
- (E), later line 360: Account is the conjunction of five conditions.
- Later lines 117, 219 and 714: an unstated relation or a missing declared input leaves
  the corresponding assessment, or a verdict that depends on it, unsettled.
- The recorded answer R1.3 (draft line 150): a role built from parts, some unknown, is
  settled wherever every way of settling the unknown parts gives the same verdict.
- R2.1 option A (completion): the verdict is settled wherever every joint completion of
  the missing inputs gives the same verdict, and unsettled otherwise.
- R2.1 option B (strong Kleene, conjunct by conjunct): a conjunct is false, true or
  unsettled by completions of the inputs it reads, taken separately; the conjunction is
  false if one conjunct is false, true if all are true, unsettled otherwise.
- R2.1 option C (weak Kleene): any unsettled conjunct makes the conjunction unsettled.
- (F2), draft line 340, on a one-port case; (FS), later line 388.

Universe of claim K3: one missing input with three possible completions, and five
conjuncts, each a function from completions to true or false (8 to the power 5 = 32768
tuples), exhaustive. Runs in about a second. Standard library only; it does not import
the harness.
"""

from __future__ import annotations

import itertools
import sys

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS ' if ok else 'FAILS '} {name}: {text}")


def completion_verdict(conjuncts, completions):
    vals = {all(c(r) for c in conjuncts) for r in completions}
    return vals.pop() if len(vals) == 1 else None


def strong_kleene(conjuncts, completions):
    per = []
    for c in conjuncts:
        vs = {c(r) for r in completions}
        per.append(vs.pop() if len(vs) == 1 else None)
    if any(v is False for v in per):
        return False
    if all(v is True for v in per):
        return True
    return None


def weak_kleene(conjuncts, completions):
    per = []
    for c in conjuncts:
        vs = {c(r) for r in completions}
        per.append(vs.pop() if len(vs) == 1 else None)
    if any(v is None for v in per):
        return None
    return all(per)


# ---------------------------------------------------------------- K1: A-08's over-report case
# Target: one port u in {0,1}, its one component's relation unstated.  Model: one port w in
# {0,1,2}, component w free; map the identity into {0,1,2}.  (F2) at the baseline pair
# compares the image of the target's solutions with the model's solutions {0,1,2}.
dom_u = [0, 1]
completions = [frozenset(s) for r in range(3) for s in itertools.combinations(dom_u, r)]
model_sol = frozenset({0, 1, 2})
f2_values = {frozenset(R) == model_sol for R in completions}
claim("K1", f2_values == {False},
      "with the target's only relation unstated and a model admitting a value no target "
      "value maps to, (F2) fails under every completion, so option A gives false where "
      "later line 219 read literally gives unsettled")

# ---------------------------------------------------------------- K2: joint versus separate completions
# One unstated relation R on a two-valued port; conjunct X needs R = {0}; conjunct Y needs
# R = {1}.  Every joint completion fails one of them.
compl2 = [frozenset(s) for r in range(3) for s in itertools.combinations([0, 1], r)]
cx = lambda R: R == frozenset({0})
cy = lambda R: R == frozenset({1})
claim("K2", completion_verdict([cx, cy], compl2) is False and strong_kleene([cx, cy], compl2) is None
      and weak_kleene([cx, cy], compl2) is None,
      "when two conditions read one unstated relation and need incompatible completions, "
      "option A gives false and options B and C give unsettled")

# ---------------------------------------------------------------- K3: exhaustive comparison
comps = [0, 1, 2]
fns = [dict(zip(comps, v)) for v in itertools.product([False, True], repeat=3)]
agree_sk = 0
a_settles_more = 0
b_wrong = 0
wk_unsettled_but_false = 0
total = 0
for tup in itertools.product(range(len(fns)), repeat=5):
    cs = [(lambda r, f=fns[i]: f[r]) for i in tup]
    a = completion_verdict(cs, comps)
    b = strong_kleene(cs, comps)
    c = weak_kleene(cs, comps)
    total += 1
    if b is not None and b != a:
        b_wrong += 1
    if b is not None and b == a:
        agree_sk += 1
    if a is not None and b is None:
        a_settles_more += 1
    if c is None and a is False:
        wk_unsettled_but_false += 1
claim("K3a", b_wrong == 0,
      f"over {total} five-conjunct cases, wherever option B settles, option A settles the "
      "same way: completion is never less decisive than strong Kleene")
claim("K3b", a_settles_more > 0,
      f"option A settles {a_settles_more} cases that option B leaves unsettled")
claim("K3c", wk_unsettled_but_false > 0,
      f"option C leaves {wk_unsettled_but_false} cases unsettled that every completion "
      "refutes, among them a conjunct false outright beside an unsettled one")

# ---------------------------------------------------------------- K4: one false conjunct beside one unsettled
always_false = lambda r: False
depends = lambda r: r == 0
claim("K4", completion_verdict([always_false, depends], comps) is False
      and strong_kleene([always_false, depends], comps) is False
      and weak_kleene([always_false, depends], comps) is None,
      "a condition that fails on supplied relations beside one that reads a missing input: "
      "options A and B give false, option C gives unsettled")

# ---------------------------------------------------------------- K5: an input no conjunct reads (R2.6, W2.3)
reason_completions = ["reason-1", "reason-2", "no-reason-given-later"]
conj = [lambda r: True, lambda r: True]
claim("K5", completion_verdict(conj, reason_completions) is True,
      "an input that no condition of (E) reads, such as the reason for a stated exclusion or "
      "the map class of a transport that is given, leaves (E) settled under option A; a rule "
      "that makes (E) unsettled for want of it would be an exception to option A")

# ---------------------------------------------------------------- K6: graded standard (D-11, R2.7)
# Contract of four pairs, weight 1 each; one class K = {p1, p2}; tolerance 0; fidelity
# fails at p4, which no class contains.
C = ["p1", "p2", "p3", "p4"]
w = {p: 1.0 for p in C}
classes = [{"p1", "p2"}]
fid = {"p1", "p2", "p3"}
eps = 0.0
meets_fs = all(sum(w[p] for p in K - fid) / sum(w[p] for p in K) <= eps for K in classes)
uncovered = [p for p in C if not any(p in K for K in classes)]
uncovered_failures = [p for p in uncovered if p not in fid]
share = sum(w[p] for p in uncovered) / sum(w.values())
claim("K6", meets_fs and uncovered_failures == ["p4"] and abs(share - 0.5) < 1e-9,
      "with a failure at a pair no class contains, (FS) as defined at later line 388 is met; "
      "option A of R2.7 keeps that verdict and reports the uncovered share 0.5 and the failing "
      "pair, option B would make the standard fail, option C would leave it unsettled")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
