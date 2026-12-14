#!/usr/bin/env python3
# LLM-assisted. Final check of the CFS revision: the sceptic's verdicts (03_verdicts.md).
#
# Bears on: finding FC-16 and the first reader's result for Derivation 11 (draft lines 244,
# 246, 252 and 878); question R3.2 (answer recorded, left to the recommendation).
#
# Encodes, from semantics/spec/05_revision/draft/cfs_revision_draft.md:
#   - line 244: a transport is the tuple (pi, tau, sigma, lambda, (phi_k)_k);
#   - line 246: each port w of E is computed by one map pi_w from a fixed set of ports of D;
#     phi_k is (pi_w) for w in V_k; exposed ports include every port the anchor shares;
#   - line 252: the composite anchors m to lambda(lambda'(m)) with exposed ports
#     d-lambda(lambda'(m)), computes each port of F by composing the maps that compute it;
#     the identity transport anchors each component to itself with all its ports exposed.
# Two readings are compared: T5, a transport is the 5-tuple, phi_k being the family of maps
# pi_w with the fixed sets of ports each reads (the exposed-port set is a designation outside
# the tuple); TX, the exposed-port set of each anchor is a further datum of the transport.
# Case (the first reader's): object E with ports x, y, z and components k1 (x = y) and
# k2 (y = z); F with components m1 (any y') and m2 (y' = z'); t' anchors m1 to {k1} exposing
# {y} and m2 to {k2} exposing {y, z}; pi'_{y'} reads y, pi'_{z'} reads z.
# Universe: this one case. Runs in well under a second.
import sys

# t' : pi as {port of F: (tuple of ports of E it reads, name of map)}
t_prime = {
    "pi": {"y'": (("y",), "id"), "z'": (("z",), "id")},
    "lam": {"m1": frozenset({"k1"}), "m2": frozenset({"k2"})},
    "exp": {"m1": frozenset({"y"}), "m2": frozenset({"y", "z"})},
}
FOOT_E = {"k1": {"x", "y"}, "k2": {"y", "z"}}
V_F = {"m1": ["y'"], "m2": ["y'", "z'"]}
# identity on E: pi_w reads w itself; anchors k to {k}; all ports exposed
ident = {
    "pi": {w: ((w,), "id") for w in ("x", "y", "z")},
    "lam": {k: frozenset({k}) for k in FOOT_E},
    "exp": {k: frozenset(FOOT_E[k]) for k in FOOT_E},
}


def compose(t1, t2):
    """t2 after t1 (line 252)."""
    pi = {}
    for w, (reads, name) in t2["pi"].items():
        new_reads = []
        for v in reads:
            new_reads.extend(t1["pi"][v][0])
        pi[w] = (tuple(new_reads), name)          # identity maps compose to the same map
    lam, exp = {}, {}
    for m, anc in t2["lam"].items():
        lam[m] = frozenset().union(*(t1["lam"][k] for k in anc))
        exp[m] = frozenset().union(*(t1["exp"][k] for k in anc))
    return {"pi": pi, "lam": lam, "exp": exp}


def phi(t):
    return {m: tuple((w, t["pi"][w]) for w in V_F[m]) for m in V_F}


comp = compose(ident, t_prime)
T5 = lambda t: (tuple(sorted(t["pi"].items())), tuple(sorted(t["lam"].items())),
                tuple(sorted(phi(t).items())))
TX = lambda t: T5(t) + (tuple(sorted(t["exp"].items())),)

claims = [
    ("reading T5: t' after the identity has the same pi, lambda and phi as t' (left identity law holds)",
     T5(comp) == T5(t_prime)),
    ("reading TX: t' after the identity exposes {x, y} at m1 where t' exposes {y} (law fails as tuples)",
     TX(comp) != TX(t_prime) and comp["exp"]["m1"] == frozenset({"x", "y"})),
    ("the right identity law holds under both readings (identity on F after t' is t')",
     TX(compose(t_prime, {"pi": {w: ((w,), "id") for w in ("y'", "z'")},
                          "lam": {m: frozenset({m}) for m in V_F},
                          "exp": {m: frozenset(V_F[m]) for m in V_F}})) == TX(t_prime)),
]
ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
