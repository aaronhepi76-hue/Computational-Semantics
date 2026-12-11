"""K2.5: eval_noncircular on build_w3_03a_p_because_p in both modes.

The builder returns two cases: the plain 'p because p' account and 'p because p with law deletion'. Both are run.
eval_noncircular is called in each mode (strengthened_v1 and strict_baseline); check_account is also called in
each mode so the other conjuncts are on record. LLM-assisted.
"""
import json

from k2_common import banner, MODES, show_verdict

from fable_harness.kernel import check_account, eval_noncircular, validate_static_and_algebra
from tests.fable_harness.m2_witness_builders import build_w3_03a_p_because_p

(c1, c2) = build_w3_03a_p_because_p()
CASES = [("case 1", c1), ("case 2", c2)]
for label, (d, e, q, cand) in (("case 1 (p because p)", c1), ("case 2 (p because p with law deletion)", c2)):
    banner(label)
    print("target components:", [c.comp_id for c in d.components], "| model components:", [c.comp_id for c in e.components])
    print("model edits:", [(x.edit_id, x.repl, x.edit_tag.kind) for x in e.edits])
    print("contract pairs:", q.contract_pairs, "| active_gamma:", cand.active_gamma)
    for mode in MODES:
        co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)
        show_verdict(f"eval_noncircular [{mode}]", eval_noncircular(co_d, co_e, q, cand, cfs_semantics_mode=mode))
        show_verdict(f"check_account [{mode}]", check_account(co_d, co_e, q, cand, cfs_semantics_mode=mode))

# ----------------------------------------------------------------------------------------------------
# Extra (not in the hand-off): which contract edit does the strict reading's block clause rest on?
# eval_noncircular does not name the witness edit in its output, so the contract is varied through the public
# QuestionIR constructor: the identity pair plus ONE other pair at a time. Only the contract differs from the
# run above; nothing inside the kernel is touched.
banner("Extra: strict_baseline and strengthened_v1 with the identity pair plus one other contract pair")
for label, (d, e, q, cand) in CASES:
    pairs = list(q.contract_pairs)
    for other in [p for p in pairs if p[0] != d.identity_edit]:
        q1 = q.model_copy(update={"contract_pairs": [(d.identity_edit, other[1]), other]})
        for mode in MODES:
            co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)
            try:
                v = eval_noncircular(co_d, co_e, q1, cand, cfs_semantics_mode=mode)
                det = json.loads(v.details_json)
                print(f"{label}; contract = identity + {other}; [{mode}] -> {v.status}; failed_clause={det.get('failed_clause')}; warnings={det.get('warnings')}")
            except Exception as exc:
                print(f"{label}; contract = identity + {other}; [{mode}] RAISED {type(exc).__name__}: {str(exc)[:200]}")
