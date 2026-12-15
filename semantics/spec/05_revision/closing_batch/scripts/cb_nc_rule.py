#!/usr/bin/env python3
# LLM-assisted. CFS revision, closing batch: a throwaway finite-case check, not a proof.
#
# Bears on: question R5.1 (the owner's Decision 5, option 2, as ruling 1 of the closing batch
# reads it), question R5.2 (option 1), question R5.10 (option 1, ruling 7), rulings 11 and 17 of
# the closing batch, findings FC-08 and H-01 of
# semantics/audit/13_harness_audit_package/02_mapping.md, and the attacks listed in section 4 of
# closing_batch/03_amendments.md.
#
# Encodes, from the candidate draft (.superpowers/audit/2026-12-10-revision/revision/
# closing_batch/candidate/cfs_revision_draft.md, after the repair round):
#   - line 111: each port is assigned by at most one component, which has it in its footprint;
#     assignment is data;
#   - line 115: a component an edit does not replace keeps its baseline relation;
#   - line 121 (amendment 5.08 as corrected): a component j constrains a port v of its footprint
#     at a pair when L_j(a,b) contains a valuation of V_j and omits another that differs from it
#     at v alone; on a set of pairs when it does so at some pair of the set; the setting relation
#     constrains no port other than v;
#   - line 117 (O): Sol is the set of valuations every component accepts;
#   - line 348: the answer is an operation on the set of readings of the solutions;
#   - line 354 (amendments 5.17 and 5.56): (1) every port of the assembled candidate that the
#     query reads there is assigned by a component; (2) each component assigns only ports it
#     constrains on the translated pairs of C; where either fails, non-circular dependence fails;
#     (3) a witness (a,b) in C has (1,b) in C, its translated edit replaces no component that
#     assigns a read port and none that constrains one on the translated pairs, the assembled
#     candidate has a solution at the translated pair (R5.10), and the answer differs from its
#     value at (1,b) or is no longer a single value; (4) a chain through other components is left
#     to the restatement judgment;
#   - line 714: a relation not supplied leaves the verdict unsettled where it depends on it;
#   - lines 340 and 350, (F2) and (A), for the candidates with a nontrivial transport.
#   - for comparison, nc_draft encodes the witness clause of draft line 354 as it stood before
#     this batch (the draft at semantics/spec/05_revision/draft/), and nc(..., need_solutions=False)
#     encodes amendment 5.17 without the condition of R5.10.
# The first cases are self-checks (the candidate is the target with the identity transport, so the
# translated pairs are the pairs of C); the cases marked "translated" use candidates with renamed
# ports, translated edits and boundaries, and components the target lacks (ruling 17). The
# restatement judgment is not modelled: "witness" below means that the computable part of
# non-circular dependence holds and the judgment decides. The cases of lines 451 (two balances)
# and 467 (odd-order skew-symmetric matrices, 3 by 3, entries in {-1,0,1}, with skewness as a
# component of its own and, separately, substituted into the products) are encoded as the lines
# state them. Runs in a few seconds.
import itertools
import sys

UNSTATED = object()


class Org:
    def __init__(self, domains, comps, assign, edits, query_ports, answer):
        self.domains = domains          # port -> tuple of values
        self.comps = comps              # name -> (footprint tuple, {(edit, b): predicate or UNSTATED})
        self.assign = assign            # port -> component name (at most one)
        self.edits = edits              # edit -> set of replaced component names
        self.query_ports = query_ports  # ports the query reads
        self.answer = answer            # function of the set of readings

    def rel(self, comp, a, b):
        fp, table = self.comps[comp]
        if comp in self.edits.get(a, set()):
            return table[(a, b)]
        return table[("1", b)]

    def sol(self, a, b, solver=None):
        ports = list(self.domains)
        if solver:
            return solver(self, a, b)
        out = []
        for vals in itertools.product(*(self.domains[p] for p in ports)):
            z = dict(zip(ports, vals))
            ok = True
            for c, (fp, _t) in self.comps.items():
                r = self.rel(c, a, b)
                if r is UNSTATED:
                    return UNSTATED
                if not r(z):
                    ok = False
                    break
            if ok:
                out.append(z)
        return out

    def constrains(self, comp, v, a, b):
        fp, _t = self.comps[comp]
        r = self.rel(comp, a, b)
        if r is UNSTATED:
            return UNSTATED
        others = [p for p in fp if p != v]
        for vals in itertools.product(*(self.domains[p] for p in others)):
            base = dict(zip(others, vals))
            seen = set()
            for x in self.domains[v]:
                z = dict(base)
                z[v] = x
                seen.add(bool(r(z)))
            if len(seen) == 2:
                return True
        return False

    def constrains_on(self, comp, v, C):
        res = [self.constrains(comp, v, a, b) for (a, b) in C]
        if any(r is True for r in res):
            return True
        if any(r is UNSTATED for r in res):
            return UNSTATED
        return False


def readings(org, a, b, solver=None):
    s = org.sol(a, b, solver)
    if s is UNSTATED:
        return UNSTATED
    return org.answer([tuple(z[p] for p in org.query_ports) for z in s])


def nc(org, C, solver=None, need_solutions=True):
    """Computable part of non-circular dependence, line 354 of the candidate draft.
    Returns 'fails', 'witness' (the restatement judgment then decides) or 'unsettled'.
    need_solutions encodes the condition of R5.10 (amendment 5.56): the assembled candidate has a
    solution at the witnessing pair; need_solutions=False encodes amendment 5.17 without it."""
    for v in org.query_ports:
        if v not in org.assign:
            return "fails"
    for v, comp in org.assign.items():
        r = org.constrains_on(comp, v, C)
        if r is UNSTATED:
            return "unsettled"
        if r is False:
            return "fails"
    unsettled = False
    for (a, b) in C:
        if a == "1" or ("1", b) not in C:
            continue
        repl = org.edits[a]
        bad = False
        for comp in repl:
            if any(org.assign.get(v) == comp for v in org.query_ports):
                bad = True
            fp, _t = org.comps[comp]
            for v in org.query_ports:
                if v in fp:
                    r = org.constrains_on(comp, v, C)
                    if r is UNSTATED:
                        unsettled = True
                    elif r:
                        bad = True
        if bad:
            continue
        if need_solutions:
            sw = org.sol(a, b, solver)
            if sw is UNSTATED:
                unsettled = True
                continue
            if len(sw) == 0:
                continue
        x, y = readings(org, a, b, solver), readings(org, "1", b, solver)
        if x is UNSTATED or y is UNSTATED:
            unsettled = True
            continue
        if x != y:
            return "witness"
    return "unsettled" if unsettled else "fails"


def nc_draft(org, C):
    """The witness clause of draft line 354 before this batch: no replaced component assigns a
    read port, and the answer changes (here: against (1,b)); no assignment requirement."""
    for (a, b) in C:
        if a == "1":
            continue
        if any(org.assign.get(v) in org.edits[a] for v in org.query_ports):
            continue
        if readings(org, a, b) != readings(org, "1", b):
            return "witness"
    return "fails"


B = (False, True)
full = lambda z: True


def preset(variant):
    """The preset of the mapping, section 4.1: Coin {x}, Answer fixing y, edit flip replacing
    both, query reading y. Variants change only the assignment or add a component."""
    comps = {
        "Coin": (("x",), {("1", "b0"): lambda z: z["x"] is False, ("flip", "b0"): lambda z: z["x"] is True}),
        "Answer": (("x", "y"), {("1", "b0"): lambda z: z["y"] is False, ("flip", "b0"): lambda z: z["y"] is True}),
    }
    assign = {"x": "Coin", "y": "Answer"}
    edits = {"1": set(), "flip": {"Coin", "Answer"}}
    if variant == "no assigner":
        del assign["y"]
    if variant == "bridge assigns":
        comps["Bridge"] = (("x", "y"), {("1", "b0"): full})
        assign["y"] = "Bridge"
    return Org({"x": B, "y": B}, comps, assign, edits, ("y",), lambda rs: frozenset(rs))


C0 = [("1", "b0"), ("flip", "b0")]

claims = []
claims.append(("draft as it stood: the preset with y unassigned has a witness", nc_draft(preset("no assigner"), C0) == "witness"))
claims.append(("draft as it stood: the preset with Bridge assigning y has a witness", nc_draft(preset("bridge assigns"), C0) == "witness"))
claims.append(("preset, Answer assigns y (C09, F01, F02): fails", nc(preset("answer assigns"), C0) == "fails"))
claims.append(("preset, y assigned by no component: fails by the first requirement", nc(preset("no assigner"), C0) == "fails"))
claims.append(("preset, Bridge with the full relation assigns y (F03): fails by the second requirement", nc(preset("bridge assigns"), C0) == "fails"))

# Weak assigner: y in {0,1,2}; Weak assigns y with y != 2; Answer, not an assigner, fixes y.
weak = Org({"x": B, "y": (0, 1, 2)},
           {"Coin": (("x",), {("1", "b0"): lambda z: not z["x"], ("flip", "b0"): lambda z: z["x"]}),
            "Weak": (("y",), {("1", "b0"): lambda z: z["y"] != 2}),
            "Answer": (("y",), {("1", "b0"): lambda z: z["y"] == 0, ("flip", "b0"): lambda z: z["y"] == 1})},
           {"x": "Coin", "y": "Weak"}, {"1": set(), "flip": {"Coin", "Answer"}}, ("y",), lambda rs: frozenset(rs))
claims.append(("draft as it stood: the weak assigner case has a witness", nc_draft(weak, C0) == "witness"))
claims.append(("weak assigner of y beside a component that fixes y: no witness, since the edit replaces a component that constrains y", nc(weak, C0) == "fails"))

# Chain: Answer assigns m and fixes it; Copy assigns y with y = m; flip replaces Coin and Answer.
chain = Org({"x": B, "m": B, "y": B},
            {"Coin": (("x",), {("1", "b0"): lambda z: not z["x"], ("flip", "b0"): lambda z: z["x"]}),
             "Answer": (("m",), {("1", "b0"): lambda z: not z["m"], ("flip", "b0"): lambda z: z["m"]}),
             "Copy": (("m", "y"), {("1", "b0"): lambda z: z["y"] == z["m"]})},
            {"x": "Coin", "m": "Answer", "y": "Copy"}, {"1": set(), "flip": {"Coin", "Answer"}}, ("y",), lambda rs: frozenset(rs))
claims.append(("chain y = m with m fixed by the overwritten component: the computable part holds and the judgment decides (not stopped by the rule)", nc(chain, C0) == "witness"))

# Boundary switch: a boundary component fixes y differently at b0 and b1; edit e replaces Coin only.
def switch(with_b1_baseline):
    comps = {"Coin": (("x",), {("1", "b0"): lambda z: not z["x"], ("1", "b1"): lambda z: not z["x"],
                               ("e", "b0"): lambda z: z["x"], ("e", "b1"): lambda z: z["x"]}),
             "Bound": (("y",), {("1", "b0"): lambda z: z["y"] is False, ("1", "b1"): lambda z: z["y"] is True})}
    return Org({"x": B, "y": B}, comps, {"x": "Coin", "y": "Bound"}, {"1": set(), "e": {"Coin"}}, ("y",), lambda rs: frozenset(rs))
Cs = [("1", "b0"), ("e", "b1")]
claims.append(("boundary switch, (1,b1) not in C: no witness (R5.2)", nc(switch(False), Cs) == "fails"))
claims.append(("boundary switch, (1,b1) in C: the answer at (e,b1) equals its value at (1,b1), no witness", nc(switch(True), Cs + [("1", "b1")]) == "fails"))

# Empty relation: edit 'kill' replaces Coin by the empty relation; Answer assigns y and fixes it.
empty = Org({"x": B, "y": B},
            {"Coin": (("x",), {("1", "b0"): lambda z: not z["x"], ("kill", "b0"): lambda z: False}),
             "Answer": (("y",), {("1", "b0"): lambda z: z["y"] is False})},
            {"x": "Coin", "y": "Answer"}, {"1": set(), "kill": {"Coin"}}, ("y",), lambda rs: frozenset(rs))
claims.append(("without the condition of R5.10, an edit that replaces a non-reading component by the empty relation empties Sol and changes the answer: the computable part holds", nc(empty, [("1", "b0"), ("kill", "b0")], need_solutions=False) == "witness"))
claims.append(("with the condition of R5.10 (amendment 5.56), the empty-relation edit is no witness: stopped", nc(empty, [("1", "b0"), ("kill", "b0")]) == "fails"))

# Unstated relation of the replacing component.
unst = Org({"x": B, "y": B},
           {"Coin": (("x",), {("1", "b0"): lambda z: not z["x"], ("flip", "b0"): UNSTATED}),
            "Bridge": (("x", "y"), {("1", "b0"): lambda z: z["y"] == z["x"]})},
           {"x": "Coin", "y": "Bridge"}, {"1": set(), "flip": {"Coin"}}, ("y",), lambda rs: frozenset(rs))
claims.append(("a replacing relation not supplied: unsettled", nc(unst, C0) == "unsettled"))

# Genuine account and the idle reader that the rule over-excludes.
def genuine(idle):
    comps = {"Coin": (("x",), {("1", "b0"): lambda z: not z["x"], ("flip", "b0"): lambda z: z["x"]}),
             "Bridge": (("x", "y"), {("1", "b0"): lambda z: z["y"] == z["x"]})}
    edits = {"1": set(), "flip": {"Coin"}}
    doms = {"x": B, "y": B}
    if idle:
        doms = {"x": (0, 1), "y": (0, 1, 2)}
        comps = {"Coin": (("x",), {("1", "b0"): lambda z: z["x"] == 0, ("flip", "b0"): lambda z: z["x"] == 1}),
                 "Bridge": (("x", "y"), {("1", "b0"): lambda z: z["y"] == z["x"]}),
                 "Idle": (("y",), {("1", "b0"): lambda z: z["y"] != 2, ("flip", "b0"): lambda z: z["y"] != 2})}
        edits = {"1": set(), "flip": {"Coin", "Idle"}}
    return Org(doms, comps, {"x": "Coin", "y": "Bridge"}, edits, ("y",), lambda rs: frozenset(rs))
claims.append(("genuine account (Coin, Bridge y = x, flip replaces Coin): witness", nc(genuine(False), C0) == "witness"))
claims.append(("the same contrast bundled with an idle component that constrains y: no witness (a cost of the rule)", nc(genuine(True), C0) == "fails"))

# Line 451: two balances, masses in {-1,0,1,2} held nonnegative, readings y1 = x+bA, y2 = x+bB.
M = (-1, 0, 1, 2)
def bal_solver(org, a, b):
    out = []
    for x, ba, bb in itertools.product(M, M, M):
        for y1, y2 in [(x + ba, x + bb)]:
            z = {"x": x, "bA": ba, "bB": bb, "y1": y1, "y2": y2}
            if all(org.rel(c, a, b)(z) for c in org.comps):
                out.append(z)
    return out
rng = tuple(range(-2, 5))
bal = Org({"x": M, "bA": M, "bB": M, "y1": rng, "y2": rng},
          {"Mx": (("x",), {("1", "b"): lambda z: z["x"] >= 0}),
           "MA": (("bA",), {("1", "b"): lambda z: z["bA"] >= 0, ("cal", "b"): lambda z: z["bA"] == 1}),
           "MB": (("bB",), {("1", "b"): lambda z: z["bB"] >= 0}),
           "Bal1": (("x", "bA", "y1"), {("1", "b"): lambda z: z["y1"] == z["x"] + z["bA"]}),
           "Bal2": (("x", "bB", "y2"), {("1", "b"): lambda z: z["y2"] == z["x"] + z["bB"]})},
          {"x": "Mx", "bA": "MA", "bB": "MB", "y1": "Bal1", "y2": "Bal2"},
          {"1": set(), "cal": {"MA"}}, ("x", "y1", "y2"),
          lambda rs: all(len({r[0] for r in rs if r[1:] == k}) == 1 for k in {r[1:] for r in rs}))
Cb = [("1", "b"), ("cal", "b")]
claims.append(("line 451: unedited, the readings do not identify x", readings(bal, "1", "b", bal_solver) is False))
claims.append(("line 451: under the calibration of b_A, the readings identify x", readings(bal, "cal", "b", bal_solver) is True))
claims.append(("line 451: every read port assigned, every assigner constrains its port, and the calibration witnesses", nc(bal, Cb, bal_solver) == "witness"))

# Line 467: 3x3 matrices with entries in {-1,0,1}; skewness component on the entries, one
# component per Leibniz product assigning its product port, the sum assigning det.
idx = [(i, j) for i in range(3) for j in range(3)]
perms = list(itertools.permutations(range(3)))
def sign(p):
    s = 1
    for i in range(3):
        for j in range(i + 1, 3):
            if p[i] > p[j]:
                s = -s
    return s
def skew_solver(org, a, b):
    out = []
    for vals in itertools.product((-1, 0, 1), repeat=9):
        z = {f"a{i}{j}": v for (i, j), v in zip(idx, vals)}
        for k, p in enumerate(perms):
            z[f"p{k}"] = sign(p) * z[f"a0{p[0]}"] * z[f"a1{p[1]}"] * z[f"a2{p[2]}"]
        z["det"] = sum(z[f"p{k}"] for k in range(6))
        if all(org.rel(c, a, b)(z) for c in org.comps):
            out.append(z)
    return out
doms = {f"a{i}{j}": (-1, 0, 1) for (i, j) in idx}
doms.update({f"p{k}": (-1, 0, 1) for k in range(6)})
doms["det"] = tuple(range(-6, 7))
comps = {"Skew": (tuple(f"a{i}{j}" for (i, j) in idx),
                  {("1", "f"): lambda z: all(z[f"a{i}{j}"] == -z[f"a{j}{i}"] for (i, j) in idx),
                   ("rs", "f"): full})}
for k, p in enumerate(perms):
    comps[f"Prod{k}"] = ((f"a0{p[0]}", f"a1{p[1]}", f"a2{p[2]}", f"p{k}"),
                         {("1", "f"): (lambda k, p: lambda z: z[f"p{k}"] == sign(p) * z[f"a0{p[0]}"] * z[f"a1{p[1]}"] * z[f"a2{p[2]}"])(k, p)})
comps["Sum"] = (tuple(f"p{k}" for k in range(6)) + ("det",), {("1", "f"): lambda z: z["det"] == sum(z[f"p{k}"] for k in range(6))})
assign = {f"p{k}": f"Prod{k}" for k in range(6)}
assign["det"] = "Sum"
skew = Org(doms, comps, assign, {"1": set(), "rs": {"Skew"}}, ("det",), lambda rs: not any(r[0] != 0 for r in rs))
Ck = [("1", "f"), ("rs", "f")]
claims.append(("line 467: unedited, no invertible matrix in the family", readings(skew, "1", "f", skew_solver) is True))
claims.append(("line 467: with skewness removed, I_3 is in the family", any(z["det"] != 0 for z in skew_solver(skew, "rs", "f"))))
claims.append(("line 467: det assigned by the sum, every assigner constrains its port, and removal of skewness witnesses", nc(skew, Ck, skew_solver) == "witness"))

# --- Repair round (rulings 7 and 17 of the closing batch) ---------------------------------------
# Ceases to be determined (ruling 7 (i), ruling 17): Coin fixes x = 0, Bridge y = x; the edit
# 'free' replaces Coin by the full relation, so y is no longer a single value though solutions
# remain; the edit 'kill' replaces Coin by the empty relation, so no solution remains.
det = Org({"x": B, "y": B},
          {"Coin": (("x",), {("1", "b0"): lambda z: not z["x"], ("free", "b0"): full, ("kill", "b0"): lambda z: False}),
           "Bridge": (("x", "y"), {("1", "b0"): lambda z: z["y"] == z["x"]})},
          {"x": "Coin", "y": "Bridge"}, {"1": set(), "free": {"Coin"}, "kill": {"Coin"}}, ("y",),
          lambda rs: frozenset(rs))
claims.append(("ceases to be determined: under 'free' the answer claimed single has two values and solutions remain: a witness",
               nc(det, [("1", "b0"), ("free", "b0")]) == "witness" and len(readings(det, "free", "b0")) == 2))
claims.append(("a pair at which no solution remains ('kill') is no witness under R5.10, though the answer differs there",
               nc(det, [("1", "b0"), ("kill", "b0")]) == "fails" and readings(det, "kill", "b0") != readings(det, "1", "b0")))


# Nontrivial transports (ruling 17). Target D: Coin on x, Bridge y = x, edit flip replaces Coin;
# query reads y; contract {(1,b0),(flip,b0)}. Each candidate E renames the ports, translates the
# edit and the boundary, and is checked for (F2) and (A) at the translated pairs before the rule
# of line 354 is applied to E at those pairs (tau(1) = 1, so (1,b) translates to (1,sigma(b))).
D = genuine(False)
CD = [("1", "b0"), ("flip", "b0")]


def f2_and_a(D, E, CD, pi, tau, sigma):
    """(F2): the image of Sol_D under pi, projected onto E's ports, is Sol_E at the translated
    pair; (A): the induced answers agree. Every port of E is in V<Gamma> here."""
    for (a, b) in CD:
        img = {tuple(pi(z)[p] for p in E.domains) for z in D.sol(a, b)}
        sol_e = {tuple(z[p] for p in E.domains) for z in E.sol(tau[a], sigma[b])}
        if img != sol_e:
            return False
        if frozenset(readings(D, a, b)) != frozenset(readings(E, tau[a], sigma[b])):
            return False
    return True


def cand(kind):
    X, Y, Mid = ("u", "v"), (0, 1, 2), (10, 11)
    enc = {False: "u", True: "v"}
    if kind in ("range", "range bundled"):
        comps = {"Coin'": (("X",), {("1", "c0"): lambda z: z["X"] == "u", ("flip'", "c0"): lambda z: z["X"] == "v"}),
                 "Bridge'": (("X", "Y"), {("1", "c0"): lambda z: z["Y"] == (0 if z["X"] == "u" else 1)}),
                 # an assembly-background component the target does not have
                 "Range": (("Y",), {("1", "c0"): lambda z: z["Y"] != 2, ("flip'", "c0"): full})}
        repl = {"Coin'"} if kind == "range" else {"Coin'", "Range"}
        E = Org({"X": X, "Y": Y}, comps, {"X": "Coin'", "Y": "Bridge'"}, {"1": set(), "flip'": repl}, ("Y",),
                lambda rs: frozenset((y,) for (y,) in rs))
        pi = lambda z: {"X": enc[z["x"]], "Y": int(z["y"])}
    else:
        comps = {"Coin'": (("X",), {("1", "c0"): lambda z: z["X"] == "u", ("flip'", "c0"): lambda z: z["X"] == "v"}),
                 # an intermediate port M and two components the target does not have
                 "Copy1": (("X", "M"), {("1", "c0"): lambda z: z["M"] == (10 if z["X"] == "u" else 11)}),
                 "Copy2": (("M", "Y"), {("1", "c0"): lambda z: z["Y"] == z["M"] - 10,
                                        ("flip'", "c0"): lambda z: z["Y"] == 1})}
        repl = {"Coin'"} if kind == "split" else {"Coin'", "Copy2"}
        E = Org({"X": X, "M": Mid, "Y": Y}, comps, {"X": "Coin'", "M": "Copy1", "Y": "Copy2"},
                {"1": set(), "flip'": repl}, ("Y",), lambda rs: frozenset((y,) for (y,) in rs))
        pi = lambda z: {"X": enc[z["x"]], "M": 10 + int(z["y"]), "Y": int(z["y"])}
    return E, pi


# the target's readings are booleans; compare as integers
D.answer = lambda rs: frozenset((int(y),) for (y,) in rs)
tau, sigma = {"1": "1", "flip": "flip'"}, {"b0": "c0"}
CE = [("1", "c0"), ("flip'", "c0")]
for kind, expect, text in [
        ("range", "witness", "renamed ports and a background component Range (Y != 2) the target lacks, not replaced: a witness"),
        ("range bundled", "fails", "the same candidate whose translation of flip also replaces Range, which constrains Y: no witness, though the target's edit replaces only Coin (a cost: the rule reads the candidate's own translation)"),
        ("split", "witness", "an intermediate port M and components Copy1, Copy2 the target lacks, flip translated as replacing Coin' only: a witness"),
        ("split overwrite", "fails", "the same candidate whose translation of flip also overwrites Copy2, which assigns Y: no witness, though (F2) and (A) hold")]:
    E, pi = cand(kind)
    claims.append((f"translated: {kind}: (F2) and (A) hold at the translated pairs", f2_and_a(D, E, CD, pi, tau, sigma)))
    claims.append((f"translated: {text}", nc(E, CE) == expect))


# Line 467 with skewness substituted into the products (the sceptic's reading of the candidate):
# the products read the upper entries, with a_ji = -a_ij and zero diagonal built in; removal of
# skewness replaces the products by the unsubstituted ones. No product has det in its footprint.
def skew_sub_solver(org, a, b):
    out = []
    for vals in itertools.product((-1, 0, 1), repeat=9):
        z = {f"a{i}{j}": v for (i, j), v in zip(idx, vals)}
        ok = True
        for k, p in enumerate(perms):
            fp, tab = org.comps[f"Prod{k}"]
            z[f"p{k}"] = (tab[("1", b)] if a == "1" else tab[(a, b)])(z)
        z["det"] = sum(z[f"p{k}"] for k in range(6))
        if all(org.rel(c, a, b)(z) for c in org.comps if not c.startswith("Prod")):
            out.append(z)
    return out


def ent(z, i, j, substituted):
    if not substituted:
        return z[f"a{i}{j}"]
    if i == j:
        return 0
    return z[f"a{i}{j}"] if i < j else -z[f"a{j}{i}"]


comps2 = {}
for k, p in enumerate(perms):
    comps2[f"Prod{k}"] = (tuple(f"a{i}{j}" for (i, j) in idx) + (f"p{k}",),
                          {("1", "f"): (lambda p: lambda z: sign(p) * ent(z, 0, p[0], True) * ent(z, 1, p[1], True) * ent(z, 2, p[2], True))(p),
                           ("rs", "f"): (lambda p: lambda z: sign(p) * ent(z, 0, p[0], False) * ent(z, 1, p[1], False) * ent(z, 2, p[2], False))(p)})
comps2["Sum"] = comps["Sum"]


class SkewSub(Org):
    def rel(self, comp, a, b):
        if comp.startswith("Prod"):
            fp, tab = self.comps[comp]
            k = int(comp[4:])
            fn = tab[(a, b)] if comp in self.edits.get(a, set()) else tab[("1", b)]
            return lambda z, k=k, fn=fn: z[f"p{k}"] == fn(z)
        return Org.rel(self, comp, a, b)


skew2 = SkewSub(doms, comps2, assign, {"1": set(), "rs": {f"Prod{k}" for k in range(6)}}, ("det",),
                lambda rs: not any(r[0] != 0 for r in rs))
claims.append(("line 467, skewness substituted into the products: unedited, no invertible matrix", readings(skew2, "1", "f", skew_sub_solver) is True))
claims.append(("line 467, skewness substituted: removal of skewness replaces the products, none of which assigns or constrains det, and witnesses",
               nc(skew2, Ck, skew_sub_solver) == "witness"))

# Amendment 5.08 as corrected: the setting relation {z : z_v in S_v} on a footprint {v, u, w}
# constrains no port other than v, for every proper subset S_v of X_v, the empty one included;
# it constrains v exactly when S_v is nonempty.
fpdoms = {"v": (0, 1, 2), "u": B, "w": B}
set_ok = True
for r in range(0, 3):
    for S in itertools.combinations((0, 1, 2), r):
        o = Org(fpdoms, {"Set": (("v", "u", "w"), {("1", "b"): (lambda S: lambda z: z["v"] in S)(S)})}, {}, {"1": set()}, (), None)
        if o.constrains("Set", "u", "1", "b") or o.constrains("Set", "w", "1", "b"):
            set_ok = False
        if o.constrains("Set", "v", "1", "b") != (len(S) > 0):
            set_ok = False
claims.append(("5.08: the setting relation constrains no port other than v for every proper target set, the empty one included, and constrains v exactly when the set is nonempty", set_ok))

ok = True
for text, holds in claims:
    print(("HOLDS  " if holds else "FAILS  ") + text)
    ok = ok and holds
sys.exit(0 if ok else 1)
