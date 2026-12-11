"""K1.1: the A-01 two-port case through check_f1_single_subset and verify_f1_portfolio, both modes.

LLM-assisted. Case: target D has one port u in {0,1} and one component j with
relation {0}. Model E has one port w in {0,1}, a component k allowing {0,1} and
a subnetwork background component kbg allowing {0}. Lambda anchors k to j; pi
sends w to u. Contract {(1,b0)}. Built with the public IR constructors in the
shape of build_bg_cex (tests/fable_harness/m2_witness_builders.py).
"""
import cr_common  # noqa: F401  (puts the repository root on sys.path)
from cr_common import MODES, show_f1_single, show_verdict

from fable_harness.ir import (
    AnchorMapEntry, BoundaryMapEntry, CompDecl, EditDecl, EditIdentityTag, EditMapEntry,
    ExtRel, FullRel, IntRangeSort, OrganizationIR, PortDecl, PortMapEntry, RelationEntry,
    TransportIR, int_val,
)
from fable_harness.ir.builders import ExprBuilder
from fable_harness.kernel import check_f1_single_subset, validate_static_and_algebra, verify_f1_portfolio

bs = IntRangeSort(kind="int_range", lo=0, hi=1)


def var_dag(p):
    b = ExprBuilder()
    b.var(p)
    return b.build()


def rel(rows):
    return ExtRel(kind="ext_rel", rows=[[int_val(r)] for r in rows])


def org(org_id, port, comps):
    """comps: list of (comp_id, rows) each with footprint [port]."""
    return OrganizationIR(
        org_id=org_id,
        ports=[PortDecl(port_id=port, sort=bs)],
        components=[CompDecl(comp_id=c, footprint=[port]) for c, _ in comps],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[RelationEntry(comp_id=c, edit_id="1", boundary_id="b0", spec=rel(r)) for c, r in comps],
    )


def transport(tid, d, e, lam):
    return TransportIR(
        transport_id=tid, src_org_id=d.org_id, dst_org_id=e.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=k, target_comps=js) for k, js in lam],
        pi=[PortMapEntry(target_port="w", source_ports=["u"], value_map=None, expr_map=var_dag("u"))],
    )


def run(title, d, e, t, gamma, sub_bg):
    print(f"\n=== {title} ===")
    co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)
    for mode in MODES:
        print(f" mode {mode}; gamma={gamma}; subnetwork_background={sub_bg}")
        res = check_f1_single_subset(co_d, co_e, t, gamma, "1", "b0", "1", "b0",
                                     subnetwork_background=sub_bg, cfs_semantics_mode=mode)
        show_f1_single(res, f"{mode} single")
        v = verify_f1_portfolio(co_d, co_e, t, gamma, [("1", "b0")],
                                subnetwork_background=sub_bg, cfs_semantics_mode=mode)
        show_verdict(v, f"{mode} portfolio")


# Case 1, as the hand-off states it: k allows {0,1}, subnetwork background kbg allows {0}, target j allows {0}.
d1 = org("D_k11", "u", [("j", [0])])
e1 = org("E_k11", "w", [("k", [0, 1]), ("kbg", [0])])
t1 = transport("t_k11", d1, e1, [("k", ["j"])])
run("Case 1 (hand-off): background kbg declared as subnetwork background", d1, e1, t1, ["k"], ["kbg"])
# Control: same objects, background not declared (nothing joined).
run("Case 1 control: same objects, no subnetwork background declared", d1, e1, t1, ["k"], [])

# Nearest case for the target-side variant (D-05: the target has no background partition).
# Anchor set holds the component j and a background-like target component jb; E has k allowing {0}.
d2 = org("D_k11b", "u", [("j", [0, 1]), ("jb", [0])])
e2 = org("E_k11b", "w", [("k", [0])])
t2 = transport("t_k11b", d2, e2, [("k", ["j", "jb"])])
run("Case 2 (nearest target-side case): anchors {j, jb}, jb background-like, k allows {0}", d2, e2, t2, ["k"], [])
# Control: jb not among the anchors.
t3 = transport("t_k11c", d2, e2, [("k", ["j"])])
run("Case 2 control: only j anchored, jb left out of the anchors", d2, e2, t3, ["k"], [])
