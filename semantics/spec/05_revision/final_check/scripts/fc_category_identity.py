#!/usr/bin/env python3
# LLM-assisted. Final check of the CFS revision, formal core (01_formal_core.md).
#
# Bears on: finding FC-15 (Derivation 11, the identity laws of the category, draft lines 252,
# 863 and 878) and handed-over point 8; question R3.2, option A.
#
# Encodes, from the draft semantics/spec/05_revision/draft/cfs_revision_draft.md:
#   - a transport anchors each active component to a subnetwork and translates values on the
#     anchor's exposed ports; exposure-complete anchors expose every port they share with the
#     rest of the source, and may expose more (line 246);
#   - the composite anchors m to lambda(lambda'(m)) with exposed ports d lambda(lambda'(m)),
#     and the identity transport anchors each component to itself with all its ports exposed
#     (line 252);
#   - (F1) and (F2) (lines 334 and 340); the objects and arrows of the category (line 863).
#
# The case: object E with ports x, y, z in {0,1}, components k1 (x = y) and k2 (y = z), no
# background, contract the baseline; object F with ports y', z', components m1 (any y') and
# m2 (y' = z'); arrow t': E -> F with pi copying y and z, m1 anchored to {k1} exposing {y}
# only (exposure-complete: x is shared with no other component), m2 anchored to {k2}
# exposing {y, z}. The script checks that t' and id_E are arrows, then computes t' o id_E.
# Universe: this one case. A check of one stated case. Runs in under a second.
import itertools
import sys

E_PORTS = ("x", "y", "z")
E_COMP = {"k1": (("x", "y"), lambda z: z["x"] == z["y"]),
          "k2": (("y", "z"), lambda z: z["y"] == z["z"])}
F_PORTS = ("y'", "z'")
F_COMP = {"m1": (("y'",), lambda z: True),
          "m2": (("y'", "z'"), lambda z: z["y'"] == z["z'"])}


def sol(ports, comps, names):
    fp = sorted({p for n in names for p in comps[n][0]})
    out = set()
    for vals in itertools.product((0, 1), repeat=len(fp)):
        z = dict(zip(fp, vals))
        if all(comps[n][1](z) for n in names):
            out.add(tuple(sorted(z.items())))
    return out, fp


def proj(rel, keep):
    return {tuple((k, v) for k, v in r if k in keep) for r in rel}


def shared_ports(comps, anchor):
    inside = {p for n in anchor for p in comps[n][0]}
    outside = {p for n in comps if n not in anchor for p in comps[n][0]}
    return inside & outside


# t' : E -> F
T_ANCHOR = {"m1": {"k1"}, "m2": {"k2"}}
T_EXPOSED = {"m1": {"y"}, "m2": {"y", "z"}}
RENAME = {"y'": "y", "z'": "z"}


def f1_tprime(U, anchor, exposed):
    a = set().union(*(anchor[m] for m in U))
    ex = set().union(*(exposed[m] for m in U))
    rel, _ = sol(E_PORTS, E_COMP, a)
    lhs = proj(rel, ex)
    # phi_U: each port of F in V_U copies its E port (all read ports are exposed)
    vu = sorted({p for m in U for p in F_COMP[m][0]})
    lhs_t = {tuple(sorted((p, dict(r)[RENAME[p]]) for p in vu)) for r in lhs}
    rhs_rel, _ = sol(F_PORTS, F_COMP, U)
    rhs = proj(rhs_rel, set(vu))
    return lhs_t == rhs


claims = []
exp_complete = all(shared_ports(E_COMP, T_ANCHOR[m]) <= T_EXPOSED[m] for m in T_ANCHOR)
claims.append(("t' has exposure-complete anchors (m1 exposes {y}; x is shared with nothing)",
               exp_complete and T_EXPOSED["m1"] == {"y"}))
subsets = [set(s) for r in (1, 2) for s in itertools.combinations(F_COMP, r)]
claims.append(("t' satisfies (F1) on every nonempty set of F's components",
               all(f1_tprime(U, T_ANCHOR, T_EXPOSED) for U in subsets)))
whole_e, _ = sol(E_PORTS, E_COMP, set(E_COMP))
whole_f, _ = sol(F_PORTS, F_COMP, set(F_COMP))
img = {tuple(sorted((p, dict(r)[RENAME[p]]) for p in F_PORTS)) for r in whole_e}
claims.append(("t' satisfies (F2) at the baseline", img == whole_f))
# identity on E: anchors k -> {k}, all ports exposed (line 252)
ID_EXPOSED = {k: set(E_COMP[k][0]) for k in E_COMP}
# composite t' o id_E (line 252): anchor m -> lambda_id(lambda'(m)), exposed d lambda_id(...)
COMP_EXPOSED = {m: set().union(*(ID_EXPOSED[k] for k in T_ANCHOR[m])) for m in T_ANCHOR}
claims.append(("t' o id_E exposes {x, y} at m1 where t' exposes {y}: the composite is not "
               "t' as a tuple", COMP_EXPOSED["m1"] == {"x", "y"} != T_EXPOSED["m1"]))
claims.append(("t' o id_E gives the same (F1) verdict as t' on every nonempty set (only the "
               "exposed ports differ)",
               all(f1_tprime(U, T_ANCHOR, COMP_EXPOSED) == f1_tprime(U, T_ANCHOR, T_EXPOSED)
                   for U in subsets)))
ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
