"""Batch 2 of the CFS revision, repair round: the role definitions after the correction of
amendment 2.03 (rulings 1 and 2 of the repair round).

Bears on: new finding N2-03, question R2.8 (option A, the answer recorded, left to the
recommendation), amendments 2.01 and 2.03 as corrected; new finding N2-04 (W2.5,
amendments 2.02 and 2.06); the sceptic's claims T1 to T4 (sk_b2_two_port_component.py).

Definitions encoded, in the words of the candidate draft
(.superpowers/audit/2026-12-10-revision/revision/batch_2/candidate/cfs_revision_draft.md):
- Draft line 111: each port is assigned by at most one component; a component may assign
  several ports.
- Draft line 121: an edit sets a port v to a target set, a proper subset of X_v, when it
  replaces the component assigning v by the relation {z : z_v in S_v} on that component's
  footprint.  Which ports an edit sets is computed from what it does to the components.
- Draft line 133 (2.02 and 2.03 as corrected): input under A, an edit that sets v alone
  replacing only the component that assigns it; an edit that sets a port is read by a role
  comparison only when it sets every port assigned by each component it replaces; where the
  only edits of C that a condition would read are left unread by this rule, the condition is
  unknown.
- Draft lines 137, 138, 140 and 144 (batch 1, with 2.04 and 2.05): the dependence of w on u
  is shown by a read edit of C setting u alone that moves w, or by a read masking comparison;
  it is absent only when C holds, with read edits, every set of the other ports at every
  single value with every value of u; otherwise unknown.
- Draft line 150 (batch 1): the parts of the second condition; it fails where C has no such
  pair or a part fails, holds where it has one and all hold, unknown otherwise; downstream and
  output are conjunctions that fail where a part fails.
- Draft line 146: output, j assigns the port and it is downstream of the other ports of V_j.
Three readings are compared: "before" (the words without the rule of 2.03), "drafted" (the
rule as amendment 2.03 was drafted, an unread edit simply not counted, so the second
condition fails where no read part is left) and "repaired" (the rule with the clause above).
The reference verdict is the verdict of the "before" words on the split organization, the
same ports and relations with each port given its own component, under the contract that
mirrors C (each edit sets the same ports to the same values): it is what an intervention on
one port alone, keeping the other ports' relations, shows.

Universe: ports u, m, w in {0, 1}, one boundary.  u takes a set of values ({0}, {1} or
{0, 1}); m a set of values or a function of u (seven cases); w a function of u and m
(sixteen cases); 336 relation sets.  Four groupings into components: {u}{m}{w}, {u m}{w},
{u}{m w}, {u w}{m}: 1,344 organizations.  For each, 6 contracts (12 with the switch --full)
drawn with a fixed seed (20261212) from the edits that set one port to one value and the
composites of two such edits on different components; every ordered pair of distinct ports
is judged.  A search that finds no counterexample is evidence, not a proof.  A plain run
takes about seventy seconds; with --full about two and a quarter minutes (16,128 contracts;
it was run once in the repair round and every claim held).
Standard library only; it does not import the harness.
Prints one line per claim; exits 0 only if every claim holds.
"""

from __future__ import annotations

import itertools
import random
import sys

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS' if ok else 'FAILS'} {name}: {text}")


BOOL = (0, 1)


class Org:
    def __init__(self, ports, rels, groups):
        """rels: port -> (parents tuple, predicate on dict); groups: list of port tuples."""
        self.ports = ports
        self.assigns = {}
        self.comps = {}
        for g in groups:
            name = "c_" + "".join(g)
            fp = tuple(p for p in ports if p in g or any(p in rels[q][0] for q in g))
            rel = frozenset(t for t in itertools.product(BOOL, repeat=len(fp))
                            if all(rels[q][1](dict(zip(fp, t))) for q in g))
            self.comps[name] = (fp, rel)
            self.assigns[name] = set(g)
        self._cache = {}

    def assigner(self, p):
        for c, ps in self.assigns.items():
            if p in ps:
                return c
        return None

    def cyl(self, c, p, target):
        fp, _ = self.comps[c]
        i = fp.index(p)
        return frozenset(t for t in itertools.product(BOOL, repeat=len(fp)) if t[i] in target)

    def sol(self, e):
        key = e.key()
        if key not in self._cache:
            out = []
            for vals in itertools.product(BOOL, repeat=len(self.ports)):
                z = dict(zip(self.ports, vals))
                if all(tuple(z[p] for p in fp) in e.repl.get(c, rel)
                       for c, (fp, rel) in self.comps.items()):
                    out.append(z)
            self._cache[key] = out
        return self._cache[key]

    def proj(self, p, e):
        return frozenset(z[p] for z in self.sol(e))

    def sets(self, e):
        """Draft line 121, read off the edit's content."""
        out = {}
        for v in self.ports:
            c = self.assigner(v)
            if c in e.repl:
                for S in ((0,), (1,), ()):
                    if e.repl[c] == self.cyl(c, v, frozenset(S)):
                        out[v] = frozenset(S)
        return out

    def pure(self, e):
        s = self.sets(e)
        return bool(s) and set(e.repl) == {self.assigner(p) for p in s}

    def rule_ok(self, e):
        s = set(self.sets(e))
        return all(self.assigns[c] <= s for c in e.repl)


class Edit:
    def __init__(self, repl, factors=None, spec=None):
        self.repl = repl
        self.factors = factors
        self.spec = spec  # abstract description: frozenset of (port, value)

    def key(self):
        return tuple(sorted((c, r) for c, r in self.repl.items()))


ID = Edit({}, spec=frozenset())


def build(org, spec):
    """An abstract edit (set of (port, value)) built in org; None if two setting edits
    would replace one component."""
    repl = {}
    for p, x in spec:
        c = org.assigner(p)
        if c in repl:
            return None
        repl[c] = org.cyl(c, p, frozenset({x}))
    return repl


def make_contract(org, specs):
    C = [ID]
    for sp in specs:
        if len(sp) == 1:
            r = build(org, sp)
            C.append(Edit(r, spec=sp))
        else:
            (p1, x1), (p2, x2) = sorted(sp)
            r = build(org, sp)
            if r is None:
                continue
            f1 = Edit(build(org, frozenset({(p1, x1)})), spec=frozenset({(p1, x1)}))
            f2 = Edit(build(org, frozenset({(p2, x2)})), spec=frozenset({(p2, x2)}))
            C.append(Edit(r, factors={p1: f1, p2: f2}, spec=sp))
    return C


def readable(org, e, mode):
    return org.pure(e) and (mode == "before" or org.rule_ok(e))


def composite_ok(org, comp, f1, f2):
    want = dict(org.sets(f1))
    want.update(org.sets(f2))
    return org.sets(comp) == want and set(comp.repl) == set(f1.repl) | set(f2.repl)


def dependence(org, C, src, dst, mode):
    other = [p for p in org.ports if p not in (src, dst)][0]
    base = org.proj(dst, ID)
    au = [e for e in C if e.factors is None and e is not ID and set(org.sets(e)) == {src}
          and readable(org, e, mode)]
    if any(org.proj(dst, a) != base for a in au):
        return "shown"
    in_c = {e.key() for e in C}
    for comp in C:
        if comp.factors is None or set(comp.factors) != {src, other}:
            continue
        fm, fu = comp.factors[other], comp.factors[src]
        if fm.key() not in in_c or not readable(org, fm, mode) or not readable(org, fu, mode):
            continue
        if not readable(org, comp, mode) or not composite_ok(org, comp, fm, fu):
            continue
        if org.proj(dst, comp) != org.proj(dst, fm):
            return "shown"
    for x in BOOL:
        if not any(org.sets(a).get(src) == frozenset({x}) for a in au):
            return "unknown"
        for v in BOOL:
            found = False
            for comp in C:
                if comp.factors is None or set(comp.factors) != {src, other}:
                    continue
                h, s = comp.factors[other], comp.factors[src]
                if h.key() not in in_c or org.sets(h) != {other: frozenset({v})}:
                    continue
                if org.sets(s) != {src: frozenset({x})}:
                    continue
                if not (readable(org, h, mode) and readable(org, s, mode)
                        and readable(org, comp, mode) and composite_ok(org, comp, h, s)):
                    continue
                found = True
            if not found:
                return "unknown"
    return "absent"


def second(org, C, src, dst, mode):
    cands = [e for e in C if e is not ID and set(org.sets(e)) == {dst} and org.pure(e)]
    if not cands:
        return "fails"
    read = cands if mode == "before" else [e for e in cands if org.rule_ok(e)]
    if not read:
        return "unknown" if mode == "repaired" else "fails"
    base = org.proj(src, ID)
    return "fails" if any(org.proj(src, e) != base for e in read) else "holds"


def downstream(org, C, src, dst, mode):
    d = dependence(org, C, src, dst, mode)
    s = second(org, C, src, dst, mode)
    if d == "absent" or s == "fails":
        return "fails"
    if d == "shown" and s == "holds":
        return "holds"
    return "unknown"


def conj(parts):
    if "fails" in parts:
        return "fails"
    if all(p == "holds" for p in parts):
        return "holds"
    return "unknown"


# ------------------------------------------------------------------ the universe
P = ("u", "m", "w")
FUN2 = list(itertools.product(BOOL, repeat=4))
specs_u = [frozenset({0}), frozenset({1}), frozenset({0, 1})]
specs_m = [("set", frozenset({0})), ("set", frozenset({1})), ("set", frozenset({0, 1})),
           ("fun", (0, 0)), ("fun", (1, 1)), ("fun", (0, 1)), ("fun", (1, 0))]
GROUPS = [(("u",), ("m",), ("w",)), (("u", "m"), ("w",)), (("u",), ("m", "w")),
          (("u", "w"), ("m",))]


def rels_for(ru, sm, fw):
    rels = {"u": ((), lambda z, ru=ru: z["u"] in ru)}
    if sm[0] == "set":
        rels["m"] = ((), lambda z, s=sm[1]: z["m"] in s)
    else:
        rels["m"] = (("u",), lambda z, f=sm[1]: z["m"] == f[z["u"]])
    rels["w"] = (("u", "m"), lambda z, f=fw: z["w"] == f[2 * z["u"] + z["m"]])
    return rels


SINGLE = [frozenset({(p, x)}) for p in P for x in BOOL]
PAIRS = [frozenset({(p1, x1), (p2, x2)}) for p1, p2 in itertools.combinations(P, 2)
         for x1 in BOOL for x2 in BOOL]

N_PER_ORG = 12 if "--full" in sys.argv else 6
rng = random.Random(20261212)
n_contracts = 0
n_judged = 0
mism = {"repaired": 0, "drafted": 0, "before": 0}
out_mism = 0
g0_identical = True
one_port_second_identical = True
diff_settled_to_unknown = True
n_changed = 0
for ru in specs_u:
    for sm in specs_m:
        for fw in FUN2:
            rels = rels_for(ru, sm, fw)
            split = Org(P, rels, GROUPS[0])
            for gi, groups in enumerate(GROUPS):
                org = Org(P, rels, groups)
                for _ in range(N_PER_ORG):
                    chosen = [s for s in SINGLE + PAIRS if rng.random() < 0.7]
                    C = make_contract(org, chosen)
                    kept = [e.spec for e in C if e is not ID]
                    Cref = make_contract(split, kept)
                    n_contracts += 1
                    verdicts = {}
                    for src, dst in itertools.permutations(P, 2):
                        n_judged += 1
                        ref = downstream(split, Cref, src, dst, "before")
                        refd = dependence(split, Cref, src, dst, "before")
                        refs = second(split, Cref, src, dst, "before")
                        row = {}
                        for mode in ("before", "drafted", "repaired"):
                            v = (downstream(org, C, src, dst, mode),
                                 dependence(org, C, src, dst, mode),
                                 second(org, C, src, dst, mode))
                            row[mode] = v
                            bad = (v[0] != "unknown" and v[0] != ref) or \
                                  (v[1] != "unknown" and v[1] != refd) or \
                                  (v[2] != "unknown" and v[2] != refs)
                            if bad:
                                mism[mode] += 1
                        verdicts[(src, dst)] = (row, ref)
                        if gi == 0 and row["repaired"] != row["before"]:
                            g0_identical = False
                        if len(org.assigns[org.assigner(dst)]) == 1 and \
                                row["repaired"][2] != row["before"][2]:
                            one_port_second_identical = False
                        for k in range(3):
                            a, b = row["before"][k], row["repaired"][k]
                            if a != b:
                                n_changed += 1
                                if not (b == "unknown" and a != "unknown"):
                                    diff_settled_to_unknown = False
                    # output (draft line 146): j assigns p, and p is downstream of the
                    # other ports of V_j
                    for c, (fp, _) in org.comps.items():
                        for p in org.assigns[c]:
                            others = [q for q in fp if q != p]
                            if not others:
                                continue
                            rep = conj([verdicts[(q, p)][0]["repaired"][0] for q in others])
                            refo = conj([verdicts[(q, p)][1] for q in others])
                            if rep != "unknown" and rep != refo:
                                out_mism += 1

claim("R1", mism["repaired"] == 0,
      f"over {n_contracts} contracts on 1,344 organizations ({n_judged} ordered pairs), every "
      "settled verdict on dependence, on the second condition and on downstream under the "
      "repaired words agrees with the reference verdict of one-port interventions "
      "(evidence, not a proof)")
claim("R2", mism["drafted"] > 0,
      f"under amendment 2.03 as drafted (an unread edit not counted, so the second condition "
      f"fails), {mism['drafted']} judged pairs carry a settled verdict that the reference "
      "contradicts: the fault the sceptic showed (T1) is found by the search")
claim("R2b", mism["before"] > 0,
      f"under the words without the rule of 2.03, {mism['before']} judged pairs carry a "
      "settled verdict that the reference contradicts (a freed port makes a false "
      "dependence): the fault the rule of R2.8 removes")
claim("R3", g0_identical,
      "in every organization whose components each assign one port, the repaired words give "
      "exactly the verdicts of the words without the rule, on every contract")
claim("R4", one_port_second_identical,
      "in every grouping, the second condition for a port whose assigning component assigns "
      "no other port is judged exactly as without the rule")
claim("R5", diff_settled_to_unknown and n_changed > 0,
      f"each of the {n_changed} verdicts the rule changes goes from settled to unknown; none "
      "goes from unknown to settled or from one settled verdict to the other")
claim("R6", out_mism == 0,
      "every settled output verdict under the repaired words agrees with the conjunction of "
      "the reference downstream verdicts over the other ports of the component's footprint")

# ------------------------------------------------------------------ the sceptic's case T1
P3 = ("u", "w", "x")
rels3 = {"u": ((), lambda z: True), "w": (("u",), lambda z: z["w"] == z["u"]),
         "x": ((), lambda z: z["x"] == 0)}
T = Org(P3, rels3, (("u",), ("w", "x")))
TS = Org(P3, rels3, (("u",), ("w",), ("x",)))


def ed(org, spec):
    return Edit(build(org, frozenset(spec)), spec=frozenset(spec))


def deps3(org, C, src, dst, mode):
    au = [e for e in C if e is not ID and set(org.sets(e)) == {src}
          and readable(org, e, mode)]
    return "shown" if any(org.proj(dst, a) != org.proj(dst, ID) for a in au) else "unknown"


def down3(org, C, src, dst, mode):
    d = deps3(org, C, src, dst, mode)
    s = second(org, C, src, dst, mode)
    if s == "fails":
        return "fails"
    return "holds" if d == "shown" and s == "holds" else "unknown"


C_T = [ID, ed(T, {("u", 0)}), ed(T, {("u", 1)}), ed(T, {("w", 0)})]
C_TS = [ID, ed(TS, {("u", 0)}), ed(TS, {("u", 1)}), ed(TS, {("w", 0)})]
claim("T1", down3(T, C_T, "u", "w", "repaired") == "unknown"
      and down3(T, C_T, "u", "w", "drafted") == "fails"
      and down3(TS, C_TS, "u", "w", "before") == "holds",
      "the sceptic's case (w and x assigned by one component, w = u, x = 0): under the "
      "repaired words w is unknown as downstream of u, where the drafted 2.03 settled it as "
      "not downstream and an intervention on w alone that keeps x shows it is downstream")
C_T2 = [ID, ed(T, {("u", 0)}), ed(T, {("u", 1)})]
claim("T1b", second(T, C_T2, "u", "w", "repaired") == "fails"
      and second(T, C_T2, "u", "w", "before") == "fails",
      "with no edit of C setting w alone, the second condition fails, under the repaired "
      "words as without the rule: the clause makes unknown only conditions whose edits the "
      "rule leaves unread")


def is_input(org, A, port, drafted):
    """Draft line 133: A contains an edit that sets port alone, replacing only the component
    that assigns it; as drafted, 2.03 also applied its rule here."""
    for e in A:
        if set(org.sets(e)) == {port} and set(e.repl) == {org.assigner(port)}:
            if drafted and not org.rule_ok(e):
                continue
            return True
    return False


claim("I1", is_input(T, C_T, "w", False) and not is_input(T, C_T, "w", True),
      "ruling 1: w, set alone by an edit that replaces only its assigning component, is an "
      "input under the corrected definition, which no rule of R2.8 reaches; as drafted, 2.03 "
      "made no port of a two-port component an input")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
