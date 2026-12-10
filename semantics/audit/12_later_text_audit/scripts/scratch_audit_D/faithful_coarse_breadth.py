"""Sceptic check for D-01: a faithful coarse transport that loses range under in-scope (A)."""
XD = {0, 1, 2}
pi_c = {0: "a", 1: "b", 2: "a"}
parts = {
    "discrete": {0: "0", 1: "1", 2: "2"}, "sep0": {0: "0", 1: "12", 2: "12"},
    "sep1": {0: "02", 1: "1", 2: "02"}, "sep2": {0: "01", 1: "01", 2: "2"},
    "trivial": {0: "all", 1: "all", 2: "all"},
}
# D: one component j with relation {0,1,2} at baseline (deletion leaves the same); E: one component k with {a,b}.
solD = {"1": {0, 1, 2}}
solE = {"1": {"a", "b"}}
print("F1=F2 at baseline:", {pi_c[z] for z in solD["1"]} == solE["1"])
scope = solD["1"]
keep = [n for n, q in parts.items()
        if all(q[x] == q[y] for x in scope for y in scope if pi_c[x] == pi_c[y])
        and {q[z] for z in solD["1"]} == {q[z] for yv in solE["1"] for z in scope if pi_c[z] == yv}]
print("coarse range under in-scope (A):", keep, "; identity transport keeps all 5")
