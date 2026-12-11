#!/usr/bin/env python3
# LLM-assisted. Batch 3 of the CFS revision (transports): second sceptic's re-check after
# the repair round of 03_amendments.md.
#
# Bears on the items the first sceptic faulted (04_verdicts.md, sections 2 to 7):
# amendments 3.01 (findings B-04, B-03; R3.2, option A; ruling 5), 3.03 and 3.14
# (C-09, N3-05; R3.1, option B; rulings 1, 6 and 9), 3.04 (N3-03; R3.2; ruling 7),
# 3.11 (C-15, G-05; R3.6, option A; ruling 8), 3.18 (B-10; ruling 10), 3.20 (N3-04;
# ruling 12), 3.26 (B-04; ruling 11) and the new amendments 3.27 and 3.28 (B-09, C-08;
# R3.4, option A; ruling 13).
#
# It encodes no semantics. It reads the candidate draft built for the re-check
# (.superpowers/audit/2026-12-10-revision/revision/batch_3/candidate_recheck/
# cfs_revision_draft.md) and checks, line by line, that each faulted wording is gone and
# that each correction the rulings call for is present: draft lines 31, 248, 252, 610,
# 638, 710, 718, 825, 841, 863 and 878. The semantic claims behind 3.26 and 3.20 are
# checked by sk_b3_compose_edits.py (claims C1 to C4) and b3r_first_step_translation.py
# (claims F1 to F4), which this script does not repeat. Runs in well under a second.
# Exit status 0 only if every claim holds.
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[6]
DRAFT = ROOT / ".superpowers/audit/2026-12-10-revision/revision/batch_3/candidate_recheck/cfs_revision_draft.md"


def line(lines, n):
    return lines[n - 1]


def main():
    if not DRAFT.exists():
        print("FAILS T0 candidate draft not found at", DRAFT)
        return 1
    lines = DRAFT.read_text(encoding="utf-8").split("\n")
    claims = []

    l31 = line(lines, 31)
    claims.append(("T1", "draft line 31 claims the category only for what Derivation 11 takes as objects and arrows, and no longer names the wider class",
                   "that Derivation 11 takes as objects and arrows form a category" in l31
                   and "constrains none of their other components, with the faithful transports between them" not in l31))

    l248 = line(lines, 248)
    claims.append(("T2", "draft line 248 excludes the mechanistic claim from the claims that declare their class, in its own words, and keeps (R) among them",
                   "A claim that ranges over transports, other than a mechanistic claim, such as a representation claim (R)" in l248
                   and "or a mechanistic claim (Part XII), declares" not in l248))

    l638 = line(lines, 638)
    claims.append(("T3", "draft line 638 no longer speaks of a declared class and defines the class the claim ranges over",
                   "declared class" not in l638
                   and "outside the class the claim ranges over" in l638
                   and "ranges over the whole supplied class" in l638))

    claims.append(("T4", "no line of the draft still speaks of 'the declared class' in the sense of a mechanistic claim's class",
                   not any("the declared class" in x for x in lines)))

    l252 = line(lines, 252)
    i_list = l252.find(r"\(\tau'\tau\) and \(\sigma'\sigma\), where")
    i_def = l252.find(r"for any organization and set \(U\) of its active components, \(V_{\langle U\rangle}\)")
    claims.append(("T5", "draft line 252 finishes the list of three translations before defining the port set, and defines it with U, not Gamma",
                   i_list != -1 and i_def != -1 and i_list < i_def
                   and r"set \(\Gamma\) of its active components" not in l252))

    l610 = line(lines, 610)
    claims.append(("T6", "draft line 610 indexes the practice's selected provenance at the lineage, drops the critic's construction, and gives constructed provenance only with a construction witness",
                   "the retained practice has, at the lineage, selected provenance" in l610
                   and "owned by the critic" not in l610
                   and "has the provenance of the layer that retained it" not in l610
                   and "where an episode's construction witness prepares the retained variant" in l610
                   and "no provenance is assigned beyond what the clauses of Part IV give" in l610))

    l825 = line(lines, 825)
    claims.append(("T7", "draft line 825 marks the list as examples and names the obligations of a repair",
                   "(among them its map class" in l825 and "the obligations of a repair" in l825))

    l841 = line(lines, 841)
    claims.append(("T8", "draft line 841 states the translation of a first-step displacement or velocity edit and of an occlusion",
                   "translates one at the first step into the same change of the component for that thing's initial state" in l841
                   and "translates an occlusion of a cell into the edit of the readout component" in l841))

    l878 = line(lines, 878)
    claims.append(("T9", "draft line 878 states that an arrow from an object is faithful from its assembled source and that two arrows compose to an arrow",
                   r"an arrow from an object \(E\) is faithful from \(E|\langle\Gamma\rangle\)" in l878
                   and "the composite of two arrows is an arrow" in l878))

    l710 = line(lines, 710)
    l718 = line(lines, 718)
    claims.append(("T10", "draft lines 710 and 718 name both subjects of malfunction and limit",
                   "the malfunction and limit of a physical organization, from its operating conditions, production and history (Part XII)" in l710
                   and "the malfunction and limit of a physical organization on its operating conditions, production and history (Part XII)" in l718))

    l863 = line(lines, 863)
    claims.append(("T11", "draft line 863 still types objects by the footprint condition and arrows by the full active set, which draft line 31 now refers to",
                   "every port of which lies in some component's footprint" in l863
                   and "whose active components are the components of \\(E\\) outside its declared background" in l863))

    ok = True
    for cid, text, holds in claims:
        print(("HOLDS " if holds else "FAILS ") + cid + " " + text)
        ok = ok and holds
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
