"""Sceptic's throwaway check for finding B-01 (LLM-assisted; standard library only).

For each velocity domain {-k..k}, list for every footprint port of each thing
(position at steps 1-3, velocity at steps 1-2) the set of single target values
that a single in-line edit setting that port alone can take. Clause 4 of the
kind relation (later line 165) needs a port bijection f and value bijections
g_v carrying one thing's sets onto the other's, so the multisets of set sizes
(per port, with domain size) must match. Also report the single-edit counts
the auditor used.
"""
INIT = {1: (1, 1), 2: (5, 0)}

def traj(thing, port, val):
    p, v = INIT[thing]
    vel = {1: v, 2: v}
    disp = {}
    kind, step = port
    if kind == "pos":
        disp[step] = val
    else:
        vel[step] = val
    out, cur = [], p
    for s in (1, 2, 3):
        if s in disp:
            cur = disp[s]
        out.append(cur)
        if s < 3:
            cur += vel[s]
    return out

for k in range(1, 6):
    vdom = range(-k, k + 1)
    prof = {}
    for thing in (1, 2):
        sizes = []
        for port in [("pos", 1), ("pos", 2), ("pos", 3), ("vel", 1), ("vel", 2)]:
            dom = range(6) if port[0] == "pos" else vdom
            ok = [x for x in dom if all(0 <= q <= 5 for q in traj(thing, port, x))]
            sizes.append((port, len(dom), len(ok)))
        prof[thing] = sizes
    m1 = sorted((d, n) for _, d, n in prof[1])
    m2 = sorted((d, n) for _, d, n in prof[2])
    total1 = sum(n for _, _, n in prof[1]); total2 = sum(n for _, _, n in prof[2])
    print(f"vel domain -{k}..{k}: thing1 {[(p, n) for p, _, n in prof[1]]}")
    print(f"                   thing2 {[(p, n) for p, _, n in prof[2]]}")
    print(f"   single-edit totals {total1} vs {total2}; port profiles match={m1 == m2}")
