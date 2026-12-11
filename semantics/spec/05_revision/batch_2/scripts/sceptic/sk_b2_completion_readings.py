"""Sceptic check, batch 2. Bears on findings A-03 and B-12, questions R2.1 (option A) and R2.5
(option A), determined repair W2.3, amendments 2.08, 2.11, 2.25 and 2.26.

Encodes: draft line 219 (a scope is missing when the target's admitted changes have not been
supplied; a silent exclusion fails non-vacuity); draft line 712 (the scope of a contract is a
declared input); draft line 714 (an input is missing when it is one of the declared inputs and
has not been stated, or the admitted changes where not supplied; a verdict is settled where every
joint way of supplying the missing inputs, consistent with what was supplied, gives one verdict);
draft line 248 (a claim that ranges over transports declares its map class; an undeclared class
is a missing input where the verdict depends on it); later line 356 (non-vacuity).

Case S (the case of finding A-03): admitted edits {1, a} supplied; contract C = {(1, b0)};
no scope stated; the other four conditions of (E) hold. Two readings of 'missing scope':
  L219: the scope is missing only when the admitted changes are not supplied (draft line 219);
  L714: the scope is a declared input not stated, hence missing (draft lines 712 and 714).
Case M: a representation-style claim 'some transport in the class, the produced one, is
faithful' whose produced transport is faithful, with no class declared; completions are the
unrestricted class and a class that excludes the produced transport's maps.
Exhaustive over these finite completions; prints one line per claim; exits 0 only if all hold.
"""
import sys

admitted = {"1", "a"}
contract = {"1"}
others_hold = True


def nonvacuous(stated_exclusions):
    return all(e in contract or e in stated_exclusions for e in admitted)


def account(stated_exclusions):
    return others_hold and nonvacuous(stated_exclusions)


# L219: admitted changes are supplied, so the scope is not missing; nothing excluded is stated
v219 = account(set())
# L714: the scope is a missing input; completions consistent with what was supplied
completions = [set(), {"a"}]
verdicts = {account(s) for s in completions}
v714 = verdicts.pop() if len(verdicts) == 1 else "unsettled"

produced_maps_in = {"unrestricted": True, "excluding": False}
rep = {cls: inside for cls, inside in produced_maps_in.items()}  # faithful and directed assumed
rep_verdict = "unsettled" if len(set(rep.values())) > 1 else next(iter(rep.values()))

ok = True


def claim(name, cond, text):
    global ok
    ok = ok and cond
    print(("HOLDS " if cond else "FAILS ") + name + ": " + text)


claim("M1", v219 is False,
      "on draft line 219 the case of A-03 is a silent exclusion and the account fails non-vacuity")
claim("M2", v714 == "unsettled",
      "on draft lines 712 and 714 the unstated scope is a missing input, one completion states the "
      "exclusion and the account holds, another does not and it fails, so it is unsettled")
claim("M3", v219 != v714,
      "the two readings give two verdicts on one case, the overlap A-03 named, now between "
      "draft line 219 and draft line 714")
claim("M4", rep_verdict == "unsettled",
      "a true representation claim that declares no map class is unsettled under draft lines 248 "
      "and 714, since a class excluding the produced transport is a consistent completion; a claim "
      "that is false under the unrestricted class stays false")
print("all claims hold" if ok else "some claim fails")
sys.exit(0 if ok else 1)
