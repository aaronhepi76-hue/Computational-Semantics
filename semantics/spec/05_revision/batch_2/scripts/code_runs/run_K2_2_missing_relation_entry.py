"""K2.2 (Report 04 run 5, D-02): check_account on build_w3_01b_resp_table with one relation entry of a
replacing edit removed.

The builder returns the target D_binary_causal, the model E_resp_table (components kx, k_resp), the question
and the candidate. The model's replacing edits are set_x1 (replaces kx) and break_law (replaces k_resp, a
rel_replace edit); the target has set_x1 and break_law too. The hand-off says 'one relation entry of a
replacing edit'; it does not say which, so each is run:
  V0  unmodified (control)
  V1  model entry (k_resp, break_law, b0) removed   [the rel_replace edit; main reading]
  V2  model entry (kx, set_x1, b0) removed          [the port-setting edit]
  V3  target entry (claw, break_law, b0) removed
  V4  V1 with the removed entry replaced by an explicit FullRel (to compare with the silent default)
The kernel's resolved relation for the removed entry is printed. Both modes. LLM-assisted.
"""
from k2_common import banner, MODES, show_verdict

from fable_harness.ir import FullRel, OrganizationIR, RelationEntry
from fable_harness.kernel import check_account, validate_static_and_algebra
from tests.fable_harness.m2_witness_builders import build_w3_01b_resp_table


def drop(org, key, replace_with_full=False):
    data = org.model_dump()
    rels = []
    for r in data["relations"]:
        if (r["comp_id"], r["edit_id"], r["boundary_id"]) == key:
            if replace_with_full:
                r = dict(r, spec={"kind": "full_rel"})
            else:
                continue
        rels.append(r)
    assert len(rels) == len(data["relations"]) - (0 if replace_with_full else 1)
    data["relations"] = rels
    return OrganizationIR.model_validate(data)


d0, e0, q, cand = build_w3_01b_resp_table()
variants = [
    ("V0 unmodified", d0, e0, None),
    ("V1 model (k_resp, break_law, b0) removed", d0, drop(e0, ("k_resp", "break_law", "b0")), ("e", "k_resp", "break_law")),
    ("V2 model (kx, set_x1, b0) removed", d0, drop(e0, ("kx", "set_x1", "b0")), ("e", "kx", "set_x1")),
    ("V3 target (claw, break_law, b0) removed", drop(d0, ("claw", "break_law", "b0")), e0, ("d", "claw", "break_law")),
    ("V4 model (k_resp, break_law, b0) replaced by explicit FullRel", d0, drop(e0, ("k_resp", "break_law", "b0"), True), ("e", "k_resp", "break_law")),
]
for name, d, e, probe in variants:
    banner(name)
    for mode in MODES:
        try:
            co_d = validate_static_and_algebra(d)
            co_e = validate_static_and_algebra(e)
        except Exception as exc:  # the kernel refuses the organization itself: print exactly what it raised
            print(f"[{mode}] validate_static_and_algebra RAISED {type(exc).__name__}: {exc}")
            continue
        if probe is not None:
            co = co_e if probe[0] == "e" else co_d
            print(f"[{mode}] resolved relation for {probe[1:]} at b0: {co.get_effective_rel_spec(probe[1], probe[2], 'b0')!r}")
        try:
            v = check_account(co_d, co_e, q, cand, cfs_semantics_mode=mode)
        except Exception as exc:
            print(f"[{mode}] check_account RAISED {type(exc).__name__}: {exc}")
            continue
        show_verdict(f"check_account [{mode}]", v)
