r"""Batch 4 repair round: the sufficient condition for an inert added pair (amendment 4.23).

Bears on: findings A-04 and C-01; question R4.7 (option A, the answer recorded, left to the
recommendation); ruling 5 of batch 4; amendments 4.23 (draft line 572) and 4.53 (draft
line 803). LLM-assisted.

Definitions encoded (draft lines of the candidate draft
.superpowers/audit/2026-12-10-revision/revision/batch_4/candidate/cfs_revision_draft.md):
  (O), lines 111 to 119: solutions are the valuations every component relation accepts.
  (F1), line 334, and (F2), line 340: with one target component, one model component, the
    identity port map and an anchor exposing its one port, both say
    Sol_E(tau(a), sigma(b)) = pi[Sol_D(a, b)] at every pair of the contract; tau(1) = 1.
  (A) and the induced reading, line 348: Ans_p(a,b) = gamma(nu_p[Sol_D(a,b)]), nu_p may read
    the pair, gamma does not; the induced reading must be well defined for two solutions at
    one pair, or at two pairs of C with one translation.
  Line 572 (amendment 4.23 as repaired): an addition is inert when removing it changes no
    candidate; an added pair is inert when it has a matched pair in the contract at the same
    boundary (a pair already there, or the unedited pair of that boundary where that pair is
    itself in the contract), the target's solutions under it are those under the matched
    pair, and the query reads each solution at the added pair as at the matched pair.

The reading of "inert" is the sceptic's (sk_b4_inert_cases.py): every candidate on the
smaller contract has a translation of the added pair that satisfies the conditions there.

Universe (complete enumeration; a plain run takes a few seconds): target with one port u in
{0,1} and one component; edits {1, a', a}, all single (no composite edits); boundaries {b0}
for the duplicate search and {b0, b1} for the no-op search; every target relation at every
pair is any subset of {0,1}; model with one port, one component, edits {1, e1} or
{1, e1, e2} and boundaries {B0} (or {B0, B1}), every model relation any subset of {0,1};
queries: the plain reading, and readings nu(z,(e,b)) = (z, d(e)) for every dose map d on the
edits, each with gamma the identity on sets of readings or gamma forgetting the dose.

Claims (one line each; exit 0 only if all hold):
  1. Sceptic's case B: (a,b1), a no-op whose unedited pair (1,b1) is not in the contract,
     does not meet the repaired condition, and is not inert.
  2. Control B: with (1,b1) in the contract, the condition is met and the pair is inert.
  3. Sceptic's case Q: a renamed duplicate whose pair-reading answer differs does not meet
     the repaired condition, and is not inert.
  4. Control Q: with the plain reading, the duplicate meets the condition and is inert.
  5. Case Q' (found in this round): a renamed duplicate whose readings differ at a and a'
     while gamma forgets the difference, so that the answers agree, would meet the condition
     as ruling 5 words it (answer equal) and is NOT inert; it does not meet the repaired
     condition (readings equal). So the answer-only wording is unsound, and the reading-wise
     wording is the smallest sound alternative.
  6. Search, duplicate universe: every added pair (a,b0) that meets the repaired condition
     against a' is inert (no counterexample on this universe; evidence, not a proof).
  7. Search, no-op universe: every added no-op pair that meets the repaired condition through
     the unedited pair is inert (evidence on this universe).
  8. Search: an invariance contrast (solutions change, answer does not) that is not inert
     exists on this universe, so an unchanged answer alone does not make a pair inert.
"""
import itertools
import sys

VALS = (0, 1)
SUBSETS = [frozenset(s) for r in range(3) for s in itertools.combinations(VALS, r)]


def check_pair(target_rel, nu, gamma, model_rel, te, sb, edit, bnd, trans):
    s_d = target_rel[(edit, bnd)]
    s_e = model_rel[(te, sb)]
    if s_e != s_d:
        return False
    readings = {}
    for (tp, mp) in trans:
        for z in target_rel[tp]:
            readings.setdefault((mp, z), set()).add(nu(z, tp))
    if any(len(rs) > 1 for rs in readings.values()):
        return False
    ans_p = gamma({nu(z, (edit, bnd)) for z in s_d})
    got = set()
    for y in s_e:
        rs = readings.get(((te, sb), y))
        if rs is None:
            return False
        got |= rs
    return gamma(got) == ans_p


def satisfies(target_rel, nu, gamma, model_rel, tau, sigma, contract):
    trans = [((a, b), (tau[a], sigma[b])) for (a, b) in contract]
    return all(check_pair(target_rel, nu, gamma, model_rel, tau[a], sigma[b], a, b, trans)
               for (a, b) in contract)


def inert(target_rel, nu, gamma, small, added, edit_opts, bnd_opts):
    small_edits = sorted({a for a, _ in small})
    small_bnds = sorted({b for _, b in small})
    add_e, add_b = added
    for model_edits in edit_opts:
        for model_bnds in bnd_opts:
            pairs = [(e, b) for e in model_edits for b in model_bnds]
            for rels in itertools.product(SUBSETS, repeat=len(pairs)):
                model_rel = dict(zip(pairs, rels))
                for tv in itertools.product(model_edits, repeat=len(small_edits)):
                    tau = dict(zip(small_edits, tv))
                    if tau.get("1", "1") != "1":
                        continue
                    for sv in itertools.product(model_bnds, repeat=len(small_bnds)):
                        sigma = dict(zip(small_bnds, sv))
                        if not satisfies(target_rel, nu, gamma, model_rel, tau, sigma, small):
                            continue
                        e_opts = [tau[add_e]] if add_e in tau else list(model_edits)
                        b_opts = [sigma[add_b]] if add_b in sigma else list(model_bnds)
                        ok = False
                        for te in e_opts:
                            for sb in b_opts:
                                t2 = dict(tau); t2[add_e] = te
                                s2 = dict(sigma); s2[add_b] = sb
                                if satisfies(target_rel, nu, gamma, model_rel, t2, s2,
                                             small + [added]):
                                    ok = True
                                    break
                            if ok:
                                break
                        if not ok:
                            return False
    return True


def repaired_condition(target_rel, nu, small, added, matched):
    """Line 572 as repaired: matched pair in the contract at the same boundary, same
    solutions, and the reading of each solution at the added pair equal to its reading at
    the matched pair."""
    if matched not in small or matched[1] != added[1]:
        return False
    if target_rel[added] != target_rel[matched]:
        return False
    return all(nu(z, added) == nu(z, matched) for z in target_rel[added])


def ruling_wording(target_rel, nu, gamma, small, added, matched):
    """Ruling 5's wording: matched pair in the contract, same solutions, same answer."""
    if matched not in small or matched[1] != added[1]:
        return False
    if target_rel[added] != target_rel[matched]:
        return False
    return gamma({nu(z, added) for z in target_rel[added]}) == \
        gamma({nu(z, matched) for z in target_rel[matched]})


def nu_plain(z, pair):
    return z


def g_id(s):
    return frozenset(s)


def g_forget(s):
    return frozenset(x[0] if isinstance(x, tuple) else x for x in s)


def make_nu(dose):
    return lambda z, pair: (z, dose[pair[0]])


results = []


def claim(text, ok):
    results.append(ok)
    print(("HOLDS   " if ok else "FAILS   ") + text)


E1 = [["1", "e1"], ["1", "e1", "e2"]]

# 1, 2: the sceptic's case B and its control.
relB = {("1", "b0"): frozenset({0}), ("1", "b1"): frozenset({1}),
        ("a", "b0"): frozenset({0}), ("a", "b1"): frozenset({1})}
smallB = [("1", "b0")]
claim("case B: (a,b1) with (1,b1) not in the contract does not meet the repaired condition "
      "and is not inert",
      not repaired_condition(relB, nu_plain, smallB, ("a", "b1"), ("1", "b1"))
      and not inert(relB, nu_plain, g_id, smallB, ("a", "b1"), [["1", "e"]], [["B0", "B1"]]))
smallB2 = [("1", "b0"), ("1", "b1")]
claim("control B: with (1,b1) in the contract the condition is met and (a,b1) is inert",
      repaired_condition(relB, nu_plain, smallB2, ("a", "b1"), ("1", "b1"))
      and inert(relB, nu_plain, g_id, smallB2, ("a", "b1"), [["1", "e"]], [["B0", "B1"]]))

# 3, 4: the sceptic's case Q and its control.
relQ = {("1", "b0"): frozenset({0, 1}), ("a'", "b0"): frozenset({0}), ("a", "b0"): frozenset({0})}
smallQ = [("1", "b0"), ("a'", "b0")]
nuQ = make_nu({"1": 0, "a'": 0, "a": 1})
claim("case Q: a renamed duplicate whose pair-reading answer differs does not meet the "
      "repaired condition and is not inert",
      not repaired_condition(relQ, nuQ, smallQ, ("a", "b0"), ("a'", "b0"))
      and not inert(relQ, nuQ, g_id, smallQ, ("a", "b0"), E1, [["B0"]]))
claim("control Q: with the plain reading the duplicate meets the condition and is inert",
      repaired_condition(relQ, nu_plain, smallQ, ("a", "b0"), ("a'", "b0"))
      and inert(relQ, nu_plain, g_id, smallQ, ("a", "b0"), E1, [["B0"]]))

# 5: case Q', readings differ, gamma forgets the dose, answers agree.
claim("case Q': readings differ at a and a' but the answers agree; ruling 5's answer-only "
      "wording calls it inert, it is not inert, and the reading-wise condition excludes it",
      ruling_wording(relQ, nuQ, g_forget, smallQ, ("a", "b0"), ("a'", "b0"))
      and not inert(relQ, nuQ, g_forget, smallQ, ("a", "b0"), E1, [["B0"]])
      and not repaired_condition(relQ, nuQ, smallQ, ("a", "b0"), ("a'", "b0")))

# 6: search over the duplicate universe.
nus = [(nu_plain, g_id)]
for d in itertools.product((0, 1), repeat=3):
    nu = make_nu(dict(zip(["1", "a'", "a"], d)))
    nus += [(nu, g_id), (nu, g_forget)]
bad = 0
checked = 0
for r1, r2, r3 in itertools.product(SUBSETS, repeat=3):
    rel = {("1", "b0"): r1, ("a'", "b0"): r2, ("a", "b0"): r3}
    for small in ([("a'", "b0")], [("1", "b0"), ("a'", "b0")]):
        for nu, gamma in nus:
            if repaired_condition(rel, nu, small, ("a", "b0"), ("a'", "b0")):
                checked += 1
                if not inert(rel, nu, gamma, small, ("a", "b0"), E1, [["B0"]]):
                    bad += 1
claim(f"search (duplicates): {checked} cases meet the repaired condition and every one is "
      f"inert (counterexamples: {bad})", bad == 0 and checked > 0)

# 7: search over the no-op universe.
bad = 0
checked = 0
for r10, r11 in itertools.product(SUBSETS, repeat=2):
    rel = {("1", "b0"): r10, ("1", "b1"): r11, ("a", "b0"): r10, ("a", "b1"): r11}
    for small in ([("1", "b1")], [("1", "b0"), ("1", "b1")]):
        if repaired_condition(rel, nu_plain, small, ("a", "b1"), ("1", "b1")):
            checked += 1
            if not inert(rel, nu_plain, g_id, small, ("a", "b1"), [["1", "e"]], [["B0", "B1"]]):
                bad += 1
claim(f"search (no-ops): {checked} cases meet the repaired condition and every one is inert "
      f"(counterexamples: {bad})", bad == 0 and checked > 0)

# 8: an invariance contrast that is not inert.
found = False
for r1, r3 in itertools.product(SUBSETS, repeat=2):
    rel = {("1", "b0"): r1, ("a", "b0"): r3, ("a'", "b0"): r1}
    if r1 == r3 or not r1 or not r3:
        continue
    gamma = lambda s: frozenset({len(s) > 0})  # the answer: whether a solution exists
    if gamma({z for z in r1}) != gamma({z for z in r3}):
        continue
    if not inert(rel, nu_plain, gamma, [("1", "b0")], ("a", "b0"), [["1", "e1"]], [["B0"]]):
        found = True
        break
claim("an invariance contrast (solutions change, the answer 'a solution exists' does not) "
      "that is not inert exists on this universe", found)

sys.exit(0 if all(results) else 1)
