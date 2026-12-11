r"""Batch 4 sceptic check: the characterization of inert additions (amendment 4.23).

Bears on: findings A-04 and C-01; question R4.7 (option A, left to the recommendation);
amendments 4.23 (draft line 572), 4.48 (draft line 740) and 4.53 (draft line 803).
Draft = .superpowers/audit/2026-12-10-revision/revision/batch_4/candidate_sceptic/cfs_revision_draft.md

Definitions encoded (draft lines):
  (O), lines 115 to 119: solutions are the valuations every component relation accepts.
  (F1), line 334, and (F2), line 340: with one target component k, one model component m,
    an identity port map and an anchor m -> k exposing its one port, both conditions say
    Sol_E(tau(a), sigma(b)) = pi[Sol_D(a, b)] at every pair of the contract.
  (A) and the induced reading, line 348: Ans_p(a,b) = gamma(nu_p[Sol_D(a,b)]), where nu_p
    may also read the pair; the induced reading on the model must be well defined, which
    where nu_p reads the pair "is required of two solutions at one pair, or at two pairs of
    C with one translation"; tau(1) = 1 (line 340).
  Line 572 (amendment 4.23): "An addition is inert when removing it changes no such
    candidate", "a candidate on the larger contract being compared with its restriction to
    the smaller", and the sentence "A pair under which the target's solutions ... are its
    solutions under one pair already in the contract at the same boundary, as a renamed
    duplicate's are, or under the unedited pair of that boundary, is inert".

Reading of "restriction" used here (the most favourable to the amendment, and the one its
"can translate" implies): a candidate on the smaller contract is the model organization E
with its relations and the translations of the edits and boundaries of the smaller contract;
it extends when some translation of the added pair's edit and boundary satisfies the
conditions there. The added pair is inert exactly when every candidate on the smaller
contract extends.

Universe (complete enumeration, runs in well under a second): target with one port u in
{0,1} and one component k; model with one port w in {0,1}, one component m, the identity
port map; the model's edits are the identity and one or two further edits, its boundaries
one or two; every relation of m at every model pair is any subset of {0,1} (a model edit
that replaces nothing keeps the baseline relation, so such an edit is covered by the case
in which its relations equal the identity's). Composition of edits is not modelled: each
contract holds only single edits, none of them composite.

Claims checked (each printed on one line; the script exits 0 only if all hold):
  1. Case B (new boundary): a no-op edit a at boundary b1, whose unedited pair (1,b1) is not
     in the contract, has the solutions of "the unedited pair of that boundary", so line 572
     calls (a,b1) inert; yet a candidate on {(1,b0)} has no extension, so it is not inert.
  2. Control for case B: with (1,b1) in the contract, (a,b1) is inert on this universe.
  3. Case Q (query reads the pair): a renamed duplicate a of a' (same solutions at the same
     boundary) is called inert by line 572; with a query whose reading reads the pair and
     gives a and a' different answers, a candidate on {(1,b0),(a',b0)} has no extension.
  4. Control for case Q: with a query that does not read the pair, the duplicate is inert.
This is a counterexample search on one small universe, so claims 1 and 3 are proofs by
example; claims 2 and 4 are evidence on this universe only.
"""
import itertools
import sys

VALS = (0, 1)
SUBSETS = [frozenset(s) for r in range(3) for s in itertools.combinations(VALS, r)]


def sol_target(rel, edit, bnd):
    return rel[(edit, bnd)]


def check_pair(target_rel, nu, model_rel, tau_e, sigma_b, edit, bnd, contract_trans):
    """(F1)=(F2) and (A) at one target pair, given the model pair it translates to.

    contract_trans lists (target pair, model pair) for every pair of the contract being
    checked, so that the induced reading's well-definedness across pairs with one
    translation is tested."""
    s_d = sol_target(target_rel, edit, bnd)
    s_e = model_rel[(tau_e, sigma_b)]
    if s_e != s_d:  # identity port map
        return False
    # induced reading: a model valuation y at model pair P reads as nu(z, target pair)
    # for every in-scope target valuation z with pi(z) = y at a target pair translated to P.
    readings = {}
    for (tp, mp) in contract_trans:
        for z in sol_target(target_rel, tp[0], tp[1]):
            key = (mp, z)
            readings.setdefault(key, set()).add(nu(z, tp))
    for key, rs in readings.items():
        if len(rs) > 1:
            return False  # induced reading not well defined: (A) not defined
    ans_p = {nu(z, (edit, bnd)) for z in s_d}
    ans_e = set()
    for y in s_e:
        rs = readings.get(((tau_e, sigma_b), y))
        if rs is None:
            return False
        ans_e |= rs
    return ans_e == ans_p


def candidates(model_edits, model_bnds):
    pairs = [(e, b) for e in model_edits for b in model_bnds]
    for rels in itertools.product(SUBSETS, repeat=len(pairs)):
        yield dict(zip(pairs, rels))


def satisfies(target_rel, nu, model_rel, tau, sigma, contract):
    trans = [((a, b), (tau[a], sigma[b])) for (a, b) in contract]
    return all(check_pair(target_rel, nu, model_rel, tau[a], sigma[b], a, b, trans)
               for (a, b) in contract)


def inert(target_rel, nu, small, added, model_edits_options, model_bnds_options):
    """True when every candidate on `small` extends to `small + [added]`."""
    small_edits = sorted({a for a, _ in small})
    small_bnds = sorted({b for _, b in small})
    add_e, add_b = added
    for model_edits in model_edits_options:
        for model_bnds in model_bnds_options:
            non_id = [e for e in model_edits if e != "1"]
            for model_rel in candidates(model_edits, model_bnds):
                for tau_vals in itertools.product(model_edits, repeat=len(small_edits)):
                    tau = dict(zip(small_edits, tau_vals))
                    if tau.get("1", "1") != "1":
                        continue
                    for sig_vals in itertools.product(model_bnds, repeat=len(small_bnds)):
                        sigma = dict(zip(small_bnds, sig_vals))
                        if not satisfies(target_rel, nu, model_rel, tau, sigma, small):
                            continue
                        ext = False
                        e_opts = [tau[add_e]] if add_e in tau else list(model_edits)
                        b_opts = [sigma[add_b]] if add_b in sigma else list(model_bnds)
                        for te in e_opts:
                            for sb in b_opts:
                                t2 = dict(tau); t2[add_e] = te
                                s2 = dict(sigma); s2[add_b] = sb
                                if satisfies(target_rel, nu, model_rel, t2, s2, small + [added]):
                                    ext = True
                                    break
                            if ext:
                                break
                        if not ext:
                            return False, (model_rel, tau, sigma)
    return True, None


def nu_plain(z, pair):
    return z


results = []


def claim(text, ok):
    results.append(ok)
    print(("HOLDS   " if ok else "FAILS   ") + text)


# Case B: a no-op edit at a boundary whose unedited pair is not in the contract.
relB = {("1", "b0"): frozenset({0}), ("1", "b1"): frozenset({1}),
        ("a", "b0"): frozenset({0}), ("a", "b1"): frozenset({1})}  # a replaces nothing
okB, witnessB = inert(relB, nu_plain, [("1", "b0")], ("a", "b1"),
                      [["1", "e"]], [["B0", "B1"]])
claim("case B: (a,b1), a no-op whose solutions are those of the unedited pair (1,b1), which line "
      "572 calls inert, is not inert when (1,b1) is not in the contract", not okB)
okB2, _ = inert(relB, nu_plain, [("1", "b0"), ("1", "b1")], ("a", "b1"),
                [["1", "e"]], [["B0", "B1"]])
claim("control B: with (1,b1) in the contract, (a,b1) is inert on this universe", okB2)

# Case Q: a renamed duplicate with a query that reads the pair.
relQ = {("1", "b0"): frozenset({0, 1}), ("a'", "b0"): frozenset({0}), ("a", "b0"): frozenset({0})}
dose = {"1": 0, "a'": 0, "a": 1}


def nu_pair(z, pair):
    return (z, dose[pair[0]])


okQ, witnessQ = inert(relQ, nu_pair, [("1", "b0"), ("a'", "b0")], ("a", "b0"),
                      [["1", "e1"], ["1", "e1", "e2"]], [["B0"]])
claim("case Q: a renamed duplicate (a, same solutions as a' at b0), which line 572 calls inert, "
      "is not inert when the query's reading reads the pair and differs at a and a'", not okQ)
okQ2, _ = inert(relQ, nu_plain, [("1", "b0"), ("a'", "b0")], ("a", "b0"),
                [["1", "e1"], ["1", "e1", "e2"]], [["B0"]])
claim("control Q: with a query that does not read the pair, the duplicate is inert on this universe",
      okQ2)
if not okB:
    print("        witness B (model relations, tau, sigma):", {k: sorted(v) for k, v in witnessB[0].items()},
          witnessB[1], witnessB[2])
if not okQ:
    print("        witness Q (model relations, tau, sigma):", {k: sorted(v) for k, v in witnessQ[0].items()},
          witnessQ[1], witnessQ[2])

sys.exit(0 if all(results) else 1)
