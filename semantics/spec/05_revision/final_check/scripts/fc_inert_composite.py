#!/usr/bin/env python3
# LLM-assisted. Final check of the CFS revision, formal core (01_formal_core.md).
#
# Bears on: finding FC-09 (draft line 572, the description of inert added pairs by
# solutions, stated as a sufficient condition) and handed-over point 11; question R4.7,
# option A, as rulings 5 and 12 of batch 4 word it.
#
# Encodes, from the draft semantics/spec/05_revision/draft/cfs_revision_draft.md:
#   - organizations, components, assignment, edits with their own relations, Sol (lines 111
#     to 121); an edit keeps the relation of every component it does not replace (line 115);
#     composition of edits is a partial operation on edits, and nothing fixes the relations
#     under a composite from those under its factors (line 111);
#   - a transport with pi, tau, anchors and exposed ports (line 246);
#   - (F1), (F2) with tau(1) = 1 and tau(a2 a1) = tau(a2) tau(a1), and (A) with a reading of
#     each solution (lines 334, 340, 348, 350);
#   - inertness through the candidates (line 572): an added pair is inert when removing it
#     changes no candidate that satisfies (F1), (F2) and (A), a candidate on the larger
#     contract being compared with its restriction to the smaller; and the sufficient
#     condition by solutions (same line).
#
# The text does not fix the domain of tau. Two readings are checked:
#   R-total:    tau is defined on every edit of the source, the homomorphism condition is
#               required wherever a composite is defined, and a candidate is compared with
#               its restriction to the edits of the smaller contract;
#   R-contract: tau is defined on the edits that occur in the contract, and the homomorphism
#               condition is required wherever the two factors and the composite are in its
#               domain; a candidate on the larger contract extends tau to the added edit.
#
# Universe: the one case built below (one port of two values on each side, one component on
# each side, one boundary), searched exhaustively over every tau into the six model edits,
# plus a control without the composite. A finite check of one stated counterexample, not a
# proof of anything general. A plain run takes well under a second.
import itertools
import sys

# ---- target D: port u in {0,1}; component j assigns u; footprint {u}
D_EDITS = ["1", "a", "a2", "c", "ca", "ca2"]           # a2 is a renamed duplicate of a
D_REL = {"1": {0, 1}, "a": {0}, "a2": {0}, "c": {1}, "ca": {1}, "ca2": {1}}
D_COMP = {("c", "a"): "ca", ("c", "a2"): "ca2"}        # partial composition (besides identity)

# ---- model E: port w in {0,1}; component k; footprint {w}
E_EDITS = ["1", "e0", "e0x", "e1", "e1e0", "e1e0x"]
E_REL = {"1": {0, 1}, "e0": {0}, "e0x": {1}, "e1": {1}, "e1e0": {1}, "e1e0x": {1}}
E_COMP = {("e1", "e0"): "e1e0", ("e1", "e0x"): "e1e0x"}

PI = {0: 0, 1: 1}      # pi_w = identity on values; k is anchored to {j}, exposed ports {u}


def compose(table, x, y):
    if x == "1":
        return y
    if y == "1":
        return x
    return table.get((x, y))


def homomorphic(tau):
    dom = set(tau)
    for x in dom:
        for y in dom:
            xy = compose(D_COMP, x, y)
            if xy is None or xy not in dom:
                continue
            img = compose(E_COMP, tau[x], tau[y])
            if img is None or img != tau[xy]:
                return False
    return tau.get("1", "1") == "1"


def faithful_at(tau, a):
    # One component on each side, no background: (F1) for U = {k} and (F2) coincide.
    lhs = {PI[v] for v in D_REL[a]}
    rhs = E_REL[tau[a]]
    # (A): the query reads u (a reading of each solution, not of the pair); the induced
    # reading reads w; gamma is the set of readings.
    ans_d = set(D_REL[a])
    ans_e = set(E_REL[tau[a]])
    return lhs == rhs and ans_d == ans_e


def satisfies(tau, contract):
    return homomorphic(tau) and all(faithful_at(tau, a) for a in contract)


def taus(domain):
    for img in itertools.product(E_EDITS, repeat=len(domain)):
        yield dict(zip(domain, img))


def inert_by_candidates(small, added, reading):
    """Removing `added` changes no satisfying candidate, compared by restriction."""
    large = small + [added]
    dom_small = sorted(set(small) | {"1"})
    if reading == "R-total":
        # tau is total and homomorphic wherever a composite is defined; a candidate on the
        # larger contract is compared with its restriction to the edits of the smaller one.
        restrict = lambda t: tuple(sorted((k, v) for k, v in t.items() if k in dom_small))
        r_small = {restrict(t) for t in taus(D_EDITS) if satisfies(t, small)}
        r_large = {restrict(t) for t in taus(D_EDITS) if satisfies(t, large)}
        return r_small == r_large
    dom_large = sorted(set(large) | {"1"})
    sat_small = [t for t in taus(dom_small) if satisfies(t, small)]
    sat_large = [t for t in taus(dom_large) if satisfies(t, large)]
    restricted = {tuple(sorted((k, v) for k, v in t.items() if k in dom_small)) for t in sat_large}
    return {tuple(sorted(t.items())) for t in sat_small} == restricted


def sufficient_condition(small, added, matched):
    # matched pair in the contract at the same boundary; the target's solutions under the
    # added and matched edits agree for every set of components and for the whole (one
    # component here), and the query reads each solution alike at both pairs.
    return matched in small and D_REL[added] == D_REL[matched]


claims = []
small = ["1", "a", "c", "ca2"]          # the composite c.a2 is already in the contract
claims.append(("the added pair (a2,b) meets the sufficient condition of draft line 572 with "
               "matched pair (a,b), the composite c.a2 being in the contract",
               sufficient_condition(small, "a2", "a")))
for reading in ("R-total", "R-contract"):
    claims.append((f"[{reading}] with c.a2 in the contract, (a2,b) is NOT inert by the "
                   "definition through candidates (a candidate that translates c.a2 to "
                   "e1.e0x satisfies on the smaller contract and has no extension)",
                   not inert_by_candidates(small, "a2", reading)))
control = ["1", "a", "c"]
for reading in ("R-total", "R-contract"):
    claims.append((f"[{reading}] control: without the composite, (a2,b) is inert by the "
                   "definition, as the sufficient condition says",
                   inert_by_candidates(control, "a2", reading)))

ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
