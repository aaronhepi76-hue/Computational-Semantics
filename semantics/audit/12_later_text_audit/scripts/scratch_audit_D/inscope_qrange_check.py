"""Sceptic check for D-01: in-scope (A) on the W2-04 shape (standard library only)."""
from itertools import combinations
D_rel = {"j1": {0, 1}, "j2": {1, 2}, "j3": {1}}
E_rel = {"k1": {"a", "b"}, "k2": {"a", "b"}, "k3": {"b"}}
anchor = {"k1": "j1", "k2": "j2", "k3": "j3"}
pi_c = {0: "a", 1: "b", 2: "a"}
pi_f = {0: 0, 1: 1, 2: 2}
XD, XE = {0, 1, 2}, {"a", "b"}
edits = {"1": set(), "del3": {"j3"}, "del_all": {"j1", "j2", "j3"}}
emap = {"j1": "k1", "j2": "k2", "j3": "k3"}
parts = {
    "discrete": {0: "0", 1: "1", 2: "2"},
    "sep0": {0: "0", 1: "12", 2: "12"},
    "sep1": {0: "02", 1: "1", 2: "02"},
    "sep2": {0: "01", 1: "01", 2: "2"},
    "trivial": {0: "all", 1: "all", 2: "all"},
}
def sol(rel, dom, comps, repl):
    s = set(dom)
    for c in comps:
        s &= dom if c in repl else rel[c]
    return s
def faithful(pi, contract, Erel, XEd, emap_):
    for e in contract:
        rD = edits[e]; rE = {emap_[j] for j in rD}
        for n in range(1, 4):
            for U in combinations(sorted(Erel), n):
                lhs = {pi[z] for z in sol(D_rel, XD, [anchor[k] for k in U], rD)}
                rhs = sol(Erel, XEd, U, rE)
                if lhs != rhs: return False
        if {pi[z] for z in sol(D_rel, XD, D_rel, rD)} != sol(Erel, XEd, Erel, rE): return False
    return True
def qrange(pi, contract, Erel, XEd, emap_, inscope_only):
    scope = set().union(*[sol(D_rel, XD, D_rel, edits[e]) for e in contract]) if inscope_only else XD
    keep = []
    for name, q in parts.items():
        ok = all(q[z1] == q[z2] for z1 in scope for z2 in scope if pi[z1] == pi[z2])
        if ok:
            for e in contract:
                rE = {emap_[j] for j in edits[e]}
                ansD = {q[z] for z in sol(D_rel, XD, D_rel, edits[e])}
                ansE = {q[z] for y in sol(Erel, XEd, Erel, rE) for z in scope if pi[z] == y}
                if ansD != ansE: ok = False
        if ok: keep.append(name)
    return keep
fine_rel = {"k1": {0, 1}, "k2": {1, 2}, "k3": {1}}
for contract in (["1"], ["1", "del3"], ["1", "del_all"]):
    print(contract, "coarse faithful:", faithful(pi_c, contract, E_rel, XE, emap))
    for io in (False, True):
        print("  in-scope only" if io else "  whole domain",
              "coarse:", qrange(pi_c, contract, E_rel, XE, emap, io),
              "fine:", len(qrange(pi_f, contract, fine_rel, XD, emap, io)))
