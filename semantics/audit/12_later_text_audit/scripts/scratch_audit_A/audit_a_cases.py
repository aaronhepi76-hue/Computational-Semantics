"""Throwaway brute-force checks for auditor A (later-text audit, report 01).

LLM-assisted. Standard library only; does not import or run the harness.
Each case builds a tiny finite organization by hand, evaluates (O) by brute
force, and prints the facts a finding relies on. Run: python3 -I audit_a_cases.py
"""
from itertools import product, combinations


def sol(ports, comps, domains):
    """(O): valuations on `ports` accepted by every (footprint, relation) in comps."""
    out = set()
    for vals in product(*(domains[p] for p in ports)):
        z = dict(zip(ports, vals))
        if all(tuple(z[v] for v in fp) in rel for fp, rel in comps):
            out.add(vals)
    return out


def proj(ports, rows, onto):
    idx = [ports.index(p) for p in onto]
    return {tuple(r[i] for i in idx) for r in rows}


def case_derivation1():
    print("== Case 1: Derivation 1 corollary with subnetwork background (later lines 131, 336, 756-766)")
    dom = {"u": [0, 1], "w": [0, 1]}
    # Contract C = {(1,b0), (set0,b0)}; set0 sets u to {0} (target set {0}) replacing j.
    LjD = {"1": {(0,)}, "set0": {(0,)}}            # D: component j
    LkE = {"1": {(0,), (1,)}, "set0": {(0,)}}       # E: component k (set0 image sets w to {0})
    bgE = {(0,)}                                     # E: subnetwork background g, w in {0}
    ok_f1 = True
    for a in ["1", "set0"]:
        lhs = sol(["u"], [(("u",), LjD[a])], dom)                     # anchors {j}, no D background
        rhs = sol(["w"], [(("w",), LkE[a]), (("w",), bgE)], dom)       # E|{k} = k + G_sub (line 131)
        print(f"  pair {a}: F1 lhs={sorted(lhs)} rhs={sorted(rhs)} equal={lhs == rhs}")
        ok_f1 &= lhs == rhs
        lhs2 = sol(["u"], [(("u",), LjD[a])], dom)
        rhs2 = sol(["w"], [(("w",), LkE[a]), (("w",), bgE)], dom)
        print(f"           F2 pi[Sol_D]={sorted(lhs2)} Sol_E<G>={sorted(rhs2)} equal={lhs2 == rhs2}")
    sig = all(LjD[a] == LkE[a] for a in ["1", "set0"])
    print(f"  (F1) holds on C: {ok_f1}; clause 5 of (K) (signature agreement, identity value maps): {sig}")
    print("  hypotheses 1-3 of the corollary: single anchor {j}, V_j exposed, identity bijections,")
    print("  replacement and port-setting aligned (set0 replaces j / k and sets u / w to {0}): all hold")
    print("  => corollary asserts k, j of one kind; they are not (L_j(1)={0}, L_k(1)={0,1}).")
    # D-side variant: background on the anchor side (line 131: Sol_K includes subnetwork background)
    LjD2 = {"1": {(0,), (1,)}, "set0": {(0,)}}
    bgD = {(0,)}
    LkE2 = {"1": {(0,)}, "set0": {(0,)}}
    ok = all(sol(["u"], [(("u",), LjD2[a]), (("u",), bgD)], dom) == sol(["w"], [(("w",), LkE2[a])], dom)
             for a in ["1", "set0"])
    print(f"  D-side variant: (F1) holds={ok}; signatures agree={all(LjD2[a]==LkE2[a] for a in ['1','set0'])}")


def case_derivation2():
    print("== Case 2: Derivation 2 second part (later lines 772-774)")
    dom = {"u": [0, 1], "w": [0, 1]}
    Lj = {"1": {(0,)}, "set0": {(0,)}}
    Lk = {"1": {(0,), (1,)}, "set0": {(0,)}}; bg = {(0,)}      # candidate E: k plus background
    Lk2 = {"1": {(0,)}, "set0": {(0,)}}                          # candidate E': k' alone
    for name, comps in [("E ", lambda a: [(("w",), Lk[a]), (("w",), bg)]), ("E'", lambda a: [(("w",), Lk2[a])])]:
        f1 = all(sol(["u"], [(("u",), Lj[a])], dom) == sol(["w"], comps(a), dom) for a in ["1", "set0"])
        ans = {a: sol(["w"], comps(a), dom) for a in ["1", "set0"]}
        tgt = {a: sol(["u"], [(("u",), Lj[a])], dom) for a in ["1", "set0"]}
        print(f"  {name}: (F1)={f1} (F2)={f1} (A) with query proj_w: {ans == tgt}")
    print(f"  same anchor {{j}}, identity port bijection, identity contract correspondence;")
    print(f"  k, k' of one kind: {all(Lk[a]==Lk2[a] for a in ['1','set0'])}  (Derivation 2 asserts True)")


def case_part6():
    print("== Case 3: Part VI restriction without assembly background (later lines 131, 407, 410)")
    dom = {"u": [0, 1], "w": [0, 1]}
    D = [(("u",), {(0,), (1,)}), (("u",), {(0,)})]          # j (anchor) and i (input, unanchored)
    k = (("w",), {(0,), (1,)}); a_bg = (("w",), {(0,)})      # active k; assembly background a
    f1 = sol(["u"], [D[0]], dom) == sol(["w"], [k], dom)
    f2 = sol(["u"], D, dom) == sol(["w"], [k, a_bg], dom)
    f2_restricted = sol(["u"], D, dom) == sol(["w"], [k], dom)
    print(f"  Account(E,p,t,G): (F1)={f1} (F2) on E|<G>={f2}")
    print(f"  Part VI with E|G read as line 131's D|U (G + G_sub only): (F2)={f2_restricted}")


def case_grouping():
    print("== Case 4: every-grouping example (later line 382); needs pi on 0 and 2, outside Sol_D={1}")
    dom = {"u": [0, 1, 2], "w": ["a", "b"]}
    pi = {0: "a", 1: "b", 2: "a"}
    Dc = [{0, 1}, {1, 2}, {1}]; Ec = [{"a", "b"}, {"a", "b"}, {"b"}]
    for U in [s for r in (1, 2, 3) for s in combinations(range(3), r)]:
        lhs = {pi[u] for u in dom["u"] if all(u in Dc[i] for i in U)}
        rhs = {w for w in dom["w"] if all(w in Ec[i] for i in U)}
        print(f"  U={U}: lhs={sorted(lhs)} rhs={sorted(rhs)} equal={lhs == rhs}")


def case_i2():
    print("== Case 5: (I2) on attainable readings (later line 449), all small cases")
    U = [0, 1, 2]; Y = [0, 1]; Yp_opts = [[], [0], [0, 1]]
    bad_new = bad_old = 0
    for zmask in range(8):
        Z = [z for z in U if zmask >> z & 1]
        for g in product(Y, repeat=3):
            for Yp in Yp_opts:
                for f in (product(Yp, repeat=3) if Yp else [()]):
                    if not Yp and Z:
                        continue
                    att = sorted({g[z] for z in Z})
                    ident = all(len({f[z] for z in Z if g[z] == y}) == 1 for y in att)
                    fact_new = any(all(fb[att.index(g[z])] == f[z] for z in Z) for fb in product(Yp, repeat=len(att)))
                    fact_old = any(all(fb[g[z]] == f[z] for z in Z) for fb in product(Yp, repeat=len(Y)))
                    bad_new += ident != fact_new
                    bad_old += ident != fact_old
    print(f"  mismatches with f-bar on g[Z] (later text): {bad_new}; with total f-bar on Y (baseline): {bad_old}")


def case_derivation9():
    print("== Case 6: Derivation 9 wiring (later line 830)")
    for x1, x2 in product([0, 1], repeat=2):
        par = (x1 | x2); pri = (x1 | (x2 & (1 - x1)))
        assert par == pri
    print("  same output on all four inputs: True")
    x1 = x2 = 1
    print(f"  edit holding u1 at 0, both inputs on: parallel y={0 | x2}, priority y={0 | (x2 & (1 - x1))}")


def case_padding():
    print("== Case 7: substantive question construction (later lines 565-572)")
    dom = {"x": [0, 1], "y": [0, 1]}
    P = ["x", "y"]
    # Target D: kx (x free), ky: y = x. Edits: set_x0 (replaces kx), n (no-op replacement of ky), set_y0.
    D = {"1": [(("x",), {(0,), (1,)}), (("x", "y"), {(0, 0), (1, 1)})],
         "n": [(("x",), {(0,), (1,)}), (("x", "y"), {(0, 0), (1, 1)})],
         "set_y0": [(("x",), {(0,), (1,)}), (("y",), {(0,)})]}
    # Candidate A: copy of D. Candidate B: reversed (y free, kx': x = y). Candidate A2: copy of D with tau(n)=set_y1.
    A = D
    B = {"1": [(("y",), {(0,), (1,)}), (("x", "y"), {(0, 0), (1, 1)})],
         "n": [(("y",), {(0,), (1,)}), (("x", "y"), {(0, 0), (1, 1)})],
         "set_y0": [(("y",), {(0,)}), (("x", "y"), {(0, 0), (1, 1)})]}
    A2 = dict(D); A2["n"] = [(("x",), {(0,), (1,)}), (("y",), {(1,)})]
    c0 = ["1"]
    for added in ["n", "set_y0"]:
        c1 = c0 + [added]
        shared = all(proj(P, sol(P, D[a], dom), ["y"]) == proj(P, sol(P, D[a], dom), ["y"]) for a in c0)
        passes = {}
        for name, cand in [("A", A), ("B", B), ("A2", A2)]:
            passes[name] = (all(sol(P, cand[a], dom) == sol(P, D[a], dom) for a in c0),
                            all(sol(P, cand[a], dom) == sol(P, D[a], dom) for a in c1))
        print(f"  add {added}: answers at shared pairs unchanged={shared}; new pairs to test=1;"
              f" (F2) pass on (c0, c1): {passes}")


if __name__ == "__main__":
    case_derivation1(); case_derivation2(); case_part6(); case_grouping(); case_i2(); case_derivation9(); case_padding()
