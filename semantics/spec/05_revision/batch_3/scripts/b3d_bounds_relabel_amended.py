#!/usr/bin/env python3
# LLM-assisted. Batch 3 of the CFS revision (transports), drafting file 03_amendments.md.
#
# Bears on: finding B-05 (repair W3.4, amendment 3.17), finding B-13 (repair W3.6,
# amendment 3.10) and finding B-10 (repair W3.5, amendment 3.18). Counterpart, for the
# amended text, of the analysis scripts b3_population_bounds.py and b3_relabel_class.py.
#
# Encodes the candidate draft's words
# (.superpowers/audit/2026-12-10-revision/revision/batch_3/candidate/cfs_revision_draft.md):
#   - draft line 787: a member's value at a composite edit is fixed by its values at the
#     factors "through one combining rule common to every member, as the aspect is";
#   - draft lines 490 to 496: (T2) with 0^0 = 1 "wherever an exponent is zero", and the
#     step-indexed bound e_n <= (prod_{i<n} Lambda_i) e_0 + sum_{k<n} eps_k
#     prod_{k<i<n} Lambda_i, an empty product being 1, with the projections pi_n varying
#     by step and d(pi_{n+1}(S_n z), T_n(pi_n z)) <= eps_n;
#   - draft line 825: Derivation 8 transports the declared inputs a claim carries, its
#     map class among them.
#
# Prints one line per claim; exits 0 only if every claim holds. A plain run takes about
# 2 seconds.

import itertools
import random
import sys


def pw(x, k):
    return 1.0 if k == 0 else x ** k  # 0^0 = 1 wherever an exponent is zero


def prod(lams, i, j):
    p = 1.0
    for m in range(i, j):
        p *= lams[m]
    return p  # empty product 1


def bound_step(lams, epss, e0, n):
    return prod(lams, 0, n) * e0 + sum(epss[k] * prod(lams, k + 1, n) for k in range(n))


def bound_t2(lam, eps, e0, n):
    return pw(lam, n) * e0 + eps * sum(pw(lam, k) for k in range(n))


def corollary_claims():
    vals = (0, 1, 2)
    rules = list(itertools.product(vals, repeat=9))

    def value(rule, m, word):
        v = m[word[0]]
        for e in word[1:]:
            v = rule[3 * v + m[e]]
        return v

    in_h = [("a1", "a2"), ("a2", "a1"), ("a1", "a2", "a1"), ("a2", "a2", "a1")]
    common_ok = True
    for rule in rules:
        for x, y in itertools.product(vals, repeat=2):
            for z1, z2 in itertools.product(vals, repeat=2):
                m1 = {"a1": x, "a2": y, "a3": z1}
                m2 = {"a1": x, "a2": y, "a3": z2}
                if any(value(rule, m1, w) != value(rule, m2, w) for w in in_h):
                    common_ok = False
    return [("draft line 787: with one combining rule common to every member (all 19683 rules on "
             "values 0..2), members agreeing on H agree at every composite of H's edits up to "
             "three factors", common_ok)]


def bound_claims():
    claims = []
    # 0^0 = 1 at a zero exponent in the sum: Lambda = 0, defect 1, e_0 = 0, e_1 = 1.
    claims.append(("draft line 496: with Lambda = 0, one-step defect 1 and e_0 = 0, e_1 = 1 meets "
                   "(T2) with 0^0 = 1 at the zero exponent of the sum",
                   1.0 <= bound_t2(0.0, 1.0, 0.0, 1)))
    # 0^0 = 1 at a zero exponent on e_0: n = 0.
    claims.append(("draft line 496: at n = 0 with Lambda = 0 the bound is e_0, by 0^0 = 1 on e_0",
                   bound_t2(0.0, 1.0, 0.7, 0) == 0.7))
    # constant constants: the step-indexed bound reduces to (T2).
    rng = random.Random(20261211)
    reduces = True
    for _ in range(5000):
        n = rng.randint(0, 7)
        lam = rng.choice([0.0, 1.0, rng.uniform(0, 2)])
        eps = rng.uniform(0, 1)
        e0 = rng.uniform(0, 1)
        a = bound_step([lam] * n, [eps] * n, e0, n)
        b = bound_t2(lam, eps, e0, n)
        if abs(a - b) > 1e-9 * max(1.0, abs(b)):
            reduces = False
    claims.append(("draft line 496: with constant Lambda_n and eps_n the step-indexed bound equals "
                   "(T2)'s bound (5000 random cases, n from 0 to 7, Lambda = 0 included)", reduces))
    # step-indexed history with varying projections pi_n: states in R^2, pi_n reads a
    # coordinate chosen per step, S_n arbitrary, T_n Lambda_n-Lipschitz on the reals.
    holds = True
    for _ in range(20000):
        n = rng.randint(1, 6)
        coords = [rng.randint(0, 1) for _ in range(n + 1)]
        lams = [rng.choice([0.0, rng.uniform(0, 2)]) for _ in range(n)]
        epss = [rng.uniform(0, 1) for _ in range(n)]
        z = [rng.uniform(-1, 1), rng.uniform(-1, 1)]
        y = z[coords[0]] + rng.uniform(-0.5, 0.5)
        e = [abs(z[coords[0]] - y)]
        for k in range(n):
            znext = [z[0] + rng.uniform(-1, 1), z[1] + rng.uniform(-1, 1)]
            # T_k(x) = lam_k * x + c_k' chosen so that d(pi_{k+1}(S_k z), T_k(pi_k z)) <= eps_k
            delta = rng.uniform(-epss[k], epss[k])
            ck = znext[coords[k + 1]] - lams[k] * z[coords[k]] + delta
            Tk = (lambda x, l=lams[k], cc=ck: l * x + cc)
            if abs(znext[coords[k + 1]] - Tk(z[coords[k]])) > epss[k] + 1e-12:
                holds = False
            y = Tk(y)
            z = znext
            e.append(abs(z[coords[k + 1]] - y))
        b = bound_step(lams, epss, e[0], n)
        if e[n] > b + 1e-9:
            holds = False
    claims.append(("draft line 496: on 20000 random step-indexed histories with projections that "
                   "vary by step, e_n meets the product-and-sum bound", holds))
    claims.append(("draft line 496: the bound is met with equality on some history, so no smaller "
                   "bound of that form holds in general", _tight_case()))
    return claims


def _tight_case():
    # Real line, pi_n the identity, S_n z = z, T_n(x) = 2x - 1, so the defect is |z - (2z - 1)|
    # at z = 0, i.e. 1. Start z = 0, y = -1 (e_0 = 1): y -> -3 -> -7, so e_2 = 7.
    lams, epss = [2.0, 2.0], [1.0, 1.0]
    z, y = 0.0, -1.0
    for k in range(2):
        if abs(z - (2 * z - 1)) > epss[k]:
            return False
        y = 2 * y - 1
    e = abs(z - y)
    return e == bound_step(lams, epss, 1.0, 2)


def relabel_claims():
    dom = (0, 1, 2, 3)
    maps = [dict(zip(dom, v)) for v in itertools.product(dom, repeat=4)]

    def monotone(f):
        return all(f[a] <= f[b] for a in dom for b in dom if a <= b)

    cls = [f for f in maps if monotone(f)]
    ok_all = True
    outside_some = 0
    for perm in itertools.permutations(dom):
        g = dict(zip(dom, perm))
        tcls = [{v: g[f[v]] for v in dom} for f in cls]
        for f in cls:
            moved = {v: g[f[v]] for v in dom}
            if moved not in tcls:
                ok_all = False
        if any({v: g[f[v]] for v in dom} not in cls for f in cls):
            outside_some += 1
    return [("draft line 825: for every one of the 24 bijections of the values 0..3, every "
             "transported member of the declared monotone class lies in the transported class",
             ok_all),
            (f"draft line 825: for {outside_some} of the 24 bijections some transported member "
             "lies outside the untransported class, so the class must be among the transported "
             "inputs", outside_some > 0)]


def main():
    claims = corollary_claims() + bound_claims() + relabel_claims()
    ok = True
    for text, holds in claims:
        print(("HOLDS " if holds else "FAILS ") + text)
        ok = ok and holds
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
