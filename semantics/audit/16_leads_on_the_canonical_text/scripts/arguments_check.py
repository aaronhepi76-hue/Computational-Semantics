"""Small cases for the leads on arguments of the canonical text
(semantics/claude_fable_semantics.md): leads 42, 43, 47, 48 and 52.

LLM-assisted audit script. Standard library only. Run: python3 arguments_check.py

Lead 42, line 172: "a coarser contract identifies more components". Kinds on a contract are
checked by enumerating every correspondence of the contract with itself (line 158: one-to-one
on edits and boundaries, identity to identity, respecting composition, port-setting to
port-setting) and every value bijection, against the five clauses of line 160-169.

Lead 43, line 366: "A table of observed answers has no component whose relation is replaced
by an intervention; it fails (F1) under any contract containing one." (F1) and (F2) are
computed for a table anchored to the subnetwork it tabulates, under a contract that contains
an intervention which leaves that subnetwork's solutions as they were.

Leads 47, 48, 52, Derivation 3 (lines 783-789): a population read through an aspect, a
tolerant retention condition, and a world whose answers differ within one aspect.
"""
from itertools import permutations, product

CLAIMS = []


def claim(text, ok):
    CLAIMS.append(ok)
    print(("HOLDS  " if ok else "FAILS  ") + text)


# ------------------------------------------------------------------ lead 42
# Organization: ports p, q in {0,1}; component j on (p,) with p=0, component k on (q,) with
# q=0. Edits: 1, a1 deletes j, a2 deletes k, a12 deletes both. a1a1=a1, a2a2=a2,
# a1a2=a2a1=a12. One boundary b. Deletions set no port.
B = (0, 1)
FULL = frozenset({(0,), (1,)})
BASE = {"j": frozenset({(0,)}), "k": frozenset({(0,)})}
REPL = {"1": set(), "a1": {"j"}, "a2": {"k"}, "a12": {"j", "k"}}
FP = {"j": "p", "k": "q"}


def comp(x, y):
    table = {("1", e): e for e in REPL} | {(e, "1"): e for e in REPL} | {
        ("a1", "a1"): "a1", ("a2", "a2"): "a2", ("a1", "a2"): "a12", ("a2", "a1"): "a12",
        ("a12", "a1"): "a12", ("a1", "a12"): "a12", ("a12", "a2"): "a12", ("a2", "a12"): "a12",
        ("a12", "a12"): "a12"}
    return table[(x, y)]


def L(c, e):
    return FULL if c in REPL[e] else BASE[c]


def self_correspondences(edits):
    for perm in permutations(edits):
        al = dict(zip(edits, perm))
        if al["1"] != "1":
            continue
        ok = True
        for x in edits:
            for y in edits:
                z = comp(x, y)
                if z in edits:            # the composite is an edit of the contract
                    if comp(al[x], al[y]) != al[z]:
                        ok = False
        if ok:
            yield al


def one_kind(c1, c2, edits):
    for al in self_correspondences(edits):
        for g in ({0: 0, 1: 1}, {0: 1, 1: 0}):
            if all(((c1 in REPL[e]) == (c2 in REPL[al[e]])) and
                   frozenset((g[t[0]],) for t in L(c1, e)) == L(c2, al[e])
                   for e in edits):
                return True
    return False


fine = ["1", "a1", "a2"]
coarse = ["1", "a1"]
print("lead 42: j and k on C' = {1, a1, a2}:", one_kind("j", "k", fine),
      "; on C = {1, a1}:", one_kind("j", "k", coarse))
claim("42: j and k are of one kind on the finer contract {1, a1, a2} (the swap a1<->a2)",
      one_kind("j", "k", fine))
claim("42: j and k are not of one kind on the coarser contract {1, a1}",
      not one_kind("j", "k", coarse))

# ------------------------------------------------------------------ lead 43
# Target D: X assigns x, x=1; G assigns y, y=x; Z assigns z, z=0 (unrelated). Contract:
# baseline, and iz, which sets z to {1} (replaces Z). Table E: one component T on (x,y),
# relation {(1,1)}, anchored to {X,G}; tau(iz) is the identity edit of E; pi is the projection.
DPORTS = ("x", "y", "z")
DREL = {"X": (("x",), {(1,)}), "G": (("x", "y"), {(0, 0), (1, 1)}), "Z": (("z",), {(0,)})}
EDITS = {"1": {}, "iz": {"Z": {(1,)}}, "ix0": {"X": {(0,)}}}


def solD(comps, e):
    out = set()
    for vals in product(B, repeat=3):
        z = dict(zip(DPORTS, vals))
        if all(tuple(z[p] for p in DREL[c][0]) in EDITS[e].get(c, DREL[c][1]) for c in comps):
            out.add(vals)
    return out


def proj_xy(S):
    return {(v[0], v[1]) for v in S}


T = {(1, 1)}
for e in ("1", "iz"):
    left = proj_xy(solD(["X", "G"], e))     # (F1) for U={T}: anchors {X,G}, exposed x,y
    whole = proj_xy(solD(["X", "G", "Z"], e))  # (F2): pi[Sol_D] projected onto E's ports
    print(f"lead 43: at {e}: anchors give {sorted(left)}, whole target gives {sorted(whole)}, "
          f"table gives {sorted(T)}")
claim("43: under a contract containing the intervention iz, the table satisfies (F1) and (F2)",
      all(proj_xy(solD(["X", "G"], e)) == T and proj_xy(solD(["X", "G", "Z"], e)) == T
          for e in ("1", "iz")))
claim("43: an intervention that moves the tabulated ports (x set to 0) makes it fail (F1)",
      proj_xy(solD(["X", "G"], "ix0")) != T)

# ------------------------------------------------------------------ leads 47, 48, 52
# Pairs: p1 (in H) and p2 (unseen), both of aspect A; p3 (unseen) of aspect A2.
# World answers: p1 -> 0, p2 -> 1, p3 -> 0 (the world is not read through the members' aspect).
# Members read pairs only through the aspect; a member is its table on aspects.
aspect = {"p1": "A", "p2": "A", "p3": "A2"}
world = {"p1": 0, "p2": 1, "p3": 0}
H = ["p1"]
population = [{"A": a, "A2": c} for a in B for c in B]


def value(m, pair):
    return m[aspect[pair]]


# Retention that requires fidelity on H:
faithful_ret = [m for m in population if all(value(m, p) == world[p] for p in H)]
claim("48/52: every member retained for fidelity on H is violated at p2, an unseen pair whose "
      "aspect H already contains",
      all(value(m, "p2") != world["p2"] for m in faithful_ret) and "p2" not in H
      and aspect["p2"] in {aspect[p] for p in H})
# Tolerant retention (keeps every member, as a detector biased toward false alarms may be kept):
tolerant_ret = list(population)
t = {"A": 0, "A2": 0}
agreeing_differing = [m for m in tolerant_ret
                      if all(value(m, p) == value(t, p) for p in H) and value(m, "p2") != value(t, "p2")]
survivor_values_p2 = {value(m, "p2") for m in tolerant_ret}
print("lead 47: survivors agreeing with t on H and differing at p2:", agreeing_differing,
      "; values of survivors at p2:", sorted(survivor_values_p2))
claim("47: no survivor agrees with t on H and differs at p2 (the claim's t' does not exist)",
      agreeing_differing == [])
claim("47: yet retention on H leaves survivors with both values at p2",
      survivor_values_p2 == {0, 1})

print()
print(f"{sum(CLAIMS)} of {len(CLAIMS)} claim lines hold")
raise SystemExit(0 if all(CLAIMS) else 1)
