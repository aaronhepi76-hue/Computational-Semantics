"""Batch 4, group 7: which added contract pairs are inert, and the closest prior contract.

Bears on: findings A-04 (as corrected by its sceptic), C-01 and C-04; questions R4.1
(options A, B and C) and R4.2 (options A, B and C) of
semantics/spec/05_revision/batch_4/01_analysis.md; the check of Build and (New) that
ledger item X4 asked for.

Definitions encoded (later-text lines): (O) at 121 (solutions are the valuations every
component relation accepts); setting a port at draft line 121 (the assigning component is
replaced by a relation constraining that port alone); (F2) at 340 and (A) at 350 for
candidates whose port map is the identity on x, y, z; substantive question construction
at 565 to 572 (the four clauses), read three ways:
  option A of R4.1 (separating reading): an added pair is inert when every candidate that
    satisfies (F2) and (A) on the prior contract extends, by some translation of the added
    pair, to one that satisfies them on the new contract;
  option B of R4.1: as A, and in addition an added pair is inert when the queried answer at
    it equals the answer at the unedited pair of its boundary (an invariance contrast);
  option C of R4.1 (literal clause 3): an added pair is substantive when some candidate
    that translates it fails at it (each pair is a test, later line 542).
(F1) is NOT encoded: the candidates mirror the target's three components one to one, and the
claims below rest on (F2) and (A) only. The universe: ports x, y, z with values {0, 1};
target components c0 (x = 0), c1 (y = x), cz (z = 0); target edits 1, ax (sets x to 1),
az (sets z to 1), az0 (sets z to 0, its baseline value), ax2 (a renamed copy of ax);
candidates E with the same three ports, x' = 0, z' = 0, y' = f(x', z') for each of the 16
functions f, admitted edits {1, sx, sz, sz0} and every translation of the target's edits
into them that sends 1 to 1. The search is exhaustive on this universe; it is evidence for
the readings on this case, not a proof for every organization.

Also checked: the bare membership encoding of a contract-content (each candidate pair a
port with values in and out) admits a value relabelling that carries the prior contract onto
the constructed one, so (New) read through such a relabelling cannot tell them apart; an
encoding whose values are the pairs themselves admits none.

Run: python3 -I b4_padding_inert.py   (well under a second)
"""
import sys
from itertools import product

PORTS = ("x", "y", "z")


def solutions(comps):
    out = set()
    for vals in product((0, 1), repeat=3):
        z = dict(zip(PORTS, vals))
        if all(tuple(z[p] for p in fp) in rel for fp, rel in comps):
            out.add(vals)
    return frozenset(out)


def target_sol(edit):
    x_rel = {(1,)} if edit in ("ax", "ax2") else {(0,)}
    z_rel = {(1,)} if edit == "az" else {(0,)}
    return solutions([(("x",), x_rel), (("x", "y"), {(0, 0), (1, 1)}), (("z",), z_rel)])


def model_sol(f, e_edit):
    x_rel = {(1,)} if e_edit == "sx" else {(0,)}
    z_rel = {(1,)} if e_edit == "sz" else {(0,)}
    y_rel = {(a, c, f[(a, c)]) for a in (0, 1) for c in (0, 1)}
    return solutions([(("x",), x_rel), (("x", "z", "y"), y_rel), (("z",), z_rel)])


def answer(sol):  # the query: the values y takes
    return frozenset(s[1] for s in sol)


E_EDITS = ("1", "sx", "sz", "sz0")
FUNCS = [dict(zip(list(product((0, 1), (0, 1))), v)) for v in product((0, 1), repeat=4)]


def ok_at(f, d_edit, e_edit):
    if d_edit == "1" and e_edit != "1":
        return False
    sd, se = target_sol(d_edit), model_sol(f, e_edit)
    return sd == se and answer(sd) == answer(se)  # (F2) with identity map, then (A)


def candidates(contract):
    """All (f, tau) with tau defined on the contract that satisfy (F2) and (A) there."""
    out = []
    others = [e for e in contract if e != "1"]
    for f in FUNCS:
        for imgs in product(E_EDITS, repeat=len(others)):
            tau = dict(zip(others, imgs))
            tau["1"] = "1"
            if all(ok_at(f, e, tau[e]) for e in contract):
                out.append((f, tau))
    return out


def inert_A(prior, added):
    """Option A: every candidate on the prior extends to the new contract."""
    return all(any(ok_at(f, added, img) for img in E_EDITS) for f, _ in candidates(prior))


def inert_B(prior, added):
    return inert_A(prior, added) or answer(target_sol(added)) == answer(target_sol("1"))


def substantive_C(prior, added):
    """Literal clause 3: some candidate on the prior fails at the added pair under some translation."""
    return any(not ok_at(f, added, img) for f, _ in candidates(prior) for img in E_EDITS)


results = []


def claim(text, value):
    results.append(value)
    print(("HOLDS   " if value else "FAILS   ") + text)


P0 = ["1", "ax"]
claim("az changes the target's solutions but not the queried answer",
      target_sol("az") != target_sol("1") and answer(target_sol("az")) == answer(target_sol("1")))
claim("az0 leaves the target's solutions as the identity leaves them", target_sol("az0") == target_sol("1"))
claim("ax2 has exactly the solutions of ax", target_sol("ax2") == target_sol("ax"))
claim("option A: az is not inert (some candidate faithful on {1, ax} has no translation of az)",
      not inert_A(P0, "az"))
claim("option A: az0 is inert", inert_A(P0, "az0"))
claim("option A: ax2 is inert", inert_A(P0, "ax2"))
claim("option B: az is inert (invariance contrast)", inert_B(P0, "az"))
claim("option B: az0 and ax2 are inert", inert_B(P0, "az0") and inert_B(P0, "ax2"))
claim("option C (literal clause 3): az, az0 and ax2 are all substantive",
      substantive_C(P0, "az") and substantive_C(P0, "az0") and substantive_C(P0, "ax2"))
claim("so later line 572 (a relabelling fails every clause) holds under options A and B and fails under C",
      inert_A(P0, "ax2") and inert_B(P0, "ax2") and substantive_C(P0, "ax2"))

# R4.2: the closest prior.  Constructed contract C1 = {1, ax, az}.
Pa = ["1", "ax"]
Pb = ["1", "ax", "az", "ax2"]
claim("against Pa = {1, ax} the difference az is substantive under option A", not inert_A(Pa, "az"))
# against Pb the difference is the absence of ax2; removing it re-adds ax2 to C1
claim("against Pb = {1, ax, az, ax2} the difference (ax2 dropped) is inert under option A",
      inert_A(["1", "ax", "az"], "ax2"))
claim("Pa and Pb are each one pair away from C1 (a tie by pair count)",
      len({"1", "ax", "az"} ^ set(Pa)) == 1 and len({"1", "ax", "az"} ^ set(Pb)) == 1)

# Build and (New): the bare membership encoding.
ALL = ("1", "ax", "az")
def membership(contract):
    return {p: ("in" if p in contract else "out") for p in ALL}
m0, m1 = membership(["1", "ax"]), membership(["1", "ax", "az"])
swap = {"in": "out", "out": "in"}
relabelled = {p: (swap[v] if p == "az" else v) for p, v in m0.items()}
claim("bare membership encoding: swapping in and out at the az port carries the prior onto the constructed contract",
      relabelled == m1)
def pairs_encoding(contract):
    return frozenset((p, target_sol(p)) for p in contract)
claim("pair-valued encoding: no bijection carries the prior's pairs onto the constructed contract's (sizes differ)",
      len(pairs_encoding(["1", "ax"])) != len(pairs_encoding(["1", "ax", "az"])))

sys.exit(0 if all(results) else 1)
