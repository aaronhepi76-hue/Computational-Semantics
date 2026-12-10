"""Throwaway brute-force checks for later-text audit report 02 (auditor B).

LLM-assisted scratch work. Standard library only; does not import the harness.
Each check prints what it found. Line numbers are lines of
semantics/claude_fable_semantics_later_text.md.
"""
from itertools import product

# ---------------------------------------------------------------------------
# Check 1. Derivation 10 (later lines 834, 840, 844) under the five-clause (K)
# (later lines 158-166). Clause 4 forces a correspondence alpha of C onto C to
# send the pairs that set a thing-1 port exactly onto the pairs that set a
# thing-2 port, so the two sets must have the same size.
# ---------------------------------------------------------------------------
CELLS = range(6)
STEPS = (1, 2, 3)
INIT = {1: (1, 1), 2: (5, 0)}  # thing: (position at step 1, velocity)


def trajectory(thing, edits, wrap=False):
    """Positions of one thing at steps 1..3 under a list of single edits."""
    p, v = INIT[thing]
    vel = {1: v, 2: v, 3: v}
    disp = {}
    for e in edits:
        kind, who, val, step = e
        if who != thing:
            continue
        if kind == "disp":
            disp[step] = val
        elif kind == "vel":
            vel[step] = val
    pos = []
    cur = p
    for s in STEPS:
        if s in disp:
            cur = disp[s]
        pos.append(cur)
        cur = cur + vel[s]
        if wrap:
            cur %= 6
    return pos


def in_line(edits, wrap=False):
    return all(0 <= x <= 5 for t in (1, 2) for x in trajectory(t, edits, wrap))


def single_edits():
    out = []
    for who in (1, 2):
        for s in STEPS:
            for x in CELLS:
                out.append(("disp", who, x, s))
        for s in (1, 2):
            for u in (-1, 0, 1):
                out.append(("vel", who, u, s))
    return out


def contract(max_len, wrap=False):
    singles = single_edits()
    pairs = [()]
    pairs += [(e,) for e in singles]
    if max_len >= 2:
        for e1 in singles:
            for e2 in singles:
                if e1 < e2 and (e1[1], e1[3], e1[0]) != (e2[1], e2[3], e2[0]):
                    pairs.append((e1, e2))
    return [p for p in pairs if in_line(p, wrap)]


def sets_thing(p, who):
    return any(e[1] == who for e in p)


def swap(p):
    return tuple(sorted((k, 3 - w, v, s) for (k, w, v, s) in p))


for wrap in (False, True):
    for n in (1, 2):
        C = contract(n, wrap)
        e1 = sum(1 for p in C if sets_thing(p, 1))
        e2 = sum(1 for p in C if sets_thing(p, 2))
        Cs = set(C)
        sym = [p for p in C if swap(p) in Cs]
        print(f"Check 1: wrap={wrap} max_len={n}: |C|={len(C)} "
              f"pairs setting thing-1 ports={e1}, thing-2 ports={e2}; "
              f"largest swap-closed subcontract={len(sym)}")

# ---------------------------------------------------------------------------
# Check 2. Derivation 3 corollary, composite case (later line 786), read per
# member. Two members agree on H = {a1, a2} and differ at the composite a2a1,
# each with its own rule fixing the composite from the factors.
# ---------------------------------------------------------------------------
members = {
    "t": {"a1": 0, "a2": 1, "rule": lambda x, y: x},
    "t_prime": {"a1": 0, "a2": 1, "rule": lambda x, y: y},
}
vals = {k: m["rule"](m["a1"], m["a2"]) for k, m in members.items()}
agree_on_H = all(members["t"][a] == members["t_prime"][a] for a in ("a1", "a2"))
print(f"Check 2: agree on H={agree_on_H}; values at a2a1: {vals}; "
      f"differ at composite={vals['t'] != vals['t_prime']}")

# ---------------------------------------------------------------------------
# Check 3. Derivation 11 (later lines 850-877): the notation (E|<Gamma>)|V.
# D: ports u1,u2 in {0,1}; j1, j2 free, j3: u1 = u2.
# E: ports w1,w2; active k1, k2 free; assembly background g: w1 = w2.
# F: ports x1,x2; one component m: x1 = x2, anchored to V = {k1, k2}.
# t: identity values, lambda(k1)={j1}, lambda(k2)={j2}. Baseline pair only.
# ---------------------------------------------------------------------------
B2 = list(product((0, 1), repeat=2))
free = set(B2)
diag = {(0, 0), (1, 1)}
Sol_D = diag                      # j1, j2 free, j3 diagonal
Sol_E_assembled = diag            # k1, k2 free plus g
Sol_E_sub = {"k1": {0, 1}, "k2": {0, 1}, "k1k2": free}  # no subnetwork background
Sol_anchor = {"j1": {0, 1}, "j2": {0, 1}, "j1j2": free}
# (F1) and (F2) for t
t_F1 = (Sol_anchor["j1"] == Sol_E_sub["k1"] and Sol_anchor["j2"] == Sol_E_sub["k2"]
        and Sol_anchor["j1j2"] == Sol_E_sub["k1k2"])
t_F2 = Sol_D == Sol_E_assembled
Sol_F = diag
readings = {
    "R-assembled (V with both backgrounds)": diag,
    "R-inherit (V with subnetwork background only)": free,
    "R-plain (V alone)": free,
}
for name, src in readings.items():
    tp_faithful = (src == Sol_F) and (Sol_E_assembled == Sol_F)
    cond3 = src == Sol_E_sub["k1k2"]
    composite_F1 = Sol_anchor["j1j2"] == Sol_F
    print(f"Check 3: t faithful={t_F1 and t_F2}; {name}: t' faithful={tp_faithful}, "
          f"condition 3 holds={cond3}, composite (F1) holds={composite_F1}")

# ---------------------------------------------------------------------------
# Check 4. (T2) at later line 493 with Lambda = 0: the k = 0 term of the sum
# needs 0^0 = 1 at every n >= 1, not only at the initial step.
# Example: Z_D = Z_E = R, pi = id, S z = 1 for every z, T y = 0 (0-Lipschitz),
# so d(pi(Sz), T(pi z)) = 1 = eps for every z; take z0 = y0 = 0, so e0 = 0.
# ---------------------------------------------------------------------------
eps, e0 = 1.0, 0.0
z1, y1 = 1.0, 0.0
e1 = abs(z1 - y1)
bound_one = (0 ** 1) * e0 + eps * 1     # k = 0 term with 0^0 = 1
bound_zero = (0 ** 1) * e0 + eps * 0    # k = 0 term read as 0
print(f"Check 4: e1={e1}; bound with 0^0=1 in sum={bound_one}; "
      f"bound with 0^0=0 in sum={bound_zero}; second bound violated={e1 > bound_zero}")
