#!/usr/bin/env python3
# LLM-assisted. Batch 3 of the CFS revision (transports), analysis file 01_analysis.md.
#
# Bears on: finding B-05 (repair W3.4) and finding B-13 (repair W3.6).
#
# B-05 encodes the corollary of Derivation 3 (later line 786, unchanged in the draft):
# "if every member's value at a composite edit, under a fixed boundary, is fixed by its
# values at the factors". Members are value assignments to two edits a1, a2 of H and a
# combining rule giving the value at the composite a2 a1. Claims: with one rule common to
# the population, members that agree on H agree at the composite (exhaustive over values
# 0..2 and all 3^9 rules); with a rule per member, two members agree on H and differ at
# the composite (auditor B's case).
#
# B-13 encodes (T2) (later lines 490 to 496): d a metric, T Lambda-Lipschitz, one-step
# defect at most epsilon, e_n <= Lambda^n e_0 + epsilon * sum_{k<n} Lambda^k, with 0^0 = 1.
# Claims: with Lambda = 0 and a one-step defect of 1, the bound at n = 1 needs 0^0 = 1 in
# the sum (not only at the initial step); for a step-indexed target (Lambda_n,
# epsilon_n), the product-and-sum bound holds on random real-line trajectories, is never
# larger than the bound with the suprema, and is strictly smaller on some.
#
# Prints one line per claim; exits 0 only if every claim holds. Runs in seconds.

import itertools
import random
import sys


def b05_claims():
    vals = (0, 1, 2)
    rules = list(itertools.product(vals, repeat=9))  # rule[3*x + y]

    def comp(rule, x, y):
        return rule[3 * x + y]

    # A member is its values at a1, a2 (in H) and a3 (not in H); its value at a composite
    # is computed by the common rule, factor by factor (two- and three-factor composites).
    def value(rule, m, word):
        v = m[word[0]]
        for e in word[1:]:
            v = comp(rule, v, m[e])
        return v

    in_h_words = [("a1", "a2"), ("a2", "a1"), ("a1", "a2", "a1"), ("a2", "a2", "a1")]
    new_words = [("a1", "a3"), ("a3", "a2", "a1")]
    common_ok = True
    new_can_differ = False
    for rule in rules:
        for x, y, z1, z2 in itertools.product(vals, repeat=4):
            m1 = {"a1": x, "a2": y, "a3": z1}
            m2 = {"a1": x, "a2": y, "a3": z2}  # agree on H, may differ off H
            for w in in_h_words:
                if value(rule, m1, w) != value(rule, m2, w):
                    common_ok = False
            if not new_can_differ:
                for w in new_words:
                    if value(rule, m1, w) != value(rule, m2, w):
                        new_can_differ = True
    first = tuple(x for x in vals for _ in vals)    # composite value = first factor
    second = tuple(y for _ in vals for y in vals)   # composite value = second factor
    m1 = {"a1": 0, "a2": 1}
    m2 = {"a1": 0, "a2": 1}
    per_member = (m1 == m2 and comp(first, m1["a1"], m1["a2"]) != comp(second, m2["a1"], m2["a2"]))
    return [
        ("B-05: with one combining rule common to the population (all 19683 rules over "
         "values 0..2), members that agree on H agree at composites of edits in H, up to "
         "three factors", common_ok),
        ("B-05: under a common rule, members that agree on H can still differ at a "
         "composite whose decomposition is new to H", new_can_differ),
        ("B-05: with a rule per member, two members agree on H = {a1, a2} and differ at "
         "the composite (one takes the first factor, the other the second)", per_member),
    ]


def pw(x, k):
    return 1.0 if k == 0 else x ** k


def b13_claims():
    claims = []
    # Zero-Lipschitz case: T constant, defect 1 at every step, e_0 = 0.
    lam, eps, e0 = 0.0, 1.0, 0.0
    e1 = 1.0
    bound_conv = pw(lam, 1) * e0 + eps * sum(pw(lam, k) for k in range(1))
    bound_noconv = (lam ** 1) * e0 + eps * sum((0.0 if (lam == 0 and k == 0) else lam ** k)
                                               for k in range(1))
    claims.append(("B-13: with Lambda = 0 and one-step defect 1, e_1 = 1 meets the bound "
                   f"only with 0^0 = 1 in the sum (bound {bound_conv} with it, "
                   f"{bound_noconv} without)", e1 <= bound_conv and e1 > bound_noconv))

    rng = random.Random(20261211)
    holds = True
    never_larger = True
    strictly_smaller = False
    for _ in range(20000):
        n = rng.randint(1, 6)
        lams = [rng.choice([0.0, rng.uniform(0, 2)]) for _ in range(n)]
        epss = [rng.uniform(0, 1) for _ in range(n)]
        # real-line trajectories: S_k(z) = z + drift, T_k(y) = lam_k * y + c_k, pi = id;
        # the one-step defect |pi(S_k z) - T_k(pi z)| is made at most eps_k by choosing
        # the target's step from the system's state.
        z = rng.uniform(-1, 1)
        y = z + rng.uniform(-0.5, 0.5)
        e = [abs(z - y)]
        for k in range(n):
            z_next = z + rng.uniform(-1, 1)
            # T_k(y') = lam_k * (y' - z) + z_next + delta, with |delta| <= eps_k
            delta = rng.uniform(-epss[k], epss[k])
            y = lams[k] * (y - z) + z_next + delta
            z = z_next
            e.append(abs(z - y))
        # product-and-sum bound
        def prod(i, j):
            p = 1.0
            for m in range(i, j):
                p *= lams[m]
            return p
        b_ps = prod(0, n) * e[0] + sum(epss[k] * prod(k + 1, n) for k in range(n))
        L, Eps = max(lams), max(epss)
        b_sup = pw(L, n) * e[0] + Eps * sum(pw(L, k) for k in range(n))
        if e[n] > b_ps + 1e-9:
            holds = False
        if b_ps > b_sup + 1e-9:
            never_larger = False
        if b_ps < b_sup - 1e-6:
            strictly_smaller = True
    claims.append(("B-13: on 20000 random step-indexed trajectories the product-and-sum "
                   "bound holds at the last step", holds))
    claims.append(("B-13: the product-and-sum bound is never larger than the bound with "
                   "the suprema of Lambda_n and epsilon_n", never_larger))
    claims.append(("B-13: and it is strictly smaller on some trajectories", strictly_smaller))
    return claims


def main():
    claims = b05_claims() + b13_claims()
    ok = True
    for text, holds in claims:
        print(("HOLDS " if holds else "FAILS ") + text)
        ok = ok and holds
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
