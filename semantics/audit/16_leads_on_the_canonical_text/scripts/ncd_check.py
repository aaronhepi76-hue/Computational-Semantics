"""Finite checker for the clauses of non-circular dependence that read supplied relations
(canonical text, semantics/claude_fable_semantics.md, line 354), with the non-vacuity
condition of line 356.

LLM-assisted audit script. Standard library only. Run: python3 ncd_check.py

What is encoded (quotations are from line 354 unless another line is named):

R1   "Every port of the assembled candidate that the query reads there ... is assigned by a
     component of the assembled candidate".
R2   "each component of the assembled candidate assigns only ports that it constrains on the
     translated pairs", with "constrains" as line 121 defines it, at some pair of the set.
W    "There exists (a,b) in C, with the unedited pair (1,b) of the same boundary also in C, that
     removes or replaces a nonempty block of Gamma ..., and whose translated edit tau(a)
     replaces no component that assigns such a port and none that constrains such a port on
     the translated pairs, at whose translation ... the assembled candidate has a solution,
     and under which the answer profile differs from its value at (1,b) ...".
     "Block" is read as nonempty subset. "While preserving the other boundary conditions" is
     read two ways: FORMAL (boundaries are the b of a pair; the clause adds nothing) and
     INPUTS (a background component declared an input is a boundary condition, and a witness
     edit may not replace one).
CARVE "where a replaced component fixes a port from which a port the query reads follows only
     through other components, ... the account is unsettled there until that judgment is
     stated". "Fixes" is read three ways: single (its own relation admits one value of the
     port), constrains (line 121), joint (its relation is a proper nonempty subset of its
     footprint's valuations, and the read port is then asked to follow from its footprint
     jointly). "Follows only through other components": in the solutions of the other
     components, the read port is a non-constant function of the fixed port(s). Both are read
     at the unedited pair of the witness's boundary (AT=same) or at the baseline (AT=b0).
NV   line 356: Sol(1,b0) nonempty.

Two readings of when the judgment of structural non-restatement is needed are reported:
NARROW (line 354 alone: only at CARVE pairs) and GENERAL (lines 362 and 714: every positive
verdict states it, and an account whose other conditions hold depends on it).

Two diagnostics, which are not conditions of the text:
LITERAL  components whose own relation, at some pair of C, admits one value of a port the
     query reads; this is the test the text applies when it states the judgment in its worked
     cases (line 467: "none is the singularity asked about"; line 843: "none of them holds the
     occupancy asked about").
IDLE     whether replacing every active component by the full relation, pair by pair, leaves
     the answer profile on C unchanged (the active commitments then matter to the query at no
     pair of C, the case line 356 says does not satisfy non-circular dependence).

Every case uses the identity transport from an organization to itself unless it says
otherwise, so translated pairs are the pairs themselves and (F1), (F2) and (A) hold at once.
"""
from itertools import product

ID = "1"
FULL = "full"


class Org:
    def __init__(self, ports, comps, edits, C, b0, read, nu=None, gamma=None, name=""):
        self.name = name
        self.ports = dict(ports)
        self.order = list(self.ports)
        self.comps = comps          # name -> dict(fp, assigns, base{b: set|FULL}, role, input)
        for k, c in comps.items():
            c.setdefault("assigns", set())
            c.setdefault("role", "active")
            c.setdefault("input", False)
            for v in c["assigns"]:
                assert v in c["fp"], (k, v)
        self.edits = {ID: {}}
        self.edits.update(edits)    # edit -> {comp: relation set | FULL}
        self.C = list(C)
        self.b0 = b0
        self.read = set(read)
        self.nu = nu or (lambda z, a, b: tuple(z[p] for p in sorted(self.read)))
        self.gamma = gamma or (lambda S: frozenset(S))
        self.active = {k for k, c in comps.items() if c["role"] == "active"}

    def full(self, k):
        return frozenset(product(*[self.ports[p] for p in self.comps[k]["fp"]]))

    def L(self, k, a, b, override=None):
        if override and k in override:
            r = override[k]
        elif k in self.edits[a]:
            r = self.edits[a][k]
        else:
            r = self.comps[k]["base"][b]
        return self.full(k) if r == FULL else frozenset(r)

    def sols(self, a, b, comps=None, override=None):
        comps = list(self.comps) if comps is None else list(comps)
        out = []
        for vals in product(*[self.ports[p] for p in self.order]):
            z = dict(zip(self.order, vals))
            if all(tuple(z[p] for p in self.comps[k]["fp"]) in self.L(k, a, b, override)
                   for k in comps):
                out.append(z)
        return out

    def ans(self, a, b, override=None):
        return self.gamma([self.nu(z, a, b) for z in self.sols(a, b, override=override)])

    # line 121
    def constrains_at(self, k, v, a, b):
        fp = self.comps[k]["fp"]
        if v not in fp:
            return False
        i = fp.index(v)
        L = self.L(k, a, b)
        for t in L:
            for x in self.ports[v]:
                t2 = t[:i] + (x,) + t[i + 1:]
                if t2 != t and t2 not in L:
                    return True
        return False

    def constrains(self, k, v):
        return any(self.constrains_at(k, v, a, b) for (a, b) in self.C)

    def R1(self):
        return all(any(v in c["assigns"] for c in self.comps.values()) for v in self.read)

    def R2(self):
        return all(self.constrains(k, v) for k, c in self.comps.items() for v in c["assigns"])

    def NV(self):
        return len(self.sols(ID, self.b0)) > 0

    def witness_parts(self, a, b, boundary_reading="FORMAL"):
        repl = set(self.edits[a])
        parts = {
            "unedited pair in C": (ID, b) in self.C,
            "replaces a block of Gamma": bool(repl & self.active),
            "replaces no assigner of a read port": not any(
                v in self.comps[k]["assigns"] for k in repl for v in self.read),
            "replaces no constrainer of a read port": not any(
                self.constrains(k, v) for k in repl for v in self.read),
            "solution at the edited pair": len(self.sols(a, b)) > 0,
            "answer differs from (1,b)": self.ans(a, b) != self.ans(ID, b),
        }
        if boundary_reading == "INPUTS":
            parts["replaces no background input"] = not any(
                self.comps[k]["input"] and self.comps[k]["role"] != "active" for k in repl)
        return parts

    def witnesses(self, boundary_reading="FORMAL"):
        return [(a, b) for (a, b) in self.C if a != ID
                and all(self.witness_parts(a, b, boundary_reading).values())]

    def _function_of(self, sols, S, y):
        table = {}
        for z in sols:
            key = tuple(z[p] for p in S)
            table.setdefault(key, set()).add(z[y])
        if not table:
            return False
        return all(len(v) == 1 for v in table.values()) and len(
            set().union(*table.values())) > 1

    def carve(self, a, b, reading, at):
        P = (ID, b) if at == "same" else (ID, self.b0)
        for k in self.edits[a]:
            others = [j for j in self.comps if j != k]
            sols_o = self.sols(P[0], P[1], comps=others)
            L = self.L(k, *P)
            fp = self.comps[k]["fp"]
            if reading == "joint":
                fixed_sets = [tuple(fp)] if (L and L != self.full(k)) else []
            else:
                fixed_sets = []
                for v in fp:
                    if reading == "single":
                        if L and len({t[fp.index(v)] for t in L}) == 1:
                            fixed_sets.append((v,))
                    elif reading == "constrains":
                        if self.constrains_at(k, v, *P):
                            fixed_sets.append((v,))
            for S in fixed_sets:
                for y in self.read:
                    if y not in S and self._function_of(sols_o, S, y):
                        return True
        return False

    def verdict_narrow(self, reading, at, boundary_reading="FORMAL"):
        if not (self.R1() and self.R2() and self.NV()):
            return "FAIL"
        W = self.witnesses(boundary_reading)
        if not W:
            return "FAIL"
        if all(self.carve(a, b, reading, at) for (a, b) in W):
            return "UNSETTLED"
        return "PASS"

    def checkable(self, boundary_reading="FORMAL"):
        return self.R1() and self.R2() and self.NV() and bool(self.witnesses(boundary_reading))

    def literal_restaters(self):
        out = set()
        for k, c in self.comps.items():
            for v in self.read:
                if v in c["fp"]:
                    for (a, b) in self.C:
                        L = self.L(k, a, b)
                        if L and len({t[c["fp"].index(v)] for t in L}) == 1:
                            out.add(k)
        return sorted(out)

    def idle(self):
        over = {k: FULL for k in self.active}
        return all(self.ans(a, b, override=over) == self.ans(a, b) for (a, b) in self.C)


CLAIMS = []


def claim(text, ok):
    CLAIMS.append(ok)
    print(("HOLDS  " if ok else "FAILS  ") + text)


def report(o, label, boundary_reading="FORMAL"):
    print(f"-- {label}: {o.name}")
    print("   answers:", {f"({a},{b})": sorted(o.ans(a, b)) for (a, b) in o.C})
    print("   R1", o.R1(), " R2", o.R2(), " NV", o.NV(),
          " witnesses", o.witnesses(boundary_reading))
    for r in ("single", "constrains", "joint"):
        for at in ("same", "b0"):
            print(f"   narrow verdict, fixes={r}, read at={at}:",
                  o.verdict_narrow(r, at, boundary_reading))
    print("   literal restaters:", o.literal_restaters(), " active set idle:", o.idle())


def eq(x, y):
    return {(a, b) for a in x for b in y if a == b}


B = (0, 1)

# ---------------------------------------------------------------- lead 15
o15 = Org(
    ports={"u": B, "v": B, "r": B, "y": B},
    comps={
        "G": {"fp": ("u", "v", "y"), "assigns": {"y"},
              "base": {"b0": {(u, v, int(u == v)) for u in B for v in B}}},
        "R1": {"fp": ("u", "r"), "base": {"b0": eq(B, B)}},
        "R2": {"fp": ("v", "r"), "base": {"b0": eq(B, B)}},
    },
    edits={"dR1": {"R1": FULL}},
    C=[(ID, "b0"), ("dR1", "b0")], b0="b0", read={"y"}, name="common source u=r, v=r, y=[u=v]")

# ---------------------------------------------------------------- lead 16
o16 = Org(
    ports={"y": B, "w": B},
    comps={
        "R": {"fp": ("y",), "assigns": {"y"}, "base": {"b": {(1,)}}},
        "g": {"fp": ("w",), "assigns": {"w"}, "base": {"b": {(0,)}}},
    },
    edits={"e": {"g": {(1,)}}, "f": {"R": {(0,)}}},
    C=[(ID, "b"), ("e", "b"), ("f", "b")], b0="b", read={"y"},
    nu=lambda z, a, b: 0 if a == "e" else z["y"], name="R: y=1 with a pair-reading query")

# ---------------------------------------------------------------- lead 17
o17 = Org(
    ports={"u": B, "y": B},
    comps={
        "G": {"fp": ("u", "y"), "assigns": {"y"}, "base": {"b0": eq(B, B), "b1": eq(B, B)}},
        "R": {"fp": ("u",), "assigns": {"u"}, "base": {"b0": {(1,)}, "b1": set()}},
    },
    edits={"e": {"R": FULL}},
    C=[(ID, "b0"), (ID, "b1"), ("e", "b1")], b0="b0", read={"y"},
    name="R: u=1 at b0, empty at b1")

# ---------------------------------------------------------------- lead 18
o18 = Org(
    ports={"u": B},
    comps={"R": {"fp": ("u",), "base": {"b0": {(1,)}, "b1": set()}}},
    edits={"e": {"R": FULL}},
    C=[(ID, "b0"), (ID, "b1"), ("e", "b1")], b0="b0", read=set(),
    nu=lambda z, a, b: 0, name="is there a solution? R tabulates it")

# ---------------------------------------------------------------- lead 36 (and 41)
R4 = (0, 1, 2, 3)
Y7 = tuple(range(-3, 4))


def shares(extra_ports=None, extra_comps=None, extra_edits=None, C=None, name=""):
    ports = {"r0": R4, "r1": R4, "y": Y7}
    ports.update(extra_ports or {})
    bs = sorted({b for (_, b) in (C or [(ID, "b0")])})
    comps = {
        "S0": {"fp": ("r0",), "assigns": {"r0"}, "base": {b: {(2,)} for b in bs}},
        "S1": {"fp": ("r1",), "assigns": {"r1"}, "base": {b: {(3,)} for b in bs}},
        "G": {"fp": ("r0", "r1", "y"), "assigns": {"y"},
              "base": {b: {(p, q, q - p) for p in R4 for q in R4} for b in bs}},
    }
    comps.update(extra_comps or {})
    edits = {"dS0": {"S0": FULL}}
    edits.update(extra_edits or {})
    return Org(ports, comps, edits, C or [(ID, "b0"), ("dS0", "b0")], "b0", {"y"}, name=name)


o36 = shares(name="shares r0=2, r1=3, y=r1-r0")
# lead 41: the same contract, with every other admitted edit expressly excluded by a stated
# scope; the stated exclusion is not a relation, so the checker sees the same organization.
o41 = shares(name="shares, contract cut to baseline and deletion of S0 by stated scope")

# ---------------------------------------------------------------- lead 37
Z3 = (0, 1, 2)
o37 = Org(
    ports={"x": B, "z": Z3, "u": B, "y": B},
    comps={
        "X": {"fp": ("x",), "assigns": {"x"}, "base": {"b0": {(0,)}}},
        "R": {"fp": ("u", "x", "z"), "assigns": {"u", "z"},
              "base": {"b0": {(1, x, x + 1) for x in B}}},
        "G": {"fp": ("u", "y"), "assigns": {"y"}, "base": {"b0": eq(B, B)}},
    },
    edits={"dR": {"R": FULL}},
    C=[(ID, "b0"), ("dR", "b0")], b0="b0", read={"y"}, name="R fuses u=1 with z=x+1; y=u")

# ---------------------------------------------------------------- lead 38
o38 = shares(
    extra_comps={"H": {"fp": ("y",), "base": {"b0": FULL, "b": set()}}},
    extra_edits={"e": {"H": FULL}},
    C=[(ID, "b0"), (ID, "b"), ("e", "b")],
    name="shares, with H empty at (1,b) and freed at (e,b)")

# ---------------------------------------------------------------- lead 39
o39 = shares(
    extra_ports={"v": B},
    extra_comps={
        "H": {"fp": ("v",), "assigns": {"v"}, "base": {"b0": FULL, "b2": {(0,)}}},
        "K": {"fp": ("v",), "role": "sub", "base": {"b0": FULL, "b2": set()}},
    },
    C=[(ID, "b0"), ("dS0", "b0"), (ID, "b2")],
    name="shares, with H assigning an unread v and constraining it only where K empties")


def main():
    print("== The ten new constructions ==")
    for label, o in [("lead 15", o15), ("lead 16", o16), ("lead 17", o17), ("lead 18", o18),
                     ("lead 36", o36), ("lead 37", o37), ("lead 38", o38), ("lead 39", o39),
                     ("lead 41", o41)]:
        report(o, label)

    claim("15: the checkable clauses pass", o15.checkable())
    claim("15: CARVE is reached on the joint reading of 'fixes' and not on single or constrains",
          o15.carve("dR1", "b0", "joint", "same") and not o15.carve("dR1", "b0", "single", "same")
          and not o15.carve("dR1", "b0", "constrains", "same"))
    claim("15: no component's own relation holds the answer (literal test finds none)",
          o15.literal_restaters() == [])
    claim("16: the checkable clauses pass through the pair-reading edit e, not through f",
          o16.witnesses() == [("e", "b")])
    claim("16: R's own relation holds the answer y=1 (literal test names R)",
          o16.literal_restaters() == ["R"])
    claim("17: the checkable clauses pass; witness (e,b1) compares with an unsolvable (1,b1)",
          o17.checkable() and o17.sols(ID, "b1") == [])
    claim("17: CARVE is reached when 'fixes' is read at b0 and not when read at b1",
          o17.carve("e", "b1", "single", "b0") and not o17.carve("e", "b1", "single", "same"))
    claim("18: the query reads no port, so R1 and both exclusions are vacuous, and it passes",
          o18.read == set() and o18.checkable())
    claim("36: the checkable clauses pass and CARVE is reached on every reading",
          o36.checkable() and all(o36.carve("dS0", "b0", r, "same")
                                  for r in ("single", "constrains", "joint")))
    claim("36: no component's own relation holds the answer (literal test finds none)",
          o36.literal_restaters() == [])
    claim("37: the checkable clauses pass and CARVE is reached on every reading",
          o37.checkable() and all(o37.carve("dR", "b0", r, "same")
                                  for r in ("single", "constrains", "joint")))
    claim("37: no component's own relation holds the answer (literal test finds none)",
          o37.literal_restaters() == [])
    claim("38: the witness is (e,b), which replaces H only; the shares are never replaced",
          o38.witnesses() == [("e", "b")] and not o38.carve("e", "b", "joint", "same"))
    claim("39: H satisfies R2 only at (1,b2), where K leaves no solution",
          o39.R2() and o39.sols(ID, "b2") == [] and
          not any(o39.constrains_at("H", "v", a, b) for (a, b) in o39.C if b != "b2"))
    claim("39: H changes no verdict: the witnesses and narrow verdicts are those of lead 36",
          o39.witnesses() == o36.witnesses() and all(
              o39.verdict_narrow(r, "same") == o36.verdict_narrow(r, "same")
              for r in ("single", "constrains", "joint")))
    claim("41: the cut contract gives the verdicts of lead 36",
          all(o41.verdict_narrow(r, at) == o36.verdict_narrow(r, at)
              for r in ("single", "constrains", "joint") for at in ("same", "b0")))

    print()
    print("== Lead 40: the comparison the witness makes ==")
    # Target D: shares at boundary b; candidate E: the same organization read at sigma(b)=b',
    # plus a boundary b of E's own at which E's shares give 0. tau(1)=1, tau(a)=d, where d
    # replaces a full, unassigned component H of E.
    D = shares(extra_comps={"H": {"fp": ("y",), "base": {"b": FULL}}},
               extra_edits={"a": {"H": FULL}}, C=[(ID, "b"), ("a", "b")],
               name="target D")
    E = shares(extra_comps={"H": {"fp": ("y",), "base": {"b": FULL, "bp": FULL}}},
               extra_edits={"d": {"H": FULL}}, C=[(ID, "bp"), ("d", "bp"), (ID, "b")],
               name="candidate E")
    E.comps["S0"]["base"]["b"] = {(3,)}
    tau = {ID: ID, "a": "d"}
    sigma = {"b": "bp"}
    for (a, b) in D.C:
        print(f"   target ({a},{b}): {sorted(D.ans(a, b))};  candidate at translation "
              f"({tau[a]},{sigma[b]}): {sorted(E.ans(tau[a], sigma[b]))}")
    print("   candidate at the untranslated (1,b):", sorted(E.ans(ID, "b")))
    claim("40: (A) holds at both pairs of C",
          all(D.ans(a, b) == E.ans(tau[a], sigma[b]) for (a, b) in D.C))
    claim("40: the answer profile at (a,b) equals its value at (1,b), so (a,b) is no witness",
          D.ans("a", "b") == D.ans(ID, "b"))
    claim("40: only a comparison with the candidate at the untranslated (1,b) differs",
          E.ans("d", "bp") != E.ans(ID, "b"))

    print()
    print("== Earlier findings re-run: lead 20 (round 1 F2) ==")
    f2 = Org(
        ports={"w": B},
        comps={"g": {"fp": ("w",), "assigns": {"w"}, "base": {"b": {(0,)}}}},
        edits={"e": {"g": {(1,)}}},
        C=[(ID, "b"), ("e", "b")], b0="b", read=set(),
        nu=lambda z, a, b: int(a == "e"), name="idle g, reading [a=e]")
    report(f2, "lead 20")
    claim("20: the checkable clauses pass", f2.checkable())
    claim("20: no component's relation holds the answer, and the active set is idle",
          f2.literal_restaters() == [] and f2.idle())

    print()
    print("== Earlier findings re-run: leads 2, 21 (round 1 F3) and 8, 14, 28, 35 ==")
    f3 = Org(
        ports={"w": B, "x": B, "y": B},
        comps={
            "g": {"fp": ("w",), "assigns": {"w"}, "base": {"b": {(0,)}}},
            "Ix": {"fp": ("x",), "assigns": {"x"}, "role": "asm", "input": True,
                   "base": {"b": {(1,)}}},
            "Rd": {"fp": ("x", "y"), "assigns": {"y"}, "role": "asm", "base": {"b": eq(B, B)}},
        },
        edits={"e": {"g": {(1,)}, "Ix": {(0,)}}},
        C=[(ID, "b"), ("e", "b")], b0="b", read={"y"}, name="idle g, edit also sets input x")
    report(f3, "F3 main, FORMAL boundary reading")
    claim("2/21: on the FORMAL reading the checkable clauses pass and the active set is idle",
          f3.checkable("FORMAL") and f3.idle())
    claim("2/21: on the INPUTS reading of 'preserving the other boundary conditions' it has no "
          "witness", not f3.checkable("INPUTS"))

    print()
    print("== Earlier findings re-run: leads 3, 22 (round 1 F4) ==")

    def prod(ix_role):
        return Org(
            ports={"x": B, "y": B},
            comps={"G": {"fp": ("x", "y"), "assigns": {"y"}, "base": {"b": eq(B, B)}},
                   "Ix": {"fp": ("x",), "assigns": {"x"}, "role": ix_role, "input": True,
                          "base": {"b": {(1,)}}}},
            edits={"s0": {"Ix": {(0,)}}},
            C=[(ID, "b"), ("s0", "b")], b0="b", read={"y"}, name=f"y=x, input {ix_role}")
    p_bg, p_act = prod("asm"), prod("active")
    report(p_bg, "F4, input as assembly background")
    report(p_act, "F4, input declared active from the outset")
    claim("3/22: with the input as background there is no witness", not p_bg.checkable())
    claim("3/22: with the input declared active the witness holds and CARVE is reached",
          p_act.checkable() and p_act.carve("s0", "b", "single", "same"))

    print()
    print("== Earlier findings re-run: leads 4, 10, 23, 30 (round 1 F5, round 2 F2) ==")
    law = Org(
        ports={"x": B, "y": B},
        comps={"G": {"fp": ("x", "y"), "assigns": {"y"}, "base": {"b": eq(B, B)}},
               "Ix": {"fp": ("x",), "assigns": {"x"}, "role": "asm", "base": {"b": {(1,)}}}},
        edits={"flip": {"G": {(x, 1 - x) for x in B}}},
        C=[(ID, "b"), ("flip", "b")], b0="b", read={"y"}, name="law edit y=x -> y=1-x")
    par = Org(
        ports={"x": B, "k": B, "y": B},
        comps={"G": {"fp": ("x", "k", "y"), "assigns": {"y"},
                     "base": {"b": {(x, k, x ^ k) for x in B for k in B}}},
               "K": {"fp": ("k",), "assigns": {"k"}, "base": {"b": {(0,)}}},
               "Ix": {"fp": ("x",), "assigns": {"x"}, "role": "asm", "base": {"b": {(1,)}}}},
        edits={"setk": {"K": {(1,)}}},
        C=[(ID, "b"), ("setk", "b")], b0="b", read={"y"},
        name="the same variation carried by a parameter port k")
    report(law, "F5, law edit")
    report(par, "F5, parameter port")
    claim("4/10/23/30: the law-edit contract has no witness (the edit replaces y's assigner)",
          not law.checkable() and law.ans("flip", "b") != law.ans(ID, "b"))
    claim("4/10/23/30: the parameter-port organization has a witness, sent to the judgment",
          par.checkable() and par.carve("setk", "b", "single", "same"))

    print()
    print(f"{sum(CLAIMS)} of {len(CLAIMS)} claim lines hold")
    raise SystemExit(0 if all(CLAIMS) else 1)


if __name__ == "__main__":
    main()
