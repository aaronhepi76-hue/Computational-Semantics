"""Sceptic re-check for verdicts on report 01 (LLM-assisted). Standard library only; no harness import.
One port per organization, so Sol of a set of one-port components is the intersection of their relations."""
from itertools import product

DOM = {0, 1}

def sol(*rels):
    out = set(DOM)
    for r in rels:
        out &= r
    return out

def a01():
    # Target D: j = {0}; model E: active k = {0,1}, subnetwork background g = {0}.
    # Contract: identity and set0 (replaces j in D and k in E, sets the port to {0}).
    Lj = {"1": {0}, "set0": {0}}
    Lk = {"1": {0, 1}, "set0": {0}}
    g = {0}
    f1 = all(sol(Lj[a]) == sol(Lk[a], g) for a in Lj)          # later line 336: singleton RHS joins g
    f2 = all(sol(Lj[a]) == sol(Lk[a], g) for a in Lj)          # E|<Gamma> = k + both background sets
    f1_bare = all(sol(Lj[a]) == sol(Lk[a]) for a in Lj)        # baseline line 307: singleton RHS is L_k
    sig = all(Lj[a] == Lk[a] for a in Lj)                       # clause 5 of kind, identity value maps
    print("A-01: F1(later)=", f1, "F2=", f2, "F1(baseline singleton)=", f1_bare, "signatures agree=", sig)

def a02_replacement():
    # No background. Target D: j = {0,1}; contract {1, r}, where r replaces j by the same relation.
    # Candidate E translates r to an edit r_E replacing k by the same relation;
    # candidate E' translates r to an edit r_E' that replaces nothing. Neither sets a port.
    Lj = {"1": {0, 1}, "r": {0, 1}}
    Lk = {"1": {0, 1}, "r": {0, 1}}; repl_E = {"1": set(), "r": {"k"}}
    Lk2 = {"1": {0, 1}, "r": {0, 1}}; repl_E2 = {"1": set(), "r": set()}
    f_ok = all(sol(Lj[a]) == sol(Lk[a]) == sol(Lk2[a]) for a in Lj)
    sig = all(Lk[a] == Lk2[a] for a in Lk)
    repl_aligned = all(("k" in repl_E[a]) == ("k2" in {"k2" for _ in repl_E2[a]}) for a in Lk)
    print("A-02 (no background): F1/F2/A hold for both=", f_ok, "signatures agree=", sig,
          "replacement aligned=", repl_aligned)

if __name__ == "__main__":
    a01(); a02_replacement()
