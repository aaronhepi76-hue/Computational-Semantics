"""Batch 1, second correction of the role definitions (LLM-assisted; throwaway).

Bears on: finding A-09; question R1.2, option A (the masker, amendment 1.08 as
corrected and the new amendment 1.42 to later line 142); the new question R1.6
(the edit of the second downstream condition, new amendment 1.41 to later line
140, and amendment 1.09 as corrected); question R1.3, option A (unchanged rule
for roles built from parts).

Encodes the words of the corrected draft
(.superpowers/audit/2026-12-10-revision/revision/batch_1/candidate_round2/cfs_revision_draft.md):
  draft line 121  setting a port: its assigning component is replaced by the
                  cylinder on that port with a proper target set;
  draft line 135  both pairs of a comparison must be in C;
  draft line 137  first condition: a_u in C sets u alone and replaces only the
                  components that assign the ports it sets;
  draft line 138  second condition: an edit in C that sets w alone and replaces
                  only the components that assign the ports it sets (R1.6 option A);
  draft line 140  masking: a_u sets u alone; a_m sets the masking port u' and
                  possibly other ports, but neither u nor w; a_u, a_m and the
                  composite each replace only the components that assign the
                  ports they set; the composite and a_m are in C;
  draft line 144  the exhaustive-holding condition for an absent dependence;
  draft line 150  parts of the second condition and the rule for roles built
                  from parts (three values).
Every pure edit a contract lists sets each of its ports to one value, and a
composite is read as replacing what its two edits replace (later edit wins).
One boundary; the boundary masker is therefore not exercised.

For comparison it also encodes the words of the draft before this correction
("candidate": the masker need only set some port other than u and w without
setting u; the second condition's edit need only set w without setting u) and
option B of R1.6 (the second condition's edit is pure and sets w without
setting u).

Claims (one line each; exit 0 only if every claim holds):
  M   the masker case of sk_b1r_masker_recheck.py (claims M1 to M4) no longer
      gives downstream, and the verdict the corrected words give;
  G   the case of b1r_roles_setting.py claim G: with a pure edit setting w alone
      in the contract the verdict is downstream; without one it is not downstream;
  U   a pure edit that sets w together with a port upstream of u: option A
      against option B;
  O   a contract whose only edit that sets w also sets another port;
  AB  option A against option B on the full pure contract over the universe below;
  I   inertness, exhaustive: adding to a contract a pair whose edit is not pure
      changes no verdict on dependence (shown, absent, unknown) or downstream,
      under the corrected words; the same search under the candidate words finds
      changes (a control that the search can see the fault).

Universe of the exhaustive search: three ports, each two-valued; one boundary;
each port has one assigning component, which is either free (the full relation
on that port) or a function of a subset of the other two ports (every function:
2 of none, 4 of each single port, 16 of both), so 27 choices a port and 27^3 =
19683 organizations. Base contracts: F, every pure edit that sets any set of
ports to single values (27 edits, identity included); F1, the identity and the
six edits that set one port; F2, F without the six edits that set one port.
Edits that are not pure: each edit of F with one further component, not among
those it replaces, replaced by the full relation, the empty relation, its own
baseline relation, any non-constant function of the other ports of its
footprint, or a proper cylinder on another port of its footprint. Ordered pairs
(u, w): all six. Finite search: evidence, not a proof.

Standard library only; it does not import or run the harness.
"""
import sys
from itertools import combinations, product
from multiprocessing import Pool

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


# ---------------------------------------------------------------------------
# Organizations on n two-valued ports; a valuation is an integer whose bit i is
# the value of port i; a relation is a bit mask over the 2^n valuations.


class Org:
    def __init__(self, n, comps):
        """comps[i] = (footprint tuple including i, relation mask); component i assigns port i."""
        self.n = n
        self.N = 1 << n
        self.ALL = (1 << self.N) - 1
        self.comps = comps
        self.cache = {}
        self._cyl = {}
        self._sets = {}
        self._proj = {}
        for p in range(n):
            for S in ((), (0,), (1,), (0, 1)):
                m = 0
                for z in range(self.N):
                    if ((z >> p) & 1) in S:
                        m |= 1 << z
                self._cyl[(p, S)] = m
        self._setmask = {}
        for p in range(n):
            for S in ((), (0,), (1,)):
                self._setmask[(p, self._cyl[(p, S)])] = S

    def cyl(self, p, S):
        return self._cyl[(p, tuple(sorted(S)))]

    def sol(self, edit):
        r = self.cache.get(edit)
        if r is None:
            d = dict(edit)
            r = self.ALL
            for i in range(self.n):
                r &= d.get(i, self.comps[i][1])
            self.cache[edit] = r
        return r

    def proj(self, p, edit):
        key = (p, edit)
        r = self._proj.get(key)
        if r is None:
            m = self.sol(edit)
            r = 0
            if m & self.ALL & ~self._cyl[(p, (1,))]:
                r |= 1
            if m & self._cyl[(p, (1,))]:
                r |= 2
            self._proj[key] = r
        return r

    def sets(self, edit):
        """Draft line 121: port i is set to S when component i is replaced by the
        cylinder on i with S a proper subset of {0, 1}."""
        r = self._sets.get(edit)
        if r is None:
            r = {}
            for c, m in edit:
                S = self._setmask.get((c, m))
                if S is not None:
                    r[c] = S
            self._sets[edit] = r
        return r

    def pure(self, edit):
        """Replaces only the components that assign the ports it sets."""
        s = self.sets(edit)
        return all(c in s for c, _ in edit)

    def setter(self, targets):
        return frozenset((p, self.cyl(p, (v,))) for p, v in targets.items())


ID = frozenset()


def compose(*edits):
    d = {}
    for e in edits:
        d.update(dict(e))
    return frozenset(d.items())


def and3(*vals):
    if any(v is False for v in vals):
        return False
    if all(v is True for v in vals):
        return True
    return None


def dependence(org, C, u, w, wording):
    """'shown', 'absent' or 'unknown'. wording: 'corrected' or 'candidate'."""
    pw = lambda e: org.proj(w, e)
    first_kind = lambda a: set(org.sets(a)) == {u} and org.pure(a)
    # first condition (draft line 137): both (a_u, b) and (1, b) in C
    if ID in C:
        for a in C:
            if first_kind(a) and pw(a) != pw(ID):
                return "shown"
    # masking (draft line 140)
    us = [frozenset([(u, org.cyl(u, S))]) for S in ((), (0,), (1,))]  # every edit that sets u alone, purely
    for am in C:
        s = set(org.sets(am))
        if wording == "corrected":
            ok = bool(s) and u not in s and w not in s and org.pure(am)
        else:  # candidate: sets the masking port u' without setting u (purity not required)
            ok = bool(s - {u, w}) and u not in s
        if not ok:
            continue
        for au in us:
            comp = compose(am, au)
            if comp not in C:
                continue
            if wording == "corrected" and not org.pure(comp):
                continue
            if pw(comp) != pw(am):
                return "shown"
    # exhaustive holding (draft line 144): pure holdings only, in both wordings
    others = [p for p in range(org.n) if p not in (u, w)]
    for k in range(len(others) + 1):
        for S in combinations(others, k):
            for vals in product((0, 1), repeat=k):
                H = org.setter(dict(zip(S, vals))) if S else ID
                for x in (0, 1):
                    if H not in C or compose(H, org.setter({u: x})) not in C:
                        return "unknown"
    return "absent"


def second(org, C, u, w, option):
    """Second condition with the parts of draft line 150. option: 'A' (corrected words:
    sets w alone, pure), 'B' (pure, sets w without setting u), 'candidate' (sets w
    without setting u)."""
    parts = []
    for a in C:
        s = set(org.sets(a))
        if option == "A":
            ok = s == {w} and org.pure(a)
        elif option == "B":
            ok = w in s and u not in s and org.pure(a)
        else:
            ok = w in s and u not in s
        if ok:
            parts.append(org.proj(u, a) == org.proj(u, ID) if ID in C else None)
    if not parts:
        return False
    return and3(*parts)


DEP3 = {"shown": True, "absent": False, "unknown": None}


def downstream(org, C, u, w, wording="corrected", option=None):
    if option is None:
        option = "A" if wording == "corrected" else "candidate"
    d = dependence(org, C, u, w, wording)
    return d, and3(DEP3[d], second(org, C, u, w, option))


# ---------------------------------------------------------------------------
# helpers for building organizations by footprint and function


def functional(n, p, parents, f):
    """Component assigning p as f(values of parents); f maps a tuple to 0/1."""
    m = 0
    for z in range(1 << n):
        if ((z >> p) & 1) == f(tuple((z >> q) & 1 for q in parents)):
            m |= 1 << z
    return (tuple(parents) + (p,), m)


def free(n, p):
    return ((p,), (1 << (1 << n)) - 1)


def rule(org, c, parents, f):
    return (c, functional(org.n, c, parents, f)[1])


# ---------------------------------------------------------------------------


def part_m():
    # ports: u=0, u'=1, w=2; w = 0 (independent of u); the masker sets u' and changes w's rule to w = u
    n = 3
    u, up, w = 0, 1, 2
    org = Org(n, [free(n, u), free(n, up), functional(n, w, (u,), lambda t: 0)])
    a_u = org.setter({u: 1})
    a_m = compose(org.setter({up: 0}), frozenset([rule(org, w, (u,), lambda t: t[0])]))
    s_w = org.setter({w: 0})
    C = {ID, a_u, a_m, compose(a_m, a_u), s_w}
    dc, downc = downstream(org, C, u, w, "candidate")
    claim("M: candidate words: the masker that sets u' and changes w's rule shows the dependence and w is "
          "downstream of u, settled (claims M1 to M4 reproduced)", dc == "shown" and downc is True)
    d, down = downstream(org, C, u, w)
    claim("M: corrected words (draft line 140): that masker is not pure, so it supplies no comparison; the "
          "dependence is unknown and so is downstream (not settled true)", d == "unknown" and down is None)
    Cx = set(C)
    for v in (0, 1):
        Cx.add(org.setter({up: v}))
        for x in (0, 1):
            Cx.add(compose(org.setter({up: v}), org.setter({u: x})))
    Cx.add(org.setter({u: 0}))
    d2, down2 = downstream(org, Cx, u, w)
    claim("M: with the pure holdings of u' added, the dependence is absent and w is not downstream of u, "
          "settled, although the impure masker is still in the contract", d2 == "absent" and down2 is False)


def part_g():
    # u=0 free; w=1 copies u; x=2 copies u; the edit sets w and changes x's rule to x = 0 (it moves u)
    n = 3
    u, w, x = 0, 1, 2
    org = Org(n, [free(n, u), functional(n, w, (u,), lambda t: t[0]), functional(n, x, (u,), lambda t: t[0])])
    a_w = compose(org.setter({w: 0}), frozenset([(x, org.cyl(x, (0,)) & org.cyl(u, (0,)))]))
    C = {ID, org.setter({u: 0}), org.setter({u: 1}), a_w}
    claim("G: the edit of claim G sets w and changes the rule of x's component, so it is not pure and is no "
          "part of the second condition", set(org.sets(a_w)) == {w} and not org.pure(a_w))
    Cp = set(C) | {org.setter({w: 0})}
    d, down = downstream(org, Cp, u, w)
    _, downc = downstream(org, Cp, u, w, "candidate")
    claim("G: with a pure edit setting w alone in the contract, the corrected words make w downstream of u, "
          "settled (the decided verdict); the candidate words made it not downstream",
          d == "shown" and down is True and downc is False)
    d0, down0 = downstream(org, C, u, w)
    claim("G: on claim G's own contract, whose only edit that sets w is that impure edit, the second condition "
          "has no part, so w is not downstream of u, settled (a consequence for the owner)",
          d0 == "shown" and down0 is False)


def part_u():
    # x=2 free; u=0 copies x; w=1 copies u. A pure edit sets w together with x (upstream of u).
    n = 3
    u, w, x = 0, 1, 2
    org = Org(n, [functional(n, u, (x,), lambda t: t[0]), functional(n, w, (u,), lambda t: t[0]), free(n, x)])
    e_wx = org.setter({w: 0, x: 0})
    C = {ID, org.setter({u: 0}), org.setter({u: 1}), org.setter({w: 0}), e_wx}
    a = downstream(org, C, u, w, option="A")
    b = downstream(org, C, u, w, option="B")
    claim("U: a pure edit that sets w with x, upstream of u, moves u; under option A it is no part, and with a "
          "pure edit setting w alone w is downstream of u, settled", org.proj(u, e_wx) != org.proj(u, ID) and a == ("shown", True))
    claim("U: under option B the same contract makes the genuinely downstream w not downstream, settled "
          "(why B is not drafted)", b == ("shown", False))
    C2 = C - {org.setter({w: 0})}
    claim("U: without the edit setting w alone, option A gives not downstream (no part) and option B gives not "
          "downstream (the part moves u)",
          downstream(org, C2, u, w, option="A")[1] is False and downstream(org, C2, u, w, option="B")[1] is False)


def part_o():
    # u=0 free; w=1 copies u; x=2 free and independent. The only edit that sets w also sets x.
    n = 3
    u, w, x = 0, 1, 2
    org = Org(n, [free(n, u), functional(n, w, (u,), lambda t: t[0]), free(n, x)])
    C = {ID, org.setter({u: 0}), org.setter({u: 1}), org.setter({w: 0, x: 0})}
    a = downstream(org, C, u, w, option="A")
    b = downstream(org, C, u, w, option="B")
    claim("O: a contract whose only edit that sets w also sets x (independent of u): option A gives not "
          "downstream, settled, for a genuinely downstream w (a consequence for the owner); option B gives downstream",
          a == ("shown", False) and b == ("shown", True))


# ---------------------------------------------------------------------------
# exhaustive universe


def port_options(n, p):
    others = [q for q in range(n) if q != p]
    opts = [free(n, p)]
    for k in range(3):
        for parents in combinations(others, k):
            for table in product((0, 1), repeat=1 << k):
                idx = lambda t: sum(b << i for i, b in enumerate(t))
                opts.append(functional(n, p, parents, (lambda tb, ix: lambda t: tb[ix(t)])(table, idx)))
    return opts


def impure_replacements(org, c):
    """Relations (full-valuation masks) that replace component c without setting its port."""
    n = org.n
    fp = org.comps[c][0]
    rest = [q for q in fp if q != c]
    out = {org.ALL, 0, org.comps[c][1]}
    for k in range(len(rest) + 1):
        for parents in combinations(rest, k):
            for table in product((0, 1), repeat=1 << k):
                if len(set(table)) < 2:
                    continue  # constant: a cylinder on c, i.e. a setting
                idx = lambda t: sum(b << i for i, b in enumerate(t))
                out.add(functional(n, c, parents, (lambda tb, ix: lambda t: tb[ix(t)])(table, idx))[1])
    for q in rest:
        for v in (0, 1):
            out.add(org.cyl(q, (v,)))
    for S in ((), (0,), (1,)):
        out.discard(org.cyl(c, S))
    return out


N3 = 3
OPTS = [port_options(N3, p) for p in range(N3)]


def check_org(idx):
    comps = [OPTS[p][i] for p, i in enumerate(idx)]
    org = Org(N3, comps)
    F = [org.setter(dict(zip(S, vals))) if S else ID
         for k in range(N3 + 1) for S in combinations(range(N3), k) for vals in product((0, 1), repeat=k)]
    F1 = [e for e in F if len(e) <= 1]
    F2 = [e for e in F if len(e) != 1]
    impure = []
    for e in F:
        replaced = {c for c, _ in e}
        for c in range(N3):
            if c in replaced:
                continue
            for m in impure_replacements(org, c):
                impure.append(compose(e, frozenset([(c, m)])))
    pairs = [(u, w) for u in range(N3) for w in range(N3) if u != w]
    res = {"corrected": 0, "candidate": 0, "checks": 0, "ab_diff": 0, "ab_b_false": 0,
           "verdicts": set(), "impure_ok": all(not org.pure(e) for e in impure)}
    for base in (frozenset(F), frozenset(F1), frozenset(F2)):
        for wording in ("corrected", "candidate"):
            before = {(u, w): downstream(org, base, u, w, wording) for (u, w) in pairs}
            if wording == "corrected":
                res["verdicts"] |= set(before.values())
            for e in impure:
                Ce = base | {e}
                for (u, w) in pairs:
                    if wording == "corrected":
                        res["checks"] += 1
                    if downstream(org, Ce, u, w, wording) != before[(u, w)]:
                        res[wording] += 1
    Ff = frozenset(F)
    for (u, w) in pairs:
        a = downstream(org, Ff, u, w, option="A")
        b = downstream(org, Ff, u, w, option="B")
        if a != b:
            res["ab_diff"] += 1
            if a[1] is True and b[1] is False:
                res["ab_b_false"] += 1
    return res


def part_i():
    idxs = list(product(*(range(len(o)) for o in OPTS)))
    tot = {"corrected": 0, "candidate": 0, "checks": 0, "ab_diff": 0, "ab_b_false": 0}
    verdicts = set()
    impure_ok = True
    with Pool() as pool:
        for r in pool.imap_unordered(check_org, idxs, chunksize=64):
            for k in tot:
                tot[k] += r[k]
            verdicts |= r["verdicts"]
            impure_ok &= r["impure_ok"]
    print("   universe: %d organizations (3 two-valued ports, %d choices a port), base contracts F, F1, F2, "
          "6 ordered pairs; %d (contract with one impure pair, pair of ports) checks under each wording"
          % (len(idxs), len(OPTS[0]), tot["checks"]))
    claim("I: every added edit of the search replaces a component that assigns no port it sets (not pure)", impure_ok)
    claim("I: corrected words: adding one pair whose edit is not pure changes no verdict on dependence or "
          "downstream (%d changes)" % tot["corrected"], tot["corrected"] == 0)
    claim("I: control, candidate words: the same additions change %d verdicts, so the search sees the fault"
          % tot["candidate"], tot["candidate"] > 0)
    dv = {v[0] for v in verdicts}
    dn = {v[1] for v in verdicts}
    claim("I: the corrected words reach every verdict in the universe (dependence shown, absent, unknown; "
          "downstream true, false, unknown)", dv == {"shown", "absent", "unknown"} and dn == {True, False, None})
    claim("AB: on the full pure contract F, options A and B differ in %d (organization, pair) cases, and in "
          "every one B makes a w that A finds downstream not downstream, because a pure edit that sets w with "
          "another port moves u" % tot["ab_diff"], tot["ab_diff"] > 0 and tot["ab_diff"] == tot["ab_b_false"])


def main():
    part_m()
    part_g()
    part_u()
    part_o()
    part_i()
    print("%d claim(s) failed" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
