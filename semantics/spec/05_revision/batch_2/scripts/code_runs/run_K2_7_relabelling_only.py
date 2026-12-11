"""K2.7: check_account on build_w3_04b_relabelling_and_ledger, to see which condition the kernel says a
relabelling-only contract fails (the hand-off expects non-vacuity, defect 'relabelling_only').

Only the first four items the builder returns are used (target D_relab_only, model E_resp_table, the question
q_relab_only whose contract is [(1,b0),(relab,b0)], and the candidate); the ledger and ledger entry are the
builder's second case (post-failure narrowing) and are not part of this run.
check_account is called in both modes, with relabelling_edits left at its default () and with
relabelling_edits=["relab"] (the caller-declared form the kernel's own docstring describes). eval_nonvacuous is
also called alone, as the existing test does. LLM-assisted.
"""
from k2_common import banner, MODES, show_verdict

from fable_harness.kernel import check_account, eval_nonvacuous, validate_static_and_algebra
from tests.fable_harness.m2_witness_builders import build_w3_04b_relabelling_and_ledger

d_rel, e_resp, q, cand, _ledger, _entry = build_w3_04b_relabelling_and_ledger()
print("contract pairs:", q.contract_pairs, "| scope_exclusions:", q.scope_exclusions)
print("target edits:", [(x.edit_id, x.repl, x.edit_tag.kind) for x in d_rel.edits])
for decl in ((), ["relab"]):
    banner(f"relabelling_edits = {list(decl)}")
    for mode in MODES:
        co_d, co_e = validate_static_and_algebra(d_rel), validate_static_and_algebra(e_resp)
        show_verdict(f"check_account [{mode}]", check_account(co_d, co_e, q, cand, cfs_semantics_mode=mode, relabelling_edits=decl))
        show_verdict(f"eval_nonvacuous [{mode}] alone", eval_nonvacuous(co_d, co_e, q, cand, relabelling_edits=decl))
