"""Batch 4 drafting check: provenance after a represented choice, the restatement judgment,
the institutional record and newness at a setting.

Bears on: findings N4-04, N4-01, C-06 and C-05; questions R4.3 (option A), R4.2 (option A),
R4.9 (option A) and R4.6 (option A), as amendments 4.06 to 4.08, 4.28 and 4.29, 4.10, 4.31
and 4.21 of semantics/spec/05_revision/batch_4/03_amendments.md word them.

Definitions encoded, word for word where quoted, from the candidate draft
(.superpowers/audit/2026-12-10-revision/revision/batch_4/candidate/cfs_revision_draft.md):
  Draft line 258: the clauses are read in order, and the first that applies is t's provenance.
  Draft line 260 (Selected): "No member of the history represents t, H, or rho."
  Draft line 264 (Constructed): an episode whose construction witness prepares t, with t or
    its target available as a represented target.
  Draft line 266 (Induced): a builder that is selected or constructed; "A learner that
    retains among candidate transports by a condition, representing neither the candidates
    nor the condition, is a selection process".
  Draft line 268 (Declared) and draft line 270 (Accidental): "A choice or retention of a
    transport by a participant or process that represents it, among candidates that the
    chooser did not prepare, prepares nothing ... the transport keeps the provenance its
    preparation gave it ... a transport that no process of these kinds prepared is
    accidental, and so makes nothing represent".
  Draft line 292: a selected transport can direct when its retention depended on tracking.
  Draft line 311: "An accidental one makes nothing represent".
  Draft line 610: lineage cases (unrepresented comparisons: selected at the lineage;
    represented criticism with no preparing episode: the variant keeps its preparation's
    provenance, and a practice of unprepared variants is accidental at the lineage).
  Draft line 362: the restatement judgment is a declared input of an account claim.
  Draft line 714: the completion rule: a verdict depends on its missing inputs when two ways
    of supplying them give different verdicts; otherwise it is settled.
  Draft line 612: institutional attribution needs a record of five organizations; a record
    lacking one leaves the attribution unsettled wherever its verdict depends on it.
  Draft line 551: deployment, the repertoire and (New) are read at the declared participant
    setting.

The cases are small hand-built records, not a search over all histories; they show the
clauses deciding the cases the batch names, and are evidence, not proofs.

Run: python3 -I b4d_reasoner_amended.py   (well under a second)
"""
import sys
from itertools import product

results = []


def claim(text, value):
    results.append(bool(value))
    print(("HOLDS   " if value else "FAILS   ") + text)


# ---- provenance (draft lines 258 to 270) ---------------------------------------------
def provenance(rec):
    """rec: a record of how t came to be.
    keys: retained_by ('none' | 'unrepresented' | 'represented'), episode_prepares (bool),
    builder (None | 'selected' | 'constructed'), declared (bool), prepared_by (provenance its
    preparation gave it, or None)."""
    # Selected: retained by a condition and no member of the history represents t.
    if rec.get("retained_by") == "unrepresented":
        return "selected"
    if rec.get("episode_prepares"):
        return "constructed"
    if rec.get("builder") in ("selected", "constructed"):
        return rec["builder"] + "-induced"
    if rec.get("declared"):
        return "declared"
    # Accidental clause, with the represented-choice sentence of draft line 270.
    if rec.get("retained_by") == "represented":
        return rec.get("prepared_by") or "accidental"
    return "accidental"


def can_represent(prov, tracked):
    """Draft line 292 (selected needs tracking), line 311 (accidental and declared make nothing represent)."""
    if prov in ("accidental", "declared"):
        return False
    if prov in ("selected", "selected-induced"):
        return tracked
    return True  # constructed or constructed-induced: further conditions of (R) not modelled


claim("a learner retaining by a condition it does not represent is selection (draft line 266)",
      provenance({"retained_by": "unrepresented"}) == "selected")
claim("a represented choice among candidates prepared by an episode keeps 'constructed' (draft line 270)",
      provenance({"retained_by": "represented", "prepared_by": "constructed"}) == "constructed")
claim("a represented choice among candidates a selection prepared keeps 'selected'",
      provenance({"retained_by": "represented", "prepared_by": "selected"}) == "selected")
claim("a represented choice among unprepared candidates leaves t accidental (draft line 270)",
      provenance({"retained_by": "represented", "prepared_by": None}) == "accidental")
PREP_ALONE = {"constructed": {"episode_prepares": True}, "selected": {"retained_by": "unrepresented"},
              "declared": {"declared": True}, None: {}}
claim("a represented choice adds nothing: with it, t has the provenance its preparation alone gives",
      all(provenance({"retained_by": "represented", "prepared_by": p}) == provenance(PREP_ALONE[p])
          for p in PREP_ALONE))

# ---- lineages (draft line 610), and the consequence ruling 2 asks to state ---------------
lineage_unrep = provenance({"retained_by": "unrepresented"})
lineage_crit_unprepared = provenance({"retained_by": "represented", "prepared_by": None})
claim("practice kept by unrepresented comparisons: selected at the lineage", lineage_unrep == "selected")
claim("practice of unintended variants kept by represented criticism: accidental at the lineage",
      lineage_crit_unprepared == "accidental")
claim("the first can represent at the lineage when its retention tracked (draft line 292)",
      can_represent(lineage_unrep, tracked=True))
claim("the second represents nothing at the lineage, whatever the criticism tracked (draft line 311)",
      not can_represent(lineage_crit_unprepared, tracked=True))
claim("so the practice kept by the more critical process gets less at the lineage (reported in section 9)",
      can_represent(lineage_unrep, True) and not can_represent(lineage_crit_unprepared, True))
claim("a variant designed in a preparing episode with the practice represented is constructed (draft line 610)",
      provenance({"episode_prepares": True}) == "constructed")


# ---- completion over the restatement judgment (draft lines 362 and 714) ------------------
def account(other_conditions_hold, judgment_no_restatement):
    """(E): the account holds when its other conditions hold and no component merely restates."""
    return other_conditions_hold and judgment_no_restatement


def completed(verdict_fn, supplied):
    """Draft line 714: settled when every way of supplying the missing input gives one verdict."""
    ways = [supplied] if supplied is not None else [True, False]
    vs = {verdict_fn(w) for w in ways}
    return vs.pop() if len(vs) == 1 else "unsettled"


claim("judgment not stated, other conditions hold: the account is unsettled",
      completed(lambda j: account(True, j), None) == "unsettled")
claim("judgment not stated, another condition fails: the negative verdict is settled",
      completed(lambda j: account(False, j), None) is False)
claim("judgment stated (no component restates): the positive verdict is settled and states it",
      completed(lambda j: account(True, j), True) is True)
claim("judgment stated (a component restates the answer, as in 'p because p'): the account fails",
      completed(lambda j: account(True, j), False) is False)

# ---- institutional record (draft line 612) ----------------------------------------------
ORGS5 = ("access", "interpretation", "responsibility", "retrieval", "correction")


def ek_institution(adequate, deployable, record):
    """(EK) for an institution: adequate and deployable, with every recorded organization shown."""
    return adequate and deployable and all(record[o] for o in ORGS5)


def complete_record(adequate, deployable, partial):
    missing = [o for o in ORGS5 if o not in partial]
    vs = set()
    for vals in product((True, False), repeat=len(missing)):
        rec = dict(partial)
        rec.update(zip(missing, vals))
        vs.add(ek_institution(adequate, deployable, rec))
    return vs.pop() if len(vs) == 1 else "unsettled"


partial = {o: True for o in ORGS5 if o != "correction"}
claim("record lacks correction, all else holds: institutional (EK) is unsettled",
      complete_record(True, True, partial) == "unsettled")
claim("record lacks correction, the account is not adequate: the negative verdict is settled",
      complete_record(False, True, partial) is False)
claim("public acceptance alone (no record, no account) gives no instance of (EK)",
      complete_record(False, False, {}) is False)

# ---- newness at the declared setting (draft line 551) ----------------------------------
deployed_with = {"c": {"tutor"}}  # content c deployed before only with a tutor present


def in_repertoire(content, setting):
    return any(help_ <= setting for help_ in [deployed_with.get(content, None)] if help_ is not None)


def new(content, setting):
    return not in_repertoire(content, setting)


claim("c, deployed before only with a tutor, is in the repertoire at the setting with the tutor",
      in_repertoire("c", {"tutor"}))
claim("c is not in the repertoire at a setting without the tutor, so (New) can hold there",
      new("c", set()))

sys.exit(0 if all(results) else 1)
