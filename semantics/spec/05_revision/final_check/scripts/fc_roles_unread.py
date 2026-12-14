#!/usr/bin/env python3
# LLM-assisted. Final check of the CFS revision, formal core (01_formal_core.md).
#
# Bears on: finding FC-01 (draft lines 133 and 150) and handed-over point 2; question R2.8,
# option A, as corrected in batch 2's repair round ("a role condition whose only edits it
# leaves unread is unknown, not failed"), and question R1.6, option A.
#
# Encodes, from the draft semantics/spec/05_revision/draft/cfs_revision_draft.md:
#   - assignment, Sol and the definition of setting a port (lines 111, 115, 119, 121);
#   - line 133: an edit that sets a port is read by a role comparison only when it sets every
#     port assigned by each component it replaces; where the only edits of C that a condition
#     would read are left unread, the condition is unknown;
#   - lines 137 and 138: the dependence and the second condition of downstream;
#   - line 150: the parts of the second condition, which fails where C has no such pair or a
#     part fails, holds where it has one and all hold, and is unknown otherwise.
#
# The case: ports u, w, w2 in {0,1}; component ju assigns u (relation: any u); component j
# assigns w and w2, footprint {u, w, w2}, relation w = u and w2 = u. Contract at one boundary:
# the identity, e_u0 (replaces ju by u in {0}) and e_w0 (replaces j by w in {0}; it sets w
# alone and leaves w2 free). Three readings of the second condition are computed:
#   L150-literal: every pair whose edit sets w alone, replacing only the component that
#                 assigns w, is a part (line 150 as worded);
#   L150-filtered: only edits that line 133 reads are parts, and "no such pair" fails;
#   L133:         the condition is unknown when its only edits are unread (line 133).
# Universe: this one case. A check of one stated case, not a search. Runs in under a second.
import itertools
import sys

PORTS = ("u", "w", "w2")
DOM = (0, 1)
COMPS = {"ju": (("u",), ("u",)), "j": (("u", "w", "w2"), ("w", "w2"))}   # footprint, assigns


def base_rel(c, z):
    if c == "ju":
        return True
    return z["w"] == z["u"] and z["w2"] == z["u"]


EDITS = {"1": {}, "e_u0": {"ju": lambda z: z["u"] == 0}, "e_w0": {"j": lambda z: z["w"] == 0}}
SETS = {"1": set(), "e_u0": {"u"}, "e_w0": {"w"}}       # ports each edit sets (line 121)


def sol(e):
    out = []
    for vals in itertools.product(DOM, repeat=3):
        z = dict(zip(PORTS, vals))
        if all((EDITS[e][c](z) if c in EDITS[e] else base_rel(c, z)) for c in COMPS):
            out.append(z)
    return out


def proj(e, p):
    return {z[p] for z in sol(e)}


def read_by_133(e):
    for c in EDITS[e]:
        if not set(COMPS[c][1]) <= SETS[e]:
            return False
    return True


C = ["1", "e_u0", "e_w0"]
cands = [e for e in C if SETS[e] == {"w"} and all(set(COMPS[c][1]) & {"w"} for c in EDITS[e])]


def second(reading):
    parts = cands if reading == "L150-literal" else [e for e in cands if read_by_133(e)]
    if not parts:
        if reading == "L133" and cands:
            return "unknown"
        return "fails"
    return "fails" if any(proj(e, "u") != proj("1", "u") for e in parts) else "holds"


dependence_shown = read_by_133("e_u0") and proj("e_u0", "w") != proj("1", "w")
verdicts = {r: second(r) for r in ("L150-literal", "L150-filtered", "L133")}
claims = [
    ("e_w0 sets w alone and replaces only the component that assigns w, which also assigns w2",
     SETS["e_w0"] == {"w"} and set(EDITS["e_w0"]) == {"j"} and "w2" in COMPS["j"][1]),
    ("line 133 leaves e_w0 unread", not read_by_133("e_w0")),
    ("the dependence of w on u is shown by e_u0, which line 133 reads", dependence_shown),
    ("second condition, line 150 as worded: holds", verdicts["L150-literal"] == "holds"),
    ("second condition, line 150 with only read edits as parts: fails",
     verdicts["L150-filtered"] == "fails"),
    ("second condition, line 133: unknown", verdicts["L133"] == "unknown"),
    ("so 'w is downstream of u' is holds, fails or unknown by the clause read",
     len(set(verdicts.values())) == 3),
]
ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
