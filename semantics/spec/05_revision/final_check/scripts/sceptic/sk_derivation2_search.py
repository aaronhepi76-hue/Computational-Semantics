#!/usr/bin/env python3
# LLM-assisted. Final check of the CFS revision: the sceptic's verdicts (03_verdicts.md).
#
# Bears on: Derivation 2 (draft lines 773 and 775), tried once more; question R1.4 (answer
# recorded, left to the recommendation: fidelity yields kinds only where background makes no
# difference), whose amendments 1.30 to 1.32 ask the background condition on the MODEL side
# only.
#
# Encodes, from semantics/spec/05_revision/draft/cfs_revision_draft.md:
#   - line 115: a component an edit does not replace keeps its baseline relation;
#   - line 121: an edit sets a port when it replaces the assigning component by a relation
#     that constrains that port alone to a proper subset;
#   - line 127/129: subnetwork background joined whenever a subnetwork is evaluated;
#   - (F1) line 334, (F2) line 340, (A) line 350 with the plain reading of the one port;
#   - line 342: background makes no difference to k on the model side;
#   - lines 158 to 168: correspondence and the five clauses of the kind relation;
#   - line 773: Derivation 2's added hypotheses (same anchor; port and value bijections
#     carrying phi_k onto its counterpart; one-to-one correspondence of the two translations
#     of C respecting identity, composition and port-setting; aligned replacement and target
#     sets; model-side background making no difference).
# Universe: target with one port u in {0,1}, one active component j, an optional subnetwork
# background component on u (target side, allowed to make a difference), edits {1, a} at one
# boundary, a replacing j; each candidate with one port w in {0,1}, one component k, an
# optional model background component, edits {1, e1, e2} each replacing k or not, tau sending
# a to e1 or e2, phi a bijection of {0,1}. Every combination is enumerated (64 targets, 1,600
# candidates each). A search that finds no counterexample is evidence, not a proof. Runs in a
# few seconds.
import itertools
import sys

V = (0, 1)
SUBS = [frozenset(s) for r in range(3) for s in itertools.combinations(V, r)]
PROPER = [s for s in SUBS if len(s) < 2]
BIJ = [{0: 0, 1: 1}, {0: 1, 1: 0}]


def img(f, s):
    return frozenset(f[x] for x in s)


def candidates():
    for lb in SUBS:
        for e1 in [None] + SUBS:
            for e2 in [None] + SUBS:
                for h in SUBS:
                    rel = {"1": lb, "e1": lb if e1 is None else e1, "e2": lb if e2 is None else e2}
                    rep = {"1": False, "e1": e1 is not None, "e2": e2 is not None}
                    sets = {e: (rep[e] and rel[e] in PROPER) for e in rel}
                    for ta in ("e1", "e2"):
                        for phi in BIJ:
                            yield dict(rel=rel, rep=rep, sets=sets, h=h, ta=ta, phi=phi)


cases = 0
pairs = 0
bad = 0
for rb in SUBS:
    for ra in SUBS:
        for g in SUBS:
            d_rel = {"1": rb, "a": ra}
            ok = []
            for c in candidates():
                tau = {"1": "1", "a": c["ta"]}
                good = True
                for x in ("1", "a"):
                    lhs = img(c["phi"], d_rel[x] & g)          # anchor joined with target background
                    rhs = c["rel"][tau[x]] & c["h"]            # k joined with model background
                    if lhs != rhs:                            # (F1) = (F2) = (A) here
                        good = False
                        break
                    if c["rel"][tau[x]] & c["h"] != c["rel"][tau[x]]:
                        good = False                          # model side makes a difference
                        break
                if good:
                    ok.append(c)
            cases += 1
            for c1, c2 in itertools.product(ok, ok):
                gmap = {c1["phi"][x]: c2["phi"][x] for x in V}  # carries phi_k onto phi_k'
                t1, t2 = c1["ta"], c2["ta"]
                if c1["rep"][t1] != c2["rep"][t2]:
                    continue                                   # replacement alignment
                if c1["sets"][t1] != c2["sets"][t2]:
                    continue                                   # port-setting correspondence
                if c1["sets"][t1] and img(gmap, c1["rel"][t1]) != c2["rel"][t2]:
                    continue                                   # target sets correspond
                pairs += 1
                for x, y in (("1", "1"), (t1, t2)):
                    if img(gmap, c1["rel"][x]) != c2["rel"][y]:
                        bad += 1                               # clause 5 fails
                        break

claims = [
    (f"{cases} targets searched; {pairs} pairs of candidates meet every hypothesis of Derivation 2",
     pairs > 0),
    ("in every such pair, corresponding components satisfy the signature clause of the kind "
     "relation (no counterexample on this universe)", bad == 0),
]
okall = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    okall = okall and holds
sys.exit(0 if okall else 1)
