#!/usr/bin/env python3
# LLM-assisted. CFS revision, closing batch, the sceptic's throwaway finite-case checks; not a proof.
#
# Bears on: question R5.1 (the owner's Decision 5 as ruling 1 of the closing batch reads it) and
# amendments 5.08, 5.17, 5.21; finding FC-16 / Derivation 11 and amendment 5.11; question R5.3
# (the owner's Decision 6) and amendment 5.32; points H-01, FC-08, FR-13.
#
# Encodes, from the candidate draft built by the sceptic
# (.superpowers/audit/2026-12-10-revision/revision/closing_batch/candidate_sceptic/cfs_revision_draft.md):
#   - line 121 (amendment 5.08): j constrains v at a pair when L_j contains a valuation of V_j and
#     omits another that differs from it at v alone; a target set is a proper subset S_v of X_v,
#     and the setting relation is {z : z_v in S_v}, "which constrains v alone";
#   - line 354 (amendment 5.17): every read port assigned; each assigner constrains its port on
#     the pairs of C (self-checks, so translated pairs are the pairs of C); a witness (a,b) has
#     (1,b) in C, replaces no component that assigns a read port and none that constrains one on
#     C, and the answer differs from its value at (1,b); for comparison, the witness clause as it
#     stood before the batch (no replaced component assigns a read port; answer changes);
#   - line 461 (Part VII, explanations that remove structure): a target where the effect is held at
#     zero by a blocker and couplings set to zero; the contract switches the couplings on,
#     replacing whatever blocks them;
#   - line 451 (amendment 5.21): the bound "mass >= 0" on a domain of nonnegative values only;
#   - line 252 (amendment 5.11) and line 855 (Derivation 11, condition 3): the condition compares
#     the anchors' solutions with and without the assembly background, projected onto the exposed
#     ports, for any exposure-complete designation;
#   - lines 559 to 561 (New), 549 (RepSet), 574 to 576 (G), 584 (amendment 5.32), 601 to 604 (EK):
#     a timeline of states, newness read against the repertoire strictly before e.
# Universe: two to four ports of two or three values, explicit relations; the search for 5.11
# enumerates every relation of the anchor on three binary ports and of a background on two
# binary ports (256 x 16 cases). Runs in a few seconds.
import itertools
import sys

claims = []


def constrains(rel, fp, dom, v):
    """line 121: rel contains a valuation and omits another differing at v alone."""
    others = [p for p in fp if p != v]
    for vals in itertools.product(*(dom[p] for p in others)):
        base = dict(zip(others, vals))
        seen = set()
        for x in dom[v]:
            z = dict(base); z[v] = x
            seen.add(bool(rel(z)))
        if len(seen) == 2:
            return True
    return False


# (1) Amendment 5.08: a setting relation with an empty target set constrains no port.
dom = {"v": (0, 1, 2), "u": (0, 1)}
empty_set_rel = lambda z: z["v"] in ()
nonempty_set_rel = lambda z: z["v"] in (1,)
claims.append(("5.08: the setting relation with the empty target set (a proper subset of X_v) constrains v by line 121's definition",
               constrains(empty_set_rel, ("v", "u"), dom, "v") is False))
# The claim above is expected to be False -> we assert the conflict exists (constrains is False).
claims[-1] = ("5.08: with the empty target set the setting relation constrains no port, so 'which constrains v alone' is false there",
              constrains(empty_set_rel, ("v", "u"), dom, "v") is False and constrains(empty_set_rel, ("v", "u"), dom, "u") is False)
claims.append(("5.08: with a nonempty proper target set the setting relation constrains v and not u",
               constrains(nonempty_set_rel, ("v", "u"), dom, "v") and not constrains(nonempty_set_rel, ("v", "u"), dom, "u")))


# (2) Line 461 under amendment 5.17: an eliminative account whose blocker holds the effect port.
def sol(doms, comps, a):
    ports = list(doms)
    out = []
    for vals in itertools.product(*(doms[p] for p in ports)):
        z = dict(zip(ports, vals))
        if all(c[1].get(a, c[1]["1"])(z) for c in comps.values()):
            out.append(z)
    return out


def answer(doms, comps, a, q):
    return frozenset(tuple(z[p] for p in q) for z in sol(doms, comps, a))


def nc_new(doms, comps, assign, edits, C, q):
    for v in q:
        if v not in assign:
            return "fails"
    for v, c in assign.items():
        fp, tab = comps[c]
        if not any(constrains(tab.get(a, tab["1"]), fp, doms, v) for a in C):
            return "fails"
    for a in C:
        if a == "1":
            continue
        bad = False
        for c in edits[a]:
            fp, tab = comps[c]
            if any(assign.get(v) == c for v in q):
                bad = True
            for v in q:
                if v in fp and any(constrains(tab.get(x, tab["1"]), fp, doms, v) for x in C):
                    bad = True
        if not bad and answer(doms, comps, a, q) != answer(doms, comps, "1", q):
            return "witness"
    return "fails"


def nc_old(doms, comps, assign, edits, C, q):
    for a in C:
        if a == "1":
            continue
        if any(assign.get(v) in edits[a] for v in q):
            continue
        if answer(doms, comps, a, q) != answer(doms, comps, "1", q):
            return "witness"
    return "fails"


B = (0, 1)
# Source s fixed at 1, coupling c set to 0, law y = s*c assigns y; a blocker holds y at 0.
elim_doms = {"s": B, "c": B, "y": B}
elim_comps = {
    "Src": (("s",), {"1": lambda z: z["s"] == 1}),
    "Coup": (("c",), {"1": lambda z: z["c"] == 0, "on": lambda z: z["c"] == 1}),
    "Law": (("s", "c", "y"), {"1": lambda z: z["y"] == z["s"] * z["c"]}),
    "Block": (("y",), {"1": lambda z: z["y"] == 0, "on": lambda z: True}),
}
elim_assign = {"s": "Src", "c": "Coup", "y": "Law"}
elim_edits = {"1": set(), "on": {"Coup", "Block"}}
C = ["1", "on"]
claims.append(("line 461: switching the coupling on changes the effect (the answer moves)",
               answer(elim_doms, elim_comps, "on", ("y",)) != answer(elim_doms, elim_comps, "1", ("y",))))
claims.append(("line 461 before the batch: the switch-on edit witnesses (it replaces no assigner of y)",
               nc_old(elim_doms, elim_comps, elim_assign, elim_edits, C, ("y",)) == "witness"))
claims.append(("line 461 under 5.17: a blocker that holds y without assigning it makes the switch-on edit no witness",
               nc_new(elim_doms, elim_comps, elim_assign, elim_edits, C, ("y",)) == "fails"))
# The same eliminative case with the blocker on the coupling port only: a witness.
elim2 = dict(elim_comps); del elim2["Block"]
claims.append(("line 461 under 5.17: with the blocker acting on the coupling port only, the switch-on edit witnesses",
               nc_new(elim_doms, elim2, elim_assign, {"1": set(), "on": {"Coup"}}, C, ("y",)) == "witness"))

# (3) Amendment 5.21: the bound "x >= 0" on a domain of nonnegative values only constrains nothing.
claims.append(("5.21: a nonnegativity bound on a domain {0,1,2} constrains no port, so it cannot assign the mass under 5.17",
               not constrains(lambda z: z["x"] >= 0, ("x",), {"x": (0, 1, 2)}, "x")))
claims.append(("5.21: the same bound on a domain {-1,0,1,2} constrains the mass",
               constrains(lambda z: z["x"] >= 0, ("x",), {"x": (-1, 0, 1, 2)}, "x")))

# (4) Amendment 5.11: condition 3 of Derivation 11 gives one verdict for every exposure-complete
# designation. Anchor k on ports p, q, r (binary); assembly background g on q and s (binary);
# q is the port the anchor shares with the rest; the maps compute from p. Designations {p, q}
# and {p, q, r} are both exposure-complete.
def proj(S, ports):
    return frozenset(tuple(z[p] for p in ports) for z in S)

vals3 = list(itertools.product(B, B, B))
vals2 = list(itertools.product(B, B))
mismatch = 0
cases = 0
for kmask in range(1 << 8):
    krel = {v for i, v in enumerate(vals3) if kmask >> i & 1}
    for gmask in range(1 << 4):
        grel = {v for i, v in enumerate(vals2) if gmask >> i & 1}
        without = [dict(p=p, q=q, r=r, s=s) for (p, q, r) in krel for s in B]
        with_g = [z for z in without if (z["q"], z["s"]) in grel]
        v_small = proj(with_g, ("p", "q")) == proj(without, ("p", "q"))
        v_large = proj(with_g, ("p", "q", "r")) == proj(without, ("p", "q", "r"))
        cases += 1
        if v_small != v_large:
            mismatch += 1
claims.append((f"5.11: condition 3 gives the same verdict on the designations {{p,q}} and {{p,q,r}} in all {cases} cases",
               mismatch == 0))

# (5) Amendment 5.32: an instance of (G) 'for s at e' against (EK)'s Origin at e_c.
# States 0..4 in order; e_c = 1, xi' = 2, e = 4. c is deployable (nontrivially) from state 2 on.
deployable_from = 2
repset = {x: ({"c"} if x >= deployable_from else set()) for x in range(5)}
def new(c, e):
    return not any(c in repset[x] for x in range(e))   # RepSet before e: states strictly before e
e_c, xi_p, e = 1, 2, 4
claims.append(("5.32: New(s,c,h,e_c) holds, so (EK)'s conjunct Origin(s,c,p,h,e_c) can hold",
               new("c", e_c)))
claims.append(("5.32: New(s,c,h,e) fails once c is deployed at xi' strictly before e, so no instance of (G) for c 'at e' exists",
               not new("c", e)))
claims.append(("5.32: with xi' = e the instance at e is possible, so the pin forces the deploying state to be e itself",
               (lambda: not any("c" in ({"c"} if x >= 4 else set()) for x in range(4)))()))

ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
