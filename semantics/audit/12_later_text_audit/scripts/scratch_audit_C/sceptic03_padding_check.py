"""Sceptic scratch for verdicts on report 03, finding C-01. Standard library only; no harness import.
Target: ports x, y, z in {0,1}; components x=0 (replaced by ax: x=1), y=x, z=0 (replaced by az: z=1).
Query: the set of values y takes. Prior contract C0 = {1, ax}.
Additions tested: az (sets z to 1, nothing reads z), az0 (sets z to 0, same solutions as identity),
ax2 (a duplicate of ax with identical solutions).
Readings of the clauses tested:
  clause 1 at the remaining pairs (does any remaining pair's answer change?);
  clause 1 on the domain reading (the profile is a function on the contract, so any addition changes it);
  'separating test' reading of clauses 3/4: does the addition change which simple models y=f(x,z),
  with the natural edit translation, answer correctly on the contract?"""
from itertools import product

EFFECT = {"1": (0, 0), "ax": (1, 0), "ax2": (1, 0), "az": (0, 1), "az0": (0, 0)}  # (x, z) under edit


def target_solutions(edit):
    x, z = EFFECT[edit]
    return {(x, x, z)}  # (x, y, z) with y = x


def answer(edit):
    return frozenset(s[1] for s in target_solutions(edit))


def answering_models(contract):
    models = []
    for vals in product([0, 1], repeat=4):
        f = dict(zip(product([0, 1], [0, 1]), vals))
        if all(frozenset({f[EFFECT[e]]}) == answer(e) for e in contract):
            models.append(vals)
    return set(models)


C0 = ["1", "ax"]
for add in ["az", "az0", "ax2"]:
    C1 = C0 + [add]
    same_sol_as_identity = target_solutions(add) == target_solutions("1")
    cl1_remaining = any(answer(e) != answer(e) for e in C0)  # removal leaves remaining answers as they were
    cl1_domain = set(C0) != set(C1)
    sep = answering_models(C0) != answering_models(C1)
    print(f"add {add}: Sol equals identity's={same_sol_as_identity}; answer at added pair={sorted(answer(add))}; "
          f"clause1(remaining pairs)={cl1_remaining}; clause1(domain reading)={cl1_domain}; "
          f"answering models {len(answering_models(C0))}->{len(answering_models(C1))} (separating test={sep})")
