#!/usr/bin/env python3
"""Second sceptic's re-check of the closing batch after its repair round (LLM-assisted).

Bears on: amendment 5.08 (the empty target set; H-01, ruling 5), amendments 5.32 and
5.58 (FR-13; the owner's answer to R5.3, ruling 6, and the answer recorded for R5.11,
candidate (a), ruling 8), amendment 5.56 (H-01; the answer recorded for R5.10,
option 1, ruling 7), amendment 5.17 as corrected (H-01; ruling 17, a transport that is
many-to-one on edits), and amendment 5.64 (Derivation 10; ruling 13, the declared
inputs that (New) reads through amendment 5.29, the answer recorded for R5.6).

Definitions encoded, all lines of the candidate draft built for the re-check
(.superpowers/audit/2026-12-10-revision/revision/closing_batch/candidate_recheck/):
- draft line 121: "constrains" at a pair and on a set of pairs; a setting relation
  {z : z_v in S_v} on a footprint, S_v a proper subset of X_v (possibly empty);
- draft line 354: the rule of non-circular dependence (every port the query reads is
  assigned; every assigner constrains its port on the translated pairs; a witness whose
  translated edit replaces no assigner or constrainer of a read port, whose unedited pair
  is in C, at whose translation the assembled candidate has a solution, and under which
  the answer differs);
- draft lines 549, 559 to 563: the repertoire and (New), read with the completion rule of
  draft line 714 (a verdict is unsettled when two ways of supplying a missing input give
  different verdicts);
- draft line 584: a creative critical episode contains an instance of (G) delimited at some
  e' before or at e within the episode, connected to its inquiry by its content being in
  Result(Delta);
- draft lines 601 to 604: (EK), of which only the time order, Origin at e_c and
  c in Result(Delta) are encoded.

Everything here is a stated case or an exhaustive search of a small stated universe; a
search that finds no counterexample is evidence, not a proof. Standard library only; the
harness is neither imported nor run. A plain run takes well under a second.
"""
import itertools
import sys

results = []


def claim(text, ok):
    results.append(ok)
    print(("HOLDS  " if ok else "FAILS  ") + text)


# ---------------------------------------------------------------- draft line 121
def constrains(rel, ports, domains, v):
    """rel: set of valuation tuples over ports; True if rel contains a valuation and omits
    another that differs from it at v alone (draft line 121)."""
    i = ports.index(v)
    for z in rel:
        for x in domains[v]:
            if x != z[i]:
                z2 = z[:i] + (x,) + z[i + 1:]
                if z2 not in rel:
                    return True
    return False


def setting_cases():
    for n_other in (0, 1, 2):
        for size in (2, 3):
            ports = ["v"] + ["u%d" % k for k in range(n_other)]
            domains = {p: list(range(size)) for p in ports}
            allvals = list(itertools.product(*[domains[p] for p in ports]))
            for r in range(0, size):  # proper subsets only: sizes 0 .. size-1
                for S in itertools.combinations(range(size), r):
                    rel = {z for z in allvals if z[0] in S}
                    yield ports, domains, rel, set(S)


ok_other = True
ok_v = True
n = 0
for ports, domains, rel, S in setting_cases():
    n += 1
    if any(constrains(rel, ports, domains, p) for p in ports if p != "v"):
        ok_other = False
    if constrains(rel, ports, domains, "v") != bool(S):
        ok_v = False
claim("5.08 corrected: every setting relation, the empty target set included, constrains "
      "no port other than v (%d cases)" % n, ok_other)
claim("5.08 corrected: the setting relation constrains v exactly when its target set is "
      "nonempty, so which edits set a port is unchanged by the new words", ok_v)


# ------------------------------------------------- draft lines 559 to 563, 584, 601 to 604
def new_at(deploy_times, e_prime):
    """(New) at e': no recoding of c is deployable before e'.  deploy_times: the states at
    which a content carried onto c by a recoding is deployable."""
    return all(t >= e_prime for t in deploy_times)


def cce_instance_corrected(start, e, instances, result):
    """Draft line 584 after 5.32 and 5.58: some instance (content, e') with
    start <= e' <= e and content in Result(Delta)."""
    return any(start <= ep <= e and c in result for (c, ep) in instances)


def cce_instance_pinned(e, instances):
    """5.32 as first drafted: an instance of (G) at e itself."""
    return any(ep == e for (_, ep) in instances)


# The first sceptic's timeline: episode starts at 1, c built at e_c = 2, deployed at
# xi' = 3, episode delimited at e = 5; no other content originates.
start, e_c, xi1, e = 1, 2, 3, 5
deploy_c = [xi1]
instances = [("c", t) for t in range(0, 7) if t == e_c and new_at(deploy_c, t)]
claim("ruling 6 timeline: (EK)'s Origin of c at e_c holds (New at e_c)",
      new_at(deploy_c, e_c))
claim("ruling 6 timeline: with the pin of 5.32 as first drafted, no instance at e exists",
      not cce_instance_pinned(e, [("c", t) for t in range(0, 7) if new_at(deploy_c, t)
                                  and t == e]))
claim("ruling 6 timeline: under the corrected words of draft line 584 the instance at e_c "
      "is an instance within the episode, so (EK) is not narrowed",
      cce_instance_corrected(start, e, instances, {"c"}))

# Exhaustive: over every order start <= e_c <= xi' <= e within 0..6, and every Result that
# contains c, (EK)'s own conjuncts (Origin of c at e_c, c in Result) meet the corrected
# clause of draft line 584 with no further condition.
ok = True
count = 0
for s0, ec, x1, ee in itertools.product(range(7), repeat=4):
    if not (s0 <= ec <= x1 <= ee):
        continue
    for extra in ([], ["d"]):
        result = {"c", *extra}
        inst = [("c", ec)] if new_at([x1], ec) else []
        count += 1
        if not cce_instance_corrected(s0, ee, inst, result):
            ok = False
claim("R5.11 candidate (a): wherever (EK)'s Origin at e_c lies within the episode and c is "
      "in Result(Delta), the connection of draft line 584 holds (%d orders searched)" % count,
      ok)

# Candidate (a) asks something only of an instance outside Result(Delta):
claim("R5.11 candidate (a): an instance whose content is not in Result(Delta) does not "
      "connect, as the words say",
      not cce_instance_corrected(1, 5, [("d", 2)], {"c"}))


# --------------------------------------------- Derivation 10, (New) at e_c (draft line 563)
def in_repertoire(task_declared_nontrivial, judgment_stated, faithful_directed):
    """Draft line 549: c' is in the repertoire at a state when Deploy holds for some
    declared use task in a nontrivial use respect, which needs the integration judgment."""
    return faithful_directed and task_declared_nontrivial and judgment_stated


def new_verdict(prior_ways):
    """(New) for c at e_c, where one prior content c' is a recoding of c held before e_c,
    under each way of supplying its unstated deployment inputs (draft line 714)."""
    verdicts = {not in_repertoire(*w) for w in prior_ways}
    return "settled " + str(verdicts.pop()) if len(verdicts) == 1 else "unsettled"


ways_unstated = [(t, j, True) for t in (False, True) for j in (False, True)]
claim("Derivation 10: if s held, before e_c, a recoding of c that its own (R) transport "
      "carries and whose use task and integration judgment are unstated, (New) at e_c is "
      "unsettled (draft line 563)", new_verdict(ways_unstated) == "unsettled")
claim("Derivation 10: with no such prior content, or with its deployment inputs stated, "
      "(New) at e_c is settled",
      new_verdict([(False, False, True)]) == "settled True"
      and new_verdict([(True, True, False)]) == "settled True")


# ------------------------------------------- draft line 354: a many-to-one translation
def sols(ports, domains, comps, edit):
    out = []
    for z in itertools.product(*[domains[p] for p in ports]):
        val = dict(zip(ports, z))
        if all(tuple(val[p] for p in fp) in rel(edit) for (fp, rel, _) in comps.values()):
            out.append(val)
    return out


def comp_rel_at(comp, edit):
    return comp[1](edit)


# Target D: x assigned by Coin (x=0, replaced by flipA and flipB with x=1), y assigned by
# Bridge (y = x). Query reads y. Contract C = {1, flipA, flipB} at one boundary.
D_ports = ["x", "y"]
D_dom = {"x": [0, 1], "y": [0, 1]}
D_comps = {
    "Coin": (("x",), lambda a: {(1,)} if a in ("flipA", "flipB") else {(0,)}, "x"),
    "Bridge": (("x", "y"), lambda a: {(0, 0), (1, 1)}, "y"),
}
D_repl = {"1": set(), "flipA": {"Coin"}, "flipB": {"Coin"}}
C = ["1", "flipA", "flipB"]

# Candidate E: ports X, Y renamed; tau sends flipA and flipB to one edit "flip".
E_ports = ["X", "Y"]
E_dom = {"X": [0, 1], "Y": [0, 1]}
E_comps = {
    "Coin'": (("X",), lambda a: {(1,)} if a == "flip" else {(0,)}, "X"),
    "Bridge'": (("X", "Y"), lambda a: {(0, 0), (1, 1)}, "Y"),
}
E_repl = {"1": set(), "flip": {"Coin'"}}
tau = {"1": "1", "flipA": "flip", "flipB": "flip"}
pi = {"x": "X", "y": "Y"}


def proj_image(D_sol):
    return sorted(tuple(sorted((pi[k], v) for k, v in z.items())) for z in D_sol)


def as_key(E_sol):
    return sorted(tuple(sorted(z.items())) for z in E_sol)


f2 = all(proj_image(sols(D_ports, D_dom, D_comps, a)) ==
         as_key(sols(E_ports, E_dom, E_comps, tau[a])) for a in C)
claim("many-to-one tau: (F2) holds at every pair of C (renamed ports, flipA and flipB "
      "translated to one edit)", f2)

read = ["Y"]
assign = {c[2]: name for name, c in E_comps.items()}
translated = sorted(set(tau[a] for a in C))
req1 = all(p in assign for p in read)
req2 = all(any(constrains(comp_rel_at(E_comps[name], a), list(E_comps[name][0]),
                          E_dom, port) for a in translated)
           for port, name in assign.items())


def answer(edit):
    return frozenset(z["Y"] for z in sols(E_ports, E_dom, E_comps, edit))


def is_witness(a):
    ta = tau[a]
    if not E_repl[ta]:
        return False
    for name in E_repl[ta]:
        fp = list(E_comps[name][0])
        if assign.get("Y") == name:
            return False
        if "Y" in fp and any(constrains(comp_rel_at(E_comps[name], t), fp, E_dom, "Y")
                             for t in translated):
            return False
    if not sols(E_ports, E_dom, E_comps, ta):
        return False
    return answer(ta) != answer("1")


claim("many-to-one tau: both requirements of draft line 354 hold on the translated pairs",
      req1 and req2)
claim("many-to-one tau: flipA and flipB give one verdict, each a witness, since the rule "
      "reads the one translated edit", is_witness("flipA") and is_witness("flipB"))

# (F2) carries emptiness: where (F2) holds the assembled candidate has a solution at the
# translated pair exactly when the target has one at the pair, so the condition of R5.10
# gives one verdict for every faithful candidate of a target.
ok = True
for size in (1, 2, 3):
    for k in range(0, size + 1):
        for D_sol in itertools.combinations(range(size), k):
            for mapping in itertools.product(range(2), repeat=size):
                E_sol = {mapping[z] for z in D_sol}
                if bool(D_sol) != bool(E_sol):
                    ok = False
claim("R5.10 under (F2): the image of a nonempty solution set is nonempty and of an empty "
      "one empty, so the condition gives one verdict for every faithful candidate", ok)

sys.exit(0 if all(results) else 1)
