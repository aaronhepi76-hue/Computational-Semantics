r"""Batch 4 sceptic check: three textual claims of the amendments and one completion case.

Bears on: amendment 4.39 (determined repair W4.3, finding C-02: "the complete list of declared
inputs", draft line 712); amendment 4.18 (question R4.5, option B: "shared origin changes no
verdict", draft line 540); amendments 4.31 and 4.38 (question R4.9, option A, draft lines 612
and 712); amendment 4.49 (W4.11, draft line 742) against draft line 582.
Reads the candidate draft built by the sceptic:
  .superpowers/audit/2026-12-10-revision/revision/batch_4/candidate_sceptic/cfs_revision_draft.md
Pass another path as the first argument to check another build.

Definitions encoded:
  The completion rule, draft line 714: a verdict depends on its missing inputs when two joint
  ways of supplying them, each consistent with what has been supplied, give different
  verdicts; where every way gives the same verdict, the verdict is settled.
  (EK), draft lines 599 to 608: its conjuncts are CreativeCriticalEpisode, Repair, Origin,
  Account, membership in Result, Deploy and ProducesVia; none of them reads the record of
  organizations that draft line 612 asks an institutional attribution to show.

Claims (one line each; exit 0 only if all hold):
  1. Draft line 712 calls its list, with line 714's, "the complete list of declared inputs".
  2. Declared inputs named elsewhere in the draft are not in that list: the declared use task
     of Deploy (line 549), the declared contrasts of an active route (line 508), and the
     probability of truth, merit function or measure of worth that line 45 says is a declared
     input where a claim needs one.
  3. Draft line 538 makes a received leaf usable only with a reliability leaf "held
     independently of the received claim", a verdict that reads independence, while draft
     line 540 says shared origin "changes no verdict".
  4. On a finite model of the completion rule, an institutional attribution read as (EK)
     alone never depends on the record: with every conjunct of (EK) holding and the record
     missing, every way of supplying the record gives the same verdict, so the "unsettled"
     clause of line 612 never applies; read as (EK) and the record together, it does.
  5. Draft line 742 says a final presenter "inherits no contribution it reports", while draft
     line 582 says only that it "does not inherit ownership of every contribution it reports".
"""
import itertools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
DEFAULT = ROOT / ".superpowers/audit/2026-12-10-revision/revision/batch_4/candidate_sceptic/cfs_revision_draft.md"
path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
lines = path.read_text(encoding="utf-8").split("\n")


def line(n):
    return lines[n - 1]


results = []


def claim(text, ok):
    results.append(ok)
    print(("HOLDS   " if ok else "FAILS   ") + text)


l712 = line(712)
claim("draft line 712 calls the list complete",
      "are the complete list of declared inputs" in l712)
claim("draft line 549 names a declared use task U, which line 712's list omits",
      "declared use task" in line(549) and "use task" not in l712)
claim("draft line 508 reads an active route under declared contrasts, which line 712's list omits",
      "declared contrasts" in line(508) and "contrast" not in l712.replace("contrast region", ""))
claim("draft line 45 makes a probability of truth or a measure of worth a declared input where a "
      "claim needs one, and line 712's list omits it",
      "probability of truth" in line(45) and "declared input" in line(45)
      and "probability" not in l712 and "worth" not in l712)
claim("draft line 538 makes usability read independence, while line 540 says shared origin "
      "changes no verdict",
      "held independently of the received claim" in line(538)
      and "shared origin changes no verdict" in line(540))

# Claim 4: the completion rule on a two-valued record input.
EK_CONJUNCTS = ["CreativeCriticalEpisode", "Repair", "Origin", "Account", "Result", "Deploy", "ProducesVia"]


def ek(values):
    return all(values[c] for c in EK_CONJUNCTS)


def verdict_attribution(values, record_shows_all, conjunctive):
    return ek(values) and record_shows_all if conjunctive else ek(values)


def completion(values, conjunctive):
    """Record missing: compare every way of supplying it."""
    outs = {verdict_attribution(values, r, conjunctive) for r in (True, False)}
    return outs.pop() if len(outs) == 1 else "unsettled"


never_depends = all(completion(dict(zip(EK_CONJUNCTS, vs)), conjunctive=False) != "unsettled"
                    for vs in itertools.product((True, False), repeat=len(EK_CONJUNCTS)))
all_true = dict.fromkeys(EK_CONJUNCTS, True)
claim("read as (EK) alone, no assignment of (EK)'s conjuncts makes the attribution depend on a "
      "missing record, so line 612's 'unsettled' clause never applies", never_depends)
claim("read as (EK) together with the record, a missing record leaves the attribution unsettled "
      "where (EK) holds", completion(all_true, conjunctive=True) == "unsettled")
claim("the record is read by no conjunct of (EK): none of Result, ProducesVia or Deploy at "
      "draft lines 549 and 608 mentions the record of line 612",
      "record" not in line(608) and "record of the" not in line(549))

claim("draft line 742 says a final presenter inherits no contribution it reports, while draft "
      "line 582 says only that it does not inherit ownership of every contribution",
      "a final presenter inherits no contribution it reports" in line(742)
      and "does not inherit ownership of every contribution it reports" in line(582))

sys.exit(0 if all(results) else 1)
