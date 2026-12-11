"""Batch 2 of the CFS revision, drafting step: the role definitions as amendments 2.01 to
2.06 leave them, against the words of the draft before this batch.

Bears on: new findings N2-02 (determined repair W2.4, amendments 2.04 and 2.05), N2-03
(question R2.8, option A, amendments 2.01 and 2.03) and N2-04 (determined repair W2.5,
amendments 2.02 and 2.06).

Definitions encoded, word for word as the candidate draft
(.superpowers/audit/2026-12-10-revision/revision/batch_2/candidate/cfs_revision_draft.md)
states them:
- Draft line 111 (amendment 2.01): each port is assigned by at most one component, which
  has it in its footprint; a component may assign several ports.
- Draft line 121 (batch 1): an edit sets a port v to a target set, a proper subset S_v of
  X_v, when it replaces the component assigning v by the relation {z : z_v in S_v} on that
  component's footprint.  Which ports an edit sets is computed from what it does to the
  components, not from a label.
- Draft line 133 (amendments 2.02 and 2.03): input; an edit that sets a port is read by a
  role only when it sets every port assigned by each component it replaces.
- Draft lines 135, 137, 140 and 144 (batch 1, with amendments 2.04 and 2.05): the
  dependence of w on u is shown by an edit in C setting u alone that moves w, or by the
  masking comparison; it is absent only when C holds every set of the other ports at every
  single value, with every value of u; otherwise unknown.  Each edit read replaces only the
  components that assign the ports it sets; each composite read sets exactly the ports its
  two edits set, to the same target sets, and replaces exactly the components they
  replace.
- Draft line 148 (amendment 2.06): the edit of the observation role is in C and replaces
  only the component reporting v.
"Draft words" below means the same definitions without amendments 2.01 to 2.06 (the
draft before this batch); "amended" means with them.

Universe of the search (claims S1 to S3): ports u, m, w, each in {0, 1}, one boundary.
Shape P1: components cu, cm, cw assigning u, m and w; cu and cm each one of {0}, {1},
{0,1}; cw the graph of one of the 16 functions w = f(u, m).  Shape P2: one component c_um
assigning u and m, with one of four relations, and cw as before.  208 organizations.  For
each, the full contract C* holds the identity, every edit setting one port to one value,
and the composites of an edit setting m with an edit setting u, built as unions; 40
contracts per organization are drawn with a fixed seed, each dropping some edits of C* and
adding faulty edits (a composite that also sets w, a composite that drops the setting of
u, an edit that sets u and deletes cw).  8,320 contracts.  A search that finds no
counterexample is evidence, not a proof.  Runs in a few seconds.  Standard library only;
it does not import the harness.
"""

from __future__ import annotations

import itertools
import random
import sys
from dataclasses import dataclass, field

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS ' if ok else 'FAILS '} {name}: {text}")


@dataclass
class Org:
    domains: dict
    comps: dict  # comp -> (footprint, frozenset of tuples)
    assigns: dict  # comp -> set of ports

    def assigner(self, port):
        for c, ps in self.assigns.items():
            if port in ps:
                return c
        return None

    def full(self, c):
        fp, _ = self.comps[c]
        return frozenset(itertools.product(*(self.domains[p] for p in fp)))

    def cyl(self, c, port, target):
        fp, _ = self.comps[c]
        i = fp.index(port)
        return frozenset(t for t in self.full(c) if t[i] in target)

    def sol(self, e):
        ps = list(self.domains)
        out = []
        for vals in itertools.product(*(self.domains[p] for p in ps)):
            z = dict(zip(ps, vals))
            ok = True
            for c, (fp, rel) in self.comps.items():
                r = e.repl.get(c, rel) if c in e.repl else rel
                if r is None:
                    continue  # deleted: full relation
                if tuple(z[p] for p in fp) not in r:
                    ok = False
                    break
            if ok:
                out.append(z)
        return out

    def proj(self, port, e):
        return frozenset(z[port] for z in self.sol(e))

    def sets(self, e):
        """Draft line 121: the ports an edit sets, with their target sets, read off its content."""
        out = {}
        for v, X in self.domains.items():
            c = self.assigner(v)
            if c is None or c not in e.repl or e.repl[c] is None:
                continue
            for r in range(len(X)):
                for S in itertools.combinations(X, r):
                    if e.repl[c] == self.cyl(c, v, frozenset(S)):
                        out[v] = frozenset(S)
        return out


@dataclass
class Edit:
    name: str
    repl: dict = field(default_factory=dict)
    factors: tuple | None = None


ID = Edit("1")


def readable(org, e, amended):
    """Draft lines 137/140/144: replaces only components assigning ports it sets;
    amended (2.03): sets every port assigned by each component it replaces."""
    s = set(org.sets(e))
    for c in e.repl:
        a = org.assigns.get(c, set())
        if not (a & s):
            return False
        if amended and not a <= s:
            return False
    return True


def composite_ok(org, comp, f1, f2, amended):
    if not amended:
        return True
    want = dict(org.sets(f1))
    want.update(org.sets(f2))
    return org.sets(comp) == want and set(comp.repl) == set(f1.repl) | set(f2.repl)


def dependence(org, C, amended):
    """Draft lines 137, 140 and 144: 'shown', 'absent' or 'unknown' for w on u."""
    names = {e.name for e in C}
    base = org.proj("w", ID)
    au = [e for e in C if e.factors is None and readable(org, e, amended)
          and set(org.sets(e)) == {"u"}]
    if any(org.proj("w", a) != base for a in au):
        return "shown"
    for comp in C:
        if comp.factors is None:
            continue
        fm, fu = comp.factors
        if fu.name not in {a.name for a in au} or fm.name not in names:
            continue
        sm = org.sets(fm)
        if not sm or "u" in sm or "w" in sm or not readable(org, fm, amended):
            continue
        if not readable(org, comp, amended) or not composite_ok(org, comp, fm, fu, amended):
            continue
        if org.proj("w", comp) != org.proj("w", fm):
            return "shown"
    # absence (draft line 144): every set of other ports ({} and {m}), every single value,
    # every value x of u.
    for x in org.domains["u"]:
        if not any(org.sets(a).get("u") == frozenset({x}) for a in au):
            return "unknown"
        for v in org.domains["m"]:
            found = False
            for comp in C:
                if comp.factors is None:
                    continue
                h, s = comp.factors
                if h.name not in names:
                    continue
                if org.sets(h) != {"m": frozenset({v})} or not readable(org, h, amended):
                    continue
                if set(org.sets(s)) != {"u"} or org.sets(s)["u"] != frozenset({x}):
                    continue
                if not readable(org, s, amended) or not readable(org, comp, amended):
                    continue
                if not composite_ok(org, comp, h, s, amended):
                    continue
                found = True
            if not found:
                return "unknown"
    return "absent"


def set_edit(org, name, port, x):
    c = org.assigner(port)
    return Edit(name, {c: org.cyl(c, port, frozenset({x}))})


def union(org, name, e1, e2):
    repl = {}
    for e in (e1, e2):
        for c, r in e.repl.items():
            repl[c] = r if c not in repl else (repl[c] & r)
    return Edit(name, repl, (e1, e2))


# ---------------------------------------------------------------- the search
BOOL = (0, 1)
funcs = list(itertools.product(BOOL, repeat=4))  # f(u,m) for (0,0),(0,1),(1,0),(1,1)


def graph(f):
    return frozenset((u, m, f[2 * u + m]) for u in BOOL for m in BOOL)


orgs = []
for ru in ({0}, {1}, {0, 1}):
    for rm in ({0}, {1}, {0, 1}):
        for f in funcs:
            orgs.append(("P1", Org({"u": BOOL, "m": BOOL, "w": BOOL},
                                   {"cu": (("u",), frozenset((x,) for x in ru)),
                                    "cm": (("m",), frozenset((x,) for x in rm)),
                                    "cw": (("u", "m", "w"), graph(f))},
                                   {"cu": {"u"}, "cm": {"m"}, "cw": {"w"}})))
for rum in (frozenset(itertools.product(BOOL, BOOL)), frozenset({(0, 0), (1, 1)}),
            frozenset({(1, 1)}), frozenset({(0, 1)})):
    for f in funcs:
        orgs.append(("P2", Org({"u": BOOL, "m": BOOL, "w": BOOL},
                               {"c_um": (("u", "m"), rum), "cw": (("u", "m", "w"), graph(f))},
                               {"c_um": {"u", "m"}, "cw": {"w"}})))


def full_contract(org):
    su = {x: set_edit(org, f"su{x}", "u", x) for x in BOOL}
    sm = {v: set_edit(org, f"sm{v}", "m", v) for v in BOOL}
    sw = {y: set_edit(org, f"sw{y}", "w", y) for y in BOOL}
    comps = {(v, x): union(org, f"c{v}{x}", sm[v], su[x]) for v in BOOL for x in BOOL}
    return su, sm, sw, comps


rng = random.Random(20261211)
mismatch_amended = 0
mismatch_draft = 0
agree_clean = True
n_contracts = 0
for shape, org in orgs:
    su, sm, sw, comps = full_contract(org)
    cstar = [ID, *su.values(), *sm.values(), *sw.values(), *comps.values()]
    truth = dependence(org, cstar, True)
    if shape == "P1" and dependence(org, cstar, False) != truth:
        agree_clean = False
    for _ in range(40):
        n_contracts += 1
        C = [ID]
        for e in [*su.values(), *sm.values(), *sw.values()]:
            if rng.random() < 0.8:
                C.append(e)
        for (v, x), good in comps.items():
            r = rng.random()
            if r < 0.4:
                C.append(good)
            elif r < 0.6:
                bad = Edit(f"bw{v}{x}", dict(good.repl), (sm[v], su[x]))
                bad.repl["cw"] = org.cyl("cw", "w", frozenset({0}))
                C.append(bad)
            elif r < 0.8:
                C.append(Edit(f"bd{v}{x}", dict(sm[v].repl), (sm[v], su[x])))
        if rng.random() < 0.3:
            x = rng.choice(BOOL)
            e = Edit(f"sud{x}", dict(su[x].repl))
            e.repl["cw"] = None
            C.append(e)
        a = dependence(org, C, True)
        d = dependence(org, C, False)
        if a != "unknown" and a != truth:
            mismatch_amended += 1
        if d != "unknown" and d != truth:
            mismatch_draft += 1

claim("S1", mismatch_amended == 0,
      f"over {n_contracts} contracts on {len(orgs)} organizations, every settled verdict on "
      "the dependence of w on u under the amended words agrees with the verdict on the full "
      "contract of well-formed edits (evidence, not a proof)")
claim("S2", mismatch_draft > 0,
      f"under the draft's words before this batch, {mismatch_draft} of those contracts give a "
      "settled verdict that the full contract contradicts, so the search can find the faults "
      "the amendments remove")
claim("S3", agree_clean,
      "on the full contract of well-formed edits of every organization of shape P1 (one "
      "port to a component), the amended and the earlier words give the same verdict: the "
      "amendments remove only verdicts reached through faulty edits")

# ---------------------------------------------------------------- hand cases
# K1: w constant (w = 0), m free, u free; the only masking composite also sets w.
K = Org({"u": BOOL, "m": BOOL, "w": BOOL},
        {"cu": (("u",), frozenset({(0,), (1,)})), "cm": (("m",), frozenset({(0,), (1,)})),
         "cw": (("u", "m", "w"), graph((0, 0, 0, 0)))},
        {"cu": {"u"}, "cm": {"m"}, "cw": {"w"}})
su1 = set_edit(K, "su1", "u", 1)
sm0 = set_edit(K, "sm0", "m", 0)
bad = Edit("c_bad", {**su1.repl, **sm0.repl, "cw": K.cyl("cw", "w", frozenset({1}))}, (sm0, su1))
C_K1 = [ID, su1, sm0, bad]
claim("K1", dependence(K, C_K1, False) == "shown" and dependence(K, C_K1, True) == "unknown",
      "a composite that also sets w makes a constant w depend on u, settled, on the earlier "
      "words; under amendment 2.04 the composite is not read and the verdict is unknown")

# K2: w = u XOR m; composites that drop the setting of u.
X = Org({"u": BOOL, "m": BOOL, "w": BOOL},
        {"cu": (("u",), frozenset({(0,)})), "cm": (("m",), frozenset({(0,), (1,)})),
         "cw": (("u", "m", "w"), graph((0, 1, 1, 0)))},
        {"cu": {"u"}, "cm": {"m"}, "cw": {"w"}})
su = {x: set_edit(X, f"su{x}", "u", x) for x in BOOL}
sm = {v: set_edit(X, f"sm{v}", "m", v) for v in BOOL}
drops = [Edit(f"d{v}{x}", dict(sm[v].repl), (sm[v], su[x])) for v in BOOL for x in BOOL]
C_K2 = [ID, *su.values(), *sm.values(), *drops]
goods = [union(X, f"g{v}{x}", sm[v], su[x]) for v in BOOL for x in BOOL]
claim("K2", dependence(X, C_K2, False) == "absent" and dependence(X, C_K2, True) == "unknown"
      and dependence(X, [ID, *su.values(), *sm.values(), *goods], True) == "shown",
      "composites that drop the setting of u make the real dependence of w = u XOR m absent, "
      "settled, on the earlier words; under amendment 2.05 they are not read (unknown), and "
      "with union composites the dependence is shown")

# A1: one component assigns u and m (both 1), w copies m; setting u alone frees m.
Y = Org({"u": BOOL, "m": BOOL, "w": BOOL},
        {"c_um": (("u", "m"), frozenset({(1, 1)})),
         "cw": (("u", "m", "w"), graph((0, 1, 0, 1)))},
        {"c_um": {"u", "m"}, "cw": {"w"}})
yu0 = set_edit(Y, "su0", "u", 0)
claim("A1", dependence(Y, [ID, yu0], False) == "shown"
      and dependence(Y, [ID, yu0], True) == "unknown",
      "where one component assigns u and m and w copies m, setting u alone frees m and makes "
      "w depend on u, settled, on the earlier words; under amendment 2.03 the edit is not "
      "read and the verdict is unknown")
claim("A2", Y.sets(Edit("both", {"c_um": frozenset({(0, 0)})})) == {},
      "on draft line 121 as batch 1 left it, an edit that replaces c_um by a relation fixing "
      "both u and m sets neither port, so under amendment 2.03 no role reads any edit that "
      "replaces c_um and every role that needs one is unknown (section 9, point 1)")


def is_input(org, A, port, amended):
    """Draft line 133: A contains an edit that sets port alone, replacing only the
    component that assigns it (2.02); read only if it sets every port that component
    assigns (2.03)."""
    for e in A:
        s = org.sets(e)
        if set(s) != {port}:
            continue
        if amended:
            if set(e.repl) != {org.assigner(port)} or not readable(org, e, True):
                continue
        else:
            if org.assigner(port) not in e.repl:
                continue
        return True
    return False


sud = Edit("sud1", {**su1.repl, "cw": None})
claim("I1", is_input(K, [ID, sud], "u", False) and not is_input(K, [ID, sud], "u", True)
      and is_input(K, [ID, su1], "u", True),
      "an edit that sets u alone and also deletes cw makes u an input on the earlier words "
      "and not under amendment 2.02; an edit replacing only cu still does")


def observation_edit_part(org, C, A, v, u, reporter, amended):
    """Draft line 148: the edit part of the observation role.  Amended (2.06): an edit in C
    replacing only the reporting component, altering its relation, with u's values as at
    the unedited pair.  Earlier words: an edit in A altering the reporting relation
    without altering u."""
    pool = C if amended else A
    for e in pool:
        if reporter not in e.repl or e.repl[reporter] == org.comps[reporter][1]:
            continue
        if amended and set(e.repl) != {reporter}:
            continue
        if org.proj(u, e) == org.proj(u, ID):
            return True
    return False


# O: u free, v reports u (v = u), plus a component cz on a port z that the bad edit deletes.
O = Org({"u": BOOL, "v": BOOL, "z": BOOL},
        {"cu": (("u",), frozenset({(0,), (1,)})), "cv": (("u", "v"), frozenset({(0, 0), (1, 1)})),
         "cz": (("z",), frozenset({(0,)}))},
        {"cu": {"u"}, "cv": {"v"}, "cz": {"z"}})
recal = Edit("recal", {"cv": frozenset({(0, 1), (1, 0)})})
recal_and_z = Edit("recal_z", {"cv": frozenset({(0, 1), (1, 0)}), "cz": None})
claim("O1", observation_edit_part(O, [ID], [ID, recal], "v", "u", "cv", False)
      and not observation_edit_part(O, [ID], [ID, recal], "v", "u", "cv", True),
      "an edit held in A but not in C supplies the observation's edit part on the earlier "
      "words and not under amendment 2.06")
claim("O2", observation_edit_part(O, [ID, recal_and_z], [ID, recal_and_z], "v", "u", "cv", False)
      and not observation_edit_part(O, [ID, recal_and_z], [], "v", "u", "cv", True)
      and observation_edit_part(O, [ID, recal], [], "v", "u", "cv", True),
      "an edit that changes the reading and deletes another component supplies the part on "
      "the earlier words, not under amendment 2.06; an edit changing only the reading does")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
