#!/usr/bin/env python3
# LLM-assisted. CFS revision, closing batch: a throwaway finite-case check, not a proof.
#
# Bears on: finding FC-11 as the final check's sceptic corrected it (cases V1 to V4 of
# final_check/scripts/sceptic/sk_inert_variants.py), the answer recorded for R4.7 (unchanged),
# and Derivation 5's two examples.
#
# Encodes, from the candidate draft (.superpowers/audit/2026-12-10-revision/revision/
# closing_batch/candidate/cfs_revision_draft.md):
#   - line 111: edits closed under a partial associative composition with identity 1;
#   - line 340 (F2): tau(1) = 1 and tau(a2 a1) = tau(a2) tau(a1) wherever the composite is defined;
#   - line 334 (F1): with one component on each side and no background, (F1) and (F2) coincide at
#     each pair, as in the sceptic's script; (A) with the plain query reads the same value sets;
#   - line 572: an addition is inert when removing it changes no candidate that satisfies (F1),
#     (F2) and (A), a candidate on the larger contract compared with its restriction to the
#     smaller; the amended sufficient condition: the added edit has no composite with an edit
#     other than the identity, on either side, and is not the composite of two edits neither of
#     which is the identity; it has a matched pair in the contract with the same solutions and
#     readings.
#   - line 803: Derivation 5's examples, narrowed alike.
# Both readings of the domain of tau are used, as in the sceptic's script: R-total (tau on every
# edit) and R-contract (tau on the edits of the contract).
# Claims: (1) cases V1 to V4 do not meet the amended condition (each fails the isolation clause);
# (2) on every model of a random but seeded family (one port with values {0,1} on each side,
# up to six target edits, random partial compositions and relations), every added pair that
# meets the amended condition is inert under both readings; (3) the condition is not vacuous:
# the family contains such pairs, inert, and pairs that meet the condition without the
# isolation clause and are not inert. A finite check on stated cases, not a proof.
# Runs in under a minute.
import itertools
import random
import sys


def compose(table, x, y):
    if x == "1":
        return y
    if y == "1":
        return x
    return table.get((x, y))


def homomorphic(m, tau):
    if tau.get("1", "1") != "1":
        return False
    for x in tau:
        for y in tau:
            xy = compose(m["d_comp"], x, y)
            if xy is None or xy not in tau:
                continue
            img = compose(m["e_comp"], tau[x], tau[y])
            if img is None or img != tau[xy]:
                return False
    return True


def satisfies(m, tau, contract):
    return homomorphic(m, tau) and all(m["d_rel"][a] == m["e_rel"][tau[a]] for a in contract)


def taus(m, domain):
    others = [d for d in domain if d != "1"]
    for img in itertools.product(list(m["e_rel"]), repeat=len(others)):
        t = dict(zip(others, img))
        t["1"] = "1"
        yield t


def inert(m, small, added, reading):
    large = small + [added]
    dsmall = sorted(set(small) | {"1"})
    key = lambda t: tuple(sorted((k, v) for k, v in t.items() if k in dsmall))
    if reading == "R-total":
        alld = list(m["d_rel"])
        s = {key(t) for t in taus(m, alld) if satisfies(m, t, small)}
        l = {key(t) for t in taus(m, alld) if satisfies(m, t, large)}
        return s == l
    dlarge = sorted(set(large) | {"1"})
    s = {key(t) for t in taus(m, dsmall) if satisfies(m, t, small)}
    l = {key(t) for t in taus(m, dlarge) if satisfies(m, t, large)}
    return s == l


def isolated(m, added):
    for (x, y), z in m["d_comp"].items():
        if added in (x, y) or z == added:
            return False
    return True


def matched_condition(m, small, added, matched):
    return matched in small and m["d_rel"][added] == m["d_rel"][matched]


def amended(m, small, added, matched):
    return isolated(m, added) and matched_condition(m, small, added, matched)


E_STD = {"1": frozenset({0, 1}), "e0": frozenset({0}), "e0x": frozenset({1}), "e1": frozenset({1}),
         "e1e0": frozenset({1}), "e1e0x": frozenset({1})}
E_STD_C = {("e1", "e0"): "e1e0", ("e1", "e0x"): "e1e0x"}
fs = frozenset
V1 = dict(d_rel={"1": fs({0, 1}), "a": fs({0}), "a2": fs({0}), "c": fs({1}), "ca": fs({1}), "ca2": fs({1})},
          d_comp={("c", "a"): "ca", ("c", "a2"): "ca2"}, e_rel=E_STD, e_comp=E_STD_C)
V2 = dict(d_rel={"1": fs({0, 1}), "a": fs({0}), "c": fs({0, 1}), "d": fs({0, 1}), "cd": fs({0})},
          d_comp={("c", "d"): "cd"},
          e_rel={"1": fs({0, 1}), "f": fs({0}), "g": fs({0, 1}), "h": fs({0, 1}), "gh": fs({1}), "k0": fs({0})},
          e_comp={("g", "h"): "gh"})
V4 = dict(d_rel={"1": fs({0, 1}), "n": fs({0, 1}), "c": fs({1}), "cn": fs({1})},
          d_comp={("c", "n"): "cn"}, e_rel=E_STD, e_comp=E_STD_C)

claims = []
claims.append(("V1 (c.a2 in the contract) fails the isolation clause", not amended(V1, ["1", "a", "c", "ca2"], "a2", "a")))
claims.append(("V2 (the added edit is c.d) fails the isolation clause", not amended(V2, ["1", "a", "c", "d"], "cd", "a")))
claims.append(("V3 (c.a and c.a2 in the contract) fails the isolation clause", not amended(V1, ["1", "a", "c", "ca", "ca2"], "a2", "a")))
claims.append(("V4 (a no-op n with c.n in the contract) fails the isolation clause", not amended(V4, ["1", "c", "cn"], "n", "1")))

rng = random.Random(20261215)
SUBSETS = [fs(), fs({0}), fs({1}), fs({0, 1})]
met = inert_met = met_without = noninert_without = 0
bad = []
for trial in range(400):
    d_names = ["1"] + [f"d{i}" for i in range(rng.randint(2, 5))]
    e_names = ["1"] + [f"e{i}" for i in range(rng.randint(2, 4))]
    d_rel = {n: rng.choice(SUBSETS) for n in d_names}
    d_rel["1"] = fs({0, 1})
    e_rel = {n: rng.choice(SUBSETS) for n in e_names}
    e_rel["1"] = fs({0, 1})
    nonid = d_names[1:]
    d_comp = {}
    for x, y in itertools.product(nonid, nonid):
        if rng.random() < 0.15:
            d_comp[(x, y)] = rng.choice(nonid)
    e_comp = {}
    enon = e_names[1:]
    for x, y in itertools.product(enon, enon):
        if rng.random() < 0.3:
            e_comp[(x, y)] = rng.choice(enon)
    m = dict(d_rel=d_rel, d_comp=d_comp, e_rel=e_rel, e_comp=e_comp)
    for added in nonid:
        rest = [n for n in d_names if n != added]
        small = rest  # the unedited pair and every other edit are in the contract
        for matched in small:
            if not matched_condition(m, small, added, matched):
                continue
            iso = isolated(m, added)
            for reading in ("R-total", "R-contract"):
                ine = inert(m, small, added, reading)
                if iso:
                    met += 1
                    if ine:
                        inert_met += 1
                    else:
                        bad.append((trial, added, matched, reading))
                else:
                    met_without += 1
                    if not ine:
                        noninert_without += 1
            break

claims.append((f"random family: every added pair meeting the amended condition is inert under both readings ({inert_met} of {met} checks)", met > 0 and not bad))
claims.append((f"random family: without the isolation clause some pairs meeting the rest are not inert ({noninert_without} of {met_without} checks)", noninert_without > 0))

ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
if bad:
    print("counterexamples:", bad[:5])
sys.exit(0 if ok else 1)
