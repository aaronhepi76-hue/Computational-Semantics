r"""Batch 4 drafting check: inert additions, the prior contracts, and Derivation 5's encoding.

Bears on: findings A-04, C-01, C-04 and N4-02; questions R4.7 (option A) and R4.8
(option A) and determined repair W4.4, as amendments 4.22, 4.23 and 4.51 to 4.53 of
semantics/spec/05_revision/batch_4/03_amendments.md word them.

Definitions encoded, from the candidate draft; the amended ones word for word
(.superpowers/audit/2026-12-10-revision/revision/batch_4/candidate/cfs_revision_draft.md):
  (O), draft lines 115 to 119: solutions are the valuations every component relation
    accepts, a component an edit does not replace keeping its baseline relation; draft
    line 133: an edit that sets a port replaces only the component that assigns it.
  (F1), draft line 334: for every nonempty set U of active components, the anchors'
    joint solutions projected onto their exposed ports and translated equal the joint
    relation of U projected onto its ports. Here every anchor exposes all its ports and
    the port map is the identity, so both sides are read on the ports of U.
  (F2), draft line 340, and (A), draft line 350, with the query "the values y takes".
  Draft line 572 (amendment 4.23), word for word:
    "Removing a difference meets a clause only when it changes which candidates satisfy
    (F1), (F2) and (A) for the question, a candidate on the larger contract being
    compared with its restriction to the smaller. An addition is **inert** when removing
    it changes no such candidate. A pair under which the target's solutions, of each set
    of its active components with the subnetwork background and of the whole, are its
    solutions under one pair already in the contract at the same boundary, as a renamed
    duplicate's are, or under the unedited pair of that boundary, is inert: every such
    candidate can translate it as it translates that pair, or as the identity edit. Any
    other added pair is not inert, an invariance contrast included, a pair under which
    the target's solutions change and the queried answer does not: a candidate that
    satisfies those conditions without it, and admits no edit to which it can be
    translated, fails at it."
  Draft line 565 (amendment 4.22), word for word:
    "For each such \(c_0\), the construction witness identifies the local difference
    \(\delta\) prepared between \(c_1\) and \(c_0\) and an edit that removes exactly
    that difference while preserving the remainder, and the construction is substantive
    only when that difference is substantive for every such \(c_0\)."
  Draft line 803 (amendments 4.51 to 4.53), word for word:
    "the port for its pairs taking as values the pairs of the contract themselves, each
    read with the target's organization, so that a value carries the edit and boundary
    it admits and the target's relations under them;"
    and
    "with pairs as values, a recoding must carry each pair onto a pair with
    corresponding relations, and none carries a contract onto one that adds a pair of a
    new kind."
  A recoding (Derivation 8) is encoded as a bijection of ports and of each port's values
  that carries the target's components onto its components. Against the pair-valued
  encoding, the bare membership encoding (one in/out port per listed pair).

The universe. Target D: ports x, y, z with values {0, 1}; components c0 (x = 0) on {x},
c1 (y = x) on {x, y}, cz (z = 0) on {z}. Target edits: 1; ax and ax2 (each replaces c0 by
x = 1; ax2 is ax renamed); az (replaces cz by z = 1); az0 (replaces cz by z = 0). Candidate
E: ports x, y, z, port map the identity; components k0 (x = 0) anchored to {c0}, kz (z = 0)
anchored to {cz}, and ky, either on {x, y} with any of the 16 relations, anchored to {c1},
or on {x, y, z} with any of the 256 relations, anchored to {c1, cz}; E's admitted edits: 1,
sx and sx0 (replace k0 by x = 1, x = 0), sz and sz0 (replace kz by z = 1, z = 0); every
translation of the contract's edits into them that sends 1 to 1. The search over this
universe is exhaustive; it is evidence about these cases, not a proof for every
organization or every candidate (a real candidate may have other components, anchors and
port maps).

A second universe adds subnetwork background: target ports x, y; active c1 (y = x) and
subnetwork background g (x = 0); edits a1 (c1 becomes y = 0) and a2 (c1 becomes y = 1);
candidates have one active component ky (any of the 16 relations on {x, y}) anchored to c1
with the same background, admitting either every replacement of ky or the identity only.

Run: python3 -I b4d_inert_prior_amended.py   (a few seconds)
"""
import sys
from itertools import product, permutations

PORTS = ("x", "y", "z")
VALS = (0, 1)

# ---- target --------------------------------------------------------------------------
D_COMPS = {"c0": (("x",), frozenset({(0,)})),
           "c1": (("x", "y"), frozenset({(0, 0), (1, 1)})),
           "cz": (("z",), frozenset({(0,)}))}
D_EDITS = {"1": {}, "ax": {"c0": frozenset({(1,)})}, "ax2": {"c0": frozenset({(1,)})},
           "az": {"cz": frozenset({(1,)})}, "az0": {"cz": frozenset({(0,)})}}


def rel_under(comps, edits, name, edit):
    return edits[edit].get(name, comps[name][1])


def sol(comps, edits, names, edit, ports):
    """Valuations of `ports` accepted by every component in `names` under `edit` (draft line 119, and line 121 for a subnetwork)."""
    out = set()
    for vals in product(VALS, repeat=len(ports)):
        z = dict(zip(ports, vals))
        if all(tuple(z[p] for p in comps[n][0]) in rel_under(comps, edits, n, edit) for n in names):
            out.add(vals)
    return frozenset(out)


def ports_of(comps, names):
    return tuple(p for p in PORTS if any(p in comps[n][0] for n in names))


# ---- candidates ----------------------------------------------------------------------
E_EDIT_REPL = {"1": {}, "sx": {"k0": frozenset({(1,)})}, "sx0": {"k0": frozenset({(0,)})},
               "sz": {"kz": frozenset({(1,)})}, "sz0": {"kz": frozenset({(0,)})}}


def candidate_orgs():
    for fp, anchor in ((("x", "y"), ("c1",)), (("x", "y", "z"), ("c1", "cz"))):
        tuples = list(product(VALS, repeat=len(fp)))
        for mask in range(1 << len(tuples)):
            rel = frozenset(t for i, t in enumerate(tuples) if mask >> i & 1)
            comps = {"k0": (("x",), frozenset({(0,)})), "ky": (fp, rel), "kz": (("z",), frozenset({(0,)}))}
            anchors = {"k0": ("c0",), "ky": anchor, "kz": ("cz",)}
            yield comps, anchors


ORGS = list(candidate_orgs())
SUBSETS = [s for r in (1, 2, 3) for s in __import__("itertools").combinations(("k0", "ky", "kz"), r)]
_cache = {}


def ok_at(org_i, d_edit, e_edit):
    """(F1), (F2) and (A) at one pair: d_edit translated to e_edit."""
    key = (org_i, d_edit, e_edit)
    if key in _cache:
        return _cache[key]
    comps, anchors = ORGS[org_i]
    res = True
    for U in SUBSETS:  # (F1)
        vp = ports_of(comps, U)
        anc = tuple(sorted({a for k in U for a in anchors[k]}))
        lhs = sol(D_COMPS, D_EDITS, anc, d_edit, vp) if set(vp) <= set(ports_of(D_COMPS, anc)) else None
        rhs = sol(comps, E_EDIT_REPL, U, e_edit, vp)
        if lhs != rhs:
            res = False
            break
    if res:  # (F2) on all ports, identity port map, no background
        sd = sol(D_COMPS, D_EDITS, tuple(D_COMPS), d_edit, PORTS)
        se = sol(comps, E_EDIT_REPL, tuple(comps), e_edit, PORTS)
        res = sd == se and frozenset(v[1] for v in sd) == frozenset(v[1] for v in se)  # (A)
    _cache[key] = res
    return res


def candidates(contract):
    """Every (organization, translation) satisfying (F1), (F2) and (A) at every pair of the contract."""
    others = [e for e in contract if e != "1"]
    out = []
    for oi in range(len(ORGS)):
        if not ok_at(oi, "1", "1"):
            continue
        for imgs in product(E_EDIT_REPL, repeat=len(others)):
            if all(ok_at(oi, e, i) for e, i in zip(others, imgs)):
                out.append((oi, tuple(zip(others, imgs))))
    return out


def restrict(cands, keep):
    return {(oi, tuple(p for p in tau if p[0] in keep)) for oi, tau in cands}


def inert(smaller, larger):
    """Draft line 572: removing the difference changes no candidate (restriction comparison)."""
    return restrict(candidates(larger), set(smaller)) == set(candidates(smaller))


results = []


def claim(text, value):
    results.append(bool(value))
    print(("HOLDS   " if value else "FAILS   ") + text)


P0 = ["1", "ax"]
claim("the mirror candidate (ky = y = x on {x, y}, identity translations) satisfies (F1), (F2), (A) on {1, ax, az}",
      any(ORGS[oi][0]["ky"][0] == ("x", "y") and ORGS[oi][0]["ky"][1] == frozenset({(0, 0), (1, 1)})
          for oi, _ in candidates(["1", "ax", "az"])))
claim("R4.7 A: az (an invariance contrast: solutions change, the answer does not) is not inert against {1, ax}",
      not inert(P0, P0 + ["az"]))
claim("R4.7 A: az0 (relations those of the unedited pair) is inert against {1, ax}", inert(P0, P0 + ["az0"]))
claim("R4.7 A: ax2 (a renamed duplicate of ax) is inert against {1, ax}", inert(P0, P0 + ["ax2"]))


def read_sets(edit):
    """Every solution set the conditions read on the target: each set of active components, and the whole."""
    names = tuple(D_COMPS)
    subs = [c for r in (1, 2, 3) for c in __import__("itertools").combinations(names, r)]
    return tuple(sol(D_COMPS, D_EDITS, U, edit, ports_of(D_COMPS, U)) for U in subs)


ok = True
for added in ("ax2", "az", "az0"):
    dup = any(read_sets(added) == read_sets(e) for e in P0)
    ok &= (inert(P0, P0 + [added]) == dup)
claim("on this universe an added pair is inert exactly when its read solution sets are those under one pair already in the contract or the unedited pair (draft line 572)", ok)

# A second universe with subnetwork background: a pair that changes an active relation only
# where the background already excludes is inert, which a test on component relations
# alone would misjudge; the amended words read solutions with the background.
B_COMPS = {"c1": (("x", "y"), frozenset({(0, 0), (1, 1)}))}
B_BG = {"g": (("x",), frozenset({(0,)}))}
B_EDITS = {"1": {}, "a1": {"c1": frozenset({(0, 0), (1, 0)})}, "a2": {"c1": frozenset({(0, 1), (1, 1)})}}
BE_RELS = [frozenset(t for i, t in enumerate(product(VALS, repeat=2)) if m >> i & 1) for m in range(16)]


def b_sol(comps, bg, edits, edit):
    allc = dict(comps)
    allc.update(bg)
    return sol(allc, edits, tuple(allc), edit, ("x", "y"))


def b_candidates(contract):
    out = set()
    for base, family in product(BE_RELS, ("all", "none")):
        # a candidate admits either every replacement of ky or no edit but the identity
        comps = {"ky": (("x", "y"), base)}
        e_edits = {"1": {}}
        if family == "all":
            e_edits.update({f"r{i}": {"ky": r} for i, r in enumerate(BE_RELS)})
        for imgs in product(e_edits, repeat=len(contract)):
            tau = dict(zip(contract, imgs))
            if tau.get("1", "1") != "1":
                continue
            good = True
            for a in contract:
                # (F1) at the single component, with each side's subnetwork background; (F2); (A)
                lhs = b_sol(B_COMPS, B_BG, B_EDITS, a)
                rhs = b_sol(comps, B_BG, e_edits, tau[a])
                if lhs != rhs or {v[1] for v in lhs} != {v[1] for v in rhs}:
                    good = False
                    break
            if good:
                out.add((base, family, tuple(sorted(tau.items()))))
    return out


def b_inert(smaller, larger):
    big = {(base, fam, tuple(p for p in tau if p[0] in smaller)) for base, fam, tau in b_candidates(larger)}
    return big == b_candidates(smaller)


claim("background universe: a1 changes the active relation c1 only where the background g excludes, and is inert",
      B_EDITS["a1"]["c1"] != B_COMPS["c1"][1] and b_inert(["1"], ["1", "a1"]))
claim("background universe: a2 changes the solutions read with the background, and is not inert",
      not b_inert(["1"], ["1", "a2"]))

# R4.8: the constructed contract against each prior contract in the repertoire.
C1 = ["1", "ax", "az"]
Pa = ["1", "ax"]
Pb = ["1", "ax", "az", "ax2"]


def substantive_against(c1, c0):
    """The difference between c1 and c0 is one pair here; it is substantive when not inert."""
    if set(c0) <= set(c1):
        return not inert(c0, c1)
    if set(c1) <= set(c0):
        return not inert(c1, c0)
    raise ValueError


def substantive(c1, repertoire):
    return all(substantive_against(c1, c0) for c0 in repertoire)


claim("R4.8 A: with only Pa = {1, ax} in the repertoire, C1 = {1, ax, az} is substantive", substantive(C1, [Pa]))
claim("R4.8 A: with Pa and Pb = {1, ax, az, ax2} in the repertoire, C1 is not substantive (against Pb the difference is inert)",
      not substantive(C1, [Pa, Pb]))
claim("a closest-by-pair-count rule would tie Pa and Pb (each one pair from C1), which the amended text no longer reads",
      len(set(C1) ^ set(Pa)) == 1 and len(set(C1) ^ set(Pb)) == 1)

# W4.4: Derivation 5's encoding of a contract-content.
ALL = ("1", "ax", "az")


def membership(contract):
    return tuple("in" if p in contract else "out" for p in ALL)


m0, m1 = membership(Pa), membership(C1)
swap_at_az = tuple(("out" if v == "in" else "in") if p == "az" else v for p, v in zip(ALL, m0))
claim("bare membership encoding: a value recoding of the az port carries {1, ax} onto {1, ax, az}", swap_at_az == m1)


def profile(edit):
    return frozenset((D_COMPS[n][0], rel_under(D_COMPS, D_EDITS, n, edit)) for n in D_COMPS)


def recodings():
    """Bijections of ports and of each port's values that carry D's components onto D's components."""
    comps = {(fp, rel) for fp, rel in D_COMPS.values()}
    for perm in permutations(PORTS):
        pm = dict(zip(PORTS, perm))
        for flips in product((0, 1), repeat=3):
            vm = {p: (lambda v, f=f: v ^ f) for p, f in zip(PORTS, flips)}

            def mapc(fp, rel, pm=pm, vm=vm):
                nfp = tuple(pm[p] for p in fp)
                order = sorted(range(len(nfp)), key=lambda i: PORTS.index(nfp[i]))
                nrel = frozenset(tuple(vm[fp[i]](t[i]) for i in order) for t in rel)
                return (tuple(nfp[i] for i in order), nrel)
            if {mapc(fp, rel) for fp, rel in comps} == comps:
                yield mapc


def pair_content(contract):
    return frozenset(profile(e) for e in contract)


def equivalent(c, d):
    pc, pd = pair_content(c), pair_content(d)
    return any(frozenset(frozenset(m(fp, rel) for fp, rel in pr) for pr in pc) == pd for m in recodings())


claim("pair-valued encoding: {1, ax} is not equivalent to {1, ax, az}", not equivalent(Pa, C1))
claim("pair-valued encoding: {1, ax} is not equivalent to {1, az}", not equivalent(Pa, ["1", "az"]))
claim("pair-valued encoding: {1, ax} and {1, ax2} (a renaming) are equivalent", equivalent(Pa, ["1", "ax2"]))

sys.exit(0 if all(results) else 1)
