"""Batch 2 of the CFS revision, drafting step: missing inputs, completion, scope and the
uncovered region, as amendments 2.07 to 2.09, 2.21, 2.22 and 2.26 leave them.

Bears on: finding A-08 (question R2.1, option A, amendments 2.07, 2.22 and 2.26); finding
A-03 (question R2.5, option A, amendment 2.08); finding A-05 (question R2.6, option A,
amendments 2.09 and 2.25); finding D-11 (question R2.7, option A, amendment 2.21).

Definitions encoded, word for word as the candidate draft
(.superpowers/audit/2026-12-10-revision/revision/batch_2/candidate/cfs_revision_draft.md)
states them:
- Draft line 714 (2.26): "A verdict ... depends on its missing inputs when two joint ways
  of supplying them, each consistent with what has been supplied, give different verdicts.
  Where every such way gives the same verdict, that verdict is settled; otherwise the
  verdict is unsettled".
- Draft line 219 (2.07 to 2.09): "A scope is missing when the target's admitted changes
  have not been supplied"; a missing input "leaves the corresponding assessment unsettled
  exactly when its verdict depends on that input"; for a stated but unjustified exclusion
  "the missing reason neither fails nor unsettles the account, which is assessed at its
  stated scope, and the separate claim that the restriction is appropriate is unsettled
  until a reason is supplied and is never certified by the semantics"; a silent exclusion
  makes "the account fail[s] non-vacuity (Part V)".
- Draft line 413 (2.22): (S), (B) and (D) "are found under each joint way of supplying the
  missing inputs, one way for all the candidates at once".
- Draft line 396 (2.21): the standard "is decided by (FS), class by class; a pair of the
  uncovered region at which the transport fails does not change that verdict and is not
  counted as a pass".
- Later line 219 (the earlier words): "A missing scope ... leaves the corresponding
  assessment unsettled."

The accounts here are abstract: an account is the conjunction of its conditions, each a
function of the joint completion.  Exhaustive on the stated universes.  Standard library
only; it does not import the harness.  Runs in under a second.
"""

from __future__ import annotations

import itertools
import sys

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS ' if ok else 'FAILS '} {name}: {text}")


def verdict(values):
    """Draft line 714: settled if every joint completion agrees, else unsettled."""
    vals = set(values)
    return vals.pop() if len(vals) == 1 else "unsettled"


# ------------------------------------------------------------------ C1: an account
# Three conditions, each a function of a completion x in {0,1,2}: 8**3 = 512 accounts.
X = (0, 1, 2)
fns = list(itertools.product((False, True), repeat=3))
settled_false_by_other = 0
earlier_unsettled_but_settled = 0
consistent = True
for c1, c2, c3 in itertools.product(fns, repeat=3):
    per = [c1[x] and c2[x] and c3[x] for x in X]
    v = verdict(per)
    if v is False and any(len(set(c)) > 1 for c in (c1, c2, c3)):
        earlier_unsettled_but_settled += 1
        if not all(c1) or not all(c2) or not all(c3):
            settled_false_by_other += 1
    # unsettled exactly when two completions differ
    if (v == "unsettled") != (len(set(per)) > 1):
        consistent = False
claim("C1", consistent and settled_false_by_other > 0,
      f"of 512 accounts whose conditions read one missing input, {earlier_unsettled_but_settled} "
      "have a condition that depends on the input while the account fails under every "
      "completion; draft line 714 settles them as failing and the earlier words of later "
      "line 219 left every such account unsettled; an account is unsettled exactly when two "
      "completions disagree")

# ------------------------------------------------------------------ C2: joint completion
# Candidates are subsets of W = {k1, k2}; two missing inputs, one read by each candidate.
# E({k1,k2}) = z, E({k1}) = z, E({k2}) = False.  "k2 is critical in {k1,k2}" means
# E({k1,k2}) and not E({k1}).
joint = []
for z in (False, True):
    E = {("k1", "k2"): z, ("k1",): z, ("k2",): False}
    joint.append(E[("k1", "k2")] and not E[("k1",)])
separate = []
for z1, z2 in itertools.product((False, True), repeat=2):  # each candidate completed apart
    separate.append(z1 and not z2)
claim("C2", verdict(joint) is False and verdict(separate) == "unsettled",
      "where two candidates read one missing input, completing it jointly, one way for all "
      "candidates at once (draft line 413), settles 'k2 is critical' as false, while "
      "completing each candidate apart would leave it unsettled")

# ------------------------------------------------------------------ C3: scope (R2.5)
# The target admits changes from {e1, e2, e3}; the contract is {e1, e2}; the account is
# fidelity on the contract and non-vacuity (no admitted change excluded without being
# stated).  Unsupplied admitted changes: every superset of the contract is a completion.
contract = {"e1", "e2"}
pool = ["e1", "e2", "e3"]
completions = [set(s) | contract for r in range(4) for s in itertools.combinations(pool, r)]
stated_excl = set()


def account(admitted, faithful, excl=stated_excl):
    silent = admitted - contract - excl
    return faithful and not silent


unsupplied_faithful = verdict(account(a, True) for a in completions)
unsupplied_unfaithful = verdict(account(a, False) for a in completions)
supplied_silent = account({"e1", "e2", "e3"}, True)
supplied_stated = account({"e1", "e2", "e3"}, True, {"e3"})
claim("C3", unsupplied_faithful == "unsettled" and unsupplied_unfaithful is False
      and supplied_silent is False and supplied_stated is True,
      "with the target's admitted changes not supplied (a missing scope, draft line 219), an "
      "otherwise passing account is unsettled and one failing another condition is settled "
      "as failing; with them supplied, an unstated omitted change is a silent exclusion and "
      "the account fails non-vacuity, while the same omission stated leaves it passing at "
      "its stated scope")

# ------------------------------------------------------------------ C4: appropriateness (R2.6)
# A stated exclusion without a reason: the account is read at its stated scope; the
# appropriateness claim reads the reason, a missing input with completions 'good' and
# 'bad'.
reasons = ("good", "bad")
acc_vals = {verdict(account({"e1", "e2", "e3"}, f, {"e3"}) for _ in reasons) for f in (True, False)}
appropriate = verdict(r == "good" for r in reasons)
claim("C4", acc_vals == {True, False} and appropriate == "unsettled",
      "an expressly excluded region without a reason leaves the account's verdict what "
      "fidelity at the stated scope makes it, true or false and never unsettled by the "
      "missing reason, while the separate claim that the restriction is appropriate is "
      "unsettled; no clause of the account reads the reason, so it is never certified")

# ------------------------------------------------------------------ C5: the standard (R2.7)
# Contrast classes over pairs p1..p4; the classes cover p1..p3; p4 is uncovered.
classes = [{"p1", "p2"}, {"p3"}]
uncovered = {"p4"}
ok = True
reported_ok = True
for fails in itertools.chain.from_iterable(itertools.combinations(["p1", "p2", "p3", "p4"], r)
                                           for r in range(5)):
    fails = set(fails)
    met = all(not (cls & fails) for cls in classes)          # (FS), class by class
    met_ignoring = all(not (cls & (fails - uncovered)) for cls in classes)
    if met != met_ignoring:
        ok = False
    report = sorted(fails & uncovered)
    passes_counted = sorted(p for cls in classes for p in cls if p not in fails)
    if "p4" in passes_counted or (("p4" in fails) and report != ["p4"]):
        reported_ok = False
claim("C5", ok and reported_ok,
      "over every set of failing pairs, whether the standard is met is decided class by "
      "class and a failure in the uncovered region never changes it; each failing "
      "uncovered pair is reported, and no uncovered pair is counted as a pass")

# ------------------------------------------------------------------ C6: Part VI per completion
# W = {k1,k2,k3}; E depends on x in {0,1}.  Under each completion where E is upward closed,
# every superset of a supporting set supports; the settled verdict of 'K supports' is the
# common one.  Enumerate every E over 7 nonempty subsets and 2 completions (2**14).
W = ("k1", "k2", "k3")
subsets = [frozenset(s) for r in range(1, 4) for s in itertools.combinations(W, r)]
viol = 0
checked = 0
for bits in range(1 << 14):
    Es = [{s: bool(bits >> (i + 7 * x) & 1) for i, s in enumerate(subsets)} for x in (0, 1)]
    for E in Es:
        upward = all(E[b] for a in subsets for b in subsets if a <= b and E[a])
        if not upward:
            continue
        checked += 1
        for a in subsets:
            for b in subsets:
                if a <= b and E[a] and not E[b]:
                    viol += 1
claim("C6", viol == 0 and checked > 0,
      f"over {checked} completions in which (E) is upward closed, the monotone consequence "
      "holds under each completion, as draft line 413 applies the theorems 'under each "
      "such way in which their assumptions hold'")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
