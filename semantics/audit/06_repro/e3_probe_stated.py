"""Experiment 3: give stated behaviour to unstated parts of two probe encodings.

Run from the repository root: python3 semantics/audit/06_repro/e3_probe_stated.py
The probe module is imported read-only. Question, contract, Gamma and background are rebuilt unchanged.
"""

from __future__ import annotations

import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as C  # noqa: E402

import encode_readings as ER  # noqa: E402


def sym(builder_fn):
    b = C.ExprBuilder()
    builder_fn(b)
    return C.SymFiniteRel(kind="sym_finite_rel", expr=b.build()) if hasattr(C, "SymFiniteRel") else ER.R_sym(b.build())


def variant_run(label, built, new_base, description):
    draft = copy.deepcopy(built["draft"])
    for comp, spec in new_base.items():
        draft.base[comp] = spec
    active = [c[2:] for c in built["cand"].active_gamma]
    background = [c[2:] for c in built["cand"].subnetwork_background]
    d, e, q, cand = ER.assemble(draft, built["question"].query, active, background)
    rk = ER.run_kernel(d, e, q, cand)
    rec = C.standard_set(d, e, q, cand, with_f1_cex=True)
    rec["label"] = label
    rec["run_kernel_check_status"] = rk["check_status"]
    rec["run_kernel_error"] = rk.get("error")
    rec["parts_given_behaviour"] = description
    rec["unchanged"] = {"query": q.query.model_dump(), "contract_pairs": [list(p) for p in q.contract_pairs],
                        "gamma": cand.active_gamma, "subnetwork_background": cand.subnetwork_background}
    rec["profile_same_at_all_pairs_that_set_no_queried_port"] = C.profile_constant_at_no_queried_set_pairs(rec)
    print("=" * 100)
    print("VARIANT", label)
    print("parts given behaviour:", description)
    print("run_kernel check_status:", rk["check_status"])
    print(C.brief(rec))
    print("F1 info:", rec.get("f1_info"))
    print("profile same set at every pair whose edit sets no queried port:",
          rec["profile_same_at_all_pairs_that_set_no_queried_port"])
    return rec


def q3_variants(built):
    out = {}
    out["original"] = variant_run("Q3-G-glm-5.3-flash-1 original", built, {}, {})

    def node_n(b):  # alt <-> not a_det
        b.iff(b.var("alt"), b.not_(b.var("a_det")))

    def spec_y(b):  # free_f <-> alt
        b.iff(b.var("free_f"), b.var("alt"))

    def verdict(b):  # consistent <-> free_f
        b.iff(b.var("consistent"), b.var("free_f"))

    base1 = {"node_n": sym(node_n), "spec_Y": sym(spec_y), "verdict": sym(verdict)}
    desc1 = {"node_n": "alt <-> not a_det", "spec_Y": "free_f <-> alt (src and rsn unconstrained)",
             "verdict": "consistent <-> free_f", "spec_X": "unchanged: a_det <-> x_nec (x_nec free)"}
    out["3A-1"] = variant_run("3A-1", built, base1, desc1)

    def spec_x2(b):  # x_nec and (a_det <-> x_nec)
        b.and_(b.var("x_nec"), b.iff(b.var("a_det"), b.var("x_nec")))

    base2 = dict(base1)
    base2["spec_X"] = sym(spec_x2)
    desc2 = dict(desc1)
    desc2["spec_X"] = "x_nec and (a_det <-> x_nec)"
    out["3A-2"] = variant_run("3A-2", built, base2, desc2)
    return out


def q2_variants(built):
    out = {}
    out["original"] = variant_run("Q2-G-deepseek-v4-pro:0813-3 original", built, {}, {})

    def guard1(b):  # phi1 <-> blk = rest
        b.iff(b.var("phi1"), b.eq(b.var("blk"), b.enum_const("rest")))

    base1 = {"guard1": sym(guard1)}
    desc1 = {"guard1": "phi1 <-> (blk = rest)"}
    out["3B-1"] = variant_run("3B-1", built, base1, desc1)

    def step1(b):  # s1 = 1 if blk = Istar else 0
        b.eq(b.var("s1"), b.ite(b.eq(b.var("blk"), b.enum_const("Istar")), b.int_const(1), b.int_const(0)))

    def step2(b):
        b.eq(b.var("s2"), b.var("s1"))

    def true_of(port):
        def f(b):
            b.eq(b.var(port), b.bool_const(True))
        return f

    base2 = dict(base1)
    base2.update({"step1": sym(step1), "step2": sym(step2), "guard2": sym(true_of("phi2")),
                  "budget1": sym(true_of("ok1")), "budget2": sym(true_of("ok2")), "accept": sym(true_of("psi"))})
    desc2 = dict(desc1)
    desc2.update({"step1": "s1 = (1 if blk = Istar else 0)", "step2": "s2 = s1", "guard2": "phi2 = true",
                  "budget1": "ok1 = true", "budget2": "ok2 = true", "accept": "psi = true",
                  "blk_in": "unchanged: full_rel (both blocks admitted)"})
    out["3B-2"] = variant_run("3B-2", built, base2, desc2)
    return out


def main():
    res = {}
    res["Q3-G-glm-5.3-flash-1"] = q3_variants(ER.ENCODERS["Q3-G-glm-5.3-flash-1"]())
    res["Q2-G-deepseek-v4-pro:0813-3"] = q2_variants(ER.ENCODERS["Q2-G-deepseek-v4-pro:0813-3"]())
    for enc in res.values():
        for rec in enc.values():
            rec.pop("draft", None)
    C.write_json("e3_probe_stated", res)
    print("=" * 100)
    print("SUMMARY")
    for enc, vs in res.items():
        for name, rec in vs.items():
            ca = rec.get("check_account") or {}
            n1 = rec.get("nc_strengthened_v1") or {}
            n2 = rec.get("nc_strict_baseline") or {}
            print(f"{enc} {name}: check_status={rec.get('check_status')!r} F1={ca.get('F1')} "
                  f"NC strengthened={n1.get('status')}/{n1.get('failed_clause')}/{n1.get('branch')} "
                  f"strict={n2.get('status')}/{n2.get('failed_clause')}")


if __name__ == "__main__":
    main()
