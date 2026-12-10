"""Throwaway checks for later-text audit report 03 (auditor C). Standard library only.
Does not import or run the harness. Run: python3 -I audit_c_checks.py"""
from itertools import product, permutations

# ---------- Check 1: Part 0 lines 33 and 61 against the five-clause kind relation (lines 160-170)
def solutions(ports, comps, edit):
    """ports: dict port->domain; comps: dict name->(footprint tuple, relation fn(edit)->set of tuples)."""
    names = list(ports)
    out = set()
    for vals in product(*[ports[p] for p in names]):
        z = dict(zip(names, vals))
        if all(tuple(z[p] for p in fp) in rel(edit) for fp, rel in comps.values()):
            out.add(vals)
    return out

print("Check 1a: footprints of different size, contract = {(1,b0)} only")
dom_j, dom_k = [0, 1], [0, 1, 2]
print("  value bijection exists:", len(dom_j) == len(dom_k), "-> clause 2 of line 163 fails, so not one kind;")
print("  yet the contract holds no change at all, so no admitted change separates them.")

print("Check 1b: equal domains, edit a replaces j with the same relation, j' never replaced")
ports = {"u": [0, 1], "v": [0, 1]}
full = {(0,), (1,)}
comps = {"j": (("u",), lambda e: full), "jp": (("v",), lambda e: full)}
Repl = {"1": set(), "a": {"j"}}
C = ["1", "a"]
print("  Sol at 1 == Sol at a:", solutions(ports, comps, "1") == solutions(ports, comps, "a"))
# correspondences of C with itself must send identity to identity, so alpha(a)=a
ok = all(("j" in Repl[e]) == ("jp" in Repl[e]) for e in C)
print("  replacement alignment (line 164) under the only admissible alpha:", ok, "-> not one kind")

# ---------- Check 2: substantive question construction (lines 565-572) on an unexercised pair
ports = {"x": [0, 1], "y": [0, 1], "z": [0, 1]}
def target(edit):
    return {
        "c0": (("x",), lambda e: {(1,)} if e in ("ax", "ax2") else {(0,)}),
        "c1": (("x", "y"), lambda e: {(0, 0), (1, 1)}),
        "cz": (("z",), lambda e: {(1,)} if e == "az" else {(0,)}),
    }
def ans(edit):  # query Q: values y takes
    return frozenset(s[1] for s in solutions(ports, target(edit), edit))
def profile(C):
    return {e: ans(e) for e in C}
C0 = ["1", "ax"]
C1 = ["1", "ax", "az"]
p0, p1 = profile(C0), profile(C1)
print("Check 2: prior C0 =", C0, " constructed C1 =", C1, " added pair az (sets z, nothing reads z)")
print("  answers on C1:", {k: sorted(v) for k, v in p1.items()})
print("  clause 1, profile read as a function on the contract: changed =", p0 != p1)
print("  clause 1, profile read at the pairs that remain: changed =",
      any(p0[e] != p1[e] for e in C0))
# clause 4: which one-component models y=f(x,z) answer the question (answers equal at every pair)
def answers_with(f, C):
    return all(ans(e) == frozenset(
        f[(xv, zv)] for xv, zv in [((1 if e in ("ax", "ax2") else 0), (1 if e == "az" else 0))])
        for e in C)
fs = [dict(zip(list(product([0, 1], [0, 1])), vals)) for vals in product([0, 1], repeat=4)]
n0 = sum(answers_with(f, C0) for f in fs)
n1 = sum(answers_with(f, C1) for f in fs)
print("  clause 4: models y=f(x,z) answering on C0:", n0, " on C1:", n1,
      "-> class of accounts that count changes =", n0 != n1)

# ---------- Check 3: 'closest prior contract' with a tie (line 565)
Pa = ["1", "ax"]                 # lacks az
Pb = ["1", "ax", "az", "ax2"]    # already has az, plus ax2, a relabelled duplicate of ax
print("Check 3: constructed C1 =", C1, " available priors Pa =", Pa, " Pb =", Pb)
print("  ax2 has the same solutions as ax at every port:",
      solutions(ports, target("ax"), "ax") == solutions(ports, target("ax2"), "ax2"))
d = lambda A, B: len(set(A) ^ set(B))
print("  pair-count distance C1-Pa:", d(C1, Pa), " C1-Pb:", d(C1, Pb), "(a tie)")
na = sum(answers_with(f, Pa) for f in fs)
nb = sum(answers_with(f, Pb) for f in fs)
print("  against Pa: removing the difference (az) changes the answering class:", na != n1)
print("  against Pb: removing the difference (re-adding ax2) changes the answering class:", nb != n1)
