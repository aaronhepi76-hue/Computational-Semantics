"""K2.8: check_account on build_w3_04a_silent_narrowing in both modes (hand-off expects refuted under
non-vacuity in both modes).

The question's contract is [(1,b0)] with no scope_exclusions, over a target whose other admitted edits are
set_x1 and break_law. check_account and eval_nonvacuous are run in each mode, with the default
require_scope_exclusions=True and, as a contrast, with require_scope_exclusions=False. LLM-assisted.
"""
from k2_common import banner, MODES, show_verdict

from fable_harness.kernel import check_account, eval_nonvacuous, validate_static_and_algebra
from tests.fable_harness.m2_witness_builders import build_w3_04a_silent_narrowing

d, e, q, cand = build_w3_04a_silent_narrowing()
print("contract pairs:", q.contract_pairs, "| scope_exclusions:", q.scope_exclusions)
print("target edits:", [x.edit_id for x in d.edits])
for req in (True, False):
    banner(f"require_scope_exclusions = {req}")
    for mode in MODES:
        co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)
        show_verdict(f"check_account [{mode}]", check_account(co_d, co_e, q, cand, cfs_semantics_mode=mode, require_scope_exclusions=req))
        show_verdict(f"eval_nonvacuous [{mode}] alone", eval_nonvacuous(co_d, co_e, q, cand, require_scope_exclusions=req))
