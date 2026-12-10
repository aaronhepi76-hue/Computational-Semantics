"""Shared helpers for the 06_repro experiments (read-only use of src/ and of the notation probe).

Run each experiment from the repository root: python3 semantics/audit/06_repro/<name>.py
The package is imported the way pytest does it (src on the import path). If the interpreter that started the
script lacks z3, the script re-executes itself with .venv/bin/python, which has the harness dependencies.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = HERE / "out"
PROBE = REPO / "docs/superpowers/spikes/2026-12-09-notation-probe/probe"
PROBE_DATA = REPO / "docs/superpowers/spikes/2026-12-09-notation-probe/data"


def bootstrap() -> None:
    """Put src on the path; re-exec under .venv python if z3 is missing."""
    src = str(REPO / "src")
    if src not in sys.path:
        sys.path.insert(0, src)
    try:
        import z3  # noqa: F401
        import fable_harness  # noqa: F401
    except ImportError:
        venv_py = REPO / ".venv/bin/python"
        if os.environ.get("REPRO_REEXEC") != "1" and venv_py.exists():
            os.environ["REPRO_REEXEC"] = "1"
            os.environ["PYTHONPATH"] = src
            os.execv(str(venv_py), [str(venv_py)] + sys.argv)
        raise


bootstrap()

# the probe module is imported read-only; its __pycache__ is not written next to it
sys.dont_write_bytecode = True
if str(PROBE) not in sys.path:
    sys.path.insert(0, str(PROBE))

from fable_harness.ir import (  # noqa: E402
    AnchorMapEntry,
    BoundaryMapEntry,
    CandidateAccountIR,
    CompDecl,
    EditCompDeleteTag,
    EditDecl,
    EditIdentityTag,
    EditMapEntry,
    EditPortSetTag,
    EditRelationReplaceTag,
    ExprBuilder,
    ExtRel,
    FullRel,
    IntRangeSort,
    OrganizationIR,
    PortDecl,
    PortMapEntry,
    QProd,
    QuestionIR,
    RelationEntry,
    ScopeExclusion,
    TransportIR,
    int_val,
)
from fable_harness.kernel import (  # noqa: E402
    check_account,
    eval_noncircular,
    eval_nonvacuous,
    infer_respect,
    validate_static_and_algebra,
    verify_f1_portfolio,
)
from fable_harness.kernel.finite_eval import finite_proj_set  # noqa: E402

BRANCHES = {
    "(i)": "has no non-queried auxiliary/upstream ports",
    "(ii)": "remain constant across all contract pairs in C",
    "(iii)": "maps under tau to queried-only component replacement",
    "(iv)": "lacks answer variation outside standalone clamping component(s)",
}


def branch_of(failed_clause, reason):
    """Classify an NC-2b reason string into branch (i) to (iv); None when not NC-2b."""
    if failed_clause != "NC-2b":
        return None
    for name, frag in BRANCHES.items():
        if frag in (reason or ""):
            return name
    return "unclassified"


def jsafe(x):
    if isinstance(x, (set, frozenset)):
        return sorted((jsafe(i) for i in x), key=lambda v: json.dumps(v, sort_keys=True))
    if isinstance(x, tuple):
        return [jsafe(i) for i in x]
    if isinstance(x, list):
        return [jsafe(i) for i in x]
    if isinstance(x, dict):
        return {str(k): jsafe(v) for k, v in x.items()}
    if hasattr(x, "model_dump"):
        return jsafe(x.model_dump())
    return x


def write_json(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / f"{name}.json", "w", encoding="utf-8") as fh:
        json.dump(jsafe(data), fh, indent=1, sort_keys=False, ensure_ascii=False)
        fh.write("\n")


# ------------------------------------------------------------------ verdict summaries

def env_summary(v):
    det = json.loads(v.details_json)
    cex = v.counterexample
    return {
        "status": v.status,
        "details": det,
        "cex_kind": None if cex is None else cex.kind,
        "cex": None if cex is None else cex.model_dump(),
        "given": [g.model_dump() for g in v.given],
        "unsettled_reasons": list(v.unsettled_reasons),
    }


def account_record(v):
    s = env_summary(v)
    d = s["details"]
    return {
        "status": s["status"],
        "Account": d.get("Account"),
        "ExposureComplete": d.get("ExposureComplete"),
        "F1": d.get("F1"),
        "F2": d.get("F2"),
        "A": d.get("A"),
        "NonCircular": d.get("NonCircular"),
        "NonVacuous": d.get("NonVacuous"),
        "nc_failed_clause": d.get("nc_failed_clause"),
        "nv_defect_kind": d.get("nv_defect_kind"),
        "counterexample_kind": s["cex_kind"],
        "counterexample": s["cex"],
        "given": s["given"],
        "unsettled_reasons": s["unsettled_reasons"],
    }


def nc_record(v):
    s = env_summary(v)
    cex = s["cex"] or {}
    fc = cex.get("failed_clause")
    reason = cex.get("reason")
    return {
        "status": s["status"],
        "failed_clause": fc,
        "branch": branch_of(fc, reason),
        "reason": reason,
        "factor_comps": cex.get("factor_comps"),
        "clamping_comps": cex.get("clamping_comps"),
        "warnings": s["details"].get("warnings"),
        "cex_kind": s["cex_kind"],
    }


# ------------------------------------------------------------------ compiled orgs and the standard set

def compile_pair(d, e):
    return validate_static_and_algebra(d), validate_static_and_algebra(e)


def with_respect(co_d, question):
    """Same update as the probe's run_kernel: set inferred_respect from infer_respect."""
    respect, reason = infer_respect(question.query, co_d, question.contract_pairs)
    if question.inferred_respect != respect:
        question = question.model_copy(update={"inferred_respect": respect})
    return question, respect, reason


def queried_ports(query):
    if query.kind == "production":
        return list(query.target_ports)
    raise ValueError("only production queries are used")


def _gv(g):
    return g.value if hasattr(g, "value") else None


def eval_dag(dag, env):
    """Evaluate an ExprDAG (bool, enum, int nodes) under env: port_id -> python value."""
    vals = []
    for node in dag.nodes:
        k = node.kind
        if k == "var":
            vals.append(env[node.port_id])
        elif k == "const":
            vals.append(_gv(node.val))
        elif k == "unop":
            a = vals[node.arg]
            vals.append({"not": lambda x: not x, "neg": lambda x: -x}[node.op](a))
        elif k == "binop":
            a, b = vals[node.left], vals[node.right]
            ops = {"and": lambda x, y: bool(x and y), "or": lambda x, y: bool(x or y),
                   "implies": lambda x, y: (not x) or bool(y), "xor": lambda x, y: bool(x) != bool(y),
                   "iff": lambda x, y: bool(x) == bool(y), "eq": lambda x, y: x == y, "neq": lambda x, y: x != y,
                   "lt": lambda x, y: x < y, "le": lambda x, y: x <= y, "gt": lambda x, y: x > y,
                   "ge": lambda x, y: x >= y, "add": lambda x, y: x + y, "sub": lambda x, y: x - y,
                   "mul": lambda x, y: x * y, "mod": lambda x, y: x % y}
            vals.append(ops[node.op](a, b))
        elif k == "ite":
            vals.append(vals[node.then_idx] if vals[node.cond] else vals[node.else_idx])
        else:
            raise NotImplementedError(f"expression node kind {k}")
    return vals[dag.root_idx]


def port_values(org):
    out = {}
    for p in org.ports:
        s = p.sort
        if s.kind == "bool":
            out[p.port_id] = [False, True]
        elif s.kind == "enum":
            out[p.port_id] = list(s.symbols)
        elif s.kind == "int_range":
            out[p.port_id] = list(range(s.lo, s.hi + 1))
        else:
            raise NotImplementedError(f"sort {s.kind}")
    return out


def effective_spec(org, comp_id, edit_id, bnd_id):
    """Independent re-derivation of the effective relation of a component at (edit, boundary)."""
    ed = next(e for e in org.edits if e.edit_id == edit_id)
    rels = {(r.comp_id, r.edit_id, r.boundary_id): r.spec for r in org.relations}
    if comp_id not in ed.repl:
        return rels[(comp_id, org.identity_edit, bnd_id)]
    if (comp_id, edit_id, bnd_id) in rels:
        return rels[(comp_id, edit_id, bnd_id)]
    return FullRel(kind="full_rel")


def brute_force_solutions(org, edit_id, bnd_id):
    """All assignments of every port satisfying every component's effective relation (independent of the kernel)."""
    import itertools
    doms = port_values(org)
    pids = [p.port_id for p in org.ports]
    comps = [(c.comp_id, c.footprint, effective_spec(org, c.comp_id, edit_id, bnd_id)) for c in org.components]
    sols = []
    for combo in itertools.product(*[doms[p] for p in pids]):
        env = dict(zip(pids, combo))
        ok = True
        for cid, fp, spec in comps:
            if spec.kind == "full_rel":
                continue
            if spec.kind == "ext_rel":
                rows = [tuple(_gv(g) for g in row) for row in spec.rows]
                if tuple(env[p] for p in fp) not in rows:
                    ok = False
                    break
            elif spec.kind == "sym_finite_rel":
                if not eval_dag(spec.expr, env):
                    ok = False
                    break
            else:
                raise NotImplementedError(spec.kind)
        if ok:
            sols.append(env)
    return sols


def answer_profile(co_d, question, org=None):
    """Per contract pair: sorted list of value tuples of the queried ports in Sol_D(edit, boundary).

    Primary method: independent brute-force enumeration over the finite domains (org = the OrganizationIR).
    Cross-check: fable_harness.kernel.finite_eval.finite_proj_set, which returns None for symbolic relations.
    """
    q = queried_ports(question.query)
    org = org if org is not None else co_d.org
    out = {}
    cross = {}
    comps = list(co_d.comps.keys())
    ports = list(co_d.port_order)
    for (a, b) in question.contract_pairs:
        sols = brute_force_solutions(org, a, b)
        out[f"{a},{b}"] = sorted([list(s[p] for p in q) for s in sols], key=lambda t: json.dumps(t)) if False else \
            sorted({tuple(s[p] for p in q) for s in sols}, key=lambda t: json.dumps(list(t)))
        out[f"{a},{b}"] = [list(t) for t in out[f"{a},{b}"]]
        cross[f"{a},{b}"] = {"n_solutions": len(sols)}
        try:
            r = finite_proj_set(co_d, comps, ports, q, a, b, max_rows=10**7)
        except Exception as exc:  # noqa: BLE001
            r = None
            cross[f"{a},{b}"]["finite_proj_set_error"] = f"{type(exc).__name__}: {str(exc)[:100]}"
        if r is None:
            cross[f"{a},{b}"]["finite_proj_set"] = None
        else:
            conv = []
            for t in r:
                conv.append([x[1] for x in t])
            conv = sorted(conv, key=lambda t: json.dumps(t))
            cross[f"{a},{b}"]["finite_proj_set"] = conv
            cross[f"{a},{b}"]["agrees_with_brute_force"] = conv == out[f"{a},{b}"]
    return out, cross


def _spec_dump(spec):
    return spec.model_dump() if spec is not None else None


def pair_facts(d_org, e_org, question, cand):
    """Item 5: per contract pair, does the D edit set a queried port, does tau-image replace a Gamma component,
    is the edit a no-op at the relation level (every replaced component gets a relation equal to its baseline)."""
    q = set(queried_ports(question.query))
    gamma = set(cand.active_gamma)
    tau = {m.src_edit: m.dst_edit for m in cand.transport.tau}
    d_edits = {e.edit_id: e for e in d_org.edits}
    e_edits = {e.edit_id: e for e in e_org.edits}
    rels = {(r.comp_id, r.edit_id, r.boundary_id): r.spec for r in d_org.relations}
    idn = d_org.identity_edit
    out = {}
    for (a, b) in question.contract_pairs:
        ed = d_edits[a]
        tag = ed.edit_tag
        sets_port = None
        if tag.kind == "port_set":
            sets_port = tag.port_id
        sets_queried = sets_port in q if sets_port else False
        img = e_edits[tau[a]]
        replaces_gamma = sorted(set(img.repl) & gamma)
        noop = None
        detail = {}
        if a == idn:
            noop = True
        else:
            noop = True
            for c in ed.repl:
                base = rels.get((c, idn, b))
                new = rels.get((c, a, b))
                if new is None and tag.kind == "comp_delete":
                    new_d = {"kind": "full_rel"}  # kernel gives a deleted component the full relation
                else:
                    new_d = _spec_dump(new)
                base_d = _spec_dump(base)
                same = new_d == base_d
                detail[c] = {"baseline": base_d, "edit": new_d, "same": same}
                if not same:
                    noop = False
        out[f"{a},{b}"] = {
            "edit_kind": tag.kind,
            "sets_queried_port": bool(sets_queried),
            "sets_port": sets_port,
            "tau_image_replaces_gamma": replaces_gamma,
            "noop_at_relation_level": noop,
            "replaced_components": list(ed.repl),
            "noop_detail": detail,
        }
    return out


def full_rel_components(org):
    idn = org.identity_edit
    return sorted(r.comp_id for r in org.relations if r.edit_id == idn and r.spec.kind == "full_rel")


def f1_info(co_d, co_e, question, cand, account_cex):
    """F1 counterexample subset_U / edit_id / direction (from the check_account counterexample if it is one,
    else from verify_f1_portfolio)."""
    if account_cex is not None and account_cex.get("kind") == "f1_counterexample":
        return {"source": "check_account", "subset_U": account_cex["raw_subset"], "edit_id": account_cex["edit_id"],
                "boundary_id": account_cex["boundary_id"], "direction": account_cex["direction"]}
    v = verify_f1_portfolio(co_d, co_e, cand.transport, cand.active_gamma, question.contract_pairs,
                            cand.subnetwork_background, cand.cfs_semantics_mode)
    c = v.counterexample
    if c is not None and c.kind == "f1_counterexample":
        return {"source": "verify_f1_portfolio", "status": v.status, "subset_U": c.raw_subset, "edit_id": c.edit_id,
                "boundary_id": c.boundary_id, "direction": c.direction}
    return {"source": "verify_f1_portfolio", "status": v.status, "subset_U": None, "edit_id": None,
            "boundary_id": None, "direction": None}


def standard_set(d, e, question, cand, *, with_f1_cex=False, account_kwargs=None, profile=True):
    """Items 1 to 5 of the 'standard set' of the hand-off. Returns a JSON-able dict.

    Exceptions in any call are recorded in an 'errors' list and leave that item None.
    """
    rec = {"errors": []}
    t0 = time.perf_counter()
    try:
        co_d, co_e = compile_pair(d, e)
    except Exception as exc:  # noqa: BLE001
        import traceback
        rec["errors"].append({"stage": "compile", "type": type(exc).__name__, "msg": str(exc)[:400],
                              "traceback": traceback.format_exc()})
        return rec
    question, respect, rreason = with_respect(co_d, question)
    rec["infer_respect"] = respect
    rec["infer_respect_reason"] = rreason
    rec["queried_ports"] = queried_ports(question.query)
    rec["gamma"] = list(cand.active_gamma)
    rec["subnetwork_background"] = list(cand.subnetwork_background)
    rec["full_rel_components_in_D"] = full_rel_components(d)
    rec["n_full_rel_in_D"] = len(rec["full_rel_components_in_D"])

    def step(name, fn):
        import traceback
        try:
            return fn()
        except Exception as exc:  # noqa: BLE001
            rec["errors"].append({"stage": name, "type": type(exc).__name__, "msg": str(exc)[:400],
                                  "traceback": traceback.format_exc()})
            return None

    kw = dict(account_kwargs or {})
    v = step("check_account", lambda: check_account(co_d, co_e, question, cand, **kw))
    if v is not None:
        rec["check_account"] = account_record(v)
        det = rec["check_account"]
        d_ = {k: det[k] for k in ("Account", "ExposureComplete", "F1", "F2", "A", "NonCircular", "NonVacuous",
                                  "nc_failed_clause", "nv_defect_kind")}
        if det["status"] == "certified":
            rec["check_status"] = "certified"
        else:
            false_names = [n for n in ("ExposureComplete", "F1", "F2", "A", "NonCircular", "NonVacuous")
                           if d_.get(n) is False]
            rec["check_status"] = (f"{det['status']}; false: {','.join(false_names)}; "
                                   f"nc_failed_clause={d_['nc_failed_clause']}; nv_defect_kind={d_['nv_defect_kind']}")
    v2 = step("eval_noncircular strengthened_v1",
              lambda: eval_noncircular(co_d, co_e, question, cand, cfs_semantics_mode="strengthened_v1"))
    if v2 is not None:
        rec["nc_strengthened_v1"] = nc_record(v2)
    v3 = step("eval_noncircular strict_baseline",
              lambda: eval_noncircular(co_d, co_e, question, cand, cfs_semantics_mode="strict_baseline"))
    if v3 is not None:
        rec["nc_strict_baseline"] = nc_record(v3)
    if profile:
        ap = step("answer_profile", lambda: answer_profile(co_d, question, d))
        if ap is not None:
            rec["answer_profile_D"], rec["answer_profile_cross_check"] = ap
        rec["answer_profile_method"] = ("independent brute-force enumeration over the finite port domains; "
                                        "finite_proj_set recorded as a cross-check where it answers")
    rec["pair_facts"] = step("pair_facts", lambda: pair_facts(d, e, question, cand))
    if with_f1_cex:
        rec["f1_info"] = step("f1", lambda: f1_info(co_d, co_e, question, cand,
                                                    (rec.get("check_account") or {}).get("counterexample")))
    rec["seconds"] = round(time.perf_counter() - t0, 2)
    return rec


def profile_constant_at_no_queried_set_pairs(rec):
    """True when the answer profile is the same set at every pair whose edit sets no queried port;
    None if the profile is unavailable."""
    prof = rec.get("answer_profile_D")
    facts = rec.get("pair_facts")
    if not prof or not facts:
        return None
    sets = [json.dumps(prof[k], sort_keys=True) for k, f in facts.items() if not f["sets_queried_port"]]
    if any(prof[k] is None for k, f in facts.items() if not f["sets_queried_port"]):
        return None
    return len(set(sets)) <= 1


def brief(rec):
    """One-paragraph human-readable view of a standard-set record."""
    lines = []
    ca = rec.get("check_account")
    if ca:
        lines.append("check_account: status=%s Account=%s ExposureComplete=%s F1=%s F2=%s A=%s NonCircular=%s "
                     "NonVacuous=%s nc_failed_clause=%s nv_defect_kind=%s cex_kind=%s"
                     % (ca["status"], ca["Account"], ca["ExposureComplete"], ca["F1"], ca["F2"], ca["A"],
                        ca["NonCircular"], ca["NonVacuous"], ca["nc_failed_clause"], ca["nv_defect_kind"],
                        ca["counterexample_kind"]))
        if ca.get("given") or ca.get("unsettled_reasons"):
            lines.append("  given=%s" % json.dumps(ca["given"]))
            lines.append("  unsettled_reasons=%s" % json.dumps(ca["unsettled_reasons"]))
    for key in ("nc_strengthened_v1", "nc_strict_baseline"):
        r = rec.get(key)
        if r:
            lines.append("%s: status=%s failed_clause=%s branch=%s factor_comps=%s clamping_comps=%s"
                         % (key, r["status"], r["failed_clause"], r["branch"], r["factor_comps"], r["clamping_comps"]))
            lines.append("  reason: %s" % r["reason"])
            if key == "nc_strict_baseline":
                lines.append("  warnings: %s" % json.dumps(r["warnings"]))
    if rec.get("answer_profile_D") is not None:
        lines.append("answer_profile_D: %s" % json.dumps(rec["answer_profile_D"]))
    if rec.get("pair_facts"):
        for k, f in rec["pair_facts"].items():
            lines.append("  pair %s: kind=%s sets_queried=%s tau_replaces_gamma=%s noop=%s"
                         % (k, f["edit_kind"], f["sets_queried_port"], f["tau_image_replaces_gamma"],
                            f["noop_at_relation_level"]))
    if rec.get("infer_respect"):
        lines.append("infer_respect: %s" % rec["infer_respect"])
    if rec.get("errors"):
        for er in rec["errors"]:
            lines.append("ERROR in %s: %s: %s" % (er["stage"], er["type"], er["msg"]))
            lines.append(er["traceback"])
    return "\n".join(lines)
