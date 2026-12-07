"""Random small finite CFS-IR instances and a pure-Python (F1)/(F2) oracle (no fable_harness kernel code)."""

from __future__ import annotations

import itertools
import random
from dataclasses import dataclass, field

from fable_harness.ir import (
    AnchorMapEntry,
    BoundaryMapEntry,
    CompDecl,
    EditDecl,
    EditIdentityTag,
    EditMapEntry,
    EditRelationReplaceTag,
    ExprBuilder,
    ExtRel,
    FullRel,
    IntRangeSort,
    OrganizationIR,
    PortDecl,
    PortMapEntry,
    RelationEntry,
    SymFiniteRel,
    TransportIR,
    int_val,
)


@dataclass
class Inst:
    d_org: OrganizationIR
    e_org: OrganizationIR
    transport: TransportIR
    gamma: list
    sub_bg: list
    pairs: list
    # raw python model
    d_dom: dict = field(default_factory=dict)
    e_dom: dict = field(default_factory=dict)
    d_fp: dict = field(default_factory=dict)
    e_fp: dict = field(default_factory=dict)
    d_rel: dict = field(default_factory=dict)  # (comp, edit, bnd) -> set of tuples or None (Full)
    e_rel: dict = field(default_factory=dict)
    d_repl: dict = field(default_factory=dict)
    e_repl: dict = field(default_factory=dict)
    lam: dict = field(default_factory=dict)
    pi: dict = field(default_factory=dict)  # w -> (src, mapping dict or None for identity)
    tau: dict = field(default_factory=dict)
    sig: dict = field(default_factory=dict)


def _rows_to_sym(fp, rows):
    b = ExprBuilder()
    if not rows:
        b.const(False)
        return SymFiniteRel(kind="sym_finite_rel", expr=b.build())
    disj = []
    for t in rows:
        conj = [b.eq(b.var(p), b.int_const(v)) for p, v in zip(fp, t)]
        node = conj[0]
        for c in conj[1:]:
            node = b.and_(node, c)
        disj.append(node)
    root = disj[0]
    for d in disj[1:]:
        root = b.or_(root, d)
    return SymFiniteRel(kind="sym_finite_rel", expr=b.build())


def _rand_rel(rng, fp, dom, p_full=0.15, p_keep=0.6, allow_empty=True):
    if rng.random() < p_full:
        return None
    all_rows = list(itertools.product(*[dom[p] for p in fp]))
    rows = [r for r in all_rows if rng.random() < p_keep]
    if not rows and not (allow_empty and rng.random() < 0.3):
        rows = [rng.choice(all_rows)]
    return sorted(set(rows))


def gen_instance(rng: random.Random, *, sym: bool = False, max_k: int = 4, with_bg: bool = True,
                 with_edit: bool = True, partial_pi: bool = True) -> Inst | None:
    nd = rng.randint(2, 4)
    ne = rng.randint(2, 4)
    nj = rng.randint(2, 4)
    nk = rng.randint(2, max_k)
    d_dom = {f"u{i}": list(range(rng.choice([2, 2, 3]))) for i in range(nd)}
    e_dom = {f"w{i}": list(range(rng.choice([2, 2, 3]))) for i in range(ne)}
    d_ports = list(d_dom)
    e_ports = list(e_dom)
    d_fp = {f"j{i}": sorted(rng.sample(d_ports, rng.randint(1, min(2, nd)))) for i in range(nj)}
    e_fp = {f"k{i}": sorted(rng.sample(e_ports, rng.randint(1, min(2, ne)))) for i in range(nk)}
    n_bg = rng.choice([0, 0, 1, 2]) if with_bg else 0
    for bi in range(n_bg):
        e_fp[f"bg{bi}"] = sorted(rng.sample(e_ports, rng.randint(1, min(2, ne))))

    d_edits = {"1": []}
    e_edits = {"1": []}
    pairs = [("1", "b0")]
    tau = {"1": "1"}
    if with_edit and rng.random() < 0.6:
        d_edits["a1"] = [rng.choice(list(d_fp))]
        e_edits["t1"] = [rng.choice(list(e_fp))]
        tau["a1"] = "t1"
        pairs.append(("a1", "b0"))
    sig = {"b0": "b0"}

    d_rel = {}
    e_rel = {}
    for j, fp in d_fp.items():
        d_rel[(j, "1", "b0")] = _rand_rel(rng, fp, d_dom)
    for k, fp in e_fp.items():
        e_rel[(k, "1", "b0")] = _rand_rel(rng, fp, e_dom)
    for a, repl in d_edits.items():
        for j in repl:
            if rng.random() < 0.7:
                d_rel[(j, a, "b0")] = _rand_rel(rng, d_fp[j], d_dom)
    for a, repl in e_edits.items():
        for k in repl:
            if rng.random() < 0.7:
                e_rel[(k, a, "b0")] = _rand_rel(rng, e_fp[k], e_dom)

    gamma = [f"k{i}" for i in range(nk)]
    sub_bg = [f"bg{i}" for i in range(n_bg)]
    lam = {k: sorted(rng.sample(list(d_fp), rng.randint(1, min(2, nj)))) for k in gamma}

    # pi: choose source port inside every anchor footprint of comps in gamma containing w
    pi = {}
    for w in e_ports:
        ks = [k for k in gamma if w in e_fp[k]]
        allowed = set(d_ports)
        for k in ks:
            allowed &= {p for j in lam[k] for p in d_fp[j]}
        if not allowed:
            return None
        src = rng.choice(sorted(allowed))
        if rng.random() < 0.4:
            mapping = None  # identity expr var
        else:
            mapping = {v: rng.choice(e_dom[w]) for v in d_dom[src]}
            if partial_pi and rng.random() < 0.15:
                drop = rng.choice(list(mapping))
                del mapping[drop]
        pi[w] = (src, mapping)

    def mk_org(oid, dom, fp, rel, edits, sym_):
        rels = []
        for (c, a, b), rows in rel.items():
            if rows is None:
                spec = FullRel(kind="full_rel")
            elif sym_:
                spec = _rows_to_sym(fp[c], rows)
            else:
                spec = ExtRel(kind="ext_rel", rows=[[int_val(x) for x in r] for r in rows])
            rels.append(RelationEntry(comp_id=c, edit_id=a, boundary_id=b, spec=spec))
        eds = [EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))]
        for a, repl in edits.items():
            if a == "1":
                continue
            eds.append(EditDecl(edit_id=a, repl=list(repl), edit_tag=EditRelationReplaceTag(kind="rel_replace")))
        return OrganizationIR(
            org_id=oid,
            ports=[PortDecl(port_id=p, sort=IntRangeSort(kind="int_range", lo=0, hi=len(d) - 1)) for p, d in dom.items()],
            components=[CompDecl(comp_id=c, footprint=f) for c, f in fp.items()],
            boundaries=["b0"],
            identity_edit="1",
            edits=eds,
            compose_table=[],
            relations=rels,
        )

    d_org = mk_org("D_rand", d_dom, d_fp, d_rel, d_edits, sym)
    e_org = mk_org("E_rand", e_dom, e_fp, e_rel, e_edits, sym)
    pm = []
    for w, (src, mapping) in pi.items():
        if mapping is None:
            b = ExprBuilder()
            b.var(src)
            pm.append(PortMapEntry(target_port=w, source_ports=[src], value_map=None, expr_map=b.build()))
        else:
            pm.append(
                PortMapEntry(
                    target_port=w,
                    source_ports=[src],
                    value_map=[([int_val(v)], int_val(o)) for v, o in sorted(mapping.items())],
                    expr_map=None,
                )
            )
    tr = TransportIR(
        transport_id="t_rand",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=t) for a, t in tau.items()],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=k, target_comps=v) for k, v in lam.items()],
        pi=pm,
    )
    return Inst(d_org, e_org, tr, gamma, sub_bg, pairs, d_dom, e_dom, d_fp, e_fp, d_rel, e_rel,
                d_edits, e_edits, lam, pi, tau, sig)


# ---------------------------------------------------------------------------
# Pure-python oracle
# ---------------------------------------------------------------------------

def _eff_rel(rel, repl, comp, edit, bnd):
    if comp not in repl[edit]:
        return rel[(comp, "1", bnd)]
    if (comp, edit, bnd) in rel:
        return rel[(comp, edit, bnd)]
    return None  # FullRel


def sol(dom, fp, rel, repl, comps, ports, edit, bnd):
    """All assignments over `ports` satisfying every comp in comps (comps' ports must be in ports)."""
    ports = list(ports)
    out = []
    for vals in itertools.product(*[dom[p] for p in ports]):
        asg = dict(zip(ports, vals))
        ok = True
        for c in comps:
            r = _eff_rel(rel, repl, c, edit, bnd)
            if r is None:
                continue
            if tuple(asg[p] for p in fp[c]) not in set(r):
                ok = False
                break
        if ok:
            out.append(asg)
    return out


def apply_pi(inst, z, ws):
    out = []
    for w in ws:
        src, mapping = inst.pi[w]
        v = z[src]
        if mapping is None:
            o = v
        else:
            if v not in mapping:
                return None
            o = mapping[v]
        if o not in inst.e_dom[w]:
            return None
        out.append(o)
    return tuple(out)


def intersecting_bg(inst, subset):
    active = {w for k in subset for w in inst.e_fp[k]}
    sel = []
    changed = True
    while changed:
        changed = False
        for bc in inst.sub_bg:
            if bc in sel:
                continue
            if set(inst.e_fp[bc]) & active:
                sel.append(bc)
                active |= set(inst.e_fp[bc])
                changed = True
    return sel


def f1_subset(inst, subset, a, b, mode):
    """Return (ok, direction)."""
    ta, sb = inst.tau[a], inst.sig[b]
    lam_j = sorted({j for k in subset for j in inst.lam[k]})
    v_u = sorted({w for k in subset for w in inst.e_fp[k]})
    lam_ports = sorted({p for j in lam_j for p in inst.d_fp[j]} | {inst.pi[w][0] for w in v_u})
    sd = sol(inst.d_dom, inst.d_fp, inst.d_rel, inst.d_repl, lam_j, lam_ports, a, b)
    inc_bg = mode == "strengthened_v1" or len(subset) > 1
    bg = intersecting_bg(inst, subset) if inc_bg else []
    v_all = sorted(set(v_u) | {w for bc in bg for w in inst.e_fp[bc]})
    se = sol(inst.e_dom, inst.e_fp, inst.e_rel, inst.e_repl, list(subset) + bg, v_all, ta, sb)
    q = {tuple(y[w] for w in v_u) for y in se}
    p = set()
    for z in sd:
        y = apply_pi(inst, z, v_u)
        if y is None or y not in q:
            return False, "forward"
        p.add(y)
    if q - p:
        return False, "backward"
    return True, "pass"


def f1_oracle(inst, mode, gamma=None, pairs=None):
    """Return (all_ok, {pair: min_size}, failing list[(pair, U, dir)])."""
    gamma = gamma if gamma is not None else inst.gamma
    pairs = pairs if pairs is not None else inst.pairs
    fails = []
    for a, b in pairs:
        for sz in range(1, len(gamma) + 1):
            for U in itertools.combinations(gamma, sz):
                ok, d = f1_subset(inst, list(U), a, b, mode)
                if not ok:
                    fails.append(((a, b), tuple(U), d))
    return (not fails), fails


def f2_oracle(inst, e_comps):
    """pi[Sol_D(a,b)] == Sol_{E|e_comps}(tau a, sigma b) over V(e_comps)."""
    v_e = sorted({w for k in e_comps for w in inst.e_fp[k]})
    for a, b in inst.pairs:
        ta, sb = inst.tau[a], inst.sig[b]
        sd = sol(inst.d_dom, inst.d_fp, inst.d_rel, inst.d_repl, list(inst.d_fp), list(inst.d_dom), a, b)
        se = sol(inst.e_dom, inst.e_fp, inst.e_rel, inst.e_repl, e_comps, v_e, ta, sb)
        q = {tuple(y[w] for w in v_e) for y in se}
        p = set()
        for z in sd:
            y = apply_pi(inst, z, v_e)
            if y is None or y not in q:
                return False, (a, b), "f2_forward"
            p.add(y)
        if q - p:
            return False, (a, b), "f2_backward"
    return True, None, None


def gen_faithful(rng: random.Random, *, max_k: int = 4, p_perturb: float = 0.25, sym: bool = False,
                 with_bg: bool = True, with_edit: bool = True, k_fp_max: int = 2):
    """Like gen_instance, but E relations are pi-images of anchor solutions (then lightly perturbed)."""
    for _ in range(50):
        inst = gen_instance(rng, sym=False, max_k=max_k, with_bg=with_bg, with_edit=with_edit, partial_pi=False)
        if inst is None:
            continue
        break
    else:
        return None
    # recompute E relations for gamma comps
    for k in inst.gamma:
        fp = inst.e_fp[k]
        for a in inst.pairs:
            a_d, b_d = a
            ta = inst.tau[a_d]
            if ta != "1" and k not in inst.e_repl[ta]:
                continue
            if ta == "1" and a_d != "1":
                continue
            lam_j = inst.lam[k]
            lam_ports = sorted({p for j in lam_j for p in inst.d_fp[j]} | {inst.pi[w][0] for w in fp})
            sd = sol(inst.d_dom, inst.d_fp, inst.d_rel, inst.d_repl, lam_j, lam_ports, a_d, b_d)
            rows = set()
            okp = True
            for z in sd:
                y = apply_pi(inst, z, fp)
                if y is None:
                    okp = False
                    break
                rows.add(y)
            if not okp:
                return None
            rows = sorted(rows)
            if rng.random() < p_perturb:
                all_rows = list(itertools.product(*[inst.e_dom[p] for p in fp]))
                r = rng.choice(all_rows)
                if r in rows:
                    rows.remove(r)
                else:
                    rows.append(r)
                rows = sorted(rows)
            inst.e_rel[(k, ta, "b0")] = rows
    # rebuild e_org
    from fable_harness.ir import OrganizationIR as _O
    rels = []
    for (c, a, b), rows in inst.e_rel.items():
        if rows is None:
            spec = FullRel(kind="full_rel")
        elif sym:
            spec = _rows_to_sym(inst.e_fp[c], rows)
        else:
            spec = ExtRel(kind="ext_rel", rows=[[int_val(x) for x in r] for r in rows])
        rels.append(RelationEntry(comp_id=c, edit_id=a, boundary_id=b, spec=spec))
    inst.e_org = inst.e_org.model_copy(update={"relations": rels})
    inst.e_org = _O.model_validate(inst.e_org.model_dump())
    if sym:
        drels = []
        for (c, a, b), rows in inst.d_rel.items():
            spec = FullRel(kind="full_rel") if rows is None else _rows_to_sym(inst.d_fp[c], rows)
            drels.append(RelationEntry(comp_id=c, edit_id=a, boundary_id=b, spec=spec))
        inst.d_org = _O.model_validate(inst.d_org.model_copy(update={"relations": drels}).model_dump())
    return inst


def gen_hub(rng: random.Random, *, n: int = 4, sym: bool = False, hub_size: int = 4, p_perturb: float = 0.0,
            with_bg: bool = False, coarse: int = 2):
    """Hub-coupled instance: D ports u (hub) + a_i; E ports w (hub image) + b_i; k_i == pi-image of j_i."""
    d_dom = {"u": list(range(hub_size))}
    e_dom = {"w": list(range(coarse))}
    d_fp, e_fp, d_rel, e_rel = {}, {}, {}, {}
    for i in range(n):
        d_dom[f"a{i}"] = [0, 1]
        e_dom[f"b{i}"] = [0, 1]
        d_fp[f"j{i}"] = ["a%d" % i, "u"]
        e_fp[f"k{i}"] = ["b%d" % i, "w"]
    hub_map = {v: rng.randrange(coarse) for v in d_dom["u"]}
    pi = {"w": ("u", hub_map)}
    for i in range(n):
        pi[f"b{i}"] = (f"a{i}", None)
    for i in range(n):
        all_rows = list(itertools.product([0, 1], d_dom["u"]))
        rows = sorted({r for r in all_rows if rng.random() < 0.5}) or [rng.choice(all_rows)]
        d_rel[(f"j{i}", "1", "b0")] = rows
        img = sorted({(a, hub_map[u]) for (a, u) in rows})
        if rng.random() < p_perturb:
            r = rng.choice(list(itertools.product([0, 1], range(coarse))))
            img = sorted(set(img) ^ {r})
        e_rel[(f"k{i}", "1", "b0")] = img
    sub_bg = []
    if with_bg and rng.random() < 0.7:
        fp = sorted(rng.sample(list(e_dom), 2))
        e_fp["bg0"] = fp
        e_rel[("bg0", "1", "b0")] = _rand_rel(rng, fp, e_dom, p_full=0.0, p_keep=0.75, allow_empty=False)
        sub_bg = ["bg0"]
    gamma = [f"k{i}" for i in range(n)]
    lam = {f"k{i}": [f"j{i}"] for i in range(n)}
    inst = Inst(None, None, None, gamma, sub_bg, [("1", "b0")], d_dom, e_dom, d_fp, e_fp, d_rel, e_rel,
                {"1": []}, {"1": []}, lam, pi, {"1": "1"}, {"b0": "b0"})

    def mk_org(oid, dom, fp, rel):
        rels = []
        for (c, a, b), rows in rel.items():
            if rows is None:
                spec = FullRel(kind="full_rel")
            elif sym:
                spec = _rows_to_sym(fp[c], rows)
            else:
                spec = ExtRel(kind="ext_rel", rows=[[int_val(x) for x in r] for r in rows])
            rels.append(RelationEntry(comp_id=c, edit_id=a, boundary_id=b, spec=spec))
        return OrganizationIR(
            org_id=oid,
            ports=[PortDecl(port_id=p, sort=IntRangeSort(kind="int_range", lo=0, hi=len(d) - 1)) for p, d in dom.items()],
            components=[CompDecl(comp_id=c, footprint=f) for c, f in fp.items()],
            boundaries=["b0"], identity_edit="1",
            edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
            compose_table=[], relations=rels)

    inst.d_org = mk_org("D_hub", d_dom, d_fp, d_rel)
    inst.e_org = mk_org("E_hub", e_dom, e_fp, e_rel)
    pm = []
    for w, (src, mapping) in pi.items():
        if mapping is None:
            b = ExprBuilder(); b.var(src)
            pm.append(PortMapEntry(target_port=w, source_ports=[src], value_map=None, expr_map=b.build()))
        else:
            pm.append(PortMapEntry(target_port=w, source_ports=[src],
                                   value_map=[([int_val(v)], int_val(o)) for v, o in sorted(mapping.items())], expr_map=None))
    inst.transport = TransportIR(transport_id="t_hub", src_org_id="D_hub", dst_org_id="E_hub",
                                 tau=[EditMapEntry(src_edit="1", dst_edit="1")],
                                 sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
                                 lam=[AnchorMapEntry(model_comp=k, target_comps=v) for k, v in lam.items()], pi=pm)
    return inst
