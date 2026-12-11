"""Batch 1 repair round: setting a port, and the roles of Part II (LLM-assisted; throwaway).

Bears on: finding A-13 (determined repair W1.3, amendment 1.04 as corrected:
a target set is a proper subset of the port's domain, so a deletion sets no
port); finding A-09 (W1.2, amendment 1.07 as corrected: the edit that sets u
replaces only the components that assign the ports it sets); question R1.2,
option A with its strongest condition (amendment 1.08 as corrected: every
holding edit, and the masker, replaces only the components that assign the
ports it sets); question R1.3, option A (amendment 1.09 as corrected: the rule
is stated for roles, and a part of a role whose comparison the contract does
not supply is unknown); question R1.1, option A (amendment 1.06, unchanged).

Encodes the definitions of the repaired candidate draft
(.superpowers/audit/2026-12-10-revision/revision/batch_1/candidate/cfs_revision_draft.md):
setting a port and port-setting (draft line 121); the input role (later line
135, unchanged); the comparison rule (draft line 135); the first test (draft
line 137); the second condition (later line 140, unchanged); masking and the
exhaustive-holding condition (later line 142 and draft line 144); the rule for
roles built from parts (draft line 150); the block witness of non-circular
dependence (later line 354, unchanged).

Claims checked:
  A. The sceptic's case A (sk_b1_portset_corr.py): deleting the component that
     assigns the queried port sets no port, so it is again a block witness, the
     port whose assigning component is deleted is not thereby an input, and the
     deletion is not port-setting for the clauses of correspondences and kinds.
  B. The sceptic's case 1 (sk_b1_roles_rulechange.py): w is not downstream of
     an independent u.
  C. The sceptic's case 2: the dependence of w on u (exclusive-or) is not
     reported absent.
  D. The consequence of R1.1 with R1.3 recorded for the owner: adding a pair
     whose unedited pair is missing turns a settled downstream into unknown,
     and the corrected text gives exactly that verdict.
  E. A random search over small organizations whose contracts mix pure
     settings with settings that carry a changed rule: under the corrected
     wording a dependence is shown only where it exists and is reported absent
     only where it does not (exists = some holding of the other ports by pure
     settings, at the one boundary used, shows it); under the wording before
     the repair false shown verdicts occur in the search (false absent verdicts
     are shown by case C).
  F. A consequence recorded for the owner, not repaired: a port with a
     one-valued domain cannot be set, so a dependence can never be absent while
     such a port is among the other ports.
  G. An observation, not repaired (no ruling covers it): the edit of the
     second condition (later line 140) is not restricted, and a rule change
     riding on an edit that sets w can make a genuine downstream port come out
     not downstream.

Standard library only; it does not import or run the harness. Exit status 0
only if every claim holds on the cases covered. Hand-built cases and a random
search: evidence, not a proof.
"""
import random
import sys
from itertools import combinations, product

FAILS = []


def claim(text, ok):
    print(("holds : " if ok else "FAILS : ") + text)
    if not ok:
        FAILS.append(text)


class Org:
    """Ports with finite domains; components with a footprint and a relation
    (a frozenset of tuples on the footprint); each port has at most one
    assigning component. An edit is a frozenset of (component, relation): it
    replaces those components. One boundary: no restriction."""

    def __init__(self, dom, comps, assigner):
        self.dom = dom
        self.comps = comps
        self.assigner = assigner
        self.order = sorted(dom)
        self._cache = {}

    def full(self, c):
        fp = self.comps[c][0]
        return frozenset(product(*(self.dom[p] for p in fp)))

    def rel(self, c, edit):
        d = dict(edit)
        return d.get(c, self.comps[c][1])

    def sol(self, edit):
        if edit in self._cache:
            return self._cache[edit]
        rels = {c: self.rel(c, edit) for c in self.comps}
        out = set()
        for vals in product(*(self.dom[p] for p in self.order)):
            z = dict(zip(self.order, vals))
            if all(tuple(z[p] for p in self.comps[c][0]) in rels[c] for c in self.comps):
                out.add(vals)
        self._cache[edit] = frozenset(out)
        return self._cache[edit]

    def proj(self, port, edit):
        i = self.order.index(port)
        return frozenset(v[i] for v in self.sol(edit))

    def cyl(self, c, v, S):
        fp = self.comps[c][0]
        i = fp.index(v)
        return frozenset(t for t in self.full(c) if t[i] in S)

    def sets(self, edit, proper=True):
        """Draft line 121 as corrected: v is set to S when the component assigning
        v is replaced by the cylinder on v with target set S, a proper subset of X_v.
        With proper=False, the wording before the repair (any subset)."""
        out = {}
        d = dict(edit)
        for v, c in self.assigner.items():
            if c not in d:
                continue
            fp = self.comps[c][0]
            i = fp.index(v)
            S = frozenset(t[i] for t in d[c])
            if d[c] == self.cyl(c, v, S) and (not proper or S != frozenset(self.dom[v])):
                out[v] = S
        return out

    def pure(self, edit):
        """Replaces only the components that assign the ports it sets."""
        return {c for c, _ in edit} == {self.assigner[v] for v in self.sets(edit)}

    def setter(self, **targets):
        return frozenset((self.assigner[v], self.cyl(self.assigner[v], v, frozenset(S)))
                         for v, S in targets.items())


ID = frozenset()


def compose(*edits):
    d = {}
    for e in edits:
        d.update(dict(e))
    return frozenset(d.items())


def dependence(org, C, u, w, corrected=True):
    """Three-valued dependence of w on u on contract C (one boundary; a pair is an edit).
    Returns 'shown', 'absent' or 'unknown'."""
    others = [p for p in org.order if p not in (u, w)]
    if ID not in C:
        return "unknown"          # R1.1: no first-test comparison is supplied
    ok_u = lambda a: set(org.sets(a)) == {u} and (org.pure(a) or not corrected)
    for a in C:
        if ok_u(a) and org.proj(w, a) != org.proj(w, ID):
            return "shown"
    # masking: a_u o a_m against a_m, both in C
    for am in C:
        s = org.sets(am)
        if not s or u in s or w in s:
            continue
        if corrected and not org.pure(am):
            continue
        for a in C:
            if not ok_u(a):
                continue
            comp = compose(am, a)
            if comp in C and org.proj(w, comp) != org.proj(w, am):
                return "shown"
    # exhaustive holding (draft line 144)
    for k in range(len(others) + 1):
        for S in combinations(others, k):
            for vals in product(*(org.dom[p] for p in S)):
                for x in org.dom[u]:
                    target = {p: frozenset([v]) for p, v in zip(S, vals)}
                    if corrected:
                        if any(len(org.dom[p]) < 2 for p in S) or len(org.dom[u]) < 2:
                            return "unknown"
                        H = org.setter(**target) if S else ID
                        HU = compose(H, org.setter(**{u: {x}}))
                        if H not in C or HU not in C:
                            return "unknown"
                    else:
                        found = False
                        for H in C:
                            if org.sets(H, proper=False) != target:
                                continue
                            HU = compose(H, org.setter(**{u: {x}}))
                            if HU in C:
                                found = True
                                break
                        if not found:
                            return "unknown"
    return "absent"


def second_condition(org, C, u, w, ref_missing=()):
    """Later line 140 with draft line 150: three-valued. Each pair whose edit sets w
    without setting u is a part; unknown where the unedited pair at its boundary is
    missing (pairs listed in ref_missing are taken to sit at a boundary whose unedited
    pair C lacks)."""
    parts = []
    for a in C:
        s = org.sets(a)
        if w in s and u not in s:
            if a in ref_missing:
                parts.append(None)
            else:
                parts.append(org.proj(u, a) == org.proj(u, ID))
    if not parts:
        return False
    if any(p is False for p in parts):
        return False
    if all(p is True for p in parts):
        return True
    return None


def and3(*vals):
    if any(v is False for v in vals):
        return False
    if all(v is True for v in vals):
        return True
    return None


def dep3(d):
    return {"shown": True, "absent": False, "unknown": None}[d]


def true_dependence(org, u, w):
    others = [p for p in org.order if p not in (u, w)]
    for k in range(len(others) + 1):
        for S in combinations(others, k):
            for vals in product(*(org.dom[p] for p in S)):
                H = org.setter(**{p: {v} for p, v in zip(S, vals)}) if S else ID
                for x in org.dom[u]:
                    if org.proj(w, compose(H, org.setter(**{u: {x}}))) != org.proj(w, H):
                        return True
    return False


def part_a():
    dom = {"x": (0, 1), "y": (0, 1)}
    comps = {"cx": (("x",), frozenset({(0,)})), "k": (("x", "y"), frozenset({(0, 0), (1, 1)}))}
    org = Org(dom, comps, {"x": "cx", "y": "k"})
    delete_k = frozenset({("k", org.full("k"))})
    claim("A: deleting k, which assigns y, sets no port under draft line 121 (the target set would be all of X_y)",
          org.sets(delete_k) == {})
    claim("A: under the wording before the repair the same deletion set y to X_y",
          org.sets(delete_k, proper=False) == {"y": frozenset({0, 1})})
    changes = org.proj("y", delete_k) != org.proj("y", ID)
    witness = changes and "y" not in org.sets(delete_k)
    claim("A: with C = {(1,b0), (delete k, b0)} the deletion is a block witness of later line 354 "
          "(the answer ceases to be determined and the edit does not set the queried port), "
          "as on the later text's reading that deletion and setting are two operations",
          witness)
    claim("A: the deletion does not make y an input (later line 135 needs an edit that sets y alone)",
          "y" not in org.sets(delete_k))
    claim("A: the deletion is not port-setting, so the port-setting clauses of correspondences "
          "(draft line 158) and of the kind relation (later line 165) do not reach it",
          not org.sets(delete_k))
    set_y0 = org.setter(y={0})
    claim("A: an edit that replaces k by the cylinder y in {0} still sets y to {0}",
          org.sets(set_y0) == {"y": frozenset({0})})


def part_bc():
    # Case 1: u and w independent; x copies w; the sceptic's edit sets u and changes x's rule.
    dom = {"u": (0, 1), "w": (0, 1), "x": (0, 1)}
    comps = {"cu": (("u",), frozenset({(0,), (1,)})), "cw": (("w",), frozenset({(0,), (1,)})),
             "cx": (("w", "x"), frozenset({(0, 0), (1, 1)}))}
    org = Org(dom, comps, {"u": "cu", "w": "cw", "x": "cx"})
    rule = ("cx", frozenset({(0, 0)}))
    a_u = compose(org.setter(u={1}), frozenset([rule]))
    claim("B: the sceptic's edit sets u alone but also replaces cx, so it is not an edit that "
          "replaces only the components that assign the ports it sets",
          set(org.sets(a_u)) == {"u"} and not org.pure(a_u))
    C1 = {ID, a_u, org.setter(w={0})}
    d = dependence(org, C1, "u", "w")
    down = and3(dep3(d), second_condition(org, C1, "u", "w"))
    claim("B: on the sceptic's contract the dependence of w on u is not shown (it is unknown), "
          "so w is not downstream of u (downstream is unknown, not settled true)",
          d == "unknown" and down is None)
    claim("B: before the repair the same contract made w downstream of u",
          dependence(org, C1, "u", "w", corrected=False) == "shown")
    # With a full contract of pure settings, the dependence is absent and w is not downstream.
    Cfull = {ID, org.setter(w={0})}
    for xv in (0, 1):
        Cfull.add(org.setter(u={xv}))
        Cfull.add(org.setter(x={xv}))
        for uv in (0, 1):
            Cfull.add(compose(org.setter(x={xv}), org.setter(u={uv})))
    Cfull.add(a_u)
    d2 = dependence(org, Cfull, "u", "w")
    claim("B: adding the pure holdings of x, the dependence is absent and w is not downstream of u, "
          "although the rule-riding edit is still in the contract",
          d2 == "absent" and and3(dep3(d2), second_condition(org, Cfull, "u", "w")) is False)

    # Case 2: w is the exclusive-or of u and v; holding edits set v and change w's rule to w = v.
    dom2 = {"u": (0, 1), "v": (0, 1), "w": (0, 1)}
    xor = frozenset((a, b, a ^ b) for a in (0, 1) for b in (0, 1))
    comps2 = {"cu": (("u",), frozenset({(0,), (1,)})), "cv": (("v",), frozenset({(0,), (1,)})),
              "cw": (("u", "v", "w"), xor)}
    org2 = Org(dom2, comps2, {"u": "cu", "v": "cv", "w": "cw"})
    rule2 = ("cw", frozenset((a, b, b) for a in (0, 1) for b in (0, 1)))
    hold = {c: compose(org2.setter(v={c}), frozenset([rule2])) for c in (0, 1)}
    C2 = {ID, org2.setter(w={0})}
    for xv in (0, 1):
        C2.add(org2.setter(u={xv}))
    for c in (0, 1):
        C2.add(hold[c])
        for xv in (0, 1):
            C2.add(compose(hold[c], org2.setter(u={xv})))
    claim("C: before the repair the sceptic's contract made the dependence of w on u absent",
          dependence(org2, C2, "u", "w", corrected=False) == "absent")
    claim("C: under the corrected wording it is unknown, not absent (the holding edits change w's "
          "rule, so they do not count as holdings)",
          dependence(org2, C2, "u", "w") == "unknown")
    C2p = set(C2)
    for c in (0, 1):
        C2p.add(org2.setter(v={c}))
        for xv in (0, 1):
            C2p.add(compose(org2.setter(v={c}), org2.setter(u={xv})))
    claim("C: with holdings that replace only cv, the masking comparison shows the dependence",
          dependence(org2, C2p, "u", "w") == "shown")


def part_d():
    # w copies u; edits set u and set w; a second boundary b1 holds the pair (set w, b1) without (1, b1).
    dom = {"u": (0, 1), "w": (0, 1)}
    comps = {"cu": (("u",), frozenset({(0,), (1,)})), "cw": (("u", "w"), frozenset({(0, 0), (1, 1)}))}
    org = Org(dom, comps, {"u": "cu", "w": "cw"})
    sw = org.setter(w={0})
    C = {ID, org.setter(u={0}), org.setter(u={1}), sw}
    before = and3(dep3(dependence(org, C, "u", "w")), second_condition(org, C, "u", "w"))
    # the same edit at a boundary b1 whose unedited pair is missing: encoded as an extra part
    sw_b1 = compose(sw, frozenset())  # same edit; we mark its pair as reference-missing
    tag = ("cw", org.cyl("cw", "w", frozenset({1})))
    sw1 = frozenset([tag])           # a second edit setting w (to {1}) stands for the pair at b1
    C_more = set(C) | {sw1}
    after = and3(dep3(dependence(org, C_more, "u", "w")),
                 second_condition(org, C_more, "u", "w", ref_missing=(sw1,)))
    claim("D: w is downstream of u (settled) on the contract whose pairs all sit at b0", before is True)
    claim("D: adding one pair that sets w at a boundary whose unedited pair C lacks makes downstream "
          "unknown (R1.1 with R1.3, as draft line 150 states it)", after is None)


def random_search(seed=7, n=1500):
    rng = random.Random(seed)
    viol_c = {"shown_false": 0, "absent_false": 0}
    viol_o = {"shown_false": 0, "absent_false": 0}
    checked = 0
    absent_c = shown_c = 0
    for _ in range(n):
        ports = ["u", "w", "v", "x"][: rng.choice([3, 4])]
        dom = {p: (0, 1) for p in ports}
        comps, assigner = {}, {}
        for p in ports:
            extra = [q for q in ports if q != p and rng.random() < 0.4]
            fp = tuple(extra + [p])
            full = list(product(*(dom[q] for q in fp)))
            r = frozenset(t for t in full if rng.random() < 0.6) or frozenset([full[0]])
            comps["c" + p] = (fp, r)
            assigner[p] = "c" + p
        org = Org(dom, comps, assigner)
        others = [p for p in ports if p not in ("u", "w")]
        pool = [ID]
        for p in ports:
            for v in (0, 1):
                pool.append(org.setter(**{p: {v}}))
        exhaust = []
        for k in range(len(others) + 1):
            for S in combinations(others, k):
                for vals in product((0, 1), repeat=k):
                    H = org.setter(**{p: {v} for p, v in zip(S, vals)}) if S else ID
                    exhaust.append(H)
                    for xv in (0, 1):
                        exhaust.append(compose(H, org.setter(u={xv})))
        C = set()
        if rng.random() < 0.5:
            C |= set(exhaust)
        else:
            C |= {e for e in exhaust if rng.random() < 0.5}
        C.add(ID)
        C |= {e for e in pool if rng.random() < 0.5}
        # rule-riding edits: a pure setting plus a changed rule of another component
        for _ in range(rng.choice([0, 1, 2, 3])):
            base = rng.choice(exhaust)
            cname = rng.choice(list(comps))
            if cname in dict(base):
                continue
            fp = comps[cname][0]
            full = list(product(*(dom[q] for q in fp)))
            r = frozenset(t for t in full if rng.random() < 0.5) or frozenset([full[-1]])
            e = compose(base, frozenset([(cname, r)]))
            C.add(e)
            # sometimes add its composite with setting u, so it can pass as a holding edit
            if "u" not in org.sets(e):
                for xv in (0, 1):
                    if rng.random() < 0.7:
                        C.add(compose(e, org.setter(u={xv})))
        C = frozenset(C)
        truth = true_dependence(org, "u", "w")
        checked += 1
        dc = dependence(org, C, "u", "w")
        do = dependence(org, C, "u", "w", corrected=False)
        if dc == "shown":
            shown_c += 1
            viol_c["shown_false"] += (not truth)
        if dc == "absent":
            absent_c += 1
            viol_c["absent_false"] += truth
        if do == "shown":
            viol_o["shown_false"] += (not truth)
        if do == "absent":
            viol_o["absent_false"] += truth
    print("   random search: %d organizations and contracts; corrected wording: %d shown, %d absent"
          % (checked, shown_c, absent_c))
    claim("E: corrected wording: no dependence is shown where none exists, and none is reported absent "
          "where one exists (%d and %d errors)" % (viol_c["shown_false"], viol_c["absent_false"]),
          viol_c["shown_false"] == 0 and viol_c["absent_false"] == 0)
    claim("E: wording before the repair: dependences are shown where none exists (%d cases; the random "
          "search met %d false absent verdicts, which case C shows by hand)" % (viol_o["shown_false"], viol_o["absent_false"]),
          viol_o["shown_false"] > 0)
    claim("E: the corrected wording still reaches settled verdicts (some shown, some absent)",
          shown_c > 0 and absent_c > 0)


def part_f():
    dom = {"u": (0, 1), "w": (0, 1), "k": (0,)}
    comps = {"cu": (("u",), frozenset({(0,), (1,)})), "ck": (("k",), frozenset({(0,)})),
             "cw": (("u", "w"), frozenset({(0, 0), (1, 1)}))}
    org = Org(dom, comps, {"u": "cu", "w": "cw", "k": "ck"})
    claim("F: a port with a one-valued domain cannot be set (its only target set would be its whole domain)",
          org.sets(frozenset([("ck", frozenset({(0,)}))])) == {})
    # w copies u, so the dependence is shown; for an independent w the verdict can never be absent:
    comps_i = {"cu": (("u",), frozenset({(0,), (1,)})), "ck": (("k",), frozenset({(0,)})),
               "cw": (("w",), frozenset({(0,), (1,)}))}
    org_i = Org(dom, comps_i, {"u": "cu", "w": "cw", "k": "ck"})
    C = {ID, org_i.setter(u={0}), org_i.setter(u={1})}
    claim("F: so with such a port among the other ports, an independent w stays unknown on u "
          "however many edits the contract lists (a consequence of R1.2 with the corrected setting)",
          dependence(org_i, C, "u", "w") == "unknown")


def part_g():
    # u -> w genuinely (w copies u); x copies u through component cx; the edit sets w and changes cx's rule.
    dom = {"u": (0, 1), "w": (0, 1), "x": (0, 1)}
    comps = {"cu": (("u",), frozenset({(0,), (1,)})), "cw": (("u", "w"), frozenset({(0, 0), (1, 1)})),
             "cx": (("u", "x"), frozenset({(0, 0), (1, 1)}))}
    org = Org(dom, comps, {"u": "cu", "w": "cw", "x": "cx"})
    a_w = compose(org.setter(w={0}), frozenset([("cx", frozenset({(0, 0)}))]))
    C = {ID, org.setter(u={0}), org.setter(u={1}), a_w}
    claim("G (observation, not repaired): an edit that sets w and changes the rule of cx moves u, so the "
          "second condition fails and the genuine downstream w comes out not downstream of u",
          dependence(org, C, "u", "w") == "shown" and second_condition(org, C, "u", "w") is False)


def main():
    part_a()
    part_bc()
    part_d()
    random_search()
    part_f()
    part_g()
    print("%d claim(s) failed" % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
