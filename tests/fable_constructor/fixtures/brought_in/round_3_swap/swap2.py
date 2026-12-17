"""Swap trial 2: M5's 'never merged' rule against a merge (survive F iff certified AND holds in every world of F).
Checker cells: round_2/try outputs (G: out_<mode>_boundgen.txt; O: anch_<mode>_boundgen.txt), i.e. M1(b).
Runner cells: round_2/build/m1/out_v1.json, part A (G, O) and part B (Gb, Ob, Cb)."""
import json, os, re
from itertools import combinations
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "round_2")
W = ["W1", "W2", "W3", "W4", "W5"]
run = json.load(open(os.path.join(T, "build/m1/out_v1.json")))
def chk(mode):
    c = {}
    for f, var in ((f"try/out_{mode}_boundgen.txt", None), (f"try/anch_{mode}_boundgen.txt", "O")):
        for line in open(os.path.join(T, f)):
            m = re.match(r"(G|O|O2) (W\d) (\w+)", line)
            if m and (var is None and m.group(1) == "G" or var == "O" and m.group(1) == "O2"):
                c[("G" if m.group(1) == "G" else "O", m.group(2))] = m.group(3)
    return c
subsets = [set(s) for k in range(1, 6) for s in combinations(W, k)]
for mode in ("strengthened_v1", "strengthened_v2"):
    c = chk(mode)
    for runner_names in (("G", "O", "claims_part_a"), ("Gb", "Ob", "claims_part_b")):
        r = {("G" if v == runner_names[0] else "O", w): run[runner_names[2]][v][w]["verdict"] for v in runner_names[:2] for w in W}
        diffs = []
        for F in subsets:
            sep_chk = [v for v in "GO" if all(c[(v, w)] == "certified" for w in F)]
            sep_run = [v for v in "GO" if all(r[(v, w)] == "holds" for w in F)]
            merged = [v for v in "GO" if all(c[(v, w)] == "certified" and r[(v, w)] == "holds" for w in F)]
            if not (merged == sep_chk == sep_run):
                diffs.append((sorted(F), sep_chk, sep_run, merged))
        print(mode, "runner", runner_names[2], runner_names[:2], "subsets of W1..W5:", len(subsets), "where merged differs from either relation:", len(diffs))
        for d in diffs[:5]: print("   ", d)
