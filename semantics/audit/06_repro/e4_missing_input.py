"""Experiment 4: a declared input the claim depends on is absent.

Run from the repository root: python3 semantics/audit/06_repro/e4_missing_input.py
Start point: the Experiment 2 case in condition 2a in its fallback form (k_cu in Gamma, no background), because 2a
with k_cu as subnetwork background did not return certified (see e2_contrast.py).
"""

from __future__ import annotations

import json
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as C  # noqa: E402
import _case2 as K  # noqa: E402

GAMMA_FB = ("cu", "cf", "ch", "cw", "cv")
PAIRS_NO_DEL = [("1", "b0"), ("set_u1", "b0"), ("rep_f", "b0")]


def show(label, rec, note=""):
    print("=" * 100)
    print(label, note)
    print(C.brief(rec))


def main():
    res = {}

    # control: the starting case itself
    d, e, q, cand = K.make_case("4base", gamma=GAMMA_FB, sub_bg=())
    rec = C.standard_set(d, e, q, cand)
    res["start_2a_fallback_form"] = rec
    show("START: 2a in fallback form (all four pairs)", rec)

    # 4a
    d, e, q, cand = K.make_case("4a", gamma=GAMMA_FB, sub_bg=(), pairs=PAIRS_NO_DEL)
    rec = C.standard_set(d, e, q, cand)
    rec["change"] = "pair (del_w, b0) removed from the contract; del_w stays an admitted edit of D and E; no scope exclusion"
    res["4a"] = rec
    show("4a", rec, rec["change"])

    # 4b
    excl = [C.ScopeExclusion(edit_id="del_w", reason_kind="formal_scope",
                             rationale="deleting the w branch is outside the slice asked about")]
    d, e, q, cand = K.make_case("4b", gamma=GAMMA_FB, sub_bg=(), pairs=PAIRS_NO_DEL, scope_exclusions=excl)
    rec = C.standard_set(d, e, q, cand)
    rec["change"] = "as 4a, plus ScopeExclusion(del_w, formal_scope, non-empty rationale)"
    res["4b"] = rec
    show("4b", rec, rec["change"])

    # 4c
    d, e, q, cand = K.make_case("4c", gamma=GAMMA_FB, sub_bg=(), pairs=PAIRS_NO_DEL)
    rec = C.standard_set(d, e, q, cand, account_kwargs={"require_scope_exclusions": False})
    rec["change"] = "as 4a, check_account(..., require_scope_exclusions=False)"
    res["4c"] = rec
    show("4c", rec, rec["change"])

    # 4d
    d, e, q, cand = K.make_case("4d", gamma=GAMMA_FB, sub_bg=(), pairs=PAIRS_NO_DEL)
    rec = C.standard_set(d, e, q, cand)
    rec["change"] = "as 4a, plus a direct eval_nonvacuous call with defaults"
    try:
        co_d, co_e = C.compile_pair(d, e)
        q2, _, _ = C.with_respect(co_d, q)
        v = C.eval_nonvacuous(co_d, co_e, q2, cand)
        cex = v.counterexample.model_dump() if v.counterexample is not None else None
        rec["eval_nonvacuous"] = {"status": v.status, "defect_kind": (cex or {}).get("defect_kind"),
                                  "missing_edits": (cex or {}).get("missing_edits"), "reason": (cex or {}).get("reason"),
                                  "given": [g.model_dump() for g in v.given], "unsettled_reasons": list(v.unsettled_reasons),
                                  "details": json.loads(v.details_json)}
    except Exception as exc:  # noqa: BLE001
        rec["eval_nonvacuous"] = {"error": f"{type(exc).__name__}: {str(exc)[:300]}", "traceback": traceback.format_exc()}
    res["4d"] = rec
    show("4d", rec, rec["change"])
    print("eval_nonvacuous:", json.dumps(rec["eval_nonvacuous"], default=str))

    # 4e
    res["4e"] = {}
    for label, kw in (("scope_exclusions field left out", dict(omit_scope_exclusions_field=True)),
                      ("obligations_O field left out", dict(omit_obligations_field=True))):
        try:
            K.make_case("4e", gamma=GAMMA_FB, sub_bg=(), **kw)
            out = {"constructed": True}
        except Exception as exc:  # noqa: BLE001
            out = {"constructed": False, "exception_type": type(exc).__name__,
                   "first_line": str(exc).splitlines()[0] if str(exc) else "",
                   "full_message": str(exc)[:1500]}
        res["4e"][label] = out
        print("=" * 100)
        print("4e", label, "->", json.dumps(out, indent=1))

    # 4f
    d, e, q, cand = K.make_case("4f", gamma=("cf", "ch", "cw", "cv"), sub_bg=())
    rec = C.standard_set(d, e, q, cand)
    rec["change"] = "k_cu left out of Gamma and out of both background lists (E still declares k_cu)"
    res["4f"] = rec
    show("4f", rec, rec["change"])

    C.write_json("e4_missing_input", res)
    print("=" * 100)
    print("SUMMARY")
    for k, rec in res.items():
        if k == "4e":
            for kk, vv in rec.items():
                print("4e", kk, vv.get("constructed"), vv.get("exception_type"), vv.get("first_line"))
            continue
        ca = rec.get("check_account") or {}
        print(k, "status=%s NonVacuous=%s nv_defect_kind=%s NonCircular=%s nc_clause=%s unsettled_reasons=%s errors=%s"
              % (ca.get("status"), ca.get("NonVacuous"), ca.get("nv_defect_kind"), ca.get("NonCircular"),
                 ca.get("nc_failed_clause"), ca.get("unsettled_reasons"),
                 [er["type"] for er in rec.get("errors", [])]))


if __name__ == "__main__":
    main()
