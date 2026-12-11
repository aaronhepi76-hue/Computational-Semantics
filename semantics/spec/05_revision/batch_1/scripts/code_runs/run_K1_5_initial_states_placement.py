"""K1.5 (Report 04 run 4, D-07): the W1-04a persistence components with the initial states placed two ways.

LLM-assisted. No (K) checker exists, so the nearest case is run: check_f1_single_subset on each persistence
component (k1, k2) of build_derivation10_S1_variant("2comp_bg"), at every pair of the extended contract q_ext,
in both modes.
  Placement A (as built): the four initial-state components are assembly background (not passed to the
  singleton check; the check takes only a subnetwork-background list).
  Placement B: the four initial-state components (s_init_pos_1, s_init_vel_1, s_init_pos_2, s_init_vel_2)
  are passed as subnetwork_background. The occlusion mask and the sensor components stay out of it.
Second reading: placement B' passes only each component's own initial states (one call per component).
Also printed: the solution set of each persistence component alone and joined with its own initial states,
at the identity edit, projected on its footprint, through CompiledOrg.sol_formula (enumerated with z3), to show
whether the two components' joined relations differ.
"""
import cr_common  # noqa: F401
from cr_common import MODES

import z3

from fable_harness.kernel import check_f1_single_subset, validate_static_and_algebra
from tests.fable_harness.m2_witness_builders import build_derivation10_S1_variant

p_org, s1, cand, q_ext, c_sens, _ = build_derivation10_S1_variant("2comp_bg")
co_d, co_e = validate_static_and_algebra(p_org), validate_static_and_algebra(s1)
t = cand.transport
tau = {m.src_edit: m.dst_edit for m in t.tau}
sig = {m.src_boundary: m.dst_boundary for m in t.sigma}
pairs = q_ext.contract_pairs
INIT_ALL = ["s_init_pos_1", "s_init_vel_1", "s_init_pos_2", "s_init_vel_2"]
OWN = {"k1": ["s_init_pos_1", "s_init_vel_1"], "k2": ["s_init_pos_2", "s_init_vel_2"]}
print("contract pairs of q_ext:", len(pairs), "; gamma:", cand.active_gamma, "; assembly_background:", cand.assembly_background)


def sweep(mode, k, sub_bg):
    outs = []
    for a, b in pairs:
        ok, status, cex = check_f1_single_subset(
            co_d, co_e, t, [k], a, b, tau[a], sig[b], subnetwork_background=sub_bg, cfs_semantics_mode=mode)
        outs.append((a, b, ok, status))
    n_pass = sum(1 for o in outs if o[2] is True)
    fails = [(o[0], o[3]) for o in outs if o[2] is not True]
    print(f"  [{mode}] k={k} sub_bg={sub_bg}: {n_pass}/{len(outs)} pairs pass; non-passing={fails[:6]}{' ...' if len(fails) > 6 else ''} (count {len(fails)})")
    return outs


for label, getbg in [("A (as built: initial states assembly background, no subnetwork background)", lambda k: []),
                     ("B (all four initial states as subnetwork background)", lambda k: INIT_ALL),
                     ("B' (each component's own initial states as subnetwork background)", lambda k: OWN[k])]:
    print(f"\n=== Placement {label} ===")
    for mode in MODES:
        for k in cand.active_gamma:
            sweep(mode, k, getbg(k))


def solset(comps, ports):
    f = co_e.sol_formula("1", "b0", comp_subset=comps)
    s = z3.Solver(ctx=co_e.ctx)
    s.add(f)
    rows = set()
    while s.check() == z3.sat:
        m = s.model()
        row = tuple(str(co_e.decode_port_val(m, p).model_dump()) for p in ports)
        rows.add(row)
        s.add(z3.Or(*[v != m.eval(v, model_completion=True) for p in ports for v in co_e.port_vars[p]]))
        if len(rows) > 5000:
            rows = {("TOO MANY",)}
            break
    return rows


print("\n=== Solutions at the identity edit, projected on the component's footprint ===")
for k in cand.active_gamma:
    fp = co_e.comps[k].footprint
    alone = solset([k], fp)
    joined = solset([k] + OWN[k], fp)
    print(f"  {k}: alone {len(alone)} rows; joined with own initial states {len(joined)} rows")
    for r in sorted(joined)[:10]:
        print("     joined row:", r)
rows1 = {tuple(r) for r in solset(["k1"] + OWN["k1"], co_e.comps["k1"].footprint)}
rows2 = {tuple(r) for r in solset(["k2"] + OWN["k2"], co_e.comps["k2"].footprint)}
print("  joined relations of k1 and k2 (footprint order, same port values) equal:", rows1 == rows2)
a1 = solset(["k1"], co_e.comps["k1"].footprint)
a2 = solset(["k2"], co_e.comps["k2"].footprint)
print("  bare relations of k1 and k2 (footprint order) equal:", a1 == a2)
