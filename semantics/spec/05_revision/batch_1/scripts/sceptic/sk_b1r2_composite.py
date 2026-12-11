"""Third sceptic, re-check after the second correction of batch 1 (LLM-assisted; throwaway).

Bears on: finding A-09; R1.2 option A; ruling 2; R1.6 option A (ruling 13);
amendments 1.07, 1.08, 1.09, 1.41 and 1.42 as they now stand.

Encodes the words of the candidate draft built for this re-check,
.superpowers/audit/2026-12-10-revision/revision/batch_1/candidate_recheck2/cfs_revision_draft.md:
  line 111  A is closed under a partial associative composition with identity 1;
            nothing else relates a composite's replaced components or relations
            to those of its factors;
  line 115  each edit has its own Repl(a) and relations L_j(a, b);
  line 121  an edit sets v when it replaces the component assigning v by a
            cylinder on v with a proper target set;
  line 135  both pairs of a comparison must be in C;
  line 137  first test: a_u in C sets u alone and is pure;
  line 138  second condition: an edit in C that sets w alone and is pure, and no
            such edit changes u's values (parts as at line 150);
  line 140  masking: a_u sets u alone; a_m sets u' and possibly other ports but
            neither u nor w; a_u, a_m and the composite are each pure; the
            composite and a_m are in C;
  line 144  absent only under the exhaustive holdings, each holding and its
            composite with an edit setting u alone pure; otherwise unknown.
"Pure": replaces only the components that assign the ports it sets.
Unlike b1r2_roles_pure_edits.py, a composite here is whatever edit the
composition of A returns, as the words allow; it is not read as the union of its
factors.

Claims:
  P1  the second sceptic's masker (sets u', changes w's rule) is not pure, so it
      supplies no comparison under line 140 (fault (a) closed for that case);
  K1  a pure composite a_u o a_m that also sets w makes an independent w
      downstream of u, settled (the masking route still admits an edit that does
      more than its factors);
  K2  a pure composite a_u o h equal to h (it sets no u) meets the exhaustive
      condition of line 144 and makes a dependent w absent, settled;
  K3  with composites read as unions, the same contracts give the decided
      verdicts (K1: absent, not downstream; K2: shown);
  A1  the composition tables of K1 and K2 are partial associative with identity;
  S1  exhaustive over 19683 organizations on three two-valued ports (each port
      assigned by one component, free or any function of a subset of the other
      two) and all six ordered pairs (u, w), with u' the third port: on the
      contract {1, u set alone, u' set alone, w set alone, u and u' set} with
      right-wins composition, where the dependence is absent, the contract
      {1, u set alone, u' set alone, w set alone, e} whose one composite
      a_u o a_m (u=1, u'=0) is e, a pure edit that also sets w, shows it in
      some cases; where it is shown, the composition a_u o h = h on
      {1, u set alone, u' set alone, w set alone} makes it absent in some cases.
      Every composition table used is checked mechanically to be partial
      associative with identity (both sides defined together and equal).
Finite search: evidence, not a proof. Standard library only.
"""
import sys
from itertools import combinations, product

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


# Ports 0..n-1, two-valued; a valuation is an int; a relation is a bitmask over valuations.
class Org:
    def __init__(self, n, comps):
        self.n, self.N = n, 1 << n
        self.ALL = (1 << self.N) - 1
        self.comps = comps  # comps[i]: relation mask of the component assigning port i

    def cyl(self, p, S):
        m = 0
        for z in range(self.N):
            if ((z >> p) & 1) in S:
                m |= 1 << z
        return m

    def edit(self, repl):
        """repl: dict component -> relation mask (Repl(a) and its relations)."""
        return tuple(sorted(repl.items()))

    def setter(self, d):
        return self.edit({p: self.cyl(p, (v,)) for p, v in d.items()})

    def sol(self, e):
        d = dict(e)
        r = self.ALL
        for i in range(self.n):
            r &= d.get(i, self.comps[i])
        return r

    def proj(self, p, e):
        if not hasattr(self, "_pc"):
            self._pc = {}
        if (p, e) in self._pc:
            return self._pc[(p, e)]
        r = self._proj(p, e)
        self._pc[(p, e)] = r
        return r

    def _proj(self, p, e):
        m = self.sol(e)
        return (1 if m & ~self.cyl(p, (1,)) & self.ALL else 0) | (2 if m & self.cyl(p, (1,)) else 0)

    def sets(self, e):
        if not hasattr(self, "_sc"):
            self._sc = {}
        if e in self._sc:
            return self._sc[e]
        out = {}
        for c, m in e:
            for S in ((), (0,), (1,)):
                if m == self.cyl(c, S):
                    out[c] = S
        self._sc[e] = out
        return out

    def pure(self, e):
        s = self.sets(e)
        return all(c in s for c, _ in e)


ID = ()


def dependence(org, C, comp, u, w):
    """Draft lines 135-144. comp: partial composition, dict (x, y) -> x o y; identity laws added."""
    def cmp_(x, y):
        if x == ID:
            return y
        if y == ID:
            return x
        return comp.get((x, y))
    pw = lambda e: org.proj(w, e)
    alone_u = lambda a: set(org.sets(a)) == {u} and org.pure(a)
    if ID in C:
        for a in C:
            if alone_u(a) and pw(a) != pw(ID):
                return "shown"
    for am in C:
        s = set(org.sets(am))
        if not (s - {u, w}) or u in s or w in s or not org.pure(am):
            continue
        for au in C:
            if not alone_u(au):
                continue
            c = cmp_(au, am)
            if c is None or c not in C or not org.pure(c):
                continue
            if pw(c) != pw(am):
                return "shown"
    others = [p for p in range(org.n) if p not in (u, w)]
    for k in range(len(others) + 1):
        for S in combinations(others, k):
            for vals in product((0, 1), repeat=k):
                H = org.setter(dict(zip(S, vals))) if S else ID
                for x in (0, 1):
                    found = False
                    if H in C and org.pure(H):
                        for au in C | set(x2 for (x2, _) in comp):
                            if org.sets(au) == {u: (x,)} and org.pure(au):
                                c = cmp_(au, H)
                                if c is not None and c in C and org.pure(c):
                                    found = True
                    if not found:
                        return "unknown"
    return "absent"


def second(org, C, u, w):
    parts = [org.proj(u, a) == org.proj(u, ID) if ID in C else None
             for a in C if set(org.sets(a)) == {w} and org.pure(a)]
    if not parts:
        return False
    if False in parts:
        return False
    return True if all(p is True for p in parts) else None


def downstream(org, C, comp, u, w):
    d = dependence(org, C, comp, u, w)
    dv = {"shown": True, "absent": False, "unknown": None}[d]
    s = second(org, C, u, w)
    if dv is False or s is False:
        return d, False
    if dv is True and s is True:
        return d, True
    return d, None


def associative(edits, comp):
    def m(x, y):
        if x == ID:
            return y
        if y == ID:
            return x
        return comp.get((x, y))
    for x in edits:
        for y in edits:
            for z in edits:
                xy, yz = m(x, y), m(y, z)
                l = m(xy, z) if xy is not None else None
                r = m(x, yz) if yz is not None else None
                if l != r:
                    return False
    return True


def free_rel(org, p):
    return org.ALL


def func_rel(n, p, parents, f):
    m = 0
    for z in range(1 << n):
        if ((z >> p) & 1) == f(tuple((z >> q) & 1 for q in parents)):
            m |= 1 << z
    return m


def main():
    n, u, up, w = 3, 0, 1, 2
    # P1: the second sceptic's masker
    org = Org(n, [(1 << 8) - 1, (1 << 8) - 1, func_rel(n, w, (u,), lambda t: 0)])
    am_bad = org.edit({up: org.cyl(up, (0,)), w: func_rel(n, w, (u,), lambda t: t[0])})
    claim("P1: the masker of sk_b1r_masker_recheck.py (sets u', changes w's rule) is not pure, so line 140 "
          "excludes it", set(org.sets(am_bad)) == {up} and not org.pure(am_bad))

    # K1: w = 0 (independent of u); composite a_u o a_m is a pure edit that sets u, u' and w
    a_u, a_m, s_w = org.setter({u: 1}), org.setter({up: 0}), org.setter({w: 0})
    e = org.setter({u: 1, up: 0, w: 1})
    comp1 = {(a_u, a_m): e}
    C1 = {ID, a_u, a_m, e, s_w}
    r1 = downstream(org, C1, comp1, u, w)
    claim("K1: the composite a_u o a_m is pure (sets u, u' and w); with it w = 0, independent of u, comes out "
          "downstream of u, settled, by the masking comparison (got %s)" % (r1,),
          org.pure(e) and r1 == ("shown", True))
    union1 = {(a_u, a_m): org.setter({u: 1, up: 0})}
    C1u = {ID, a_u, a_m, org.setter({u: 1, up: 0}), s_w}
    claim("K3: with that composite read as the union of its factors, the dependence is not shown (got %s)"
          % (downstream(org, C1u, union1, u, w),), downstream(org, C1u, union1, u, w)[0] != "shown")

    # K2: w = u xor u' (depends on u); composites a_u o h_y are h_y
    org2 = Org(n, [(1 << 8) - 1, (1 << 8) - 1, func_rel(n, w, (u, up), lambda t: t[0] ^ t[1])])
    su = [org2.setter({u: x}) for x in (0, 1)]
    hy = [org2.setter({up: y}) for y in (0, 1)]
    comp2 = {(s, h): h for s in su for h in hy}
    comp2.update({(s, t): t for s in su for t in su})
    C2 = {ID, *su, *hy}
    r2 = downstream(org2, C2, comp2, u, w)
    claim("K2: with each composite a_u o h equal to h (pure, sets u' only), the exhaustive condition of line 144 "
          "holds and w = u xor u' is absent on u, not downstream, settled (got %s)" % (r2,),
          r2 == ("absent", False))
    comp2u = {(s, h): org2.setter({u: x, up: y}) for x, s in zip((0, 1), su) for y, h in zip((0, 1), hy)}
    C2u = C2 | set(comp2u.values())
    claim("K3: with composites read as unions, the masking comparison shows the dependence (got %s)"
          % (downstream(org2, C2u, comp2u, u, w)[0],), downstream(org2, C2u, comp2u, u, w)[0] == "shown")
    claim("A1: both composition tables are partial associative with identity",
          associative(list(C1), comp1) and associative(list(C2), comp2))

    # S1: exhaustive search over organizations, on small contracts whose composition tables are
    # checked mechanically to be partial associative with identity.
    def options(p):
        others = [q for q in range(n) if q != p]
        opts = [(1 << 8) - 1]
        for k in range(3):
            for parents in combinations(others, k):
                for table in product((0, 1), repeat=1 << k):
                    opts.append(func_rel(n, p, parents,
                                         (lambda tb: lambda t: tb[sum(b << i for i, b in enumerate(t))])(table)))
        return opts

    def merge_table(o, E):
        """Right-wins merge of the replaced components, kept where the result is in E."""
        t = {}
        for x in E:
            for y in E:
                if x == ID or y == ID:
                    continue
                r = o.edit({**dict(x), **dict(y)})
                if r in E:
                    t[(x, y)] = r
        return t

    OPTS = [options(p) for p in range(n)]
    to_shown = to_absent = total = nonassoc = 0
    for idx in product(*(range(len(o)) for o in OPTS)):
        o = Org(n, [OPTS[p][i] for p, i in enumerate(idx)])
        for uu in range(n):
            for ww in range(n):
                if uu == ww:
                    continue
                total += 1
                mm = [q for q in range(n) if q not in (uu, ww)][0]
                su = [o.setter({uu: x}) for x in (0, 1)]
                hy = [o.setter({mm: y}) for y in (0, 1)]
                sw = [o.setter({ww: v}) for v in (0, 1)]
                uni = [o.setter({uu: x, mm: y}) for x in (0, 1) for y in (0, 1)]
                E = [ID, *su, *hy, *sw, *uni]
                tu = merge_table(o, E)
                if not associative(E, tu):
                    nonassoc += 1
                    continue
                base = dependence(o, set(E), tu, uu, ww)
                if base == "absent":
                    # the composite a_u(1) o a_m(0) is a pure edit that also sets w
                    for v in (0, 1):
                        e = o.setter({uu: 1, mm: 0, ww: v})
                        E2 = [ID, *su, *hy, *sw, e]
                        t2 = {(su[1], hy[0]): e}
                        if not associative(E2, t2):
                            nonassoc += 1
                            continue
                        if dependence(o, set(E2), t2, uu, ww) == "shown":
                            to_shown += 1
                            break
                elif base == "shown":
                    # degenerate composition: a_u o h = h, a_u o a_u' = a_u'; unions dropped
                    E3 = [ID, *su, *hy, *sw]
                    t3 = {(s1, s2): s2 for s1 in su for s2 in su}
                    t3.update({(s1, h): h for s1 in su for h in hy})
                    if not associative(E3, t3):
                        nonassoc += 1
                        continue
                    if dependence(o, set(E3), t3, uu, ww) == "absent":
                        to_absent += 1
    print("   universe: 19683 organizations x 6 ordered pairs = %d (organization, pair) cases; "
          "%d composition tables rejected as not associative" % (total, nonassoc))
    claim("S1: where union composites give 'absent', a composite a_u o a_m (u=1, u'=0) that is a pure edit also "
          "setting w gives 'shown' in %d cases" % to_shown, to_shown > 0)
    claim("S1: where union composites give 'shown', the composition a_u o h = h gives 'absent' in %d cases"
          % to_absent, to_absent > 0)
    print("%d claim(s) failed" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
