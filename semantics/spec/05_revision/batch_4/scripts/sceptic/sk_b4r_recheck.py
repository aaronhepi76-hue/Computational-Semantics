r"""Batch 4, second sceptic's re-check after the repair round. LLM-assisted.

Bears on:
  Part 1. Findings A-04 and C-01; question R4.7, option A (the answer recorded, left to the
    recommendation); ruling 5 of batch 4; amendment 4.23 as repaired (draft line 572 of
    .superpowers/audit/2026-12-10-revision/revision/batch_4/candidate_recheck/cfs_revision_draft.md).
    It tests the sufficient condition for an inert added pair over a universe the repair
    round did not search: port maps other than the identity, including many-to-one maps.
  Part 2. Finding C-06; question R4.9, option A; ruling 4 of batch 4; amendment 4.31 as
    repaired (draft line 612) against the completion rule (draft line 714). It checks one
    case in which the words "unsettled exactly where a conjunct of (EK) depends on it"
    (draft line 612) and "depends on its missing inputs when two joint ways of supplying
    them ... give different verdicts" (draft line 714) come apart.

Definitions encoded (draft lines of the candidate draft named above):
  (O), line 111: a solution is a valuation every component relation accepts; here one target
    component on one port, so Sol_D(a,b) is the component's relation at (a,b).
  (F1), line 334, and (F2), line 340: with one target component and one model component on
    one port each, an anchor exposing its one port and a port map pi, both say
    pi[Sol_D(a,b)] = Sol_E(tau(a), sigma(b)) at every pair of the contract; tau(1) = 1.
  (A) and the induced reading, line 348: Ans_p(a,b) = gamma(nu_p[Sol_D(a,b)]); nu_p may read
    the pair, gamma does not; two in-scope target valuations with the same image under pi
    must have the same reading, at one pair or at two pairs of C with one translation; the
    induced answer applies gamma to the induced readings of the model's solutions.
  Line 572 (sufficient condition): the added pair has a matched pair in the contract at the
    same boundary (a pair already there, or the unedited pair of that boundary where it is
    in the contract); Sol under the added pair equals Sol under the matched pair; the query
    reads each such solution at the added pair as at the matched pair.
  "Inert" (line 572, first two sentences): every candidate that satisfies (F1), (F2) and (A)
    on the smaller contract has a translation of the added pair that satisfies them on the
    larger one.

Universe of Part 1 (complete enumeration; a plain run takes a few seconds): target port u in
{0,1,2}; edits {1, a', a} at boundary b0 (duplicate search) and edits {1, a} at boundaries
{b0, b1} (no-op search); every target relation any subset of {0,1,2}; model port in {0,1,2};
every port map pi: {0,1,2} -> {0,1,2} (27 maps); model edits {1, e1, e2}, boundaries
{B0, B1}; model relations at the images of contract pairs are fixed by (F1) and (F2), and
the relation at each other model pair is any subset; queries: the plain reading, and dose
readings nu(z,(e,b)) = (z, d(e)) for every dose map d, each with gamma the identity or
gamma forgetting the dose. Single edits only; no composite edits. A search that finds no
counterexample is evidence on this universe, not a proof.

Part 2 is a finite model of the completion rule with two conjuncts.

Each claim is printed on one line; the script exits 0 only if every claim holds.
"""
import itertools
import sys

VALS = (0, 1, 2)
SUBSETS = [frozenset(s) for r in range(4) for s in itertools.combinations(VALS, r)]
PIS = [dict(zip(VALS, img)) for img in itertools.product(VALS, repeat=3)]
MODEL_EDITS = ("1", "e1", "e2")
MODEL_BNDS = ("B0", "B1")

results = []


def claim(text, ok):
    results.append(ok)
    print(("HOLDS   " if ok else "FAILS   ") + text)


def satisfies(rel, nu, gamma, pi, mrel, tau, sigma, contract):
    """(F1), (F2) and (A) on the contract for one candidate."""
    readings = {}
    for (a, b) in contract:
        mp = (tau[a], sigma[b])
        if frozenset(pi[z] for z in rel[(a, b)]) != mrel[mp]:
            return False
        for z in rel[(a, b)]:
            readings.setdefault((mp, pi[z]), set()).add(nu(z, (a, b)))
    if any(len(r) > 1 for r in readings.values()):
        return False
    for (a, b) in contract:
        mp = (tau[a], sigma[b])
        ans = gamma(frozenset(nu(z, (a, b)) for z in rel[(a, b)]))
        induced = set()
        for y in mrel[mp]:
            induced |= readings[(mp, y)]
        if gamma(frozenset(induced)) != ans:
            return False
    return True


def candidates(rel, nu, gamma, small):
    """Every candidate on the smaller contract: pi, tau, sigma, and model relations, those
    at images fixed by (F1)/(F2) and those elsewhere any subset (only images matter for the
    extension tried below, so the free ones are represented by one choice)."""
    edits = sorted({a for a, _ in small})
    bnds = sorted({b for _, b in small})
    for pi in PIS:
        for tv in itertools.product(MODEL_EDITS, repeat=len(edits)):
            tau = dict(zip(edits, tv))
            if tau.get("1", "1") != "1":
                continue
            for sv in itertools.product(MODEL_BNDS, repeat=len(bnds)):
                sigma = dict(zip(bnds, sv))
                mrel = {(e, b): frozenset() for e in MODEL_EDITS for b in MODEL_BNDS}
                clash = False
                fixed = {}
                for (a, b) in small:
                    mp = (tau[a], sigma[b])
                    img = frozenset(pi[z] for z in rel[(a, b)])
                    if mp in fixed and fixed[mp] != img:
                        clash = True
                        break
                    fixed[mp] = img
                if clash:
                    continue
                mrel.update(fixed)
                if satisfies(rel, nu, gamma, pi, mrel, tau, sigma, small):
                    yield pi, tau, sigma, mrel


def extends_as_matched(rel, nu, gamma, small, added, matched, cand):
    pi, tau, sigma, mrel = cand
    t2 = dict(tau)
    s2 = dict(sigma)
    ma, mb = matched
    aa, ab = added
    t2[aa] = tau.get(ma, "1") if ma != "1" else "1"
    s2[ab] = sigma[mb]
    return satisfies(rel, nu, gamma, pi, mrel, t2, s2, small + [added])


def condition(rel, nu, small, added, matched):
    if matched not in small or matched[1] != added[1]:
        return False
    if rel[added] != rel[matched]:
        return False
    return all(nu(z, added) == nu(z, matched) for z in rel[added])


def g_id(s):
    return frozenset(s)


def g_forget(s):
    return frozenset(x[0] if isinstance(x, tuple) else x for x in s)


def nu_plain(z, pair):
    return z


def make_nu(dose):
    return lambda z, pair: (z, dose[pair[0]])


# ---------------- Part 1a: renamed duplicates under every port map -----------------------
met = 0
bad = 0
small = [("1", "b0"), ("a'", "b0")]
added = ("a", "b0")
matched = ("a'", "b0")
queries = [(nu_plain, g_id)]
for d in itertools.product((0, 1), repeat=3):
    dose = dict(zip(("1", "a'", "a"), d))
    for g in (g_id, g_forget):
        queries.append((make_nu(dose), g))
for r1 in SUBSETS:
    for r2 in SUBSETS:
        for r3 in SUBSETS:
            rel = {("1", "b0"): r1, ("a'", "b0"): r2, ("a", "b0"): r3}
            for nu, g in queries:
                if not condition(rel, nu, small, added, matched):
                    continue
                met += 1
                for cand in candidates(rel, nu, g, small):
                    if not extends_as_matched(rel, nu, g, small, added, matched, cand):
                        bad += 1
                        break
claim(f"duplicates, every port map on a three-value port: {met} cases meet the sufficient "
      f"condition of draft line 572, and every candidate on the smaller contract extends by "
      f"translating the added pair as the matched pair (failures: {bad})", met > 0 and bad == 0)

# ---------------- Part 1b: no-ops at a second boundary under every port map ---------------
met = 0
bad = 0
small = [("1", "b0"), ("1", "b1")]
added = ("a", "b1")
matched = ("1", "b1")
for r1 in SUBSETS:
    for r2 in SUBSETS:
        for r4 in SUBSETS:
            rel = {("1", "b0"): r1, ("1", "b1"): r2, ("a", "b0"): frozenset(), ("a", "b1"): r4}
            for nu, g in [(nu_plain, g_id)] + [
                    (make_nu(dict(zip(("1", "a"), d))), gg)
                    for d in itertools.product((0, 1), repeat=2) for gg in (g_id, g_forget)]:
                if not condition(rel, nu, small, added, matched):
                    continue
                met += 1
                for cand in candidates(rel, nu, g, small):
                    if not extends_as_matched(rel, nu, g, small, added, matched, cand):
                        bad += 1
                        break
claim(f"no-ops whose unedited pair is in the contract, every port map: {met} cases meet the "
      f"condition, and every candidate extends (failures: {bad})", met > 0 and bad == 0)

# ---------------- Part 1c: the condition is not met by the sceptic's case B ---------------
relB = {("1", "b0"): frozenset({0}), ("1", "b1"): frozenset({1}),
        ("a", "b0"): frozenset({0}), ("a", "b1"): frozenset({1})}
claim("case B (unedited pair (1,b1) not in the contract) does not meet the condition",
      not condition(relB, nu_plain, [("1", "b0")], ("a", "b1"), ("1", "b1")))

# ---------------- Part 2: completion rule and the wording of draft line 612 --------------
# Two conjuncts of (EK): K1 reads the institution's retrieval organization X (unstated),
# K2 does not read X and fails. Ways of supplying X: present or absent.
def ek(x_present, k2):
    k1 = x_present          # K1 holds exactly when X is present
    return k1 and k2


ways = [True, False]
verdicts = {ek(x, False) for x in ways}
rule_714 = "settled" if len(verdicts) == 1 else "unsettled"
conjunct_depends = len({x for x in ways}) > 1 and ({x for x in ways} != {True})
literal_612 = "unsettled" if conjunct_depends else "settled"
claim("with K2 failing and X unstated, the rule of draft line 714 gives a settled negative "
      "verdict, while 'unsettled exactly where a conjunct of (EK) depends on it' (draft line "
      "612) read literally gives unsettled: the two wordings come apart in this case",
      rule_714 == "settled" and literal_612 == "unsettled")
verdicts_k2 = {ek(x, True) for x in ways}
claim("with K2 holding and X unstated, both wordings give unsettled",
      len(verdicts_k2) > 1 and literal_612 == "unsettled")

sys.exit(0 if all(results) else 1)
