from itertools import combinations
G = frozenset({0,1,2}); S = {frozenset({0}), frozenset({0,1,2})}
def crit_block(K, W): return W in S and (W - K) not in S
crit_singletons = sorted(k for k in G if any(crit_block(frozenset({k}), W) for W in S))
mins = [W for W in S if not any(V < W for V in S)]
print("critical singletons (CFS Part VI def):", crit_singletons)
print("union of min S:", sorted(set().union(*mins)))
print("globally indispensable:", sorted(k for k in G if (G - {k}) not in S), " intersection of min S:", sorted(frozenset.intersection(*mins)))
