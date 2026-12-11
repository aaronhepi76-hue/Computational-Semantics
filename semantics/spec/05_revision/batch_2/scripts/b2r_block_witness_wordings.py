"""Batch 2 of the CFS revision, repair round: the block witness of non-circular dependence
under three wordings, on six cases (ruling 5 (c)), and Derivation 10's closing claim
(ruling 5 (a)).

Bears on: new finding N2-01, question R2.9 (option A, the answer recorded, left to the
recommendation), amendment 2.19; finding B-12 and N2-01 for amendment 2.30 as corrected
(Derivation 10); Attack A (later line 727).

Definitions encoded, and nothing stricter:
- Draft line 121 (batch 1): an edit sets a port v when it replaces the component assigning v
  by the cylinder of a proper subset of X_v on that component's footprint; deleting a
  component sets no port; a changed rule that is not such a cylinder sets no port.
- Draft line 127: components may be active (Gamma), assembly background, or neither; the
  assembled candidate E|<Gamma> includes Gamma and both background sets, and nothing else.
- The block witness (draft line 354 and later line 354): some pair of C, at the one boundary,
  that removes or replaces a nonempty block of Gamma (it replaces at least one component of
  Gamma), under which the answer differs from the answer at the unedited pair, with the
  wording's exclusion:
    A  (amendment 2.19, option A of R2.9): it replaces no component assigning a port the
       query reads;
    N  (the narrower exception of ruling 5): it neither sets a port the query reads nor
       deletes the component that assigns it;
    O  (the owner's words at later line 354, read with draft line 121): it does not itself
       set the queried port.
- The query reads the named ports and collects the set of their values over the solutions of
  the assembled candidate (a reading with an operation, draft line 348).
The cases are the six of ruling 5 (c) and an answer that moves only when it is overwritten
(Attack A).  Each is one hand-sized organization; the table is exhaustive over the edits of
each stated contract and is evidence about these cases only.  The script draws no
conclusion about which wording is right.  Runs in well under a second.  Standard library
only; it does not import the harness.  Prints one line per claim; exits 0 only if every
claim holds.
"""

from __future__ import annotations

import itertools
import sys

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS' if ok else 'FAILS'} {name}: {text}")


class Case:
    def __init__(self, domains, comps, assigns, gamma, background, reads, contract):
        self.domains = domains          # port -> tuple of values
        self.comps = comps              # comp -> (footprint, predicate)
        self.assigns = assigns          # port -> comp
        self.gamma = set(gamma)
        self.background = set(background)
        self.reads = reads              # ports the query reads
        self.contract = contract        # name -> {comp: predicate or None (delete)}

    def assembled(self):
        return self.gamma | self.background

    def answer(self, repl):
        ps = list(self.domains)
        out = set()
        for vals in itertools.product(*(self.domains[p] for p in ps)):
            z = dict(zip(ps, vals))
            ok = True
            for c in self.assembled():
                fp, pred = self.comps[c]
                r = repl.get(c, pred) if c in repl else pred
                if r is None:
                    continue
                if not r(z):
                    ok = False
                    break
            if ok:
                out.add(tuple(z[p] for p in self.reads))
        return frozenset(out)

    def sets(self, repl):
        """Draft line 121: the ports the edit sets."""
        out = set()
        for v, c in self.assigns.items():
            if c not in repl or repl[c] is None:
                continue
            fp, _ = self.comps[c]
            X = self.domains[v]
            for r in range(len(X)):
                for S in itertools.combinations(X, r):
                    same = True
                    for vals in itertools.product(*(self.domains[p] for p in fp)):
                        z = dict(zip(fp, vals))
                        if bool(repl[c](z)) != (z[v] in S):
                            same = False
                            break
                    if same:
                        out.add(v)
        return out

    def witness(self, wording):
        base = self.answer({})
        for name, repl in self.contract.items():
            if not (set(repl) & self.gamma):
                continue
            read_assigners = {self.assigns[p] for p in self.reads}
            if wording == "A" and set(repl) & read_assigners:
                continue
            if wording == "N":
                if self.sets(repl) & set(self.reads):
                    continue
                if any(c in repl and repl[c] is None for c in read_assigners):
                    continue
            if wording == "O" and self.sets(repl) & set(self.reads):
                continue
            if self.answer(repl) != base:
                return True
        return False


B = (0, 1)

cases = {}
# 1. "p because p": the component that assigns q states the answer.
cases["'p because p'"] = Case(
    {"q": B}, {"cq": (("q",), lambda z: z["q"] == 1)}, {"q": "cq"},
    ["cq"], [], ("q",),
    {"overwrite": {"cq": lambda z: z["q"] == 0}, "delete": {"cq": None}})
# 2. Later line 370: the only substantive component restates the answer, and overwriting it
# would change the answer; here the overwrite is a changed rule q == y, which sets no port.
cases["later line 370"] = Case(
    {"q": B, "y": B},
    {"cy": (("y",), lambda z: z["y"] == 0), "cq": (("q", "y"), lambda z: z["q"] == 1)},
    {"y": "cy", "q": "cq"}, ["cq"], ["cy"], ("q",),
    {"overwrite_rule": {"cq": lambda z: z["q"] == z["y"]}})
# 3. An answer that moves only when its own component is deleted.
cases["moves only when deleted"] = Case(
    {"q": B, "x": B},
    {"cx": (("x",), lambda z: True), "cq": (("q", "x"), lambda z: z["q"] == 1)},
    {"x": "cx", "q": "cq"}, ["cq"], ["cx"], ("q",),
    {"x0": {"cx": lambda z: z["x"] == 0}, "x1": {"cx": lambda z: z["x"] == 1},
     "delete": {"cq": None}})
# 4. The one-law account q == x, its input component in assembly background, with a
# contract that holds an edit changing the law's rule.
one_law_contract = {"x1": {"cx": lambda z: z["x"] == 1},
                    "law_rule": {"law": lambda z: z["q"] == 1 - z["x"]}}
cases["one law, input in background"] = Case(
    {"x": B, "q": B},
    {"cx": (("x",), lambda z: z["x"] == 0), "law": (("x", "q"), lambda z: z["q"] == z["x"])},
    {"x": "cx", "q": "law"}, ["law"], ["cx"], ("q",), one_law_contract)
# 5. The same account with its input active.
cases["one law, input active"] = Case(
    {"x": B, "q": B},
    {"cx": (("x",), lambda z: z["x"] == 0), "law": (("x", "q"), lambda z: z["q"] == z["x"])},
    {"x": "cx", "q": "law"}, ["law", "cx"], [], ("q",), one_law_contract)
# 6. The bell beside the tide: a restating tide component beside a genuine bell dependence.
cases["bell beside the tide"] = Case(
    {"q": B, "x": B, "r": B},
    {"cq": (("q",), lambda z: z["q"] == 1), "cx": (("x",), lambda z: z["x"] == 0),
     "bell": (("x", "r"), lambda z: z["r"] == z["x"])},
    {"q": "cq", "x": "cx", "r": "bell"}, ["cq", "cx", "bell"], [], ("q",),
    {"x1": {"cx": lambda z: z["x"] == 1}, "bell_rule": {"bell": lambda z: z["r"] == 1 - z["x"]},
     "overwrite": {"cq": lambda z: z["q"] == 0}, "delete": {"cq": None}})

EXPECTED = {
    "'p because p'": ("fails", "fails", "passes"),
    "later line 370": ("fails", "passes", "passes"),
    "moves only when deleted": ("fails", "fails", "passes"),
    "one law, input in background": ("fails", "passes", "passes"),
    "one law, input active": ("passes", "passes", "passes"),
    "bell beside the tide": ("fails", "fails", "passes"),
}

for i, (name, case) in enumerate(cases.items(), start=1):
    got = tuple("passes" if case.witness(w) else "fails" for w in ("A", "N", "O"))
    claim(f"B{i}", got == EXPECTED[name],
          f"{name}: block witness under option A {got[0]}, under the narrower exception "
          f"{got[1]}, under the words of later line 354 with draft line 121 {got[2]}")

# Attack A: an answer that moves only when it is overwritten.
over = Case({"q": B}, {"cq": (("q",), lambda z: z["q"] == 1)}, {"q": "cq"}, ["cq"], [],
            ("q",), {"overwrite": {"cq": lambda z: z["q"] == 0}})
claim("B7", not over.witness("A") and not over.witness("N") and not over.witness("O"),
      "Attack A: an answer that moves only when it is overwritten (by a cylinder on the "
      "answer's port) has no block witness under any of the three wordings")

# Derivation 10, closing claim, on the reading amendment 2.30 states: S_1's query is the
# occupancy of the cells, assigned by a readout component of assembly background, and the
# persistence components (Gamma) assign the positions.  One thing on a line of three cells,
# one step: init assigns s0 and v (assembly background); persist assigns p1 = s0 + v (Gamma);
# readout assigns occ = p1 (assembly background).  The translation of a velocity edit after
# the first step is a change of the persistence component's rule (draft line 841); here,
# the rule p1 = s0 (velocity zero from that step on).
D10 = dict(
    domains={"s0": (0, 1, 2), "v": (0, 1), "p1": (0, 1, 2), "occ": (0, 1, 2)},
    comps={"init": (("s0", "v"), lambda z: z["s0"] == 0 and z["v"] == 1),
           "persist": (("s0", "v", "p1"), lambda z: z["p1"] == min(2, z["s0"] + z["v"])),
           "readout": (("p1", "occ"), lambda z: z["occ"] == z["p1"])},
    assigns={"s0": "init", "v": "init", "p1": "persist", "occ": "readout"},
    gamma=["persist"], background=["init", "readout"],
    contract={"velocity_rule": {"persist": lambda z: z["p1"] == z["s0"]}})
occ_case = Case(reads=("occ",), **D10)
pos_case = Case(reads=("p1",), **D10)
claim("B8", occ_case.witness("A") and not pos_case.witness("A"),
      "Derivation 10 under option A: with S_1's query reading the occupancy, assigned by a "
      "readout component of assembly background, the changed rule of a persistence component "
      "is a block witness; were the query to read the positions the persistence components "
      "assign, no block of Gamma would be one (the sceptic's W5)")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
