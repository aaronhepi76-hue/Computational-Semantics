#!/usr/bin/env python3
"""Task 4 of the notation probe: do the selected readings fit small tables?

Standard library plus fable_harness.ir, fable_harness.kernel and z3. No network, no model call.
Subcommands: selftest, select, show <cell_id>, run, check.
Run from the repository root with PYTHONPATH=src.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPIKE = HERE.parent
DATA = SPIKE / "data"
REPO = SPIKE.parents[3]

CODE_KEYS = ["R1", "R2", "R3a", "R3b", "R3c", "R3d", "R3e", "R3f", "R3g", "R3h", "R3i",
             "R4", "R4n", "R5", "R5d", "R6", "R8"]
QUESTIONS = ["Q1", "Q2", "Q3"]

# cell_id -> reason. Discarded cells are removed from the pool and the rule is applied again.
DISCARDS: dict[str, str] = {}

D3_KEYS = ["cell_id", "ports", "max_domain", "parts", "changes", "tests", "question_kind",
           "behaviour_forms", "validated", "check_status", "path", "ms", "could_not_express",
           "variant", "model", "size_class"]


# ------------------------------------------------------------------ data and selection

def read_jsonl(path):
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def agreement(codes_a, codes_b):
    """Number of the 17 code fields on which the two judges gave the same value."""
    return sum(1 for k in CODE_KEYS if codes_a.get(k) == codes_b.get(k))


def load_all():
    grid = {g["cell_id"]: g for g in read_jsonl(DATA / "grid.jsonl")}
    j1 = {c["cell_id"]: c for c in read_jsonl(DATA / "codes_judge1.jsonl")}
    j2 = {c["cell_id"]: c for c in read_jsonl(DATA / "codes_judge2.jsonl")}
    return grid, j1, j2


def qualifies(g, c1, c2):
    if c1 is None or c2 is None:
        return False
    if c1["status"] != "ok" or c2["status"] != "ok":
        return False
    if g.get("truncated"):
        return False
    for c in (c1["codes"], c2["codes"]):
        if c.get("R1") != "formal":
            return False
        if any(c.get("R3" + x) != "yes" for x in "abcdefg"):
            return False
        if c.get("R4") == "fact":
            return False
    return True


def all_qualifying():
    grid, j1, j2 = load_all()
    out = []
    for cid, g in grid.items():
        if cid not in j1 or cid not in j2:
            continue
        if not qualifies(g, j1[cid], j2[cid]):
            continue
        out.append({"cell_id": cid, "question": g["question"], "variant": g["variant"], "model": g["model"],
                    "size_class": g["size_class"], "agreement": agreement(j1[cid]["codes"], j2[cid]["codes"])})
    return out, len(j1)


def ordered_pools(discards=None):
    discards = DISCARDS if discards is None else discards
    qual, _ = all_qualifying()
    pools = {q: [] for q in QUESTIONS}
    for r in qual:
        if r["cell_id"] in discards:
            continue
        pools[r["question"]].append(r)
    for q in QUESTIONS:
        pools[q].sort(key=lambda r: (-r["agreement"], r["cell_id"]))
    return pools


def choose_two(pool):
    """D1: first pick, then first with a different size class, else first from another model."""
    notes = []
    if not pool:
        return [], ["shortfall: empty pool"]
    first = pool[0]
    second = next((r for r in pool[1:] if r["size_class"] != first["size_class"]), None)
    if second is None:
        second = next((r for r in pool[1:] if r["model"] != first["model"]), None)
        if second is None:
            return [first], ["shortfall: no second model in the pool"]
        notes.append("one big and one small not available")
    return [first, second], notes


def selection(discards=None):
    pools = ordered_pools(discards)
    chosen, notes = [], []
    for q in QUESTIONS:
        two, n = choose_two(pools[q])
        chosen.extend(two)
        notes.extend(f"{q}: {x}" for x in n)
    return chosen, notes, pools


# ------------------------------------------------------------------ domain sizes

def domain_size(sort):
    """D3 domain size of one port sort, or None if unbounded."""
    k = sort.kind
    if k == "bool":
        return 2
    if k == "enum":
        return len(sort.symbols)
    if k == "int_range":
        return sort.hi - sort.lo + 1
    if k == "int":
        if sort.lower_bound is None or sort.upper_bound is None:
            return None
        return sort.upper_bound - sort.lower_bound + 1
    if k == "finite_set":
        return 2 ** sort.universe_size
    if k == "real":
        return None
    if k == "tuple":
        total = 1
        for f in sort.field_sorts:
            s = domain_size(f.sort)
            if s is None:
                return None
            total *= s
        return total
    raise ValueError(f"unknown sort kind {k}")


def max_domain(org):
    sizes = [domain_size(p.sort) for p in org.ports]
    if any(s is None for s in sizes):
        return None
    return max(sizes)


def unbounded_ports(org):
    return [p.port_id for p in org.ports if domain_size(p.sort) is None]


def behaviour_forms(*orgs):
    forms = set()
    for org in orgs:
        for r in org.relations:
            if r.spec.kind == "ext_rel":
                forms.add("table")
            elif r.spec.kind in ("sym_finite_rel", "smt_rel"):
                forms.add("expression")
    return sorted(forms)


def full_rel_uses(*orgs):
    return [(o.org_id, r.comp_id, r.edit_id) for o in orgs for r in o.relations if r.spec.kind == "full_rel"]


# ------------------------------------------------------------------ instrumentation (D4)

class Counters:
    def __init__(self):
        self.active = False
        self.z3_check = 0
        self.z3_tactic = 0
        self.fin = {}  # name -> [non_none, none]

    def reset(self):
        self.z3_check = 0
        self.z3_tactic = 0
        self.fin = {}

    def z3_total(self):
        return self.z3_check + self.z3_tactic

    def fin_answered(self):
        return sum(v[0] for v in self.fin.values())

    def path(self):
        fin, z = self.fin_answered(), self.z3_total()
        if fin > 0 and z == 0:
            return "finite"
        if fin == 0 and z > 0:
            return "z3"
        if fin > 0 and z > 0:
            return "mixed"
        return None  # nothing answered and no solver call


COUNTS = Counters()
_INSTALLED = False

_FIN_TARGETS = [
    ("fable_harness.kernel.f1_portfolio", "try_finite_f1_single_subset"),
    ("fable_harness.kernel.f1_portfolio", "try_finite_verify_f1_portfolio"),
    ("fable_harness.kernel.f2_a_nc_nv", "try_finite_f2_pairs"),
    ("fable_harness.kernel.f2_a_nc_nv", "try_finite_query_fidelity"),
    ("fable_harness.kernel.f2_a_nc_nv", "try_finite_eval_noncircular_answers"),
    ("fable_harness.kernel.f2_a_nc_nv", "finite_sol_subnetwork"),
    ("fable_harness.kernel.f2_a_nc_nv", "finite_proj_set"),
    ("fable_harness.kernel.roles", "finite_proj_set"),
]


def install_instrumentation():
    """Wrap z3 solver entry points and the kernel's finite-evaluator functions, in this process only."""
    global _INSTALLED
    if _INSTALLED:
        return
    import importlib
    import z3

    orig_check = z3.Solver.check

    def check(self, *a, **k):
        if COUNTS.active:
            COUNTS.z3_check += 1
        return orig_check(self, *a, **k)

    z3.Solver.check = check

    orig_call = z3.Tactic.__call__

    def tactic_call(self, *a, **k):
        if COUNTS.active:
            COUNTS.z3_tactic += 1
        return orig_call(self, *a, **k)

    z3.Tactic.__call__ = tactic_call

    for modname, attr in _FIN_TARGETS:
        mod = importlib.import_module(modname)
        orig = getattr(mod, attr)

        def make(orig, key):
            def wrapped(*a, **k):
                res = orig(*a, **k)
                if COUNTS.active:
                    slot = COUNTS.fin.setdefault(key, [0, 0])
                    slot[1 if res is None else 0] += 1
                return res
            wrapped.__wrapped__ = orig
            return wrapped

        setattr(mod, attr, make(orig, f"{modname.split('.')[-1]}.{attr}"))
    _INSTALLED = True


# ------------------------------------------------------------------ the kernel run (D5)

def verdict_summary(v):
    """Return (status, detail dict) of a VerdictEnvelope."""
    d = json.loads(v.details_json)
    return v.status, d


def check_status_string(status, d):
    if status == "certified":
        return "certified"
    false_names = [n for n in ("ExposureComplete", "F1", "F2", "A", "NonCircular", "NonVacuous") if d.get(n) is False]
    return (f"{status}; false: {','.join(false_names)}; nc_failed_clause={d.get('nc_failed_clause')}; "
            f"nv_defect_kind={d.get('nv_defect_kind')}")


def run_kernel(d_org, e_org, question, cand):
    """Validate D and E, infer respect, run check_account with defaults. Returns a result dict."""
    from fable_harness.kernel import check_account, infer_respect, validate_static_and_algebra

    install_instrumentation()
    res = {"validated": False, "check_status": None, "path": None, "ms": None, "counts": None,
           "z3_validation": None, "respect": None, "respect_reason": None, "detail": None, "error": None}
    t0 = time.perf_counter()
    COUNTS.reset()
    COUNTS.active = True
    try:
        co_d = validate_static_and_algebra(d_org)
        co_e = validate_static_and_algebra(e_org)
        COUNTS.active = False
        res["z3_validation"] = {"check": COUNTS.z3_check, "tactic": COUNTS.z3_tactic}
        res["validated"] = True
        res["respect"], res["respect_reason"] = infer_respect(question.query, co_d, question.contract_pairs)
        if question.inferred_respect != res["respect"]:
            question = question.model_copy(update={"inferred_respect": res["respect"]})
        COUNTS.reset()
        COUNTS.active = True
        v = check_account(co_d, co_e, question, cand)
        COUNTS.active = False
        status, det = verdict_summary(v)
        res["detail"] = {k: det.get(k) for k in ("Account", "ExposureComplete", "F1", "F2", "A", "NonCircular",
                                                  "NonVacuous", "nc_failed_clause", "nv_defect_kind", "warnings")}
        res["status"] = status
        res["check_status"] = check_status_string(status, det)
        res["path"] = COUNTS.path()
        res["counts"] = {"z3_check": COUNTS.z3_check, "z3_tactic": COUNTS.z3_tactic,
                         "finite": {k: {"answered": v_[0], "none": v_[1]} for k, v_ in COUNTS.fin.items()}}
    except Exception as exc:  # noqa: BLE001 - recorded, not hidden
        COUNTS.active = False
        res["error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
        res["check_status"] = f"error: {res['error']}"
        res["path"] = None
    res["ms"] = round((time.perf_counter() - t0) * 1000.0, 1)
    return res


# ------------------------------------------------------------------ selftest

def selftest():
    fails = []

    def ok(name, cond):
        print(f"  {'ok' if cond else 'FAIL'}: {name}")
        if not cond:
            fails.append(name)

    a = {k: "x" for k in CODE_KEYS}
    b = dict(a)
    b["R1"] = "y"
    b["R4n"] = "z"
    ok("agreement of two dicts differing in two fields is 15", agreement(a, b) == 15)
    ok("agreement of identical dicts is 17", agreement(a, a) == 17)

    from fable_harness.ir import (BoolSort, EnumSort, FiniteSetSort, IntRangeSort, IntSort, RealSort,
                                  ScalarPortSort, TupleSort)
    ok("bool 2", domain_size(BoolSort(kind="bool")) == 2)
    ok("enum 3", domain_size(EnumSort(kind="enum", symbols=["a", "b", "c"])) == 3)
    ok("int_range [2,6] is 5", domain_size(IntRangeSort(kind="int_range", lo=2, hi=6)) == 5)
    ok("int bounded 7", domain_size(IntSort(kind="int", lower_bound=0, upper_bound=6)) == 7)
    ok("int half bounded null", domain_size(IntSort(kind="int", lower_bound=0, upper_bound=None)) is None)
    ok("int unbounded null", domain_size(IntSort(kind="int", lower_bound=None, upper_bound=None)) is None)
    ok("finite_set 3 is 8", domain_size(FiniteSetSort(kind="finite_set", universe_size=3)) == 8)
    ok("real null", domain_size(RealSort(kind="real", nonnegative=False, strictly_positive=False)) is None)
    tup = TupleSort(kind="tuple", field_sorts=[ScalarPortSort(sort=BoolSort(kind="bool")),
                                               ScalarPortSort(sort=IntRangeSort(kind="int_range", lo=0, hi=2))])
    ok("tuple bool x [0,2] is 6", domain_size(tup) == 6)
    tup2 = TupleSort(kind="tuple", field_sorts=[ScalarPortSort(sort=BoolSort(kind="bool")),
                                                ScalarPortSort(sort=RealSort(kind="real", nonnegative=False, strictly_positive=False))])
    ok("tuple with real field null", domain_size(tup2) is None)

    sys.path.insert(0, str(REPO))
    from tests.fable_harness import nc_factor_models as nm

    c1 = nm.tide_bell_case(query="plain", pi_form="vmap_aux", kill=False)
    r1 = run_kernel(c1.d, c1.e, c1.question, c1.cand)
    print("   tide_bell:", r1["check_status"], r1["path"], r1["counts"], r1["error"])
    ok("tide_bell status refuted", r1.get("status") == "refuted")
    ok("tide_bell path finite", r1["path"] == "finite")
    ok("tide_bell z3 count 0", r1["counts"] is not None and r1["counts"]["z3_check"] + r1["counts"]["z3_tactic"] == 0)

    c2 = nm.two_genuine_case(edits="sep", query="plain", pi_form="expr")
    r2 = run_kernel(c2.d, c2.e, c2.question, c2.cand)
    print("   two_genuine:", r2["check_status"], r2["path"], r2["counts"], r2["error"])
    ok("two_genuine status certified", r2.get("status") == "certified")
    ok("two_genuine path finite", r2["path"] == "finite")
    ok("two_genuine z3 count 0", r2["counts"] is not None and r2["counts"]["z3_check"] + r2["counts"]["z3_tactic"] == 0)

    # the instrumentation must see z3 when it is used: a direct solver call inside an active window
    import z3
    COUNTS.reset()
    COUNTS.active = True
    s = z3.Solver()
    s.add(z3.Bool("p"))
    s.check()
    COUNTS.active = False
    ok("z3 wrapper counts a solver call", COUNTS.z3_check == 1)
    COUNTS.reset()

    if fails:
        print("selftest: FAILED", fails)
        return 1
    print("selftest: ok")
    return 0


# ------------------------------------------------------------------ select and show

def cmd_select():
    qual, n_coded = all_qualifying()
    print(f"qualifying responses: {len(qual)} of {n_coded}")
    for q in QUESTIONS:
        print(f"  {q}: {sum(1 for r in qual if r['question'] == q)}")
    for v in "FSG":
        print(f"  variant {v}: {sum(1 for r in qual if r['variant'] == v)}")
    for q in QUESTIONS:
        for v in "FSG":
            n = sum(1 for r in qual if r["question"] == q and r["variant"] == v)
            print(f"  {q}-{v}: {n}")
    print(f"discards in force: {len(DISCARDS)}")
    for k, v in DISCARDS.items():
        print(f"  discard {k}: {v}")
    chosen, notes, pools = selection()
    for q in QUESTIONS:
        pool = pools[q]
        print(f"pool {q}: {len(pool)} candidates; size classes: "
              f"{sorted({r['size_class'] for r in pool})}; per variant: "
              f"{ {v: sum(1 for r in pool if r['variant'] == v) for v in 'FSG'} }")
        for i, r in enumerate(pool[:10], 1):
            print(f"    {i:2d} {r['cell_id']} variant={r['variant']} model={r['model']} "
                  f"size={r['size_class']} agreement={r['agreement']}/17")
    for n in notes:
        print(n)
    print("chosen six:")
    for r in chosen:
        print(f"  {r['cell_id']} variant={r['variant']} model={r['model']} size={r['size_class']} "
              f"agreement={r['agreement']}/17")
    if len(chosen) != 6 or any("shortfall" in n for n in notes):
        print("SHORTFALL: fewer than six readings could be chosen")
        return 1
    return 0


def cmd_show(cell_id):
    grid, _, _ = load_all()
    g = grid[cell_id]
    print(f"# question={g['question']} variant={g['variant']} model={g['model']} size_class={g['size_class']}")
    print(g["content"])
    return 0


# ------------------------------------------------------------------ constructors shared by the builders
# These helpers only assemble format objects from data that each builder states by hand.

def _ir():
    import fable_harness.ir as ir
    return ir


def S_bool():
    return _ir().BoolSort(kind="bool")


def S_enum(*symbols):
    return _ir().EnumSort(kind="enum", symbols=list(symbols))


def S_rng(lo, hi):
    return _ir().IntRangeSort(kind="int_range", lo=lo, hi=hi)


def R_full():
    return _ir().FullRel(kind="full_rel")


def R_sym(dag):
    return _ir().SymFiniteRel(kind="sym_finite_rel", expr=dag)


def _mirror_entry(rel, prefix):
    return _ir().RelationEntry(comp_id=prefix + rel.comp_id, edit_id=rel.edit_id,
                               boundary_id=rel.boundary_id, spec=rel.spec)


class Draft:
    """Hand-written description of D; to_org() makes D and its mirror E."""

    def __init__(self, name, ports, comps):
        self.name = name
        self.ports = ports          # list of (port_id, sort)
        self.comps = comps          # list of (comp_id, footprint)
        self.base = {}              # comp_id -> RelationSpec
        self.edits = []             # (edit_id, kind, spec) see add_*
        self.rel_entries = []       # (comp_id, edit_id, spec)

    def add_port_set(self, edit_id, comp, port, value):
        """A port-setting edit replaces the assigned component's relation by `port = value` (checked by the
        kernel as a pure cylinder), so the assigned component must be a one-port exogenous input component."""
        self.edits.append((edit_id, "port_set", (comp, port, value)))

    def add_rel_replace(self, edit_id, replacements):
        """replacements: dict comp_id -> RelationSpec"""
        self.edits.append((edit_id, "rel_replace", dict(replacements)))

    def to_org(self, org_id, prefix):
        ir = _ir()
        edits = [ir.EditDecl(edit_id="id", repl=[], edit_tag=ir.EditIdentityTag(kind="identity"))]
        rels = [ir.RelationEntry(comp_id=prefix + c, edit_id="id", boundary_id="b0", spec=self.base[c])
                for c, _ in self.comps]
        for edit_id, kind, spec in self.edits:
            if kind == "port_set":
                comp, port, value = spec
                edits.append(ir.EditDecl(edit_id=edit_id, repl=[prefix + comp], edit_tag=ir.EditPortSetTag(
                    kind="port_set", port_id=port, assigned_comp_id=prefix + comp, target_values=[value])))
                bb = ir.ExprBuilder()
                bb.eq(bb.var(port), bb.const(value))
                rels.append(ir.RelationEntry(comp_id=prefix + comp, edit_id=edit_id, boundary_id="b0",
                                             spec=R_sym(bb.build())))
            else:
                repl = [prefix + c for c in spec]
                edits.append(ir.EditDecl(edit_id=edit_id, repl=repl,
                                         edit_tag=ir.EditRelationReplaceTag(kind="rel_replace")))
                for c, rs in spec.items():
                    rels.append(ir.RelationEntry(comp_id=prefix + c, edit_id=edit_id, boundary_id="b0", spec=rs))
        return ir.OrganizationIR(
            org_id=org_id,
            ports=[ir.PortDecl(port_id=p, sort=so) for p, so in self.ports],
            components=[ir.CompDecl(comp_id=prefix + c, footprint=list(fp)) for c, fp in self.comps],
            boundaries=["b0"], identity_edit="id", edits=edits, compose_table=[], relations=rels)

    def edit_ids(self):
        return ["id"] + [e[0] for e in self.edits]


def assemble(draft, query, active, background):
    """D, mirror E, identity transport, question with the baseline pair plus one pair per edit, candidate."""
    ir = _ir()
    d = draft.to_org(f"D_{draft.name}", "")
    e = draft.to_org(f"E_{draft.name}", "k_")
    ids = draft.edit_ids()
    question = ir.QuestionIR(
        question_id=f"q_{draft.name}", org_handle=d.org_id, baseline_boundary="b0",
        contract_pairs=[(i, "b0") for i in ids], scope_exclusions=[], query=query, obligations_O=[],
        contract_provenance="declared", inferred_respect="production", cfs_semantics_mode="strengthened_v1")
    b = ir.ExprBuilder
    pi = []
    for pid, _ in draft.ports:
        bb = b()
        bb.var(pid)
        pi.append(ir.PortMapEntry(target_port=pid, source_ports=[pid], value_map=None, expr_map=bb.build()))
    transport = ir.TransportIR(
        transport_id=f"t_{draft.name}", src_org_id=d.org_id, dst_org_id=e.org_id,
        tau=[ir.EditMapEntry(src_edit=i, dst_edit=i) for i in ids],
        sigma=[ir.BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[ir.AnchorMapEntry(model_comp="k_" + c, target_comps=[c]) for c, _ in draft.comps],
        pi=pi)
    cand = ir.CandidateAccountIR(
        candidate_id=f"cand_{draft.name}", question_handle=question.question_id, model_org=e, transport=transport,
        active_gamma=["k_" + c for c in active], subnetwork_background=["k_" + c for c in background],
        assembly_background=[], boundary_ans_ports_e=[], author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1")
    return d, e, question, cand


def prod(*ports):
    return _ir().QProd(kind="production", target_ports=list(ports), partition_map=None)


# ------------------------------------------------------------------ the six hand-written builders
# Each builder is written after reading its response in full. Port sorts, parts, edits and the query are stated
# here by hand; every stand-in is listed in data/encoding_notes.md.

ENCODERS = {}




def _built(draft, query, active, background, cne):
    d, e, q, c = assemble(draft, query, active, background)
    return {"d": d, "e": e, "question": q, "cand": c, "could_not_express": cne, "reason": None, "draft": draft}


def _eb():
    return _ir().ExprBuilder()


# --- Q1-S-glm-5.3-flash-2 -------------------------------------------------------------------------------------
def build_q1_glm():
    ir = _ir()
    ports = [("sys", S_enum("A", "B")), ("data", S_rng(0, 1)), ("obj", S_rng(0, 1)), ("theta", S_rng(0, 1)),
             ("kern", S_rng(0, 1)), ("fhat", S_rng(0, 1)), ("perf", S_rng(0, 1)), ("perf0", S_rng(0, 1)),
             ("works", S_bool())]
    comps = [("sys_in", ["sys"]), ("data_src", ["sys", "data"]), ("objective", ["data", "obj"]), ("optimizer", ["obj", "theta"]),
             ("kernel", ["theta", "kern"]), ("learner", ["kern", "data", "fhat"]), ("measure", ["fhat", "perf"]),
             ("works_def", ["perf", "perf0", "works"])]
    dr = Draft("Q1glm", ports, comps)
    for c, _ in comps:
        dr.base[c] = R_full()
    b = _eb()
    b.iff(b.var("works"), b.ge(b.sub(b.var("perf"), b.var("perf0")), b.int_const(1)))
    dr.base["works_def"] = R_sym(b.build())
    dr.add_port_set("T1_S_is_A", "sys_in", "sys", ir.enum_val("A"))
    dr.add_port_set("T1_S_is_B", "sys_in", "sys", ir.enum_val("B"))
    dr.add_rel_replace("T2_ceiling", {"optimizer": R_full()})
    dr.add_rel_replace("T4_data_surgery", {"data_src": R_full()})
    return _built(dr, prod("sys", "works"), ["kernel", "objective", "optimizer"],
                  ["sys_in", "data_src", "learner", "measure", "works_def"],
                  ["optimiser as an optimum-seeking operator (local-argopt of an objective)",
                   "attribution of the gap to additive terms with a residual",
                   "repeated restarts with a reported spread",
                   "fairness criteria of a test (symmetric protocol, one factor at a time)"])


# --- Q1-S-kimi-k3.1-pro-3 -------------------------------------------------------------------------------------
def build_q1_kimi():
    ir = _ir()
    ports = [("sys", S_enum("A", "B")), ("z", S_bool()), ("w", S_rng(0, 1)), ("k", S_rng(0, 1)), ("kx", S_rng(0, 1)),
             ("exe", S_rng(0, 1)), ("run", S_rng(0, 1)), ("plat", S_rng(0, 1)), ("q_pass", S_bool()),
             ("delta", S_rng(0, 1)), ("works", S_bool())]
    comps = [("sys_in", ["sys"]), ("z_in", ["z"]), ("workload", ["sys", "w"]), ("base_kernel", ["w", "k"]),
             ("method_X", ["z", "k", "kx"]),
             ("toolchain", ["kx", "sys", "exe"]), ("runtime", ["exe", "sys", "run"]),
             ("platform", ["run", "sys", "plat"]), ("measurement", ["plat", "q_pass", "delta"]),
             ("works_def", ["q_pass", "delta", "works"])]
    dr = Draft("Q1kimi", ports, comps)
    for c, _ in comps:
        dr.base[c] = R_full()
    b = _eb()
    b.iff(b.var("works"), b.and_(b.var("q_pass"), b.ge(b.var("delta"), b.int_const(1))))
    dr.base["works_def"] = R_sym(b.build())
    dr.add_port_set("do_z0", "z_in", "z", ir.bool_val(False))
    dr.add_port_set("do_z1", "z_in", "z", ir.bool_val(True))
    dr.add_rel_replace("sub_workload", {"workload": R_full()})
    dr.add_rel_replace("sub_toolchain", {"toolchain": R_full()})
    dr.add_rel_replace("sub_runtime", {"runtime": R_full()})
    dr.add_rel_replace("sub_platform", {"platform": R_full()})
    return _built(dr, prod("sys", "works"), ["method_X", "toolchain", "workload", "runtime", "platform"],
                  ["sys_in", "z_in", "base_kernel", "measurement", "works_def"],
                  ["improvement as a difference of two treatment arms of one system (one state per solution only)",
                   "robust estimate over repeated runs",
                   "approximate equation with an error term (delta ~ q b - o + eps)",
                   "a threshold that exceeds measurement noise",
                   "fairness criteria of a test (controlled intervention, confounds excluded)"])


# --- Q2-G-deepseek-v4-pro:0813-3 ------------------------------------------------------------------------------
def build_q2_deepseek():
    ir = _ir()
    ports = [("blk", S_enum("rest", "Istar")), ("s1", S_rng(0, 1)), ("s2", S_rng(0, 1)), ("phi1", S_bool()),
             ("phi2", S_bool()), ("ok1", S_bool()), ("ok2", S_bool()), ("psi", S_bool()), ("succ", S_bool())]
    comps = [("blk_in", ["blk"]), ("step1", ["blk", "s1"]), ("step2", ["s1", "s2"]), ("guard1", ["blk", "phi1"]),
             ("guard2", ["s1", "phi2"]), ("budget1", ["blk", "ok1"]), ("budget2", ["s1", "ok2"]),
             ("accept", ["s2", "psi"]), ("success_rule", ["phi1", "phi2", "ok1", "ok2", "psi", "succ"])]
    dr = Draft("Q2deepseek", ports, comps)
    for c, _ in comps:
        dr.base[c] = R_full()
    b = _eb()
    conj = b.and_(b.var("phi1"), b.var("phi2"), b.var("ok1"), b.var("ok2"), b.var("psi"))
    b.iff(b.var("succ"), conj)
    dr.base["success_rule"] = R_sym(b.build())
    b = _eb()
    b.eq(b.var("phi1"), b.bool_const(True))
    dr.add_rel_replace("replace_step1_guard", {"guard1": R_sym(b.build())})
    b = _eb()
    b.eq(b.var("phi2"), b.bool_const(True))
    dr.add_rel_replace("replace_step2_guard", {"guard2": R_sym(b.build())})
    dr.add_port_set("swap_block_for_rest", "blk_in", "blk", ir.enum_val("rest"))
    return _built(dr, prod("blk", "succ"),
                  ["step1", "step2", "guard1", "guard2", "budget1", "budget2"], ["blk_in", "accept", "success_rule"],
                  ["an ordered sequence of operations of unspecified length",
                   "universal quantification over all inputs of a block",
                   "existence of a mechanism triple (step, feature, safe set) to be found",
                   "instrumentation that records the first failing step"])


# --- Q2-G-mimo-v2.6-flash-3 -----------------------------------------------------------------------------------
def build_q2_mimo():
    ir = _ir()
    ports = [("interval", S_enum("inside_ab", "other")), ("inp", S_rng(0, 1)), ("enc", S_rng(0, 1)),
             ("env", S_rng(0, 1)), ("out", S_rng(0, 1)), ("mu_ok", S_bool()), ("v_ok", S_bool())]
    comps = [("inputs", ["interval", "inp"]), ("encoding", ["inp", "enc"]), ("environment", ["env"]),
             ("implementation", ["enc", "env", "out"]), ("measurement", ["out", "mu_ok"]),
             ("verifier", ["inp", "out", "v_ok"])]
    dr = Draft("Q2mimo", ports, comps)
    for c, _ in comps:
        dr.base[c] = R_full()
    dr.add_rel_replace("T1_equivalent_impl", {"implementation": R_full()})
    dr.add_rel_replace("T2_vary_environment", {"environment": R_full()})
    dr.add_rel_replace("T4_shift_boundaries", {"inputs": R_full()})
    dr.add_rel_replace("T5_vary_representation", {"encoding": R_full()})
    dr.add_rel_replace("T6_extend_domain", {"inputs": R_full()})
    dr.add_rel_replace("T7_independent_verifier", {"verifier": R_full()})
    return _built(dr, prod("interval", "mu_ok"), ["encoding", "implementation"],
                  ["inputs", "environment", "measurement", "verifier"],
                  ["a test that must leave the user's correctness check satisfied on both arms",
                   "an interval whose internal shape (uniform, peaked, monotone) is open",
                   "necessary and sufficient component for a bounded failure"])


# --- Q3-G-glm-5.3-flash-1 -------------------------------------------------------------------------------------
def build_q3_glm():
    ports = [("x_nec", S_bool()), ("a_det", S_bool()), ("alt", S_bool()), ("src", S_bool()), ("rsn", S_bool()),
             ("free_f", S_bool()), ("consistent", S_bool())]
    comps = [("spec_X", ["x_nec", "a_det"]), ("node_n", ["a_det", "alt"]),
             ("spec_Y", ["alt", "src", "rsn", "free_f"]), ("verdict", ["a_det", "free_f", "consistent"])]
    dr = Draft("Q3glm", ports, comps)
    for c, _ in comps:
        dr.base[c] = R_full()
    b = _eb()
    b.iff(b.var("a_det"), b.var("x_nec"))
    dr.base["spec_X"] = R_sym(b.build())
    dr.add_rel_replace("T2_inject_chance", {"node_n": R_full()})
    dr.add_rel_replace("T5_rewire_cause", {"spec_X": R_full()})
    dr.add_rel_replace("T6_restrict_F", {"spec_Y": R_full()})
    return _built(dr, prod("consistent"), ["spec_X", "spec_Y"], ["node_n", "verdict"],
                  ["existence of a model satisfying two axiom sets (satisfiability over structures)",
                   "transitive closure of a causal relation over a growing history",
                   "an obstruction certificate (a jointly unsatisfiable pair with its substructure)",
                   "interventions that set variables absent from the ports (parents, agent state)",
                   "the modality of 'consistent' as a parameter",
                   "fairness criteria of a test (one parameter varied, other axioms preserved)"])


# --- Q3-G-kimi-k3-3 -------------------------------------------------------------------------------------------
def build_q3_kimi():
    ir = _ir()
    ports = [("x_edge", S_enum("necessitate", "probabilify", "silent")), ("x_settles", S_bool()),
             ("omega_single", S_bool()), ("y_cond", S_enum("leeway", "sourcehood", "reasons_responsiveness")),
             ("free_ok", S_bool()), ("V", S_enum("SAT", "UNSAT"))]
    comps = [("ycond_in", ["y_cond"]), ("causal_C", ["x_edge", "x_settles"]), ("omega_P", ["x_settles", "omega_single"]),
             ("volition_d", ["x_edge", "y_cond", "free_ok"]), ("freedom_Y", ["y_cond", "omega_single", "free_ok"]),
             ("verdict", ["x_edge", "y_cond", "free_ok", "V"])]
    dr = Draft("Q3kimi", ports, comps)
    for c, _ in comps:
        dr.base[c] = R_full()
    b = _eb()
    b.iff(b.var("omega_single"), b.var("x_settles"))
    dr.base["omega_P"] = R_sym(b.build())
    dr.add_rel_replace("T1_axiom_isolation", {"causal_C": R_full()})
    dr.add_port_set("T2_leeway", "ycond_in", "y_cond", ir.enum_val("leeway"))
    dr.add_port_set("T2_sourcehood", "ycond_in", "y_cond", ir.enum_val("sourcehood"))
    dr.add_port_set("T2_reasons", "ycond_in", "y_cond", ir.enum_val("reasons_responsiveness"))
    return _built(dr, prod("V"), ["causal_C", "freedom_Y"], ["ycond_in", "omega_P", "volition_d", "verdict"],
                  ["existence of a structure satisfying axioms and facts (SAT as a model-existence claim)",
                   "a derivation of falsum and a minimal inconsistent core",
                   "removal of one axiom from an axiom set of unspecified size",
                   "a verdict that is a conditional function over instantiations",
                   "logical equivalence of two formulations of a theory"])


ENCODERS.update({
    "Q1-S-glm-5.3-flash-2": build_q1_glm,
    "Q1-S-kimi-k3.1-pro-3": build_q1_kimi,
    "Q2-G-deepseek-v4-pro:0813-3": build_q2_deepseek,
    "Q2-G-mimo-v2.6-flash-3": build_q2_mimo,
    "Q3-G-glm-5.3-flash-1": build_q3_glm,
    "Q3-G-kimi-k3-3": build_q3_kimi,
})


def encoding_line(cell, meta, built, res):
    """One D3 line. built is the builder's dict (or None if the builder raised); res the kernel result."""
    line = {"cell_id": cell, "ports": None, "max_domain": None, "parts": None, "changes": None, "tests": None,
            "question_kind": "none", "behaviour_forms": [], "validated": False, "check_status": None,
            "path": None, "ms": None, "could_not_express": [], "variant": meta["variant"], "model": meta["model"],
            "size_class": meta["size_class"]}
    if built is not None:
        d, e, q = built["d"], built["e"], built["question"]
        line["ports"] = len(d.ports)
        line["max_domain"] = max_domain(d)
        line["parts"] = len(d.components)
        line["changes"] = sum(1 for ed in d.edits if ed.edit_id != d.identity_edit)
        line["tests"] = sum(1 for p in q.contract_pairs if tuple(p) != (d.identity_edit, q.baseline_boundary))
        line["question_kind"] = q.query.kind
        line["behaviour_forms"] = behaviour_forms(d, e)
        line["could_not_express"] = built["could_not_express"]
    if res is not None:
        line["validated"] = bool(res["validated"]) and built is not None
        line["check_status"] = res["check_status"]
        line["path"] = res["path"]
        line["ms"] = res["ms"]
    return line


def cmd_run():
    from fable_harness.kernel import KernelResourceCaps
    chosen, notes, _ = selection()
    keys = [r["cell_id"] for r in chosen]
    assert keys == list(ENCODERS.keys()), f"ENCODERS {list(ENCODERS)} != selection {keys}"
    print("defaults the kernel fills in: KernelResourceCaps() =", KernelResourceCaps())
    from fable_harness.kernel.f2_a_nc_nv import _default_indices
    print("default indices:", _default_indices())
    lines = []
    for r in chosen:
        cell = r["cell_id"]
        built, res = None, None
        try:
            built = ENCODERS[cell]()
        except Exception as exc:  # noqa: BLE001
            res = {"validated": False, "check_status": f"error: {type(exc).__name__}: {str(exc)[:200]}", "path": None,
                   "ms": None, "counts": None, "z3_validation": None, "respect": None, "respect_reason": None,
                   "detail": None, "error": str(exc)[:200]}
        if built is not None:
            if built["question"] is None:
                res = {"validated": False, "check_status": f"not_run: {built['reason']}", "path": None, "ms": None,
                       "counts": None, "z3_validation": None, "respect": None, "respect_reason": None, "detail": None,
                       "error": None}
            else:
                res = run_kernel(built["d"], built["e"], built["question"], built["cand"])
        line = encoding_line(cell, r, built, res)
        lines.append(line)
        print("SUMMARY", cell, line["variant"], line["model"], line["size_class"], line["ports"], line["max_domain"],
              line["parts"], line["changes"], line["tests"], line["question_kind"], line["behaviour_forms"],
              line["validated"], line["check_status"], line["path"], line["ms"])
        print("   counts:", json.dumps(res["counts"]))
        print("   z3_during_validation:", res["z3_validation"])
        print("   detail:", json.dumps(res["detail"]))
        print("   infer_respect:", res["respect"], "|", res["respect_reason"])
        if built is not None:
            d, e = built["d"], built["e"]
            print("   unbounded ports:", unbounded_ports(d), " full_rel uses in D:",
                  [(c, ed) for (_, c, ed) in full_rel_uses(d)])
            print("   active_gamma:", built["cand"].active_gamma, " subnetwork_background:",
                  built["cand"].subnetwork_background)
    with open(DATA / "encodings.jsonl", "w", encoding="utf-8") as fh:
        for line in lines:
            fh.write(json.dumps({k: line[k] for k in D3_KEYS}, ensure_ascii=False) + "\n")
    print(f"wrote {len(lines)} lines to data/encodings.jsonl")
    return 0 if len(lines) == 6 else 1


def _collapse(t):
    return re.sub(r"\s+", " ", t).strip()


def notes_sections(text):
    """Split the notes into {heading: body} at second-level headings."""
    parts = re.split(r"(?m)^## ", text)
    out = {}
    for part in parts[1:]:
        head, _, body = part.partition("\n")
        out[head.strip()] = body
    return out


LIST_HEADS = ["### (1) Stated but not expressible", "### (2) Required but not stated", "### (3) Dropped"]


def split_lists(body):
    """Return the three list bodies of one reading section, or None where a heading is missing."""
    idx = [body.find(h) for h in LIST_HEADS]
    if any(i < 0 for i in idx) or idx != sorted(idx):
        return None
    end = body.find("### Kernel result")
    ends = idx[1:] + [end if end > idx[2] else len(body)]
    return [body[i + len(h):e] for i, h, e in zip(idx, LIST_HEADS, ends)]


def cmd_check():
    fails = []

    def bad(msg):
        fails.append(msg)
        print("FAIL:", msg)

    chosen, _, _ = selection()
    keys = [r["cell_id"] for r in chosen]
    lines = read_jsonl(DATA / "encodings.jsonl")
    if len(lines) != 6:
        bad(f"encodings.jsonl has {len(lines)} lines, expected 6")
    if [x.get("cell_id") for x in lines] != keys:
        bad("cell_id order differs from the current selection")
    types = {"cell_id": str, "ports": int, "parts": int, "changes": int, "tests": int, "question_kind": str,
             "behaviour_forms": list, "validated": bool, "check_status": str, "could_not_express": list,
             "variant": str, "model": str, "size_class": str}
    for x in lines:
        cid = x.get("cell_id")
        if set(x) != set(D3_KEYS):
            bad(f"{cid}: key set differs: {sorted(set(x) ^ set(D3_KEYS))}")
            continue
        for k, t in types.items():
            if not isinstance(x[k], t) or (t is int and isinstance(x[k], bool)):
                bad(f"{cid}: field {k} has type {type(x[k]).__name__}, expected {t.__name__}")
        if x["max_domain"] is not None and (not isinstance(x["max_domain"], int) or isinstance(x["max_domain"], bool)):
            bad(f"{cid}: max_domain type")
        if x["ms"] is not None and (not isinstance(x["ms"], (int, float)) or isinstance(x["ms"], bool)):
            bad(f"{cid}: ms type")
        if x["path"] not in ("finite", "z3", "mixed", None):
            bad(f"{cid}: path {x['path']!r}")
        no_run = x["check_status"].startswith("not_run") or x["check_status"].startswith("error")
        if (x["path"] is None) != no_run:
            bad(f"{cid}: path null is {x['path'] is None} but check_status starts with not_run or error is {no_run}")
        if not all(isinstance(i, str) for i in x["could_not_express"]):
            bad(f"{cid}: could_not_express items must be strings")
        if not set(x["behaviour_forms"]) <= {"table", "expression"} or x["behaviour_forms"] != sorted(x["behaviour_forms"]):
            bad(f"{cid}: behaviour_forms {x['behaviour_forms']}")
    notes_path = DATA / "encoding_notes.md"
    if not notes_path.exists():
        bad("encoding_notes.md is missing")
        print("check: FAILED")
        return 1
    text = notes_path.read_text(encoding="utf-8")
    fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not fm:
        bad("notes have no front matter")
    else:
        for k in ("title", "date", "status", "method"):
            if not re.search(rf"(?m)^{k}:", fm.group(1)):
                bad(f"front matter lacks {k}")
        if "LLM-assisted" not in fm.group(1):
            bad("front matter method does not say LLM-assisted")
    secs = notes_sections(text)
    grid, _, _ = load_all()
    counts = {}
    for x in lines:
        cid = x["cell_id"]
        if cid not in secs:
            bad(f"{cid}: no section in the notes")
            continue
        lists = split_lists(secs[cid])
        if lists is None:
            bad(f"{cid}: the three list headings are missing or out of order")
            continue
        content = _collapse(grid[cid]["content"])
        n_items = [len(re.findall(r"(?m)^\d+\. ", lst)) for lst in lists]
        counts[cid] = n_items
        if n_items[0] != len(x["could_not_express"]):
            bad(f"{cid}: list (1) has {n_items[0]} items in the notes but could_not_express has "
                f"{len(x['could_not_express'])}")
        for li, lst in enumerate(lists, 1):
            for item in re.split(r"(?m)^(?=\d+\. )", lst):
                if not item.strip().startswith(tuple("0123456789")):
                    continue
                if not re.search(r"(?m)^\s+> .+", item):
                    bad(f"{cid}: an item of list ({li}) has no quote line: {item.strip()[:60]!r}")
        for q in re.findall(r"(?m)^\s+> (.*)$", secs[cid]):
            if _collapse(q) not in content:
                bad(f"{cid}: quote not found in the response: {q[:70]!r}")
    disc_sec = ""
    for h, b in secs.items():
        if h.startswith("Selection rule as applied"):
            disc_sec = b
    for k in DISCARDS:
        if k not in disc_sec:
            bad(f"discard {k} not listed in the notes")
    if not DISCARDS and "Discards (S-b): none" not in disc_sec:
        bad("notes do not say 'Discards (S-b): none'")
    for cid, n in counts.items():
        print(f"  {cid}: list items (1)/(2)/(3) = {n[0]}/{n[1]}/{n[2]}")
    if fails:
        print(f"check: FAILED ({len(fails)} failures)")
        return 1
    print("check: ok")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")
    sub.add_parser("select")
    sh = sub.add_parser("show")
    sh.add_argument("cell_id")
    sub.add_parser("run")
    sub.add_parser("check")
    args = ap.parse_args(argv)
    if args.cmd == "selftest":
        return selftest()
    if args.cmd == "select":
        return cmd_select()
    if args.cmd == "show":
        return cmd_show(args.cell_id)
    if args.cmd == "run":
        return cmd_run()
    if args.cmd == "check":
        return cmd_check()
    return 1


if __name__ == "__main__":
    sys.exit(main())
