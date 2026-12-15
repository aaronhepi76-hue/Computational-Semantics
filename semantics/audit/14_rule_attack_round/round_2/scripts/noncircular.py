"""Arm-2 evidence: non-circular dependence (draft line 354) on finite organizations.
Reading: identity transport, one boundary b0, Gamma = all components, the query reads port 'q'.
R1: every read port is assigned. R2: each component constrains every port it assigns at some pair of C.
Witness: an edit a != 1 in C replacing a nonempty set of components, none assigning q (clause 'assigns'),
none constraining q at some pair of C (clause 'constrains'), with a solution, and the answer (set of q
values) differs from the baseline. A judgment trigger ('fixes a port') is read as: the replaced component's
own baseline relation admits exactly one value at some port of its footprint."""
import itertools, sys
B = (0, 1)

def tuples(fp): return list(itertools.product(B, repeat=len(fp)))

def sols(ports, comps, edit):
    out = []
    for z in itertools.product(B, repeat=len(ports)):
        v = dict(zip(ports, z))
        if all(tuple(v[p] for p in fp) in edit.get(c, rel) for c, (fp, rel, _) in comps.items()):
            out.append(v)
    return out

def answer(ports, comps, edit): return frozenset(v['q'] for v in sols(ports, comps, edit))

def constrains(fp, rel, port):
    i = fp.index(port)
    return any(t in rel and (t[:i] + (1 - t[i],) + t[i+1:]) not in rel for t in tuples(fp))

def rel_at(comps, c, edit): return edit.get(c, comps[c][1])

def check(ports, comps, C, use_assigns=True, use_constrains=True):
    assigned = {p for _, (_, _, a) in comps.items() for p in a}
    r1 = 'q' in assigned
    r2 = all(any(constrains(fp, rel_at(comps, c, e), p) for e in C) for c, (fp, _, a) in comps.items() for p in a)
    base = answer(ports, comps, {})
    wit = []
    for e in C:
        if not e: continue
        bad = False
        for c in e:
            fp, _, a = comps[c]
            if use_assigns and 'q' in a: bad = True
            if use_constrains and 'q' in fp and any(constrains(fp, rel_at(comps, c, e2), 'q') for e2 in C): bad = True
        if bad or not sols(ports, comps, e): continue
        if answer(ports, comps, e) != base: wit.append(e)
    return r1, r2, wit

def fixes(fp, rel): return any(len({t[i] for t in rel}) == 1 for i in range(len(fp)))

def line(claim, ok):
    print(claim + (" HOLDS" if ok else " FAILS"))

EQ = {(0, 0), (1, 1)}; NE = {(0, 1), (1, 0)}

# F1 (kind A): relay restatement.  Y: y=1 states the answer; X: x=y; R: q=x.
ports = ['q', 'x', 'y']
comps = {'R': (('q', 'x'), EQ, {'q'}), 'X': (('x', 'y'), EQ, {'x'}), 'Y': (('y',), {(1,)}, {'y'})}
C = [{}, {'X': NE}]
r1, r2, wit = check(ports, comps, C)
line("F1: relay passes R1 (read port q assigned):", r1)
line("F1: relay passes R2 (each component constrains what it assigns):", r2)
line("F1: relay has a block witness (replace X by x!=y, answer {1} -> {0}):", wit == [{'X': NE}])
line("F1: replaced component X fixes no port by its own relation, so the judgment clause is not triggered:", not fixes(*comps['X'][:2]))
line("F1: the stated answer sits in Y (y=1), which fixes y:", fixes(*comps['Y'][:2]))

# F2 (kind B): OR gate replaced by AND gate; inputs are background (not in Gamma, not editable in C).
OR = {(x | y, x, y) for x in B for y in B}; AND = {(x & y, x, y) for x in B for y in B}
ports = ['q', 'x', 'y']
comps = {'G': (('q', 'x', 'y'), OR, {'q'}), 'Xb': (('x',), {(1,)}, {'x'}), 'Yb': (('y',), {(0,)}, {'y'})}
C = [{}, {'G': AND}]
r1, r2, wit = check(ports, comps, C)
line("F2: gate account answer moves under OR->AND ({1} -> {0}):", answer(ports, comps, {}) != answer(ports, comps, {'G': AND}))
line("F2: gate account passes R1 and R2:", r1 and r2)
line("F2: gate account has no admissible block witness (refused):", wit == [])

# F3 (kind D): the 'assigns' half of the witness clause is idle wherever R2 holds.
# Exhaustive: ports q,x; components c1 (footprint chosen, assigns q) and c2 (footprint chosen, assigns x
# or nothing); every relation; contract = baseline plus one edit replacing one component by any relation.
cases = diff = 0
fps = [('q',), ('x',), ('q', 'x')]
for f1 in [('q',), ('q', 'x')]:
    for f2 in fps:
        for a2 in ([{'x'}, set()] if 'x' in f2 else [set()]):
            for r1s in itertools.chain.from_iterable(itertools.combinations(tuples(f1), k) for k in range(1, len(tuples(f1)) + 1)):
                for r2s in itertools.chain.from_iterable(itertools.combinations(tuples(f2), k) for k in range(1, len(tuples(f2)) + 1)):
                    comps = {'c1': (f1, set(r1s), {'q'}), 'c2': (f2, set(r2s), a2)}
                    for tgt in ['c1', 'c2']:
                        ft = comps[tgt][0]
                        for nr in itertools.chain.from_iterable(itertools.combinations(tuples(ft), k) for k in range(0, len(tuples(ft)) + 1)):
                            C = [{}, {tgt: set(nr)}]
                            a, b, w1 = check(['q', 'x'], comps, C, True, True)
                            if not (a and b): continue
                            cases += 1
                            _, _, w2 = check(['q', 'x'], comps, C, False, True)
                            diff += (bool(w1) != bool(w2))
print(f"F3: organizations checked with R1 and R2 holding: {cases}")
line("F3: dropping 'replaces no component that assigns such a port' changes no verdict:", cases > 0 and diff == 0)
sys.exit(0)
