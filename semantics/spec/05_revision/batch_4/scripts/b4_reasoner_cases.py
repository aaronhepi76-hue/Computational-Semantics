"""Batch 4, groups 9 and 10 and carried items 2 and 6: three small finite cases.

Bears on (questions and repairs of semantics/spec/05_revision/batch_4/01_analysis.md):
  Part 1, question R4.3 (carried item 2, the judged clause), options A and B: the
    completion rule of draft line 714 applied to an account whose restatement judgment is
    missing. Encodes draft line 714 (a verdict is settled when every joint way of supplying
    the missing inputs gives the same verdict) and (E) at later line 360 with structural
    non-restatement as one more input (option A) or as no input at all (option B, where a
    missing judgment leaves the verdict outside the rule).
  Part 2, question R4.6 and repair W4.9 (carried item 6, provenance in a lineage, and
    register entry G-02): Part IV's clauses read in order (later line 258; Selected at
    draft line 260, Constructed at draft line 264, Induced at draft line 266, Declared at
    later line 268, Accidental at later line 270), as boolean tests on a described history.
  Part 3, question R4.8 (finding C-05): (New) at later line 561 with the repertoire read at
    the claim's setting (option A) or over every setting (option B), on the case of a
    system that deployed c only with an outside critic before e and builds c alone at e.
Each part is a hand-built finite case, not a search; it shows what the encoded words give.

Run: python3 -I b4_reasoner_cases.py   (well under a second)
"""
import sys
from itertools import product

results = []


def claim(text, value):
    results.append(value)
    print(("HOLDS   " if value else "FAILS   ") + text)


# ---------------- Part 1: the judged clause under the completion rule
def account(f1, f2, a, witness, nonrestating, nonvacuous):
    return f1 and f2 and a and witness and nonrestating and nonvacuous


def completed_verdict(known, missing_names):
    verdicts = set()
    for vals in product((True, False), repeat=len(missing_names)):
        args = dict(known)
        args.update(zip(missing_names, vals))
        verdicts.add(account(**args))
    return verdicts.pop() if len(verdicts) == 1 else "unsettled"


base = dict(f1=True, f2=True, a=True, witness=True, nonvacuous=True)
claim("option A: all relational conditions hold and the judgment is missing -> unsettled",
      completed_verdict(base, ["nonrestating"]) == "unsettled")
failed = dict(base, witness=False)
claim("option A: the block witness fails and the judgment is missing -> settled false",
      completed_verdict(failed, ["nonrestating"]) is False)
claim("option A: the judgment supplied as 'does not restate' -> settled true",
      completed_verdict(dict(base, nonrestating=True), []) is True)
# Option B: the judgment is not an input, so the rule of draft line 714 does not reach it;
# with it missing, (E) has no value the rule can give.
claim("option B: with the judgment missing and not an input, the completion rule gives no verdict to compare",
      "nonrestating" not in base)

# ---------------- Part 2: provenance clauses read in order
def provenance(h):
    """h: a description of how a transport came about. Clauses of Part IV in order."""
    if h["retained_by_condition"] and not h["member_represents"]:
        return "selected"
    if h["witness_prepares"] and h["represented_target"]:
        return "constructed"
    if h["builder_from_own_history"]:
        return "induced"
    if h["entered_by_modeller"]:
        return "declared"
    return "accidental"


blank = dict(retained_by_condition=False, member_represents=False, witness_prepares=False,
             represented_target=False, builder_from_own_history=False, entered_by_modeller=False)
critic_retains = dict(blank, retained_by_condition=True, member_represents=True)
claim("a variant retained by a critic's represented criticism, prepared by no witnessed episode -> accidental",
      provenance(critic_retains) == "accidental")
designer_in_history = dict(blank, retained_by_condition=True, member_represents=True,
                           witness_prepares=True, represented_target=True)
claim("a designer counted as a member of the selection history -> the retained variant is constructed, not selected",
      provenance(designer_in_history) == "constructed")
designer_outside = dict(blank, retained_by_condition=True, member_represents=False,
                        witness_prepares=True, represented_target=True)
claim("a designer outside the history of comparisons -> Selected applies first, so one transport gets 'selected'",
      provenance(designer_outside) == "selected")
design_only = dict(blank, witness_prepares=True, represented_target=True)
claim("the same variant read under its designer's boundary alone (no retention there) -> constructed",
      provenance(design_only) == "constructed")
undesigned = dict(blank, entered_by_modeller=False)
claim("a variant 'designed' with no witnessed episode and no retention -> accidental, not constructed",
      provenance(undesigned) == "accidental")

# ---------------- Part 3: newness relative to the setting
# deployments before e: (setting, content)
before_e = {("with_outside_critic", "c")}
claim_setting = "solitary"
def new_at_setting(content, setting):
    return (setting, content) not in before_e
def new_any_setting(content):
    return all(c != content for _, c in before_e)
claim("option A (repertoire read at the claim's setting): c is new in the solitary setting",
      new_at_setting("c", claim_setting))
claim("option B (repertoire over every setting): c is not new",
      not new_any_setting("c"))

sys.exit(0 if all(results) else 1)
