"""Batch 2 of the CFS revision: composites of edits, the word 'assigns', and the input and
observation roles, on the role definitions as batch 1 left them.

Bears on: carried item 4, new finding N2-02 (repair W2.4: each composite a role comparison reads sets
exactly the ports its two edits set, to the same target sets, and replaces exactly the
components they replace); carried item 5, new finding N2-03 (question R2.8, option A:
every port a replaced component assigns is set by the edit); carried item 6, new finding
N2-04 (repair W2.5: the observation edit is read in the contract and replaces only the
component that reports; the input edit replaces only the component that assigns the
port).

Definitions encoded, from the draft (cfs_revision_draft.md):
- draft line 133 (input), 135 (both pairs of a comparison in C), 137 (first downstream
  condition: an edit setting u alone, replacing only the components that assign the ports
  it sets), 138 (second condition), 140 (masking comparison), 144 (absence only when the
  holdings are exhausted; unknown otherwise), 148 (observation), 150 (unknown parts).
- 'Pure', the words: every replaced component assigns some port the edit sets.
- 'Strictly pure' (R2.8 option A): in addition every port a replaced component assigns is
  set by the edit.
- 'Repaired composite' (W2.4): the composite sets exactly the union of the ports its two
  edits set, to the same target sets, and replaces exactly the union of the components.
One boundary throughout, so every pair is (edit, b0) and the identity pair is in C.
Hand-built cases K1 and K2 are those of batch 1's last sceptic
(semantics/spec/05_revision/batch_1/scripts/sceptic/sk_b1r2_composite.py), rebuilt here.
Runs in well under a second. Standard library only; it does not import the harness.
"""

from __future__ import annotations

import itertools
import sys

from b2_orgcore import Edit, Org, set_edit, union_composite

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS ' if ok else 'FAILS '} {name}: {text}")


ID = Edit("1")


def pure(org, e, strict=False):
    for c in e.repl:
        assigned = org.assigns.get(c, set())
        if not (assigned & set(e.sets)):
            return False
        if strict and not assigned <= set(e.sets):
            return False
    return True


def composite_ok(e1, e2, comp, repaired):
    if not repaired:
        return True
    sets = dict(e1.sets)
    sets.update(e2.sets)
    return comp.sets == sets and set(comp.repl) == set(e1.repl) | set(e2.repl)


def dependence(org, C, table, u, w, repaired=False, strict=False):
    """True: shown; False: absent; None: unknown (draft lines 137, 140, 144)."""
    others = [p for p in org.ports() if p not in (u, w)]
    a_us = [e for e in C if set(e.sets) == {u} and pure(org, e, strict)]
    for a in a_us:
        if org.proj(w, a) != org.proj(w):
            return True
    for a in a_us:
        for m in C:
            if not m.sets or u in m.sets or w in m.sets or not pure(org, m, strict):
                continue
            comp = table.get((a.name, m.name))
            if comp is None or comp not in C or not pure(org, comp, strict):
                continue
            if not composite_ok(a, m, comp, repaired):
                continue
            if org.proj(w, comp) != org.proj(w, m):
                return True
    # absence: every set of other ports, every single-value choice, every value of u
    for r in range(len(others) + 1):
        for P in itertools.combinations(others, r):
            for vals in itertools.product(*(org.domains[p] for p in P)):
                target = {p: frozenset({v}) for p, v in zip(P, vals)}
                if P:
                    hs = [h for h in C if h.sets == target and pure(org, h, strict)]
                else:
                    hs = [ID]
                if not hs:
                    return None
                for x in org.domains[u]:
                    found = False
                    for a in C:
                        if a.sets != {u: frozenset({x})} or not pure(org, a, strict):
                            continue
                        for h in hs:
                            comp = a if not P else table.get((a.name, h.name))
                            if comp is None or comp not in C or not pure(org, comp, strict):
                                continue
                            if P and not composite_ok(a, h, comp, repaired):
                                continue
                            found = True
                    if not found:
                        return None
    return False


def second_condition(org, C, u, w, strict=False):
    parts = [e for e in C if set(e.sets) == {w} and pure(org, e, strict)]
    if not parts:
        return False
    return all(org.proj(u, e) == org.proj(u) for e in parts)


def conj(*vals):
    if any(v is False for v in vals):
        return False
    if all(v is True for v in vals):
        return True
    return None


def downstream(org, C, table, u, w, **kw):
    strict = kw.get("strict", False)
    return conj(dependence(org, C, table, u, w, **kw), second_condition(org, C, u, w, strict))


B2 = (0, 1)
FREE1 = frozenset({(0,), (1,)})

# ---------------------------------------------------------------- K1: a composite that also sets w
K1 = Org({"u": B2, "v": B2, "w": B2},
         {"cu": (("u",), FREE1), "cv": (("v",), FREE1), "cw": (("w",), frozenset({(0,)}))},
         {"cu": {"u"}, "cv": {"v"}, "cw": {"w"}})
a_u = set_edit(K1, "a_u", "cu", "u", {1})
a_m = set_edit(K1, "a_m", "cv", "v", {0})
s_w = set_edit(K1, "s_w", "cw", "w", {0})
k_comp = Edit("k", {"cu": K1.cylinder("cu", "u", {1}), "cv": K1.cylinder("cv", "v", {0}),
                    "cw": K1.cylinder("cw", "w", {1})},
              {"u": frozenset({1}), "v": frozenset({0}), "w": frozenset({1})})
C_K1 = [ID, a_u, a_m, s_w, k_comp]
T_K1 = {("a_u", "a_m"): k_comp}
claim("K1a", downstream(K1, C_K1, T_K1, "u", "w") is True,
      "on the draft's words, a composite that also sets w makes w, which is constant, "
      "downstream of u, settled")
claim("K1b", downstream(K1, C_K1, T_K1, "u", "w", repaired=True) is None,
      "with W2.4 the composite is not one the masking comparison reads, and the verdict is "
      "unknown, as the contract has not held the other port at every value")

# K1 with a full contract of union composites: w comes out not downstream, settled.
a_u0 = set_edit(K1, "a_u0", "cu", "u", {0})
a_m1 = set_edit(K1, "a_m1", "cv", "v", {1})
full = [ID, a_u, a_u0, a_m, a_m1, s_w]
tab = {}
for a in (a_u, a_u0):
    for m in (a_m, a_m1):
        c = union_composite(K1, f"{a.name}*{m.name}", a, m)
        full.append(c)
        tab[(a.name, m.name)] = c
claim("K1c", downstream(K1, full, tab, "u", "w", repaired=True) is False,
      "with every holding and union composites, W2.4 gives w not downstream of u, settled")

# ---------------------------------------------------------------- K2: a composite that drops the setting of u
xor = frozenset((x, y, x ^ y) for x in B2 for y in B2)
K2 = Org({"u": B2, "v": B2, "w": B2},
         {"cu": (("u",), FREE1), "cv": (("v",), FREE1), "cw": (("u", "v", "w"), xor)},
         {"cu": {"u"}, "cv": {"v"}, "cw": {"w"}})
au = {x: set_edit(K2, f"au{x}", "cu", "u", {x}) for x in B2}
hv = {y: set_edit(K2, f"hv{y}", "cv", "v", {y}) for y in B2}
C_K2 = [ID, *au.values(), *hv.values()]
T_K2 = {(au[x].name, hv[y].name): hv[y] for x in B2 for y in B2}
claim("K2a", dependence(K2, C_K2, T_K2, "u", "w") is False,
      "on the draft's words, composites that drop the setting of u make the real dependence "
      "of w on u absent, settled")
claim("K2b", dependence(K2, C_K2, T_K2, "u", "w", repaired=True) is None,
      "with W2.4 those composites are not read, and the dependence is unknown")
C_K2u = [ID, *au.values(), *hv.values()]
T_K2u = {}
for x in B2:
    for y in B2:
        c = union_composite(K2, f"au{x}*hv{y}", au[x], hv[y])
        C_K2u.append(c)
        T_K2u[(au[x].name, hv[y].name)] = c
claim("K2c", dependence(K2, C_K2u, T_K2u, "u", "w", repaired=True) is True,
      "with union composites in the contract the masking comparison shows the dependence")

# ---------------------------------------------------------------- N2-03: one component assigns two ports
J = Org({"u": B2, "x": B2, "w": B2},
        {"j": (("u", "x"), frozenset({(0, 0)})), "k": (("x", "w"), frozenset({(0, 0), (1, 1)}))},
        {"j": {"u", "x"}, "k": {"w"}})
j_u = set_edit(J, "j_u", "j", "u", {1})
k_w = set_edit(J, "k_w", "k", "w", {0})
C_J = [ID, j_u, k_w]
claim("A1", downstream(J, C_J, {}, "u", "w") is True,
      "where one component assigns u and x and w copies x, setting u alone frees x, and on the "
      "draft's words w comes out downstream of u, settled, though w does not depend on u")
claim("A2", downstream(J, C_J, {}, "u", "w", strict=True) is None,
      "under R2.8 option A the edit setting u is not one a comparison reads, and the verdict "
      "is unknown")

# ---------------------------------------------------------------- N2-04: observation and input
O = Org({"u": B2, "v": B2, "z": B2},
        {"cu": (("u",), FREE1), "cv": (("u", "v"), frozenset({(0, 0), (1, 1)})),
         "cz": (("z",), FREE1)},
        {"cu": {"u"}, "cv": {"v"}, "cz": {"z"}})
s_u = set_edit(O, "s_u", "cu", "u", {1})
s_v = set_edit(O, "s_v", "cv", "v", {0})
rep_A = Edit("rep", {"cv": frozenset({(0, 1), (1, 0)})})  # changes the reading only
rep_impure = Edit("rep2", {"cv": frozenset({(0, 1), (1, 0)}), "cz": frozenset({(0,)})})
C_O = [ID, s_u, s_v]
A_O = C_O + [rep_A, rep_impure]
ds = downstream(O, C_O, {}, "u", "v")


def observation(edits_for_reading, only_reading):
    if ds is not True:
        return ds
    for e in edits_for_reading:
        if "cv" not in e.repl or e.sets:
            continue
        if only_reading and set(e.repl) != {"cv"}:
            continue
        if O.proj("u", e) == O.proj("u"):
            return True
    return None  # no comparison supplied: unknown under R1.1 and R1.3


claim("O1", ds is True and observation(A_O, False) is True and observation(C_O, True) is None,
      "on the draft's words v is an observation of u through an edit in A that the contract "
      "does not hold; read in C, as every other role comparison is, the part is unknown")
claim("O2", observation([rep_impure], False) is True and observation([rep_impure], True) is None,
      "an edit that changes the reading and another component also makes v an observation on "
      "the words, though the sentence glosses the edit as changing only the reading")
del_z_and_set_u = Edit("su_dz", {"cu": O.cylinder("cu", "u", {1}), "cz": None}, {"u": frozenset({1})})


def is_input(edits, only):
    for e in edits:
        if set(e.sets) == {"u"} and "cu" in e.repl and (not only or set(e.repl) == {"cu"}):
            return True
    return False


claim("I1", is_input([del_z_and_set_u], False) and not is_input([del_z_and_set_u], True),
      "an edit that sets u alone and also deletes another component makes u an input on the "
      "words of draft line 133 and not when the edit replaces only u's component")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
