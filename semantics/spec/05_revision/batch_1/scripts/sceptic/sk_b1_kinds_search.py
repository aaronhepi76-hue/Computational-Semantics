"""Sceptic, batch 1 (LLM-assisted; throwaway).

Bears on: findings A-01 and A-02 under question R1.4, option C (amendments
1.17, 1.24 to 1.31), and determined repairs W1.3, W1.5 and W1.7.

Encodes the candidate draft (.superpowers/audit/2026-12-10-revision/revision/
batch_1/candidate_sceptic/cfs_revision_draft.md): setting a port (draft line
121); (F1) with the target's subnetwork background on the anchor side and the
model side projected onto V_U (draft lines 332 to 336); "background makes no
difference" (draft line 342); Derivation 1's corollary with hypotheses 1 to 4
(draft lines 758 to 767); Derivation 2's kind conclusion (draft line 773); the
kind relation (later lines 160 to 170).

Claims checked:
  1. A random search over two-port components with background components that
     reach a further port on both sides, random port and value bijections, rule
     changes and port-setting edits, finds no case that meets (F1) and
     hypotheses 1 to 4 and is not of one kind (evidence, not a proof).
  2. The search also finds cases that meet (F1) and hypotheses 1 to 3 with
     background that makes a difference and are not of one kind, so hypothesis 4
     does work.
  3. Derivation 2: a case with subnetwork background only on the target side,
     shared by both candidates' anchor, gives two candidates whose components
     are of one kind, while the amended hypothesis (background makes no
     difference, which includes the anchor side) fails: the amended claim is
     silent on a true case that the unamended claim covered.

Standard library only; it does not import or run the harness. Exit status 0
only if every claim holds on the cases covered.
"""
import random
import sys
from itertools import product, permutations

FAILS = []
B2 = (0, 1)


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


ALL2 = list(product(B2, repeat=2))


def join_proj(rel, bg):
    """rel on (p1,p2); bg on (p2,extra) or None. Return proj onto (p1,p2) of the join."""
    if bg is None:
        return frozenset(rel)
    return frozenset(t for t in rel if any((t[1], e) in bg for e in B2))


def is_cyl(rel, i):
    S = {t[i] for t in rel}
    return frozenset(rel) == frozenset(t for t in ALL2 if t[i] in S), frozenset(S)


def sets_of(rel):
    """Ports (0 or 1) that a replacement by rel sets, with target sets (draft line 121)."""
    out = {}
    for i in (0, 1):
        ok, S = is_cyl(rel, i)
        if ok:
            out[i] = S
    return out


def rand_rel(rng):
    return frozenset(t for t in ALL2 if rng.random() < 0.6)


def rand_bg(rng):
    if rng.random() < 0.4:
        return None
    return frozenset(t for t in ALL2 if rng.random() < 0.7)


def run_search(trials, seed):
    rng = random.Random(seed)
    met4, cex, need4 = 0, 0, 0
    for _ in range(trials):
        Lj = rand_rel(rng)
        gD, gE = rand_bg(rng), rand_bg(rng)
        perm = rng.choice([(0, 1), (1, 0)])               # f: u_i -> w_perm[i]
        flips = (rng.random() < 0.5, rng.random() < 0.5)   # g on each port

        def phi(t):
            out = [None, None]
            for i in (0, 1):
                out[perm[i]] = t[i] ^ int(flips[i])
            return tuple(out)

        def phiS(i, S):
            return frozenset(s ^ int(flips[i]) for s in S)

        n = rng.choice([1, 2])
        D_edits, E_edits = [None], [None]                  # None: the identity (no replacement)
        for _ in range(n):
            D_edits.append(rand_rel(rng) if rng.random() < 0.8 else None)
            if rng.random() < 0.7 and D_edits[-1] is not None:
                E_edits.append(frozenset(phi(t) for t in D_edits[-1]))
            else:
                E_edits.append(rand_rel(rng) if rng.random() < 0.7 else None)
        Lk = frozenset(phi(t) for t in Lj) if rng.random() < 0.5 else rand_rel(rng)
        if len({(d, e) for d, e in zip(D_edits, E_edits)}) < len(D_edits):
            continue

        def LjA(i):
            return Lj if D_edits[i] is None else D_edits[i]

        def LkA(i):
            return Lk if E_edits[i] is None else E_edits[i]

        pairs = range(len(D_edits))
        f1 = all(frozenset(phi(t) for t in join_proj(LjA(i), gD)) == join_proj(LkA(i), gE) for i in pairs)
        if not f1:
            continue
        # Hypothesis 3: identity kept, one-to-one, replacement both ways, port-setting both ways with
        # corresponding target sets (the identity is index 0; other edits do not compose with each other).
        h3 = True
        for i in pairs:
            if i == 0:
                continue
            if (D_edits[i] is None) != (E_edits[i] is None):
                h3 = False
            if D_edits[i] is not None and E_edits[i] is not None:
                sd, se = sets_of(D_edits[i]), sets_of(E_edits[i])
                want = {perm[p]: phiS(p, S) for p, S in sd.items()}
                if want != se:
                    h3 = False
        h4 = all(join_proj(LjA(i), gD) == LjA(i) and join_proj(LkA(i), gE) == LkA(i) for i in pairs)
        # Kind: is there any f, g meeting clauses 3 to 5 across the same correspondence?
        kind = False
        for pp in permutations((0, 1)):
            for fl in product((False, True), repeat=2):
                def ph(t, pp=pp, fl=fl):
                    out = [None, None]
                    for i in (0, 1):
                        out[pp[i]] = t[i] ^ int(fl[i])
                    return tuple(out)
                ok = True
                for i in pairs:
                    if frozenset(ph(t) for t in LjA(i)) != LkA(i):
                        ok = False
                    if (D_edits[i] is None) != (E_edits[i] is None):
                        ok = False
                    if D_edits[i] is not None and E_edits[i] is not None:
                        sd, se = sets_of(D_edits[i]), sets_of(E_edits[i])
                        if {pp[p]: frozenset(s ^ int(fl[p]) for s in S) for p, S in sd.items()} != se:
                            ok = False
                if ok:
                    kind = True
        if h3 and h4:
            met4 += 1
            if not kind:
                cex += 1
        if h3 and not h4 and not kind:
            need4 += 1
    return met4, cex, need4


def derivation2_target_side():
    # Target: u in {0,1}, anchor j allows both, target subnetwork background allows 0 only.
    Lj = {0, 1}
    gD = {0}
    anchor_side = Lj & gD
    # Two candidates without model background: k = {0}, k' = {0}; identity maps; contract {(1,b0)}.
    Lk, Lk2 = {0}, {0}
    f1_E = anchor_side == Lk
    f1_E2 = anchor_side == Lk2
    one_kind = Lk == Lk2
    no_difference = (Lj & gD) == Lj
    claim("Derivation 2, target-side background only: both candidates meet (F1) and their components are "
          "of one kind, yet background makes a difference on the anchor side, so the amended claim "
          "(draft line 773) does not cover this true case",
          f1_E and f1_E2 and one_kind and not no_difference)


def main():
    met4, cex, need4 = run_search(60000, 11)
    print("   random two-port search: %d cases with (F1) and hypotheses 1 to 4" % met4)
    claim("Derivation 1 corollary (draft lines 758 to 767): no case with (F1) and hypotheses 1 to 4 fails "
          "to be of one kind", met4 > 0 and cex == 0)
    claim("Derivation 1: cases with (F1), hypotheses 1 to 3, background that makes a difference and no kind "
          "exist (%d), so hypothesis 4 does work" % need4, need4 > 0)
    derivation2_target_side()
    print("%d claim(s) failed" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
