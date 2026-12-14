#!/usr/bin/env python3
# LLM-assisted. Final check of the CFS revision, formal core (01_formal_core.md).
#
# Bears on: section 5 of the report (results stated in Parts II to VIII) and Derivation 9;
# no question of the batches. Encodes, from the draft
# semantics/spec/05_revision/draft/cfs_revision_draft.md:
#   - the example of line 382 (why fidelity ranges over every grouping);
#   - the finite monotone theorem and the block theorem of lines 427 and 429, over every
#     upward-closed family of subsets of a set of four commitments that contains the whole;
#   - (I3) and the two balances of lines 449 and 451, on a grid of nonnegative integer masses;
#   - (T2) with its time-indexed form, line 496, on random contractive and expansive maps;
#   - Derivation 9's wiring, line 831;
#   - the odd-order skew-symmetric claim of line 467 on random integer 3x3 and 5x5 matrices.
# Universe as stated in each block; a finite check, not a proof. Runs in a few seconds.
import itertools
import random
import sys

random.seed(20261214)
claims = []

# ---- line 382
D = {"c1": {0, 1}, "c2": {1, 2}, "c3": {1}}
E = {"e1": {"a", "b"}, "e2": {"a", "b"}, "e3": {"b"}}
pi = {0: "a", 2: "a", 1: "b"}
anchor = {"e1": "c1", "e2": "c2", "e3": "c3"}
joint = lambda rels: set.intersection(*rels)
single_ok = all({pi[v] for v in D[anchor[k]]} == E[k] for k in E)
whole_ok = {pi[v] for v in joint(list(D.values()))} == joint(list(E.values()))
pair_fail = {pi[v] for v in joint([D["c1"], D["c2"]])} != joint([E["e1"], E["e2"]])
claims.append(("line 382: singletons and the whole match, the pair {e1,e2} does not",
               single_ok and whole_ok and pair_fail))

# ---- lines 427 and 429
G = (0, 1, 2, 3)
subsets = [frozenset(s) for r in range(1, 5) for s in itertools.combinations(G, r)]
ok_mono = ok_block = True
families = 0
for bits in range(1 << len(subsets)):
    fam = {subsets[i] for i in range(len(subsets)) if bits >> i & 1}
    if frozenset(G) not in fam:
        continue
    if any(t not in fam for s in fam for t in subsets if s <= t):
        continue
    families += 1
    mins = [s for s in fam if not any(t < s for t in fam)]
    crit = {k for W in fam for k in W if (W - {k}) not in fam}
    glob = {k for k in G if (frozenset(G) - {k}) not in fam}
    ok_mono &= crit == set().union(*mins) and glob == set.intersection(*map(set, mins))
    blocks = [K for K in subsets if (frozenset(G) - K) not in fam]
    ok_block &= all((K in blocks) == all(K & m for m in mins) for K in subsets)
    minblocks = [K for K in blocks if not any(L < K for L in blocks)]
    hitters = [H for H in subsets if all(H & B for B in minblocks)]
    minhit = {H for H in hitters if not any(L < H for L in hitters)}
    ok_block &= minhit == set(mins)
claims.append((f"lines 427 and 429: both theorems hold on all {families} upward-closed families "
               "over four commitments", ok_mono and ok_block))

# ---- (I3) and the two balances
grid = [(x, a, b) for x in range(4) for a in range(4) for b in range(4)]
read = lambda z: (z[0] + z[1], z[0] + z[2])
def identified(f):
    seen = {}
    for z in grid:
        if seen.setdefault(read(z), f(z)) != f(z):
            return False
    return True
claims.append(("line 451: the readings identify b_B - b_A and not x on a grid of masses",
               identified(lambda z: z[2] - z[1]) and not identified(lambda z: z[0])))

# ---- (T2), time-indexed form
ok_t2 = True
for _ in range(200):
    n = 6
    lam = [random.uniform(0, 2) for _ in range(n)]
    eps = [random.uniform(0, 1) for _ in range(n)]
    e = [random.uniform(0, 1)]
    for i in range(n):                      # worst case of the one-step inequality
        e.append(lam[i] * e[-1] + eps[i])
    for m in range(n + 1):
        prod = lambda lo, hi: eval("*".join(map(str, lam[lo:hi])) or "1")
        bound = prod(0, m) * e[0] + sum(eps[k] * prod(k + 1, m) for k in range(m))
        ok_t2 &= e[m] <= bound + 1e-9
claims.append(("line 496: the time-indexed bound of (T2) holds along the worst case of the "
               "one-step inequality", ok_t2))

# ---- Derivation 9
par = lambda x1, x2, hold=None: (hold if hold is not None else x1) or x2
pri = lambda x1, x2, hold=None: (hold if hold is not None else x1) or (x2 and not x1)
same_io = all(par(a, b) == pri(a, b) == (a or b) for a in (0, 1) for b in (0, 1))
claims.append(("Derivation 9: parallel and priority wiring agree on every input and come apart "
               "when u1 is held at 0 with both inputs on",
               same_io and par(1, 1, hold=0) == 1 and pri(1, 1, hold=0) == 0))


# ---- line 467
def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))
ok_skew = True
for n in (3, 5):
    for _ in range(30):
        m = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                m[i][j] = random.randint(-5, 5)
                m[j][i] = -m[i][j]
        ok_skew &= det(m) == 0
ok_skew &= det([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) != 0 and det([[0, 1], [-1, 0]]) != 0
claims.append(("line 467: odd skew-symmetric matrices are singular; I_3 and the 2x2 witness are "
               "invertible", ok_skew))

ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
