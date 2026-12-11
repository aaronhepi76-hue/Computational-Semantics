"""K1.6: chained against full subnetwork-background join on every suite builder that declares background.

LLM-assisted. Scans the public build_* functions of tests/fable_harness/witness_builders.py and
tests/fable_harness/m2_witness_builders.py (called with no arguments), the fixed cases (all_fixed_cases, background_cases, orphan_port_cases) and the 60 random
background cases (random_bg_case(0..59)) of tests/fable_harness/nc_factor_models.py (the seeds the suite uses).
For each candidate with a non-empty subnetwork_background, and for every non-empty subset U of active_gamma
(all subsets if |gamma| <= 8; otherwise singletons, pairs and the whole), it compares
kernel.f1_portfolio._intersecting_subnetwork_bg(co_e, U, bg) with the full bg list. Where they differ it asks,
through CompiledOrg.sol_formula and z3, whether the model-side image of any contract pair (tau, sigma of the
candidate's transport) empties some component of the difference, and, as a wider reading, whether ANY edit of the
model organization at ANY of its boundaries does. Local builders inside test modules (for example
tests/fable_harness/test_track1_m2_f1.py) are not importable as functions and are listed as not scanned.
"""
import inspect
from itertools import combinations

import cr_common  # noqa: F401

import z3

import tests.fable_harness.m2_witness_builders as m2b
import tests.fable_harness.witness_builders as wb
import tests.fable_harness.nc_factor_models as ncm
from fable_harness.ir import CandidateAccountIR, OrganizationIR, TransportIR
from fable_harness.kernel import validate_static_and_algebra
from fable_harness.kernel.f1_portfolio import _intersecting_subnetwork_bg as _isb_f1
from fable_harness.kernel.finite_eval import _intersecting_sub_bg as _isb_fin

CROSS = {"calls": 0, "disagree": 0}


def _intersecting_subnetwork_bg(co_e, U, bg):
    """f1_portfolio's chained join; also compared (as a set) with finite_eval's own copy."""
    a = _isb_f1(co_e, U, bg)
    b = _isb_fin(co_e, U, bg)
    CROSS["calls"] += 1
    if set(a) != set(b):
        CROSS["disagree"] += 1
    return a


def walk(x, out):
    if isinstance(x, (CandidateAccountIR,)):
        out.append(x)
    elif isinstance(x, (list, tuple)):
        for y in x:
            walk(y, out)
    elif isinstance(x, dict):
        for y in x.values():
            walk(y, out)
    elif hasattr(x, "cand") and isinstance(getattr(x, "cand"), CandidateAccountIR):
        out.append(x.cand)


def subsets(gamma):
    if len(gamma) <= 8:
        return [list(c) for r in range(1, len(gamma) + 1) for c in combinations(gamma, r)]
    return [[g] for g in gamma] + [list(c) for c in combinations(gamma, 2)] + [list(gamma)]


def unsat(co, edit, bnd, comp):
    s = z3.Solver(ctx=co.ctx)
    s.add(co.sol_formula(edit, bnd, comp_subset=[comp]))
    return s.check() == z3.unsat


def analyse(label, subnet, gamma, co_e, tau_sigma_pairs, all_pairs):
    n_sub = 0
    diff_sets = []
    for U in subsets(gamma):
        n_sub += 1
        chained = _intersecting_subnetwork_bg(co_e, U, subnet)
        diff = [c for c in subnet if c not in chained]
        if diff:
            diff_sets.append((U, chained, diff))
    print(f"- {label}: gamma={gamma} sub_bg={subnet}; subsets tested={n_sub}; subsets where chained != full: {len(diff_sets)}")
    verdict_differs = False
    for U, chained, diff in diff_sets[:3]:
        print(f"    U={U}: chained={chained} full={subnet} difference={diff}")
    comps_in_diff = sorted({c for _, _, d in diff_sets for c in d})
    for c in comps_in_diff:
        emptied_contract = [(e, b) for e, b in tau_sigma_pairs if unsat(co_e, e, b, c)]
        emptied_any = [(e, b) for e, b in all_pairs if unsat(co_e, e, b, c)]
        print(f"    difference component {c}: emptied at contract-image pairs: {emptied_contract}; at any (edit,boundary) of the model org: {emptied_any[:4]}{' ...' if len(emptied_any) > 4 else ''}")
        if emptied_contract:
            verdict_differs = True
    return len(diff_sets), verdict_differs


def pairs_of(cand, co_e):
    t = cand.transport
    ts = [(m.dst_edit, s.dst_boundary) for m in t.tau for s in t.sigma]
    allp = [(e, b) for e in co_e.edits for b in co_e.org.boundaries]
    return ts, allp


results = []
not_called = []
scanned = 0
for modname, mod in (("witness_builders", wb), ("m2_witness_builders", m2b)):
    for name, fn in inspect.getmembers(mod, inspect.isfunction):
        if not name.startswith("build_") or fn.__module__ != mod.__name__:
            continue
        sig = inspect.signature(fn)
        if any(p.default is inspect._empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD) for p in sig.parameters.values()):
            not_called.append(f"{modname}.{name} (needs arguments)")
            continue
        try:
            res = fn()
        except Exception as ex:
            not_called.append(f"{modname}.{name} (raised {type(ex).__name__})")
            continue
        scanned += 1
        cands = []
        walk(res, cands)
        has_bg = False
        for cand in cands:
            if cand.subnetwork_background:
                has_bg = True
                co_e = validate_static_and_algebra(cand.model_org)
                ts, allp = pairs_of(cand, co_e)
                n, vd = analyse(f"{modname}.{name}[{cand.candidate_id}]", list(cand.subnetwork_background), list(cand.active_gamma), co_e, ts, allp)
                results.append((f"{modname}.{name}", n, vd))
        # builders that return a bare tuple (d, e, transport, gamma, sub_bg, pairs), as build_bg_cex does
        if isinstance(res, tuple) and len(res) == 6 and isinstance(res[0], OrganizationIR) and isinstance(res[2], TransportIR) \
                and isinstance(res[4], list) and res[4] and all(isinstance(c, str) for c in res[4]):
            d_, e_, t_, g_, sb_, p_ = res
            has_bg = True
            co_e = validate_static_and_algebra(e_)
            ts = [(m.dst_edit, s.dst_boundary) for m in t_.tau for s in t_.sigma]
            allp = [(e, b) for e in co_e.edits for b in co_e.org.boundaries]
            n, vd = analyse(f"{modname}.{name}[tuple]", list(sb_), list(g_), co_e, ts, allp)
            results.append((f"{modname}.{name}", n, vd))
        if not has_bg:
            pass

print(f"\nbuilders called: {scanned}; not called: {not_called}")

nc_cases = list(ncm.all_fixed_cases()) + list(ncm.background_cases()) + list(ncm.orphan_port_cases()) + [ncm.random_bg_case(s) for s in range(60)]
nc_with_bg = 0
nc_diff = 0
nc_vd = 0
for case in nc_cases:
    cand = case.cand
    if not cand.subnetwork_background:
        continue
    nc_with_bg += 1
    co_e = validate_static_and_algebra(cand.model_org)
    ts, allp = pairs_of(cand, co_e)
    # quiet analysis for the many random cases
    sub = list(cand.subnetwork_background)
    gamma = list(cand.active_gamma)
    diffs = []
    for U in subsets(gamma):
        ch = _intersecting_subnetwork_bg(co_e, U, sub)
        if len(ch) != len(sub):
            diffs.append((U, [c for c in sub if c not in ch]))
    if diffs:
        nc_diff += 1
        print(f"- nc_factor_models {case.name}: gamma={gamma} sub_bg={sub}; {len(diffs)} subset(s) with chained != full, e.g. U={diffs[0][0]} difference={diffs[0][1]}")
        for c in sorted({c for _, d in diffs for c in d}):
            em_c = [(e, b) for e, b in ts if unsat(co_e, e, b, c)]
            em_a = [(e, b) for e, b in allp if unsat(co_e, e, b, c)]
            print(f"    {c}: emptied at contract-image pairs {em_c}; at any pair of the model org {em_a[:4]}")
            if em_c:
                nc_vd += 1
print(f"\nnc_factor_models: cases scanned={len(nc_cases)}; with subnetwork background={nc_with_bg}; with some subset where chained != full={nc_diff}; (difference component, emptied at a contract-image pair) count={nc_vd}")
print(f"\nf1_portfolio._intersecting_subnetwork_bg against finite_eval._intersecting_sub_bg: calls={CROSS['calls']}, disagreements={CROSS['disagree']}")
print("\nSUMMARY builders with background and (subsets differing, verdict could differ):")
for r in results:
    print("  ", r)
