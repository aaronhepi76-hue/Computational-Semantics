#!/usr/bin/env python3
# LLM-assisted. Final check of the CFS revision: the sceptic's verdicts (03_verdicts.md).
#
# Bears on: finding FC-11 (draft lines 572 and 803), question R4.7, option A (the answer
# recorded, left to the recommendation), rulings 5 and 12 of batch 4; and on Derivation 5,
# tried once more.
#
# Encodes, from semantics/spec/05_revision/draft/cfs_revision_draft.md:
#   - line 111: edits closed under a PARTIAL associative composition with identity 1; nothing
#     fixes the relations under a composite from those under its factors;
#   - line 115: a component an edit does not replace keeps its baseline relation (here each
#     side has one component, and every edit below replaces it, so each edit has its own
#     relation);
#   - line 246: a transport with pi (the identity on values here), tau, one anchor exposing
#     its one port;
#   - line 340: (F2) with tau(1) = 1 and tau(a2 a1) = tau(a2) tau(a1); line 334: (F1), which
#     with one component on each side and no background coincides with (F2) at each pair;
#   - line 348 and (A), line 350: the plain query reads u of each solution;
#   - line 572: an added pair is inert when removing it changes no candidate that satisfies
#     (F1), (F2) and (A), a candidate on the larger contract compared with its restriction to
#     the smaller; and the sufficient condition by solutions and readings at a matched pair.
# The domain of tau is not fixed by the text, so both readings of the first reader's script
# are used: R-total (tau on every edit; homomorphism wherever a composite is defined) and
# R-contract (tau on the edits of the contract; homomorphism where factors and composite are
# in its domain).
#
# This is my own rebuild, not an import of fc_inert_composite.py. Cases:
#   V1  the first reader's case: c.a2 in the smaller contract, a2 added, matched to a;
#   V2  the added edit is itself a composite c.d of edits of the contract (no composite with
#       the added edit as a factor is in the contract), matched to a;
#   V3  c.a AND c.a2 both in the contract, so the matched and the added edit compose alike
#       with c in the target; a2 added;
#   V4  Derivation 5's second example: a no-op n (solutions those of the unedited pair) added,
#       matched to (1,b), with c.n in the contract;
#   C1, C2 controls without any composite tied to the added edit: inert.
# Universe: the six cases above, one port of two values on each side, one boundary, every tau
# into the model's edits. A finite check of stated cases, not a proof. Runs in well under a
# second.
import itertools
import sys


def make(d_rel, d_comp, e_rel, e_comp):
    return dict(d_rel=d_rel, d_comp=d_comp, e_rel=e_rel, e_comp=e_comp)


def compose(table, x, y):
    if x == "1":
        return y
    if y == "1":
        return x
    return table.get((x, y))


def homomorphic(case, tau):
    for x in tau:
        for y in tau:
            xy = compose(case["d_comp"], x, y)
            if xy is None or xy not in tau:
                continue
            img = compose(case["e_comp"], tau[x], tau[y])
            if img is None or img != tau[xy]:
                return False
    return tau.get("1", "1") == "1"


def ok_at(case, tau, a):
    # (F1) = (F2) here; (A) with the plain reading is the same equality of value sets.
    return set(case["d_rel"][a]) == set(case["e_rel"][tau[a]])


def satisfies(case, tau, contract):
    return homomorphic(case, tau) and all(ok_at(case, tau, a) for a in contract)


def taus(case, domain):
    for img in itertools.product(list(case["e_rel"]), repeat=len(domain)):
        yield dict(zip(domain, img))


def inert(case, small, added, reading):
    large = small + [added]
    dsmall = sorted(set(small) | {"1"})
    key = lambda t, dom: tuple(sorted((k, v) for k, v in t.items() if k in dom))
    if reading == "R-total":
        alld = list(case["d_rel"])
        s = {key(t, dsmall) for t in taus(case, alld) if satisfies(case, t, small)}
        l = {key(t, dsmall) for t in taus(case, alld) if satisfies(case, t, large)}
        return s == l
    dlarge = sorted(set(large) | {"1"})
    s = {key(t, dsmall) for t in taus(case, dsmall) if satisfies(case, t, small)}
    l = {key(t, dsmall) for t in taus(case, dlarge) if satisfies(case, t, large)}
    return s == l


def sufficient(case, small, added, matched):
    # matched pair in the contract (or the unedited pair, itself in the contract); same
    # solutions for every set of components and the whole (one component); same readings.
    return matched in small and set(case["d_rel"][added]) == set(case["d_rel"][matched])


E_STD = {"1": {0, 1}, "e0": {0}, "e0x": {1}, "e1": {1}, "e1e0": {1}, "e1e0x": {1}}
E_STD_C = {("e1", "e0"): "e1e0", ("e1", "e0x"): "e1e0x"}

V1 = make({"1": {0, 1}, "a": {0}, "a2": {0}, "c": {1}, "ca": {1}, "ca2": {1}},
          {("c", "a"): "ca", ("c", "a2"): "ca2"}, E_STD, E_STD_C)
V2 = make({"1": {0, 1}, "a": {0}, "c": {0, 1}, "d": {0, 1}, "cd": {0}},
          {("c", "d"): "cd"},
          {"1": {0, 1}, "f": {0}, "g": {0, 1}, "h": {0, 1}, "gh": {1}, "k0": {0}},
          {("g", "h"): "gh"})
V4 = make({"1": {0, 1}, "n": {0, 1}, "c": {1}, "cn": {1}},
          {("c", "n"): "cn"}, E_STD, E_STD_C)

claims = []
for reading in ("R-total", "R-contract"):
    claims.append((f"V1 [{reading}] c.a2 in the contract: (a2) meets the sufficient condition "
                   "against (a) and is not inert",
                   sufficient(V1, ["1", "a", "c", "ca2"], "a2", "a")
                   and not inert(V1, ["1", "a", "c", "ca2"], "a2", reading)))
    claims.append((f"V2 [{reading}] the added edit c.d is a composite of edits of the contract, "
                   "no composite with it as a factor is in the contract: it meets the "
                   "sufficient condition against (a) and is not inert",
                   sufficient(V2, ["1", "a", "c", "d"], "cd", "a")
                   and not inert(V2, ["1", "a", "c", "d"], "cd", reading)))
    claims.append((f"V3 [{reading}] c.a and c.a2 both in the contract (a and a2 compose alike "
                   "with c in the target): (a2) meets the sufficient condition and is not inert",
                   sufficient(V1, ["1", "a", "c", "ca", "ca2"], "a2", "a")
                   and not inert(V1, ["1", "a", "c", "ca", "ca2"], "a2", reading)))
    claims.append((f"V4 [{reading}] Derivation 5's second example: a no-op (n) matched to the "
                   "unedited pair, with c.n in the contract, is not inert",
                   sufficient(V4, ["1", "c", "cn"], "n", "1")
                   and not inert(V4, ["1", "c", "cn"], "n", reading)))
    claims.append((f"C1 [{reading}] control: (a2) with no composite tied to it is inert",
                   inert(V1, ["1", "a", "c"], "a2", reading)))
    claims.append((f"C2 [{reading}] control: the no-op (n) with no composite in the contract is inert",
                   inert(V4, ["1", "c"], "n", reading)))

ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
