"""Shared helpers for the 07_repro experiments (read-only use of src/, of the notation probe and of 06_repro).

Run each experiment from the repository root: python3 semantics/audit/07_repro/<name>.py
The helpers of 06_repro/_common.py are imported unchanged (that module re-executes the interpreter under
.venv/bin/python when z3 is missing). Everything in the section "independent enumeration" below is written from the
definitions in the hand-off and does not call any kernel function that decides (F1) or the clamp rule.
"""

from __future__ import annotations

import itertools
import json
import sys
import traceback
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = HERE / "out"
R06 = REPO / "semantics/audit/06_repro"
for p in (str(R06), str(REPO)):
    if p not in sys.path:
        sys.path.insert(0, p)

import _common as C  # noqa: E402  (06_repro, unchanged; puts src and the probe on the path)
import _case2 as K  # noqa: E402  (06_repro, unchanged)
import encode_readings as ER  # noqa: E402  (probe module, read-only)

ModeS = "strengthened_v1"
ModeB = "strict_baseline"


def write_json(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / f"{name}.json", "w", encoding="utf-8") as fh:
        json.dump(C.jsafe(data), fh, indent=1, ensure_ascii=False)
        fh.write("\n")


def sset(x):
    """Sorted list of value tuples, JSON-able."""
    return [list(t) for t in sorted(x, key=lambda t: json.dumps(list(t), default=str))]


# ------------------------------------------------------------------ case objects

class Case:
    def __init__(self, name, d, e, q, cand):
        self.name, self.d, self.e, self.q, self.cand = name, d, e, q, cand

    def clone_with(self, **kw):
        cand = self.cand.model_copy(update={k: v for k, v in kw.items() if k in
                                            ("active_gamma", "subnetwork_background", "assembly_background",
                                             "cfs_semantics_mode")})
        q = self.q
        if "cfs_semantics_mode" in kw:
            q = q.model_copy(update={"cfs_semantics_mode": kw["cfs_semantics_mode"]})
        return Case(self.name, self.d, self.e, q, cand)


def probe_case(cell):
    b = ER.ENCODERS[cell]()
    return Case(cell, b["d"], b["e"], b["question"], b["cand"]), b


def e2_case(label, cond, fallback=False):
    cfg = {"2a": dict(unconstrained=()), "2d": dict(unconstrained=("cf",))}[cond]
    if fallback:
        d, e, q, cand = K.make_case(f"fb_{label}{cond}", gamma=("cu", "cf", "ch", "cw", "cv"), sub_bg=(), **cfg)
    else:
        d, e, q, cand = K.make_case(f"{label}{cond}", gamma=("cf", "ch", "cw", "cv"), sub_bg=("cu",), **cfg)
    return Case(f"E2-{'fb' if fallback else 'main'} {cond}", d, e, q, cand)


def sym(fn):
    b = C.ExprBuilder()
    fn(b)
    return ER.R_sym(b.build())


def draft_case(draft, query, active, background, asm_bg=(), name=None):
    d, e, q, cand = ER.assemble(draft, query, active, background)
    if asm_bg:
        cand = cand.model_copy(update={"assembly_background": ["k_" + c for c in asm_bg]})
    return Case(name or draft.name, d, e, q, cand)


def q3_draft_variant(which):
    """3A-1 / 3A-2 as in 06_repro/e3_probe_stated.py (copied construction)."""
    import copy
    built = ER.ENCODERS["Q3-G-glm-5.3-flash-1"]()
    draft = copy.deepcopy(built["draft"])
    base1 = {"node_n": sym(lambda b: b.iff(b.var("alt"), b.not_(b.var("a_det")))),
             "spec_Y": sym(lambda b: b.iff(b.var("free_f"), b.var("alt"))),
             "verdict": sym(lambda b: b.iff(b.var("consistent"), b.var("free_f")))}
    for c, s in base1.items():
        draft.base[c] = s
    if which == "3A-2":
        draft.base["spec_X"] = sym(lambda b: b.and_(b.var("x_nec"), b.iff(b.var("a_det"), b.var("x_nec"))))
    return draft, built


def q2_draft_variant(which):
    """3B-1 / 3B-2 as in 06_repro/e3_probe_stated.py (copied construction)."""
    import copy
    built = ER.ENCODERS["Q2-G-deepseek-v4-pro:0813-3"]()
    draft = copy.deepcopy(built["draft"])
    draft.base["guard1"] = sym(lambda b: b.iff(b.var("phi1"), b.eq(b.var("blk"), b.enum_const("rest"))))
    if which == "3B-2":
        draft.base["step1"] = sym(lambda b: b.eq(b.var("s1"), b.ite(b.eq(b.var("blk"), b.enum_const("Istar")),
                                                                    b.int_const(1), b.int_const(0))))
        draft.base["step2"] = sym(lambda b: b.eq(b.var("s2"), b.var("s1")))

        def true_of(port):
            return sym(lambda b: b.eq(b.var(port), b.bool_const(True)))
        draft.base.update({"guard2": true_of("phi2"), "budget1": true_of("ok1"), "budget2": true_of("ok2"),
                           "accept": true_of("psi")})
    return draft, built


def case_3x(label):
    if label.startswith("3A"):
        draft, built = q3_draft_variant(label)
    else:
        draft, built = q2_draft_variant(label)
    active = [c[2:] for c in built["cand"].active_gamma]
    bg = [c[2:] for c in built["cand"].subnetwork_background]
    return draft, built["question"].query, active, bg


# ------------------------------------------------------------------ independent enumeration

def fp_map(org):
    return {c.comp_id: list(c.footprint) for c in org.components}


def doms(org):
    return C.port_values(org)


def solve(org, cids, edit, bnd, extra_ports=()):
    """All assignments of the ports touched by cids (plus extra_ports) satisfying the effective relation of every
    listed component at (edit, bnd). Own evaluator (06_repro/_common.effective_spec, eval_dag)."""
    fps = fp_map(org)
    d = doms(org)
    ports = sorted({p for c in cids for p in fps[c]} | set(extra_ports))
    specs = [(c, fps[c], C.effective_spec(org, c, edit, bnd)) for c in cids]
    sols = []
    for combo in itertools.product(*[d[p] for p in ports]):
        env = dict(zip(ports, combo))
        ok = True
        for _c, fp, spec in specs:
            if spec.kind == "full_rel":
                continue
            if spec.kind == "ext_rel":
                rows = [tuple(C._gv(g) for g in row) for row in spec.rows]
                if tuple(env[p] for p in fp) not in rows:
                    ok = False
                    break
            elif spec.kind == "sym_finite_rel":
                if not C.eval_dag(spec.expr, env):
                    ok = False
                    break
            else:
                raise NotImplementedError(spec.kind)
        if ok:
            sols.append(env)
    return sols


def proj(sols, ports):
    return {tuple(s[p] for p in ports) for s in sols}


def spec_kind(org, cid, edit, bnd):
    return C.effective_spec(org, cid, edit, bnd).kind


def v_of(org, comps):
    fps = fp_map(org)
    return sorted({p for c in comps for p in fps[c]})


def direct_bg(org, U, bg):
    """sub_bg parts whose footprint intersects V_U (V_U = union of the footprints of U in org)."""
    fps = fp_map(org)
    vu = set(v_of(org, U))
    return [c for c in bg if vu & set(fps[c])]


def chain_bg(org, U, bg):
    """sub_bg parts reachable from V_U through shared ports, directly or through other sub_bg parts."""
    fps = fp_map(org)
    ports = set(v_of(org, U))
    joined = []
    changed = True
    while changed:
        changed = False
        for c in bg:
            if c not in joined and ports & set(fps[c]):
                joined.append(c)
                ports |= set(fps[c])
                changed = True
    return joined


def lam_map(cand):
    return {m.model_comp: list(m.target_comps) for m in cand.transport.lam}


def lam_of(cand, comps):
    lm = lam_map(cand)
    out = []
    for c in comps:
        out.extend(lm[c])
    return out


def gv_dict(witness):
    return {w.port_id if hasattr(w, "port_id") else w["port_id"]:
            (w.value.value if hasattr(w, "value") else w["value"]["value"]) for w in witness}


# ------------------------------------------------------------------ kernel call wrappers

def compile_case(case):
    return C.compile_pair(case.d, case.e)


def kernel_f1(case, mode=ModeS, gamma=None, sub_bg=None, caps=None):
    co_d, co_e = compile_case(case)
    kw = {}
    if caps is not None:
        kw["caps"] = caps
    v = C.verify_f1_portfolio(co_d, co_e, case.cand.transport,
                              list(case.cand.active_gamma if gamma is None else gamma),
                              case.q.contract_pairs,
                              list(case.cand.subnetwork_background if sub_bg is None else sub_bg), mode, **kw)
    cex = v.counterexample
    return {"status": v.status, "mode_in_envelope": v.cfs_semantics_mode,
            "counterexample": None if cex is None else cex.model_dump(),
            "details": json.loads(v.details_json), "unsettled_reasons": list(v.unsettled_reasons)}


def check_acct(case, mode=ModeS):
    """check_account in `mode`, with the mode set on candidate and question and passed explicitly."""
    c2 = case.clone_with(cfs_semantics_mode=mode)
    co_d, co_e = compile_case(c2)
    q, respect, rreason = C.with_respect(co_d, c2.q)
    v = None
    err = None
    try:
        v = C.check_account(co_d, co_e, q, c2.cand, cfs_semantics_mode=mode)
    except TypeError:
        v = C.check_account(co_d, co_e, q, c2.cand)
    rec = C.account_record(v)
    rec["mode_in_envelope"] = v.cfs_semantics_mode
    rec["infer_respect"] = respect
    return rec


def eval_nc(case, mode=ModeS):
    c2 = case.clone_with(cfs_semantics_mode=mode)
    co_d, co_e = compile_case(c2)
    q, _, _ = C.with_respect(co_d, c2.q)
    v = C.eval_noncircular(co_d, co_e, q, c2.cand, cfs_semantics_mode=mode)
    rec = C.nc_record(v)
    rec["mode_in_envelope"] = v.cfs_semantics_mode
    return rec


def six(rec):
    return {k: rec.get(k) for k in ("status", "Account", "ExposureComplete", "F1", "F2", "A", "NonCircular",
                                    "NonVacuous", "nc_failed_clause", "nv_defect_kind", "counterexample_kind",
                                    "mode_in_envelope")}


def guarded(fn, *a, **kw):
    try:
        return fn(*a, **kw)
    except Exception as exc:  # noqa: BLE001
        return {"error": f"{type(exc).__name__}: {str(exc)[:300]}", "traceback": traceback.format_exc()}


# ------------------------------------------------------------------ tabulated twin (sym_finite_rel -> ext_rel)

def _mk_val(sort, v):
    from fable_harness import ir
    if sort.kind == "bool":
        return ir.bool_val(v)
    if sort.kind == "enum":
        return ir.enum_val(v)
    if sort.kind == "int_range":
        return ir.int_val(v)
    raise NotImplementedError(sort.kind)


def tabulate_org(org):
    sorts = {p.port_id: p.sort for p in org.ports}
    fps = {c.comp_id: list(c.footprint) for c in org.components}
    dm = C.port_values(org)
    rels = []
    n = 0
    for r in org.relations:
        if r.spec.kind == "sym_finite_rel":
            fp = fps[r.comp_id]
            rows = []
            for combo in itertools.product(*[dm[p] for p in fp]):
                env = dict(zip(fp, combo))
                if C.eval_dag(r.spec.expr, env):
                    rows.append([_mk_val(sorts[p], v) for p, v in zip(fp, combo)])
            r = r.model_copy(update={"spec": C.ExtRel(kind="ext_rel", rows=rows)})
            n += 1
        rels.append(r)
    return org.model_copy(update={"relations": rels}), n


def tabulate_case(case):
    d2, n1 = tabulate_org(case.d)
    e2, n2 = tabulate_org(case.e)
    cand = case.cand.model_copy(update={"model_org": e2})
    return Case(case.name + " (tabulated twin)", d2, e2, case.q, cand), {"n_relations_tabulated_D": n1, "n_relations_tabulated_E": n2}
