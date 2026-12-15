#!/usr/bin/env python3
# LLM-assisted. CFS revision, closing batch: a throwaway finite-case check, not a proof.
#
# Bears on: finding FC-16 (draft lines 252, 863 and 878) and the sceptic's verdict on
# Derivation 11 (final_check/03_verdicts.md, first option).
#
# Encodes, from the candidate draft (.superpowers/audit/2026-12-10-revision/revision/
# closing_batch/candidate/cfs_revision_draft.md):
#   - line 246: each port w of E is computed by one map pi_w from a fixed set of ports of D,
#     exposed by the anchor of every active component that has w; phi_k is (pi_w) for w in V_k;
#   - line 252 (amended): a transport is its five coordinates; two transports with the same
#     coordinates are one whichever exposure-complete sets of exposed ports are named, each
#     containing the ports the maps compute from, and (F1) and (F2) give them the same verdicts,
#     since phi_U reads only those ports;
#   - line 334 (F1): phi_U[proj_{exposed} Sol_{anchors}] = proj_{V_U} Sol_{E|U}.
# Case: D has ports p, q, r (Boolean), one anchor component with relation p = q and r free; E has
# one port w computed by pi_w(p) = p. The exposed set {p} and the larger {p, q, r} are both
# named; the left-hand side of (F1) is the same image under phi either way. The identity on D
# composed before the transport gives the transport's own maps. Runs instantly.
import itertools
import sys

anchor_sol = [z for z in (dict(zip("pqr", v)) for v in itertools.product((0, 1), repeat=3)) if z["p"] == z["q"]]


def lhs(exposed):
    proj = {tuple(z[x] for x in exposed) for z in anchor_sol}
    i = exposed.index("p")
    return {(t[i],) for t in proj}


ident = {x: (lambda x: lambda z: z[x])(x) for x in "pqr"}
pi_w = lambda z: z["p"]
composite = lambda z: pi_w({x: ident[x](z) for x in "pqr"})
claims = [
    ("the (F1) left-hand side is the same with exposed ports {p} and {p,q,r}", lhs(["p"]) == lhs(["p", "q", "r"])),
    ("the transport composed after the identity computes w by the same map",
     all(composite(dict(zip("pqr", v))) == pi_w(dict(zip("pqr", v))) for v in itertools.product((0, 1), repeat=3))),
]
ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
