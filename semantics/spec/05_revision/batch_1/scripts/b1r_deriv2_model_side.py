"""Batch 1 repair round: Derivation 2 with background hypothesis on the model side only (LLM-assisted; throwaway).

Bears on: findings A-01 and A-02, question R1.4, option C, and the ruling that
within option C a claim is withdrawn no further than its proof needs
(amendments 1.17, 1.31 and 1.32 as corrected: Derivation 2's kind conclusion
asks that declared background make no difference to corresponding components
on the model side, not on the anchor side).

Encodes, for single components: (F1) for a single component (draft lines 332
to 336: the anchor's joint solutions with the target's subnetwork background,
projected onto the exposed ports and translated by phi_k, equal the
component's relation joined with the model's subnetwork background and
projected onto its ports); "background makes no difference on the model side"
(draft line 342: joining the model's subnetwork background leaves the
component's relation unchanged once projected onto its ports, at every pair);
the kind relation (later lines 160 to 170, with draft line 121 for setting a
port: a target set is a proper subset of the domain); the added conditions of
Derivation 2 (draft line 773): same anchor, port and value bijections carrying
phi_k onto phi'_k', a correspondence between the two translated contracts,
replacement and port-setting alignment.

The argument the search tests: with the same anchor, both candidates' (F1)
have the same left side A(a) up to their maps, so the model-side hypothesis
makes L_k(tau a) = phi_k[A(a)] and L_k'(tau' a) = phi'_k'[A(a)] = f_g[phi_k[A(a)]],
which is signature agreement whatever the target's background does to A(a).

Claims checked (random search over one-port components with three-valued
model ports, a two-port target with an anchor on one port and target
subnetwork background reaching a second port, and model subnetwork background
on a second model port):
  1. No case meeting (F1) for both candidates, the model-side hypothesis and
     the added conditions fails to be of one kind.
  2. Such cases exist where target background makes a difference on the anchor
     side, so the claim as corrected covers true cases the claim before the
     repair (both sides) did not.
  3. Dropping the model-side hypothesis, counterexamples exist, so it does work.
  4. For the owner (reach of option C): cases exist in which model-side
     background makes a difference and the two components are still of one
     kind; the corrected claim does not cover them.

Standard library only; it does not import or run the harness. Exit status 0
only if every claim holds. A random search: evidence, not a proof.
"""
import random
import sys
from itertools import product

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


XP = (0, 1)          # target anchor port p
XQ = (0, 1)          # target background port q
XW = (0, 1, 2)       # model port w
XY = (0, 1)          # model background port y


def subsets(xs):
    xs = list(xs)
    return [frozenset(x for x, bit in zip(xs, bits) if bit) for bits in product((0, 1), repeat=len(xs))]


SUB_W = subsets(XW)
SUB_WY = subsets(product(XW, XY))


def anchor_side(Lj, Lg):
    """Joint solutions of anchor j (on p) with target background g (on p, q), projected onto p."""
    return frozenset(p for p in Lj if Lg is None or any((p, q) in Lg for q in XQ))


def model_side(Lk, Lh):
    return frozenset(w for w in Lk if Lh is None or any((w, y) in Lh for y in XY))


def make_target(rng, pairs):
    Lj = {a: frozenset(p for p in XP if rng.random() < 0.7) for a in pairs}
    use_g = rng.random() < 0.7
    Lg = {a: (frozenset(t for t in product(XP, XQ) if rng.random() < 0.5) if use_g else None) for a in pairs}
    return Lj, Lg


def make_candidate(rng, pairs, A, phi):
    """Returns (Lk, Lh, repl) meeting (F1) for k at every pair, or None."""
    use_h = rng.random() < 0.6
    repl = {a: (a != "1" and rng.random() < 0.6) for a in pairs}
    Lh = {a: (rng.choice(SUB_WY) if use_h else None) for a in pairs}
    Lk = {}
    for a in pairs:
        target = frozenset(phi[p] for p in A[a])
        if a != "1" and not repl[a]:
            Lk[a] = Lk["1"]
            if model_side(Lk[a], Lh[a]) != target:
                return None
            continue
        opts = [L for L in SUB_W if model_side(L, Lh[a]) == target]
        if not opts:
            return None
        Lk[a] = rng.choice(opts)
    return Lk, Lh, repl


def sets(L):
    """Draft line 121: a one-port relation replacing k sets w to L when L is a proper subset."""
    return L if L != frozenset(XW) else None


def search(seed=11, n=200000):
    rng = random.Random(seed)
    pairs = ["1", "a", "b"]
    stats = dict(cov=0, cov_fail=0, cov_anchor_diff=0, drop_fail=0, outside_true=0)
    for _ in range(n):
        Lj, Lg = make_target(rng, pairs)
        A = {a: anchor_side(Lj[a], Lg[a]) for a in pairs}
        anchor_diff = any(A[a] != Lj[a] for a in pairs)
        phi = {p: rng.choice(XW) for p in XP}
        perm = list(XW)
        rng.shuffle(perm)
        g = dict(zip(XW, perm))
        phi2 = {p: g[phi[p]] for p in XP}
        c1 = make_candidate(rng, pairs, A, phi)
        c2 = make_candidate(rng, pairs, A, phi2)
        if c1 is None or c2 is None:
            continue
        (Lk, Lh, r1), (Lk2, Lh2, r2) = c1, c2
        if any(r1[a] != r2[a] for a in pairs):
            continue                                            # replacement alignment
        ok_ps = True
        for a in pairs:
            if a == "1":
                continue
            s1 = sets(Lk[a]) if r1[a] else None
            s2 = sets(Lk2[a]) if r2[a] else None
            if (s1 is None) != (s2 is None) or (s1 is not None and frozenset(g[w] for w in s1) != s2):
                ok_ps = False
        if not ok_ps:
            continue                                            # port-setting alignment
        model_ok = all(model_side(Lk[a], Lh[a]) == Lk[a] and model_side(Lk2[a], Lh2[a]) == Lk2[a] for a in pairs)
        kind = all(frozenset(g[w] for w in Lk[a]) == Lk2[a] for a in pairs)
        if model_ok:
            stats["cov"] += 1
            stats["cov_fail"] += (not kind)
            stats["cov_anchor_diff"] += anchor_diff
        else:
            stats["drop_fail"] += (not kind)
            stats["outside_true"] += kind
    return stats


def main():
    s = search()
    print("   %d cases meet (F1) for both, the alignments and the model-side hypothesis; %d of them with "
          "target background that makes a difference" % (s["cov"], s["cov_anchor_diff"]))
    claim("1: no covered case fails to be of one kind (%d failures)" % s["cov_fail"], s["cov"] > 0 and s["cov_fail"] == 0)
    claim("2: covered cases with background that makes a difference on the anchor side exist (%d), which the "
          "claim with the two-sided hypothesis did not cover" % s["cov_anchor_diff"], s["cov_anchor_diff"] > 0)
    claim("3: without the model-side hypothesis, %d cases meeting (F1) and the alignments are not of one kind"
          % s["drop_fail"], s["drop_fail"] > 0)
    claim("4: for the owner: %d cases with model-side background that makes a difference are of one kind, "
          "and the corrected claim does not cover them" % s["outside_true"], s["outside_true"] > 0)
    print("%d claim(s) failed" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
