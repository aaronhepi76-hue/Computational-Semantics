"""Batch 2 of the CFS revision: how a query is read on the model through the map.

Bears on: finding A-06, question R2.2 (options A, B and C), determined repair W2.1
(carried item 1: the induced query reads through the map that (F2) uses, projected onto
the ports of the assembled organization), finding D-01 (the faithful breadth example of
its sceptic) and line 374 of the later text (QRange: two faithful transports can differ
in range).

Definitions encoded:
- (Q), later line 191 to 193: the answer at a pair is an operation on the target's
  solutions at that pair.
- Question fidelity, later lines 344 to 352: in-scope solutions are the union over the
  contract; the per-valuation condition of later line 348 (two in-scope valuations with
  one image have one answer); (A) at later line 350.
- (F2) as amended by batch 1 (draft line 340): the target side is projected onto the
  ports of the assembled organization.
- R2.2 option A: only a query that reads one value from each in-scope valuation is read
  through the map.
- R2.2 option B: a query is a per-valuation reading combined by an operation on sets of
  readings; the per-valuation condition applies to the reading; the combination is
  carried unchanged.
- R2.2 option C: set-level factorization: two pairs whose in-scope solution sets have one
  image under the map have one answer.

Every case is finite and small; the universe of claim B3 is exhaustive over three target
values, two model values, two contract pairs, two-valued readings and four combinations.
A search that finds no counterexample is evidence, not a proof. Runs in well under a
second. Standard library only; it does not import the harness.
"""

from __future__ import annotations

import itertools
import sys

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS ' if ok else 'FAILS '} {name}: {text}")


def partitions_of(xs):
    xs = list(xs)
    if not xs:
        yield []
        return
    first, rest = xs[0], xs[1:]
    for p in partitions_of(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def block_of(p, x):
    for i, b in enumerate(p):
        if x in b:
            return i
    raise ValueError(x)


def per_valuation_factorizes(in_scope, m, q) -> bool:
    seen = {}
    for z in in_scope:
        y = m[z]
        if y in seen and seen[y] != q(z):
            return False
        seen[y] = q(z)
    return True


def set_level_factorizes(sol_sets, m, ans) -> bool:
    seen = {}
    for S in sol_sets:
        img = frozenset(m[z] for z in S)
        a = ans(S)
        if img in seen and seen[img] != a:
            return False
        seen[img] = a
    return True


# ---------------------------------------------------------------- case 1 (A-06, R2.2 C)
# One pair; the target's solutions are {0, 2}; the map sends 0 and 2 to 'a'.
m_coarse = {0: "a", 1: "b", 2: "a"}
sol_single = [frozenset({0, 2})]
q_identity = lambda z: z
pv = per_valuation_factorizes(set().union(*sol_single), m_coarse, q_identity)
sl = set_level_factorizes(sol_single, m_coarse, lambda S: frozenset(q_identity(z) for z in S))
claim("C1", (not pv) and sl,
      "with one pair whose solutions 0 and 2 share an image, the per-valuation condition of "
      "later line 348 fails while set-level factorization (option C) holds: the two readings "
      "differ in what the theory claims")

# ---------------------------------------------------------------- case 2 (D-01, line 374)
# The sceptic's faithful coarse transport: target one component u in {0,1,2} (all three
# values solutions), model one component w in {a,b}, map 0,2 -> a and 1 -> b.  (F1) and
# (F2) hold at the single pair (both sides are the full relation's image).
target_sol = frozenset({0, 1, 2})
model_sol = frozenset(m_coarse[z] for z in target_sol)
f2_holds = model_sol == frozenset({"a", "b"})
parts = list(partitions_of([0, 1, 2]))
coarse_pv = [p for p in parts
             if per_valuation_factorizes(target_sol, m_coarse, lambda z, p=p: block_of(p, z))]
fine_pv = [p for p in parts
           if per_valuation_factorizes(target_sol, {0: 0, 1: 1, 2: 2}, lambda z, p=p: block_of(p, z))]
coarse_sl = [p for p in parts
             if set_level_factorizes([target_sol], m_coarse,
                                     lambda S, p=p: frozenset(block_of(p, z) for z in S))]
claim("C2a", f2_holds and len(parts) == 5 and len(coarse_pv) == 2 and len(fine_pv) == 5,
      "on the faithful coarse transport the per-valuation reading keeps 2 of the 5 partition "
      "queries and the identity keeps 5, so the breadth claim of later line 374 holds")
claim("C2b", len(coarse_sl) == 5,
      "under set-level factorization (option C) the coarse transport keeps all 5 on a one-pair "
      "contract, so option C removes the difference in range that later line 374 asserts")

# ---------------------------------------------------------------- case 3 (R2.2 B: (F2) + factorization gives (A))
# Exhaustive: target values {0,1,2}; contract of two pairs with solution sets S1, S2
# (every pair of subsets); map m into {a,b}; reading q into {0,1}; combination F one of
# image-set, some-1, all-1, none-1.  The model's solutions at the translated pair are the
# image of the target's ((F2) holds).  Claim: whenever the reading factorizes on the
# in-scope valuations, (A) holds at both pairs.
combos = {
    "image": lambda R: frozenset(R),
    "some1": lambda R: 1 in R,
    "all1": lambda R: all(r == 1 for r in R),
    "none1": lambda R: 1 not in R,
}
subsets = [frozenset(s) for r in range(4) for s in itertools.combinations([0, 1, 2], r)]
checked = 0
bad = 0
for S1, S2 in itertools.product(subsets, repeat=2):
    in_scope = S1 | S2
    for mv in itertools.product("ab", repeat=3):
        m = dict(zip([0, 1, 2], mv))
        for qv in itertools.product([0, 1], repeat=3):
            q = dict(zip([0, 1, 2], qv))
            if not per_valuation_factorizes(in_scope, m, lambda z: q[z]):
                continue
            q_ind = {m[z]: q[z] for z in in_scope}
            for F in combos.values():
                for S in (S1, S2):
                    ans_target = F([q[z] for z in S])
                    sol_model = frozenset(m[z] for z in S)
                    ans_model = F([q_ind[y] for y in sol_model])
                    checked += 1
                    if ans_target != ans_model:
                        bad += 1
claim("C3", bad == 0 and checked > 0,
      f"over {checked} pair-checks, (F2) together with the per-valuation condition on the "
      "reading gives (A) under option B for every combination tried, including set-level "
      "answers such as 'no solution reads 1' (evidence, exhaustive on this universe)")

# Option A cannot read the set-level answers of case 3: 'some1', 'all1', 'none1' are not
# the image of the solutions under one reading.  Check that 'none1' differs from every
# image-set query on some solution set.
none1_is_image = False
for qv in itertools.product([0, 1], repeat=3):
    q = dict(zip([0, 1, 2], qv))
    # none1 as a function of S versus image of q on S: types differ (bool versus set),
    # and no relabelling of images to booleans is the operation itself.
    vals = {}
    ok = True
    for S in subsets:
        img = frozenset(q[z] for z in S)
        a = combos["none1"]([q[z] for z in S])
        if img in vals and vals[img] != a:
            ok = False
            break
        vals[img] = a
    if ok:
        none1_is_image = True
claim("C3b", none1_is_image,
      "a set-level answer such as 'no solution reads 1' is a function of the image of a "
      "reading, so option B reads it, while option A (one value per valuation, answer the "
      "image itself) leaves it outside question fidelity, as Part VII's skew and "
      "identification answers would be")

# ---------------------------------------------------------------- case 4 (W2.1, carried item 1)
# Target ports u (queried) and v; target solutions at the pair: (0,0) and (1,0).
# Model ports w (on an active component) and x (on no active or background component).
# The map sends v to w and u to x.  The assembled organization's ports are {w}.
target_vals = [(0, 0), (1, 0)]
pi = lambda z: {"w": z[1], "x": z[0]}
proj = lambda e: (e["w"],)
read_u = lambda z: z[0]
through_pi = per_valuation_factorizes(target_vals, {z: tuple(sorted(pi(z).items())) for z in target_vals}, read_u)
through_proj = per_valuation_factorizes(target_vals, {z: proj(pi(z)) for z in target_vals}, read_u)
claim("C4", through_pi and not through_proj,
      "a queried target port translated to a model port outside the assembled organization "
      "passes the condition read through the map alone, but the assembled organization's "
      "solutions do not carry that port; read through the projected map that (F2) uses, the "
      "two valuations collide and the condition fails, so only the projected reading can be "
      "evaluated on the assembled candidate")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
