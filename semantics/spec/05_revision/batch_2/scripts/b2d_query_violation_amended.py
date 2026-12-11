"""Batch 2 of the CFS revision, drafting step: the query read through the map, violation
and surprise, as amendments 2.14 to 2.18, 2.27 to 2.30 leave them.

Bears on: finding A-06 (question R2.2, option B, amendment 2.17; determined repair W2.1,
amendments 2.10, 2.16 and 2.18); findings B-07 and B-14 (question R2.3, option A,
amendments 2.14 and 2.15); finding B-08 (determined repair W2.2, amendments 2.27 to 2.30);
Derivation 4 and the surprise of Derivation 10.

Definitions encoded, word for word as the candidate draft
(.superpowers/audit/2026-12-10-revision/revision/batch_2/candidate/cfs_revision_draft.md)
states them:
- Draft line 348 (2.16, 2.17): Ans_p(a,b) = gamma(nu[Sol_D(a,b)]); the induced reading is
  well defined when two in-scope valuations with one projected image have one reading;
  where the reading reads the pair, this is required of two solutions at one pair or at two
  pairs with one translation, and not across other pairs; gamma is applied unchanged.
- Draft line 340 (batch 1): (F2), the target side projected onto the assembled ports.
- Draft line 320 (2.14): a violation is a wrong expectation at a pair of C_t.
- Draft line 323 (2.15): the pairs of H lie in C_t.
- Draft lines 793 and 795 (2.27, 2.28): Derivation 4 on the declared contract.
- Draft line 837 (2.30) and later lines 834 and 838: Derivation 10's bounded line.

Universe of claims Q1 and V1: one target port with values {0, 1, 2}; two model ports, w
on the assembled organization and x outside it; every map of the target values to (w, x)
with w in {a, b} and x in {0, 1}; a contract of two pairs with every pair of solution sets;
the two pairs translated apart or to one pair; readings into {0, 1}, reading the pair or
not; four operations on sets of readings.  Exhaustive on that universe; for V1 the model's
solutions range over every subset of {a, b}.  A search that finds no counterexample is
evidence, not a proof.  Runs in under a minute.  Standard library only; it does not import
the harness.
"""

from __future__ import annotations

import itertools
import sys

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS ' if ok else 'FAILS '} {name}: {text}")


GAMMAS = {
    "image": lambda R: frozenset(R),
    "some1": lambda R: 1 in R,
    "all1": lambda R: all(r == 1 for r in R),
    "none1": lambda R: 1 not in R,
}
T = (0, 1, 2)
subsets = [frozenset(s) for r in range(4) for s in itertools.combinations(T, r)]


def induced(sols, proj, nu, reads_pair, same_translation):
    """Draft line 348: the induced reading at each translated pair, or None if not well
    defined.  sols: {pair: set of target values}; proj: target value -> model value."""
    groups = []
    if not reads_pair:
        groups = [[(p, z) for p in sols for z in sols[p]]]
    else:
        if same_translation:
            groups = [[(p, z) for p in sols for z in sols[p]]]
        else:
            groups = [[(p, z) for z in sols[p]] for p in sols]
    out = {p: {} for p in sols}
    for g in groups:
        seen = {}
        for p, z in g:
            y = proj[z]
            r = nu(p, z)
            if y in seen and seen[y] != r:
                return None
            seen[y] = r
        for p, _ in g:
            out[p] = seen
    return out


checked = 0
bad_A = 0
v_checked = 0
v_bad = 0
pair_reading_needs_pairwise = False
for S1, S2 in itertools.product(subsets, repeat=2):
    sols = {"p1": S1, "p2": S2}
    for wv in itertools.product("ab", repeat=3):
        proj = dict(zip(T, wv))
        for same in (False, True):
            if same and frozenset(proj[z] for z in S1) != frozenset(proj[z] for z in S2):
                continue  # (F2) at both pairs would give one translated pair two solution sets
            for reads_pair in (False, True):
                for nv in itertools.product((0, 1), repeat=6 if reads_pair else 3):
                    if reads_pair:
                        tab = {("p1", z): nv[z] for z in T}
                        tab.update({("p2", z): nv[3 + z] for z in T})
                        nu = lambda p, z, tab=tab: tab[(p, z)]
                    else:
                        nu = lambda p, z, nv=nv: nv[z]
                    ind = induced(sols, proj, nu, reads_pair, same)
                    if ind is None:
                        continue
                    if reads_pair and not same:
                        # would the union condition have rejected it?
                        if induced(sols, proj, nu, True, True) is None:
                            pair_reading_needs_pairwise = True
                    for gname, g in GAMMAS.items():
                        for p, S in sols.items():
                            model_sol = frozenset(proj[z] for z in S)  # (F2) holds
                            ans_t = g([nu(p, z) for z in S])
                            ans_m = g([ind[p][y] for y in model_sol])
                            checked += 1
                            if ans_t != ans_m:
                                bad_A += 1
                            # V1: any model solution set whose members all have readings
                            for r in range(3):
                                for M in itertools.combinations("ab", r):
                                    M = frozenset(M)
                                    if not M <= frozenset(ind[p]):
                                        continue  # expectation undefined there
                                    v_checked += 1
                                    expectation = g([ind[p][y] for y in M])
                                    if expectation != ans_t and M == model_sol:
                                        v_bad += 1  # a violation where (F2) holds

claim("Q1", bad_A == 0 and checked > 0,
      f"over {checked} pair checks, (F2) at a pair together with a well-defined induced "
      "reading gives (A) at that pair, for readings that read the pair or not and for two "
      "pairs translated apart or to one pair (exhaustive on this universe)")
claim("Q2", pair_reading_needs_pairwise,
      "a reading that reads the pair can be well defined pair by pair while two pairs "
      "translated apart give one valuation different readings, so requiring the condition "
      "across all in-scope valuations, as the earlier words did, would reject it although "
      "(A) holds")
claim("V1", v_bad == 0 and v_checked > 0,
      f"over {v_checked} expectation checks, a wrong expectation at a pair (a violation in "
      "the sense of amendment 2.14) occurs only where (F2) fails at that pair, so a "
      "violation inside the history is a failure of fidelity, and with coupled pairs of the "
      "history a failure of tracking (amendment 2.15)")

# ---------------------------------------------------------------- the projection (W2.1)
# Target ports u (read) and v; solutions (0,0) and (1,0).  The map sends v to w, on the
# assembled organization, and u to x, outside it.
tv = [(0, 0), (1, 0)]
full_img = {z: (z[1], z[0]) for z in tv}
proj_img = {z: (z[1],) for z in tv}


def well_defined(img, read):
    seen = {}
    for z in tv:
        if img[z] in seen and seen[img[z]] != read(z):
            return False
        seen[img[z]] = read(z)
    return True


claim("Q3", well_defined(full_img, lambda z: z[0]) and not well_defined(proj_img, lambda z: z[0]),
      "a read target port translated outside the assembled organization passes through the "
      "map alone and fails through the projected map that amendment 2.16 names, which is "
      "the only one the assembled candidate's solutions can be read with")

# ---------------------------------------------------------------- the grouping example (later line 382)
# D: u in {0,1,2}; components {0,1}, {1,2}, {1}.  E: w in {a,b}; components {a,b}, {a,b}, {b};
# map 0,2 -> a, 1 -> b.  Query 'is u equal to 1': reading [z == 1], operation the image.
m = {0: "a", 1: "b", 2: "a"}
D = [{0, 1}, {1, 2}, {1}]
E = [{"a", "b"}, {"a", "b"}, {"b"}]
sol_D = set.intersection(*D)
sol_E = set.intersection(*E)
f2 = {m[z] for z in sol_D} == sol_E
f1_pair = {m[z] for z in D[0] & D[1]} == E[0] & E[1]
translated_out_of_scope = {z for comp in D[:2] for z in comp} - sol_D
nu = lambda z: z == 1
ind = {m[z]: nu(z) for z in sol_D}
expect = frozenset(ind[y] for y in sol_E)
target_ans = frozenset(nu(z) for z in sol_D)
claim("Q4", f2 and not f1_pair and translated_out_of_scope == {0, 2} and expect == target_ans,
      "in the example at later line 382, (F1) translates 0 and 2, which are not in scope, "
      "and fails at the grouping of the first two components, while (F2) holds and the "
      "expectation for 'is u equal to 1' is right: the in-scope restriction governs the "
      "induced query alone, and under amendment 2.14 the failure of (F1) is not a violation")

# ---------------------------------------------------------------- Derivation 4
pairs = range(4)
d4_ok = True
for Ct in itertools.chain.from_iterable(itertools.combinations(pairs, r) for r in range(5)):
    Ct = set(Ct)
    for H in itertools.chain.from_iterable(itertools.combinations(sorted(Ct), r)
                                           for r in range(len(Ct) + 1)):
        H = set(H)  # draft line 323: the pairs of H lie in C_t
        surprise_possible = bool(Ct - H)
        if surprise_possible != (H < Ct):
            d4_ok = False
claim("D4", d4_ok,
      "with the pairs of the history in the declared contract (amendment 2.15), a pair of "
      "C_t outside H, which surprise needs, exists exactly when H is strictly smaller than "
      "C_t (exhaustive over contracts of up to four pairs)")

# ---------------------------------------------------------------- Derivation 10
def occupancy(occluded, v_hidden):
    pos1 = [1, 2, 2 + v_hidden]
    out = []
    for step in range(3):
        cells = {pos1[step], 5} - occluded
        out.append(frozenset(cells))
    return out


occl = occupancy({2}, 1)
occl_stop = occupancy({2}, 0)
unedited = occupancy(set(), 1)
H0 = {"baseline", "displace", "velocity"}
C_t0 = H0 | {"occlude2", "occlude2+velocity0"}
s0_expect = frozenset({5})  # nothing at the hidden cell is carried forward (later line 838)
claim("D10", unedited == [{1, 5}, {2, 5}, {3, 5}] and occl == [{1, 5}, {5}, {3, 5}]
      and occl_stop == [{1, 5}, {5}, {5}] and "occlude2" in C_t0 and "occlude2" not in H0
      and s0_expect != occl[2] and occl[:2] == occl_stop[:2] and occl[2] != occl_stop[2],
      "on the bounded line, the occlusion of cell 2 is a pair of the declared contract of "
      "t_0 outside H_0 (amendment 2.30) at which S_0's expectation {5} differs from the "
      "target's {3,5}: a violation outside the history, hence a surprise; and no rule from "
      "earlier occupancy is right under both the occlusion and the occlusion with velocity "
      "zero, as later line 840 says")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
