r"""Batch 4 repair round: the reasoner's cases as the repaired amendments word them.

Bears on: question R4.9 (option A, ruling 4; amendment 4.31, draft line 612), question R4.3
(option A, rulings 2 and 6; amendment 4.29, draft line 610), question R4.11 (option B,
ruling 3; amendments 4.20, 4.59, 4.62, 4.64, 4.65; draft lines 549, 584, 712, 718, 843).
LLM-assisted. Hand-built finite records, not a search over histories or populations.

Definitions encoded (lines of the candidate draft
.superpowers/audit/2026-12-10-revision/revision/batch_4/candidate/cfs_revision_draft.md):
  Completion rule, line 714: a verdict depends on its missing inputs when two joint ways of
    supplying them give different verdicts; otherwise the common verdict is settled.
  Line 612 (4.31 as repaired): knowledge is attributed to an institution only by (EK) with
    the institution as s; the five organizations are stated with the boundary declaration
    and are not conditions beyond what (EK)'s conjuncts read; an unstated one is an
    unsupplied part of the institution's organization (a missing input, line 714).
    Which conjunct reads which organization is not asserted, except that a deployment that
    needs a retained capability of the institution reads its retrieval routes (line 652);
    the model takes that one reading and no other.
  Lines 258 to 270, Part IV's clauses read in order (Selected, Constructed, Induced,
    Declared, Accidental), with the represented-choice sentence of line 270, and line 610
    (4.29 as repaired): the practice has at the lineage the provenance the clauses give it
    from the process that prepared the retained variant.
  Lines 292 and 311: a selected (with tracking), constructed or induced transport can be
    directed and represent; an accidental one makes nothing represent.
  Line 549 (4.20 as repaired) and line 584 (4.59): the judgment that a representation is
    integrated into problem-directed activity, and the judgment that an episode contains a
    recognized difficulty, are declared inputs; unstated, the claim is unsettled wherever
    its verdict depends on them.

Each claim is printed on one line; the script exits 0 only if all hold.
"""
import itertools
import sys

results = []


def claim(text, ok):
    results.append(ok)
    print(("HOLDS   " if ok else "FAILS   ") + text)


def complete(verdict, supplied, missing, domain=(True, False)):
    """Line 714: return the settled verdict, or 'unsettled'."""
    outs = set()
    for vals in itertools.product(domain, repeat=len(missing)):
        full = dict(supplied)
        full.update(zip(missing, vals))
        outs.add(verdict(full))
    return outs.pop() if len(outs) == 1 else "unsettled"


# ---- Institutions (ruling 4, amendment 4.31) --------------------------------------
ORGS = ["access", "interpretation", "responsibility", "retrieval", "correction"]


def ek_institution(rec, rest_holds=True, deploy_needs_retrieval=True):
    """(EK) for an institution: its other conjuncts summarized by rest_holds; deployment
    reads retrieval where it needs a retained capability of the institution (line 652)."""
    def verdict(full):
        deploy = (full["retrieval"] if deploy_needs_retrieval else True)
        return rest_holds and deploy
    return verdict


def inst_verdict(stated, **kw):
    missing = [o for o in ORGS if o not in stated]
    return complete(ek_institution(stated, **kw), stated, missing)


all_present = {o: True for o in ORGS}
claim("all five stated present: the verdict is (EK)'s (holds)",
      inst_verdict(all_present) is True)
claim("all five stated present, another conjunct of (EK) fails: the verdict is (EK)'s (fails)",
      inst_verdict(all_present, rest_holds=False) is False)
no_corr = dict(all_present); no_corr["correction"] = False
claim("correction stated absent, (EK)'s conjuncts hold: knowledge is attributed (the test the "
      "analysis gave for option A)", inst_verdict(no_corr) is True)
corr_unstated = {o: True for o in ORGS if o != "correction"}
claim("correction not stated, no conjunct reads it: the verdict is (EK)'s, settled",
      inst_verdict(corr_unstated) is True)
retr_unstated = {o: True for o in ORGS if o != "retrieval"}
claim("retrieval not stated, deployment reads it, the rest holds: unsettled",
      inst_verdict(retr_unstated) == "unsettled")
claim("retrieval not stated, another conjunct fails: settled negative",
      inst_verdict(retr_unstated, rest_holds=False) is False)
no_retr = dict(all_present); no_retr["retrieval"] = False
claim("retrieval stated absent and deployment needs it: the absence defeats the attribution",
      inst_verdict(no_retr) is False)
claim("retrieval stated absent and no conjunct reads it: the verdict is (EK)'s",
      inst_verdict(no_retr, deploy_needs_retrieval=False) is True)

# ---- Provenance at the lineage (rulings 2 and 6, amendment 4.29) --------------------


def provenance(retention, prep):
    """Part IV's clauses in order, read under the lineage's boundary.

    retention: 'unrepresented' (comparisons no member represents) or 'represented'
    (criticism holding the practice as a represented target). prep: the process that
    prepared the retained variant."""
    # Selected: population, variation, retention no member of the history represents.
    if retention == "unrepresented":
        return "selected"
    # Constructed: an episode whose witness prepares t, with t or its target represented.
    if prep == "episode_with_target":
        return "constructed"
    # Induced: a selected or constructed builder (a member's process is the lineage's).
    if prep == "selected_builder":
        return "selected-induced"
    if prep == "constructed_builder":
        return "constructed-induced"
    # Declared: not a physical process. Accidental: none of the above.
    return "accidental"


def from_preparation_alone(prep):
    if prep == "episode_with_target":
        return "constructed"
    if prep == "selected_builder":
        return "selected-induced"
    if prep == "constructed_builder":
        return "constructed-induced"
    return "accidental"


def can_represent(prov, tracked=True):
    if prov == "accidental":
        return False
    if prov == "selected":
        return tracked
    return True


PREPS = ["episode_with_target", "episode_without_target", "selected_builder",
         "constructed_builder", "unintended_variation"]
claim("represented retention adds nothing: the practice's provenance at the lineage is the "
      "one its preparation alone gives, for every preparation",
      all(provenance("represented", p) == from_preparation_alone(p) for p in PREPS))
expect = {"episode_with_target": "constructed", "episode_without_target": "accidental",
          "selected_builder": "selected-induced", "constructed_builder": "constructed-induced",
          "unintended_variation": "accidental"}
for p in PREPS:
    claim(f"represented criticism, variant prepared by {p}: {expect[p]} at the lineage",
          provenance("represented", p) == expect[p])
claim("unrepresented comparisons: selected at the lineage, whatever prepared the variants",
      all(provenance("unrepresented", p) == "selected" for p in PREPS))
less = [p for p in PREPS if can_represent("selected") and
        not can_represent(provenance("represented", p))]
claim("the represented-criticism practice gets less at the lineage (can represent nothing "
      "where the comparison-kept one can) exactly where its variant was unintended or "
      "prepared in an episode without a represented target",
      sorted(less) == ["episode_without_target", "unintended_variation"])

# ---- Deployment and episodes (ruling 3) ------------------------------------------


def deploy(full):
    return full["R"] and full["CT1"] and full["integrated"]


claim("deployment, integration judgment not stated, (R) and (CT1) hold: unsettled",
      complete(deploy, {"R": True, "CT1": True}, ["integrated"]) == "unsettled")
claim("deployment, integration judgment not stated, (R) fails: settled negative",
      complete(deploy, {"R": False, "CT1": True}, ["integrated"]) is False)
claim("deployment, judgment stated: settled positive, and the verdict states it",
      complete(deploy, {"R": True, "CT1": True, "integrated": True}, []) is True)


def complete_episode(full):
    return full["difficulty"] and full["target"] and full["objection"] and full["response"]


claim("complete critical episode, difficulty judgment not stated, the rest holds: unsettled",
      complete(complete_episode, {"target": True, "objection": True, "response": True},
               ["difficulty"]) == "unsettled")
claim("complete critical episode, no objection: settled negative whatever the judgment",
      complete(complete_episode, {"target": True, "objection": False, "response": True},
               ["difficulty"]) is False)

sys.exit(0 if all(results) else 1)
