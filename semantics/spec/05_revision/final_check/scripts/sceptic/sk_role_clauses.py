#!/usr/bin/env python3
# LLM-assisted. Final check of the CFS revision: the sceptic's verdicts (03_verdicts.md).
#
# Bears on: moderate finding FC-01 (draft lines 133, 138 and 150), question R2.8, option A
# as corrected by rulings 1 and 2 of batch 2 ("a role condition whose only edits it leaves
# unread is unknown, not failed").
#
# Encodes, from semantics/spec/05_revision/draft/cfs_revision_draft.md:
#   - line 111: each port assigned by at most one component; a component may assign several;
#   - line 121: an edit SETS v to S_v when it replaces the component assigning v by the
#     relation {z : z_v in S_v} on that component's footprint, which constrains v alone;
#   - line 133: an edit that sets a port is read by a role comparison only when it sets every
#     port assigned by each component it replaces; where the only edits of C that a condition
#     would read are left unread, the condition is unknown;
#   - line 138: the second condition of downstream: C contains an edit that sets w alone,
#     replacing only the components that assign the ports it sets, and no such edit changes
#     the values u takes;
#   - line 150: each such pair is a part, which holds where proj_u is unmoved; the condition
#     fails where C has no such pair or one part fails, holds where it has one and all hold.
# Case: ports u, w, w2 in {0,1}; component ju assigns u (footprint {u}); component j assigns w
# and w2 (footprint {u, w, w2}; w = u and w2 = u). Contract at one boundary: the identity,
# e_u0 (replaces ju by u in {0}) and e_w0 (replaces j by w in {0} on j's footprint).
# Universe: this one case, computed by enumeration. Runs in well under a second.
import itertools
import sys

PORTS = ["u", "w", "w2"]
VALS = [0, 1]
ju_base = lambda z: True                     # u free
j_base = lambda z: z["w"] == z["u"] and z["w2"] == z["u"]
EDITS = {
    "1": {"ju": ju_base, "j": j_base},
    "e_u0": {"ju": lambda z: z["u"] == 0, "j": j_base},
    "e_w0": {"ju": ju_base, "j": lambda z: z["w"] == 0},
}
REPL = {"1": set(), "e_u0": {"ju"}, "e_w0": {"j"}}
ASSIGNS = {"ju": {"u"}, "j": {"w", "w2"}}
SETS = {"1": set(), "e_u0": {"u"}, "e_w0": {"w"}}   # by line 121: e_w0 constrains w alone


def sol(e):
    out = []
    for vals in itertools.product(VALS, repeat=len(PORTS)):
        z = dict(zip(PORTS, vals))
        if all(rel(z) for rel in EDITS[e].values()):
            out.append(z)
    return out


def proj(e, p):
    return {z[p] for z in sol(e)}


def sets_alone_replacing_assigners(e, port):
    return SETS[e] == {port} and all(ASSIGNS[c] & SETS[e] for c in REPL[e])


def read_by_133(e):
    return all(ASSIGNS[c] <= SETS[e] for c in REPL[e])


cands = [e for e in EDITS if e != "1" and sets_alone_replacing_assigners(e, "w")]
parts_138 = {e: proj(e, "u") == proj("1", "u") for e in cands}
verdict_138_150 = ("fails" if not cands or not all(parts_138.values()) else "holds")
read = [e for e in cands if read_by_133(e)]
verdict_133 = "unknown" if cands and not read else verdict_138_150

claims = [
    ("e_u0 moves w (the dependence of w on u is shown by an edit line 133 reads)",
     read_by_133("e_u0") and proj("e_u0", "w") != proj("1", "w")),
    ("e_w0 sets w alone and replaces only the component that assigns w (lines 121, 138)",
     cands == ["e_w0"]),
    ("lines 138 and 150 as worded: the second condition holds", verdict_138_150 == "holds"),
    ("line 133: e_w0 is unread, so the second condition is unknown", verdict_133 == "unknown"),
    ("so lines 138/150 and line 133 give different verdicts on one case, unless line 133's "
     "rule is read as governing the parts of line 150", verdict_138_150 != verdict_133),
]
ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
