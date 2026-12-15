#!/usr/bin/env python3
# LLM-assisted. CFS revision, closing batch: a throwaway finite-case check, not a proof.
#
# Bears on: finding FC-01 (draft lines 133 and 150), the answer recorded for R2.8 as rulings 1
# and 2 of batch 2 correct it, and the answer recorded for R1.3.
#
# Encodes, from the candidate draft (.superpowers/audit/2026-12-10-revision/revision/
# closing_batch/candidate/cfs_revision_draft.md):
#   - line 133: an edit that sets a port is read by a role comparison only when it sets every port
#     assigned by each component it replaces; where the only edits a condition would read are
#     unread, the condition is unknown;
#   - line 150 (amended): in the second condition of downstream, each pair of C whose edit sets w
#     alone, replacing only the components that assign the ports it sets, and which the rule for
#     unread edits reads, is a part, holding where proj_u Sol(a,b) = proj_u Sol(1,b), failing
#     where they differ, unknown where C lacks (1,b); the condition is unknown where C has such
#     pairs and that rule reads none, fails where C has none or a part fails, holds where it has
#     a part and all hold, unknown otherwise.
#   - draft_150: the same line as it stood before this batch, which counted every such pair.
# Each edit is given abstractly: the ports it sets, the ports assigned by the components it
# replaces, its boundary, and whether it changes the values u takes (the part's comparison).
# Runs instantly.
import sys


def read(edit):
    return edit["sets"] >= edit["assigned_by_replaced"]


def candidates(C, w):
    return [e for e in C if e["sets"] == {w}]


def part(e, C):
    if ("1", e["b"]) not in {("1", x["b"]) for x in C if x.get("unedited")}:
        return "unknown"
    return "fails" if e["moves_u"] else "holds"


def combine(parts):
    if "fails" in parts:
        return "fails"
    if parts and all(p == "holds" for p in parts):
        return "holds"
    return "unknown"


def amended_150(C, w):
    cand = candidates(C, w)
    if not cand:
        return "fails"
    readable = [e for e in cand if read(e)]
    if not readable:
        return "unknown"
    return combine([part(e, C) for e in readable])


def draft_150(C, w):
    cand = candidates(C, w)
    if not cand:
        return "fails"
    return combine([part(e, C) for e in cand])


def line_133(C, w):
    cand = candidates(C, w)
    if cand and not any(read(e) for e in cand):
        return "unknown"
    return None


base = {"sets": set(), "assigned_by_replaced": set(), "b": "b", "unedited": True, "moves_u": False}
# FC-01: the only edit setting w alone replaces a component that also assigns w'.
unread = {"sets": {"w"}, "assigned_by_replaced": {"w", "w2"}, "b": "b", "moves_u": False}
readable_ok = {"sets": {"w"}, "assigned_by_replaced": {"w"}, "b": "b", "moves_u": False}
readable_bad = {"sets": {"w"}, "assigned_by_replaced": {"w"}, "b": "b", "moves_u": True}

claims = [
    ("FC-01 case: line 133 makes the condition unknown", line_133([base, unread], "w") == "unknown"),
    ("FC-01 case: line 150 as it stood made it hold (the disagreement)", draft_150([base, unread], "w") == "holds"),
    ("FC-01 case: amended line 150 makes it unknown, as line 133 does", amended_150([base, unread], "w") == "unknown"),
    ("a read edit whose part holds, beside the unread one: holds", amended_150([base, unread, readable_ok], "w") == "holds"),
    ("a read edit whose part fails: fails", amended_150([base, unread, readable_bad], "w") == "fails"),
    ("no edit sets w alone: fails", amended_150([base], "w") == "fails"),
    ("a read edit without (1,b) in C: unknown", amended_150([readable_ok], "w") == "unknown"),
]
ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
