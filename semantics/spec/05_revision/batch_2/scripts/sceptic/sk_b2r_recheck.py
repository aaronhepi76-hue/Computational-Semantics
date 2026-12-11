"""Second sceptic, batch 2 of the CFS revision: re-check after the repair round.

Bears on:
- Amendment 2.03 as corrected (question R2.8, option A, the answer recorded, left to the
  recommendation): claim R1, the first sceptic's case T1, encoded independently of the repair
  agent's script, and a one-port control.
- Amendment 2.26 as corrected, with amendment 2.08 (question R2.5, option A): claim S1, the
  case of finding A-03 read on draft line 219 and draft line 714 together.
- Amendment 2.15 as corrected (question R2.11, option A drafted): claim E1, the limited
  inference of draft line 323, including a port of S that lies in no footprint.
- Amendments 2.13 and 2.24 with the completion rule of draft line 714 (question R2.4,
  option B; question R2.1, option A), against Derivation 10's closing claim as amendments
  2.30 and 2.33 leave it: claim I1, an undeclared interpretation unsettles (R).
- Amendment 2.33 (Derivation 10, readout of S_1): claim D1, (F2) on the readout's occupancy
  port at an occlusion pair holds only if the translation of the occlusion edits the readout.
- Section 9, point 5 of the amendments file (the table of ruling 5): claim W1, the bell beside
  the tide under the narrower exception, with a contract that holds a changed rule of the
  restating component, as the row for later line 370 does.

Definitions encoded (line numbers of the candidate draft built for this re-check, and of the
later text where unchanged):
- Draft line 121: an edit sets a port v when it replaces the component assigning v by the
  cylinder of a proper subset of X_v on that component's footprint; deleting sets no port; a
  changed rule that is not such a cylinder sets no port.
- Draft line 133 (2.03 as corrected): a role comparison reads an edit that sets a port only
  when it sets every port assigned by each component it replaces; where the only edits of C a
  condition would read are left unread, the condition is unknown.
- Draft line 138 and draft line 150: the second condition of downstream.
- Draft line 219 and draft line 714 (2.08, 2.26 as corrected): a scope is missing only when the
  target's admitted changes have not been supplied; a silent exclusion fails non-vacuity; a
  verdict depending on a missing input is unsettled.
- Later line 319 (expectation on S as a whole), draft line 340 ((F2) on the assembled
  organization), draft line 348 (reading and operation), draft line 323 (the limit).
- Draft line 299 and draft line 301 ((R) with the agreement conjunct), draft line 712 (the
  interpretation is a declared input), draft line 714 (completion).
- Draft line 354 (2.19, option A of R2.9) and the narrower exception of ruling 5.

Every case is hand-sized, or a small exhaustive universe stated at the claim; this is evidence
and not a proof.  Runs in well under a second.  Standard library only; it does not import the
harness.  Prints one line per claim; exits 0 only if every claim the script supports holds.
"""

from __future__ import annotations

import itertools
import sys

RESULTS: list[bool] = []


def claim(name: str, ok: bool, text: str) -> None:
    RESULTS.append(ok)
    print(f"{'HOLDS' if ok else 'FAILS'} {name}: {text}")


B = (0, 1)


def sols(domains, rels):
    """Valuations every relation accepts.  rels: list of predicates (None = deleted)."""
    ps = list(domains)
    out = []
    for vals in itertools.product(*(domains[p] for p in ps)):
        z = dict(zip(ps, vals))
        if all(r is None or r(z) for r in rels):
            out.append(z)
    return out


def proj(ss, port):
    return frozenset(z[port] for z in ss)


# ---------------------------------------------------------------- R1: case T1 under 2.03
# Ports u, w, x in {0,1}.  Component cu assigns u (free); component c assigns w and x with
# w == u and x == 0.  The edit e_w sets w alone to {1}: it replaces c by the cylinder on w,
# which frees x.  The contract C holds (1,b) and (e_w,b).
domains = {"u": B, "w": B, "x": B}
cu = lambda z: True
c = lambda z: z["w"] == z["u"] and z["x"] == 0
assigns = {"u": "cu", "w": "c", "x": "c"}
e_w = {"c": lambda z: z["w"] == 1}            # replaces c, sets w only


def second_condition(edits, assigns_):
    """Draft lines 133, 138, 150, as corrected: each edit sets w alone, replacing only the
    component assigning w.  Read only if it sets every port of each component it replaces."""
    read, unread = [], []
    for comps_replaced, sets in edits:
        assigned = {p for p, cc in assigns_.items() if cc in comps_replaced}
        (read if assigned <= sets else unread).append((comps_replaced, sets))
    if not read and unread:
        return "unknown"
    if not read:
        return "fails"
    return "read"


v_two = second_condition([({"c"}, {"w"})], assigns)
# Control: w and x in separate components (cw: w == u; cx: x == 0).
v_one = second_condition([({"cw"}, {"w"})], {"u": "cu", "w": "cw", "x": "cx"})
# Intervention on w alone that keeps x's assignment: u's values unchanged.
base_u = proj(sols(domains, [cu, c]), "u")
keep_x_u = proj(sols(domains, [cu, lambda z: z["w"] == 1 and z["x"] == 0]), "u")
claim("R1", v_two == "unknown" and v_one == "read" and base_u == keep_x_u,
      "case T1 (w and x assigned by one component, w = u, x = 0): under draft line 133 as "
      "corrected the second condition of w downstream of u is unknown, not failed; with w "
      "and x in separate components the same edit is read, as before the rule")

# ---------------------------------------------------------------- S1: finding A-03
# Admitted changes supplied {a1, a2}; contract {a1}; no scope stated.


def nonvacuity(admitted, contract, stated_scope_excludes):
    return all(a in contract or a in stated_scope_excludes for a in admitted)


def verdict_corrected(admitted_supplied, admitted, contract, scope):
    # draft line 714 as corrected: the scope is missing only when the admitted changes
    # have not been supplied.  Here they are supplied, so scope is not missing: no
    # stated scope means nothing is excluded by a stated scope (draft line 219: silent).
    if admitted_supplied:
        return "holds" if nonvacuity(admitted, contract, scope or set()) else "fails"
    raise AssertionError


def verdict_as_drafted(admitted, contract, scope):
    # 2.26 as first drafted: an unstated scope is a missing input; completions are the
    # scopes that could be stated, each excluding some subset of the admitted changes.
    if scope is not None:
        return "holds" if nonvacuity(admitted, contract, scope) else "fails"
    vs = set()
    rest = [a for a in admitted if a not in contract]
    for r in range(len(rest) + 1):
        for s in itertools.combinations(rest, r):
            vs.add("holds" if nonvacuity(admitted, contract, set(s)) else "fails")
    return vs.pop() if len(vs) == 1 else "unsettled"


adm, con = {"a1", "a2"}, {"a1"}
claim("S1", verdict_corrected(True, adm, con, None) == "fails"
      and verdict_as_drafted(adm, con, None) == "unsettled",
      "finding A-03 (admitted changes supplied, one left out, no scope stated): draft lines "
      "219 and 714 as corrected give one verdict, failure of non-vacuity; 2.26 as first "
      "drafted gave unsettled")

# ---------------------------------------------------------------- E1: draft line 323
# Universe: D has port u in {0,1} with a nonempty relation (3); S has port w with an active
# component k (3 nonempty relations) and a port f in {0,1} lying in no footprint; no other
# component.  pi: u -> w (4 maps).  Reading of w (4 maps), operation on the set (4).
# (F2): proj_w pi[Sol_D] == Sol_{S|<Gamma>} on w.  Expectation read on S as a whole.
rels = [lambda z, a=a: z in a for a in ({0}, {1}, {0, 1})]
maps = [dict(zip(B, m)) for m in itertools.product(B, repeat=2)]
ops = [lambda s: frozenset(s), lambda s: 1 in s, lambda s: len(s), lambda s: len(s) == 0]
checked = bad = 0
for dr, kr, pi, nu, op in itertools.product(({0}, {1}, {0, 1}), ({0}, {1}, {0, 1}), maps,
                                            maps, ops):
    image = {pi[u] for u in dr}
    if image != kr:
        continue                                    # (F2) fails: not faithful
    # induced reading well defined: same image -> same reading
    well = all(nu[u1] == nu[u2] or pi[u1] != pi[u2] for u1 in dr for u2 in dr)
    if not well:
        continue
    induced = {pi[u]: nu[u] for u in dr}
    target = op({nu[u] for u in dr})
    s_whole = [(w, f) for w in kr for f in B]       # f free: lies in no footprint
    expect = op({induced[w] for (w, f) in s_whole})
    checked += 1
    bad += expect != target
claim("E1", checked > 0 and bad == 0,
      f"draft line 323 as corrected: over {checked} faithful cases with an induced reading, "
      "where S has no component outside its active set and its background but has a port in "
      "no footprint, the expectation read on S as a whole is right (exhaustive on this "
      "universe)")

# ---------------------------------------------------------------- I1: undeclared interpretation
# (R) at draft line 301: exists t [Prod & Faithful & (tau x sigma)|C_o = iota & Dir].
# Carrier contract C_o = {p0 (identity pair), p1}; content contract C_c = {q0 (identity), q1}.
# The produced transport translates p0 -> q0 and p1 -> q1; Prod, Faithful and Dir hold.
# Completions of an undeclared iota: maps C_o -> C_c preserving the identity pair.
trans = {"p0": "q0", "p1": "q1"}
completions = [{"p0": "q0", "p1": q} for q in ("q0", "q1")]
rv = {iota == trans for iota in completions}
unsettled = len(rv) > 1
declared = (trans == trans)
claim("I1", unsettled and declared,
      "an (R) claim whose transport is produced, faithful and directed is unsettled while its "
      "interpretation is undeclared (one completion agrees with the translation, one does not; "
      "draft lines 301, 712, 714), and holds once the interpretation is declared to be the "
      "translation; Derivation 10 declares no interpretation")

# ---------------------------------------------------------------- D1: Derivation 10 readout
# One thing on cells {0,1,2}: position s0 = 0, velocity 1, position at the next step p1 = 1.
# P's sensory component assigns occ1 = p1, or -1 (empty) when cell p1 is occluded.
# S_1: persistence q1 = q0 + v (Gamma), readout r1 = q1 (assembly background), as draft line
# 841 words it ("assigns the occupancy of the cells from the things' positions").
# Occlusion of cell 1 is the pair checked.  pi: identity on positions, occ1 -> r1.
dP = {"s0": (0, 1, 2), "v": (0, 1), "p1": (0, 1, 2), "occ1": (-1, 0, 1, 2)}
initP = lambda z: z["s0"] == 0 and z["v"] == 1
contP = lambda z: z["p1"] == min(2, z["s0"] + z["v"])
sens_occ = lambda z: z["occ1"] == (-1 if z["p1"] == 1 else z["p1"])
target_occ = proj(sols(dP, [initP, contP, sens_occ]), "occ1")
dS = {"q0": (0, 1, 2), "v": (0, 1), "q1": (0, 1, 2), "r1": (-1, 0, 1, 2)}
initS = lambda z: z["q0"] == 0 and z["v"] == 1
pers = lambda z: z["q1"] == min(2, z["q0"] + z["v"])
readout = lambda z: z["r1"] == z["q1"]
readout_occ = lambda z: z["r1"] == (-1 if z["q1"] == 1 else z["q1"])
model_unchanged = proj(sols(dS, [initS, pers, readout]), "r1")
model_edited = proj(sols(dS, [initS, pers, readout_occ]), "r1")
claim("D1", target_occ != model_unchanged and target_occ == model_edited,
      "Derivation 10 with amendment 2.33: at the occlusion pair, (F2) on the readout's "
      "occupancy port fails if the translation leaves the readout as it is and holds if it "
      "translates the occlusion into the matching edit of the readout, which the derivation "
      "does not state")

# ---------------------------------------------------------------- W1: bell, narrower exception
# Bell beside the tide (as in b2r_block_witness_wordings.py, case 6), but the contract also
# holds a changed rule of the restating component cq, q == x (a rule, not a cylinder: it sets
# no port; cq is given the footprint (q, x)), as the row for later line 370 does.
dB = {"q": B, "x": B, "r": B}
comps = {"cq": lambda z: z["q"] == 1, "cx": lambda z: z["x"] == 0,
         "bell": lambda z: z["r"] == z["x"]}
gamma = {"cq", "cx", "bell"}


def answer(repl):
    rr = [repl.get(k, v) if k in repl else v for k, v in comps.items()]
    return proj(sols(dB, rr), "q")


def witness(contract, wording):
    base = answer({})
    for repl in contract:
        if not set(repl) & gamma:
            continue
        if wording == "A" and "cq" in repl:
            continue
        if wording == "N" and "cq" in repl and repl["cq"] is None:
            continue
        if answer(repl) != base:
            return True
    return False


contract6 = [{"cx": lambda z: z["x"] == 1}, {"bell": lambda z: z["r"] == 1 - z["x"]},
             {"cq": None}]
contract6r = contract6 + [{"cq": lambda z: z["q"] == z["x"]}]
claim("W1", not witness(contract6, "N") and witness(contract6r, "N")
      and not witness(contract6r, "A"),
      "the bell beside the tide fails the block witness under the narrower exception on the "
      "contract of the repair's table, and passes under it once the contract holds a changed "
      "rule of the restating component, as the row for later line 370 does; under option A it "
      "fails on both")

print(f"{sum(RESULTS)} of {len(RESULTS)} claims hold")
sys.exit(0 if all(RESULTS) else 1)
