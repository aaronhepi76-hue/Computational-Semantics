"""Print the parameters of X008's two-allele copying worlds (read from the round-2 build copy)."""
import os, sys
X = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "m1", "x008")
sys.path.insert(0, X)
import lang1 as L
bl = {b.id: b for b in L.parse(open(os.path.join(X, "statements.l1")).read())}
for w in ["W0", "W1", "W2", "W3", "W4", "W5", "W6", "B1"]:
    W = bl[w].parsed
    if W["heredity"] != "copying" or len(W["alleles"]) != 2:
        print(w, "skip", W["heredity"], W["alleles"]); continue
    A, a = W["alleles"]; gAA, gAa, gaa = W["genotypes"]
    print(w, dict(p0=L.start_shares(W)[A], sAA=W["survive"][gAA], sAa=W["survive"][gAa], saa=W["survive"][gaa],
                  t=L.gamete_share(W, gAa, A)))
