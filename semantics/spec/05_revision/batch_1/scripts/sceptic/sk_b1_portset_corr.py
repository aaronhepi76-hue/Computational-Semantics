"""Sceptic, batch 1 (LLM-assisted; throwaway).

Bears on: finding A-13 (determined repair W1.3, amendments 1.04 and 1.10).

Encodes the candidate draft (.superpowers/audit/2026-12-10-revision/revision/
batch_1/candidate_sceptic/cfs_revision_draft.md): setting a port to a target set
and port-setting edits (draft line 121); a deleted component imposes the full
relation (draft line 121, unchanged from later line 123); the block witness of
non-circular dependence, which "does not itself set the queried port" (draft
line 354, unchanged from later line 354); the definition of a correspondence
and the sentence that inverses are again correspondences (draft line 158); the
kind relation (later lines 160 to 170, unchanged).

Claims checked:
  A. Under draft line 121 the deletion of the component assigning a port is a
     port-setting edit, with the whole value domain as target set; so a deletion
     of the component that assigns the queried port cannot be a block witness of
     draft line 354, and a candidate whose only witness is that deletion fails
     non-circular dependence under the draft and passes on the reading on which a
     deletion sets no port.
  B. A map that meets every condition draft line 158 states can have an inverse
     that is not a correspondence: the identity clause runs one way only, and the
     action on edits need not be one-to-one. The relation "of one kind across"
     is then not symmetric on that pair of contracts.

Standard library only; it does not import or run the harness. Exit status 0
only if every claim holds. Hand-built cases: stated counterexamples, not a search.
"""
import sys
from itertools import product

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


def part_a():
    dom = {"x": (0, 1), "y": (0, 1)}
    fp_k = ("x", "y")
    base_k = {(x, y) for x, y in product((0, 1), repeat=2) if y == x}
    full = set(product((0, 1), repeat=2))
    deleted_k = full                                   # draft line 121: deletion imposes the full relation
    S = {t[1] for t in deleted_k}
    cyl = {t for t in full if t[1] in S}
    is_setting = deleted_k == cyl
    claim("A: deleting k (which assigns y) replaces it by the cylinder on y with target set X_y, "
          "so it sets y in the sense of draft line 121", is_setting and S == set(dom["y"]))
    # E: c_x fixes x = 0 (assembly background), k: y = x is the one active commitment; the query reads y.
    def answers(rel_k):
        return {y for x, y in product((0, 1), repeat=2) if x == 0 and (x, y) in rel_k}
    changes = answers(deleted_k) != answers(base_k)
    claim("A: under the deletion the queried answer ceases to be determined (it was {0}, it becomes {0,1})",
          changes and answers(base_k) == {0})
    witness_draft = changes and not is_setting
    witness_other = changes
    claim("A: with C = {(1,b0), (delete k, b0)}, the draft finds no block witness (the only one sets the "
          "queried port), while the reading on which a deletion sets no port finds one",
          (not witness_draft) and witness_other)


def part_b():
    # Contracts as lists of (edit, boundary). Edits of C: identity '1' and e, with e;e = e, e;1 = 1;e = e.
    C = [("1", "b0"), ("e", "b1")]
    C2 = [("1", "c0"), ("1", "c1")]
    comp = {("1", "1"): "1", ("1", "e"): "e", ("e", "1"): "e", ("e", "e"): "e"}
    comp2 = {("1", "1"): "1"}
    portset = {"1": False, "e": False}                 # e replaces a component k2 by its own relation, not a cylinder
    portset2 = {"1": False}
    aA = {"1": "1", "e": "1"}
    aB = {"b0": "c0", "b1": "c1"}
    alpha = {p: (aA[p[0]], aB[p[1]]) for p in C}
    one_one_onto = sorted(alpha.values()) == sorted(C2) and len(set(alpha.values())) == len(C)
    ident = aA["1"] == "1"
    edits = {e for e, _ in C}
    compo = all(((a, b) in comp) == ((aA[a], aA[b]) in comp2) and
                ((a, b) not in comp or aA[comp[(a, b)]] == comp2[(aA[a], aA[b])])
                for a in edits for b in edits)
    ps = all(portset[a] == portset2[aA[a]] for a in edits)
    claim("B: alpha from C={(1,b0),(e,b1)} onto C'={(1,c0),(1,c1)} meets every condition of draft line 158",
          one_one_onto and ident and compo and ps)
    inv = {v: k for k, v in alpha.items()}
    inv_edit_images = {}
    for (e2, b2), (e, b) in inv.items():
        inv_edit_images.setdefault(e2, set()).add(e)
    claim("B: its inverse does not act on edits by a map (the identity edit of C' goes to both 1 and e), "
          "and it sends the identity edit to a non-identity edit",
          inv_edit_images["1"] == {"1", "e"})
    # One kind across alpha: components j (on C) and j2 (on C'), one port each with the same relation r,
    # j not replaced by e (Repl(e) = {k2}), j2 replaced by nothing: clauses 1 to 5 hold with identity f and g.
    r = {0}
    L_j = {("1", "b0"): r, ("e", "b1"): r}
    L_j2 = {("1", "c0"): r, ("1", "c1"): r}
    repl_j = {"1": False, "e": False}
    sig = all(L_j[p] == L_j2[alpha[p]] for p in C)
    rep = all(repl_j[p[0]] == False for p in C)
    claim("B: j and j2 are of one kind across alpha (clauses 1 to 5 of later lines 162 to 168)", sig and rep)
    # A correspondence from C' to C must send the identity edit to the identity edit, so it sends both
    # pairs of C' to pairs of C whose edit is 1; C has one such pair, so no map from C' onto C is one-to-one.
    claim("B: no correspondence of C' onto C exists, so j2 is not of one kind with j across any "
          "correspondence: the relation is not symmetric on this pair of contracts",
          sum(1 for e, _ in C if e == "1") < len(C2))


def main():
    part_a()
    part_b()
    print("%d claim(s) failed" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
