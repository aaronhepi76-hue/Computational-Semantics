#!/usr/bin/env python3
# LLM-assisted. Final check of the CFS revision: the sceptic's verdicts (03_verdicts.md).
#
# Bears on: Derivation 3 and its corollary (draft lines 783 to 789), tried once more;
# question R3.3 and amendment 3.17 (one combining rule common to every member).
#
# Encodes, from semantics/spec/05_revision/draft/cfs_revision_draft.md:
#   - line 787: if every member's value at a composite edit, under a fixed boundary, is fixed
#     by its values at the factors through one combining rule R common to every member, then a
#     member's values on H fix its values at every composite of edits that occur in H; proof
#     "by induction on the number of factors";
#   - line 783: a differing survivor must agree with t at every pair of H.
# Reading W (the one the proof's induction uses): a member has a value at every edit of the
# source, intermediate composites included, and v(xy) = R(v(x), v(y)) wherever xy is defined.
# Reading C (the narrow one): a member has values only at the pairs of the contract C, and the
# rule constrains a composite only through a split both of whose factors are in C.
# Universe: edits are the words of length 1 to 3 over {e1, e2} (composition is
# concatenation, defined up to length 3); values in {0, 1}; every binary rule R (16);
# every value function satisfying R (reading W). Reading C: C = {e1, e2, e1e2e1}, H = {e1, e2}.
# A search with no counterexample is evidence, not a proof. Runs in a few seconds.
import itertools
import sys

GEN = ["e1", "e2"]
WORDS = [w for n in (1, 2, 3) for w in itertools.product(GEN, repeat=n)]
SPLITS = {w: [(w[:i], w[i:]) for i in range(1, len(w))] for w in WORDS}

bad = 0
members_checked = 0
for rbits in itertools.product((0, 1), repeat=4):
    R = lambda x, y: rbits[2 * x + y]
    members = []
    # a member is fixed by its values at the generators once R is applied; but the reading
    # asks only that values satisfy R at every split, so enumerate generator values and
    # derive, rejecting where two splits disagree (R not consistent there).
    for g in itertools.product((0, 1), repeat=len(GEN)):
        v = {(e,): g[i] for i, e in enumerate(GEN)}
        consistent = True
        for w in sorted(WORDS, key=len):
            if len(w) == 1:
                continue
            vals = {R(v[a], v[b]) for a, b in SPLITS[w]}
            if len(vals) != 1:
                consistent = False
                break
            v[w] = vals.pop()
        if consistent:
            members.append(v)
    members_checked += len(members)
    for m1, m2 in itertools.product(members, members):
        if all(m1[(e,)] == m2[(e,)] for e in GEN) and any(m1[w] != m2[w] for w in WORDS):
            bad += 1

# Reading C: values only on C; the only split of e1e2e1 is (e1, e2e1) or (e1e2, e1), and
# neither e2e1 nor e1e2 is in C, so R constrains nothing there.
C_members = [{"e1": a, "e2": b, "e1e2e1": c} for a, b, c in itertools.product((0, 1), repeat=3)]
narrow_cex = any(m1["e1"] == m2["e1"] and m1["e2"] == m2["e2"] and m1["e1e2e1"] != m2["e1e2e1"]
                 for m1, m2 in itertools.product(C_members, C_members))

claims = [
    (f"reading W: {members_checked} members over 16 rules; members that agree on H agree at "
     "every composite of edits of H (no counterexample on this universe)", bad == 0),
    ("reading C (not the one the proof uses): two members agree on H and differ at e1e2e1, so "
     "the corollary needs values at intermediate composites, which reading W gives",
     narrow_cex),
]
ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
