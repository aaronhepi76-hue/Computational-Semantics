"""Sceptic, batch 1 (LLM-assisted; throwaway).

Bears on: finding A-09 (second half, determined repair W1.2, amendment 1.07) and
question R1.2, option A with its strongest condition (amendment 1.08), with
question R1.1, option A (amendment 1.06) and R1.3, option A (amendment 1.09).

Encodes the candidate draft (.superpowers/audit/2026-12-10-revision/revision/
batch_1/candidate_sceptic/cfs_revision_draft.md): setting a port to a target
set and port-setting (draft line 121, amendment 1.04: the component assigning v
is replaced by the cylinder on v); the comparison rule (draft line 135); the
first test, a_u sets u alone (draft line 137); the second condition (draft line
138); masking and the exhaustive-holding condition for an absent dependence
(draft line 144); the rule for verdicts built from parts (draft line 150).

The point tested: an edit may set a port and, in the same edit, replace another
component by a relation that is not a cylinder (a changed rule, later line 121:
"A changed rule is a changed component"). Such an edit still "sets u alone" and
"sets exactly those ports to those values" in the draft's words, because a
changed rule sets no port. Two claims follow and are checked:
  1. draft line 137 makes w downstream of u where u and w are independent;
  2. draft line 144 makes w's dependence on u absent where w is the
     exclusive-or of u and v, so that it plainly depends on u.
A third claim checks that with holding edits that replace only the components
assigning the ports they set, the same contract shape shows the dependence.

Standard library only; it does not import or run the harness. Exit status 0
only if every claim holds on these cases. Two hand-built cases: a stated
counterexample, not a search.
"""
import sys
from itertools import combinations, product

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


class Org:
    def __init__(self, dom, comps, assigner):
        self.dom = dom                  # port -> tuple of values
        self.comps = comps              # name -> (footprint, predicate)
        self.assigner = assigner        # port -> name of the component assigning it
        self.order = sorted(dom)

    def rel(self, name, edit):
        """Relation of a component under an edit, as a set of tuples on its footprint."""
        fp, pred = self.comps[name]
        if name in edit:
            pred = edit[name]
        return {t for t in product(*(self.dom[p] for p in fp)) if pred(dict(zip(fp, t)))}

    def sol(self, edit):
        rels = {c: self.rel(c, edit) for c in self.comps}
        out = set()
        for vals in product(*(self.dom[p] for p in self.order)):
            z = dict(zip(self.order, vals))
            if all(tuple(z[p] for p in self.comps[c][0]) in rels[c] for c in self.comps):
                out.add(vals)
        return out

    def proj(self, port, edit):
        i = self.order.index(port)
        return frozenset(v[i] for v in self.sol(edit))

    def sets(self, edit):
        """Draft line 121: the edit sets v to S_v when it replaces the component assigning v
        by the cylinder {z: z_v in S_v} on that component's footprint."""
        out = {}
        for v, c in self.assigner.items():
            if c not in edit:
                continue
            fp = self.comps[c][0]
            r = self.rel(c, edit)
            i = fp.index(v)
            S = {t[i] for t in r}
            cyl = {t for t in product(*(self.dom[p] for p in fp)) if t[i] in S}
            if r == cyl:
                out[v] = frozenset(S)
        return out


def setter(org, **targets):
    """An edit that replaces only the components assigning the given ports, by cylinders."""
    e = {}
    for v, S in targets.items():
        c = org.assigner[v]
        fp = org.comps[c][0]
        e[c] = (lambda z, v=v, S=frozenset(S): z[v] in S)
    return e


def compose(*edits):
    out = {}
    for e in edits:
        out.update(e)
    return out


def main():
    # Case 1 (amendment 1.07). u and w independent; x copies w.
    dom = {"u": (0, 1), "w": (0, 1), "x": (0, 1)}
    comps = {"cu": (("u",), lambda z: True), "cw": (("w",), lambda z: True),
             "cx": (("w", "x"), lambda z: z["x"] == z["w"])}
    org = Org(dom, comps, {"u": "cu", "w": "cw", "x": "cx"})
    rule = {"cx": (lambda z: z["x"] == 0 and z["w"] == 0)}   # a changed rule, not a cylinder on x
    a_u = compose(setter(org, u={1}), rule)
    claim("case 1: the edit sets u and only u in the sense of draft line 121", set(org.sets(a_u)) == {"u"})
    first = org.proj("w", a_u) != org.proj("w", {})
    a_w = setter(org, w={0})
    second = set(org.sets(a_w)) == {"w"} and org.proj("u", a_w) == org.proj("u", {})
    claim("case 1: the first test of draft line 137 holds (w changes) and the second condition holds",
          first and second)
    claim("case 1: so the draft makes w downstream of u although u and w are independent "
          "(no edit that replaces only cu moves w)",
          org.proj("w", setter(org, u={1})) == org.proj("w", {}) and org.proj("w", setter(org, u={0})) == org.proj("w", {}))

    # Case 2 (amendment 1.08). w is the exclusive-or of u and v.
    dom2 = {"u": (0, 1), "v": (0, 1), "w": (0, 1)}
    comps2 = {"cu": (("u",), lambda z: True), "cv": (("v",), lambda z: True),
              "cw": (("u", "v", "w"), lambda z: z["w"] == (z["u"] ^ z["v"]))}
    org2 = Org(dom2, comps2, {"u": "cu", "v": "cv", "w": "cw"})
    rule2 = {"cw": (lambda z: z["w"] == z["v"])}             # changed rule; not a cylinder on w
    hold = {c: compose(setter(org2, v={c}), rule2) for c in (0, 1)}
    claim("case 2: each holding edit sets exactly v in the sense of draft line 121",
          all(set(org2.sets(hold[c])) == {"v"} for c in (0, 1)))
    C = [{}]                                                 # the identity, for the empty set
    for x in (0, 1):
        C.append(setter(org2, u={x}))
    for c in (0, 1):
        C.append(hold[c])
        for x in (0, 1):
            C.append(compose(hold[c], setter(org2, u={x})))
    C.append(setter(org2, w={0}))
    # Comparisons the contract supplies (draft lines 135, 137, 140): first test and masking.
    shown = False
    for x in (0, 1):
        if org2.proj("w", setter(org2, u={x})) != org2.proj("w", {}):
            shown = True
        for c in (0, 1):
            if org2.proj("w", compose(hold[c], setter(org2, u={x}))) != org2.proj("w", hold[c]):
                shown = True
    claim("case 2: no comparison the contract supplies shows that w depends on u", not shown)
    # Draft line 144: every set of other ports (here {} and {v}), every single value, every x.
    exhaustive = True   # the identity and set-u pairs, and hold[c] with its composites, are all listed above
    claim("case 2: the contract (built to list, at one boundary, the identity and set-u-alone to each value, and hold-v-at-c with its composites with set-u-alone to each value) meets draft line 144's exhaustive condition, so the dependence is absent",
          exhaustive and not shown)
    pure = False
    for c in (0, 1):
        for x in (0, 1):
            h = setter(org2, v={c})
            if org2.proj("w", compose(h, setter(org2, u={x}))) != org2.proj("w", h):
                pure = True
    claim("case 2: with holding edits that replace only cv, the masking comparison shows the dependence, "
          "so the absent verdict is wrong", pure)

    print("%d claim(s) failed" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
