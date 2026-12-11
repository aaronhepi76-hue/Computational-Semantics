"""Batch 2 of the CFS revision: the block witness of non-circular dependence, read with
batch 1's definition of setting a port.

Bears on: new finding N2-01 (carried item 3) and question R2.9 (options A, B and C);
Attack A (later line 727) and the restatement sentences at later lines 354 and 370.

Definitions encoded:
- The block witness, later line 354: some pair of the contract removes or replaces a
  nonempty block of the active set, preserves the other boundary conditions, does not
  itself set the queried port, and changes the answer profile.
- Setting a port, batch 1 (draft line 121): replacing the component assigning the port by
  a cylinder of a proper subset; deleting a component sets no port.
- R2.9 option A: the witnessing edit replaces no component that assigns a queried port
  (neither by setting, by deletion nor by a changed rule).
- R2.9 option B: the words as they stand under batch 1 (only setting is excluded).
- R2.9 option C: the witnessing edit replaces no component whose footprint holds a queried
  port.
The answer profile is the set of values the queried port takes under each pair (one
boundary). The candidate is read on its own organization (the identity transport), which
is all the block witness reads. Three hand-built cases; runs in well under a second.
Standard library only; it does not import the harness.
"""

from __future__ import annotations

import sys

from b2_orgcore import Edit, Org, set_edit

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS ' if ok else 'FAILS '} {name}: {text}")


def block_witness(org: Org, gamma, contract, queried: str, option: str) -> bool:
    base = org.proj(queried)
    for e in contract:
        block = set(e.repl) & set(gamma)
        if not block:
            continue
        if queried in e.sets:
            continue  # sets the queried port: excluded under every option
        if option == "A" and any(queried in org.assigns.get(c, set()) for c in e.repl):
            continue
        if option == "C" and any(queried in org.comps[c][0] for c in e.repl):
            continue
        if org.proj(queried, e) != base:
            return True
    return False


# Case P: "p because p".  One port q; component k fixes q to the answer 1 and assigns q.
P = Org({"q": (0, 1)}, {"k": (("q",), frozenset({(1,)}))}, {"k": {"q"}})
P_contract = [Edit("del_k", {"k": None}), set_edit(P, "set_q0", "k", "q", {0})]
# Case G: a genuine dependence.  x is fixed to 1 by kx; q copies x by kq.
G = Org({"x": (0, 1), "q": (0, 1)},
        {"kx": (("x",), frozenset({(1,)})), "kq": (("x", "q"), frozenset({(0, 0), (1, 1)}))},
        {"kx": {"x"}, "kq": {"q"}})
G_contract = [set_edit(G, "set_x0", "kx", "x", {0})]
# Case W: the same organization, with a contract whose only edits overwrite the answer's own
# component (delete the law, or set q): an answer that moves only when it is overwritten.
W_contract = [Edit("del_kq", {"kq": None}), set_edit(G, "set_q0", "kq", "q", {0})]

claim("B1", block_witness(P, ["k"], P_contract, "q", "B"),
      "under the words as batch 1 left them (option B), deleting the component that states "
      "'p because p' sets no port and frees the answer, so it is a block witness")
claim("B2", not block_witness(P, ["k"], P_contract, "q", "A")
      and not block_witness(P, ["k"], P_contract, "q", "C"),
      "under options A and C the same candidate has no block witness")
claim("B3", all(block_witness(G, ["kx", "kq"], G_contract, "q", o) for o in "ABC"),
      "a genuine dependence keeps its witness (setting the input x) under all three options")
claim("B4", block_witness(G, ["kx", "kq"], W_contract, "q", "B")
      and not block_witness(G, ["kx", "kq"], W_contract, "q", "A"),
      "an answer that moves only when its own component is deleted passes the block witness "
      "under option B and fails it under option A, as Attack A at later line 727 says it fails")

# Option C is stronger than A: a witness that replaces a component whose footprint holds q
# without assigning it.  Here kq assigns q and kr reads q (r copies q); replacing kr is
# excluded by C though it cannot move q's answer; the difference shows where q is read by
# a component that also constrains it.
H = Org({"x": (0, 1), "q": (0, 1)},
        {"kq": (("q",), frozenset({(0,), (1,)})),
         "kc": (("x", "q"), frozenset({(1, 1), (0, 0)})),
         "kx": (("x",), frozenset({(1,)}))},
        {"kq": {"q"}, "kx": {"x"}, "kc": set()})
H_contract = [Edit("del_kc", {"kc": None})]
claim("B5", block_witness(H, ["kq", "kc", "kx"], H_contract, "q", "A")
      and not block_witness(H, ["kq", "kc", "kx"], H_contract, "q", "C"),
      "deleting a constraint that ties q to x without assigning q is a witness under option A "
      "and not under option C, so option C rejects some genuine dependences that option A keeps")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
