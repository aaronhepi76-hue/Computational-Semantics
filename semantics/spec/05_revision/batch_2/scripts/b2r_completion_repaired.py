"""Batch 2 of the CFS revision, repair round: missing inputs and the completion rule as
amendment 2.26 is corrected (rulings 3, 7 and 8), read together with draft line 219.

Bears on: findings A-03 (question R2.5, option A), A-08 (question R2.1, option A) and B-12
(W2.3), amendments 2.08, 2.11, 2.26 and 2.30 as corrected; the sceptic's claims M1 to M4
(sk_b2_completion_readings.py); Derivation 10's closing claim.

Definitions encoded, both lines at once:
- Draft line 219 (2.07 to 2.09): a scope is missing when the target's admitted changes have
  not been supplied; a missing input leaves an assessment unsettled exactly when its verdict
  depends on it; an exclusion found only by comparing the claim with the admitted changes is
  silent, and the account fails non-vacuity.
- Draft line 714 (2.26 as corrected): an input is missing when it is a declared input that has
  not been stated, the scope of a contract being missing only when the target's admitted
  changes have not been supplied; a verdict depends on its missing inputs when two joint ways
  of supplying them, each consistent with what has been supplied, give different verdicts;
  for a role, unknown is one of the verdicts compared; where every way gives one verdict it is
  settled, otherwise unsettled.
- Draft line 248 (2.11): a claim that ranges over transports declares its map class; an
  undeclared class is a missing input wherever the verdict depends on it.
- Later line 356: non-vacuity; every admitted edit left out of C is excluded by a stated scope.
The cases are hand-sized and the completions of each are enumerated exhaustively; evidence
about these cases only.  Runs in well under a second.  Standard library only; it does not
import the harness.  Prints one line per claim; exits 0 only if every claim holds.
"""

from __future__ import annotations

import sys

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS' if ok else 'FAILS'} {name}: {text}")


def settle(verdicts):
    vs = set(verdicts)
    return vs.pop() if len(vs) == 1 else "unsettled"


EDITS = ["1", "a"]           # every admitted change there could be
CONTRACT = {"1"}             # the contract of the claim


def account(admitted, scope, others_hold=True):
    """Later line 356 with draft line 219: every admitted edit outside C is excluded by the
    stated scope; otherwise the exclusion is silent and non-vacuity fails."""
    nonvacuous = all(e in CONTRACT or e in scope for e in admitted)
    return others_hold and nonvacuous


def assess(admitted_supplied, scope_stated, others_hold=True):
    """Draft lines 219 and 714: the missing inputs and their completions."""
    admitted_opts = [admitted_supplied] if admitted_supplied is not None else \
        [set(CONTRACT), set(EDITS)]
    out = []
    for admitted in admitted_opts:
        if scope_stated is not None:
            scopes = [scope_stated]
        elif admitted_supplied is not None:
            scopes = [set()]   # the scope is not missing: nothing excluded has been stated
        else:
            # the admitted changes are missing, so the scope is missing too
            outside = [e for e in admitted if e not in CONTRACT]
            scopes = [set(), set(outside)]
        for scope in scopes:
            out.append(account(admitted, scope, others_hold))
    return settle(out)


m1 = assess(admitted_supplied={"1", "a"}, scope_stated=None)
claim("M1", m1 is False,
      "the case of finding A-03 (admitted changes supplied, one left out of C, no scope "
      "stated): the scope is not missing under the corrected draft line 714, the exclusion is "
      "silent under draft line 219, and the account fails non-vacuity; one verdict")
m2 = assess(admitted_supplied=None, scope_stated=None)
claim("M2", m2 == "unsettled",
      "admitted changes not supplied: the scope is missing, and an account whose other "
      "conditions hold is unsettled, since one completion leaves nothing out and another "
      "leaves out an admitted change with no stated scope")
m3 = assess(admitted_supplied=None, scope_stated=None, others_hold=False)
claim("M3", m3 is False,
      "admitted changes not supplied, another condition failing: every completion fails, so "
      "the verdict is settled as failing, not unsettled (R2.1, option A)")
m3b = assess(admitted_supplied={"1", "a"}, scope_stated={"a"})
claim("M3b", m3b is True,
      "admitted changes supplied and the left-out change excluded by a stated scope: the "
      "account holds at its stated scope (the reason for the exclusion is read by no condition "
      "of an account, draft line 219)")

# M4: a representation claim (R) whose produced transport is faithful and directed.  Its
# verdict depends on the map class only through whether the class contains that transport's
# maps.  With no class declared, the completions are the classes; with the unrestricted class
# declared (amendment 2.30 as corrected, for Derivation 10), there is no completion to make.
classes = {"unrestricted": True, "excluding the produced maps": False}
undeclared = settle(classes.values())
declared = settle([classes["unrestricted"]])
claim("M4", undeclared == "unsettled" and declared is True,
      "a representation claim that is true under the unrestricted class is unsettled while it "
      "declares no class (draft lines 248 and 714), and holds once it declares the "
      "unrestricted class, as Derivation 10 now does")

# Ruling 8: a role whose verdict is unknown under one completion and settled under another.
claim("M5", settle(["unknown", "holds"]) == "unsettled" and settle(["unknown", "unknown"]) ==
      "unknown",
      "a role that is unknown under one way of supplying a missing input and holds under "
      "another is unsettled; one that is unknown under every way is unknown, a settled verdict "
      "of the role (draft line 714, with unknown among the verdicts compared)")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
