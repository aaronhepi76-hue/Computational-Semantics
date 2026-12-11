"""K1.11: N1-01's case through check_f2_and_tau: a model port reached by the transport but outside every
active and background component.

LLM-assisted. Target D: ports u and z in {0,1}; components j on u (full) and jz on z (full). Model E: ports w and
ze in {0,1}; component k on w (full, active, anchored to j). The port map sends w to u and ze to z. ze lies in
no active, subnetwork-background or assembly-background component. Variants:
  V1: E has no component on ze at all.
  V2: E has a component kz on ze (full) that is declared but listed in no group.
  V3 (control, ze covered): E has kz on ze and it is listed as assembly background.
  V4 (control, no ze at all): D has no z and E no ze; the transport has no entry for ze.
  V5: as V1 but D's jz allows only z = 0, so the target's solutions restricted to (u, z) are not the full square;
      a comparison of (w, ze) on the left with (w) on the right could not hold without a projection.
Contract {(1,b0)}. check_f2_and_tau is called in both modes with active_gamma=[k]. The anchored component jz of D
is not anchored (lam has k -> [j] only) in V1 and V2, and anchored to kz in V3.
"""
import cr_common  # noqa: F401
from cr_common import MODES, show_verdict

from fable_harness.ir import (
    ExtRel, int_val,
    AnchorMapEntry, BoundaryMapEntry, CompDecl, EditDecl, EditIdentityTag, EditMapEntry, FullRel,
    IntRangeSort, OrganizationIR, PortDecl, PortMapEntry, RelationEntry, TransportIR,
)
from fable_harness.ir.builders import ExprBuilder
from fable_harness.kernel import check_f2_and_tau, validate_static_and_algebra

b2 = IntRangeSort(kind="int_range", lo=0, hi=1)


def var_dag(p):
    b = ExprBuilder()
    b.var(p)
    return b.build()


def org(org_id, ports, comps, override=None):
    override = override or {}
    return OrganizationIR(
        org_id=org_id, ports=[PortDecl(port_id=p, sort=b2) for p in ports],
        components=[CompDecl(comp_id=c, footprint=[p]) for c, p in comps], boundaries=["b0"], identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))], compose_table=[],
        relations=[RelationEntry(comp_id=c, edit_id="1", boundary_id="b0", spec=override.get(c, FullRel(kind="full_rel"))) for c, _ in comps])


def transport(d, e, lam, with_z):
    pi = [PortMapEntry(target_port="w", source_ports=["u"], value_map=None, expr_map=var_dag("u"))]
    if with_z:
        pi.append(PortMapEntry(target_port="ze", source_ports=["z"], value_map=None, expr_map=var_dag("z")))
    return TransportIR(transport_id="t_k111", src_org_id=d.org_id, dst_org_id=e.org_id,
                       tau=[EditMapEntry(src_edit="1", dst_edit="1")],
                       sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
                       lam=[AnchorMapEntry(model_comp=k, target_comps=js) for k, js in lam], pi=pi)


d_z = org("D_k111", ["u", "z"], [("j", "u"), ("jz", "z")])
d_noz = org("D_k111_noz", ["u"], [("j", "u")])
d_z0 = org("D_k111_z0", ["u", "z"], [("j", "u"), ("jz", "z")], {"jz": ExtRel(kind="ext_rel", rows=[[int_val(0)]])})
cases = {
    "V1 ze in no E component": (d_z, org("E_k111_v1", ["w", "ze"], [("k", "w")]), [("k", ["j"])], True, []),
    "V2 kz on ze declared, listed in no group": (d_z, org("E_k111_v2", ["w", "ze"], [("k", "w"), ("kz", "ze")]), [("k", ["j"])], True, []),
    "V3 control: kz on ze listed as assembly background": (d_z, org("E_k111_v3", ["w", "ze"], [("k", "w"), ("kz", "ze")]), [("k", ["j"])], True, ["kz"]),
    "V5 z restricted to {0} in D, ze in no E component": (d_z0, org("E_k111_v5", ["w", "ze"], [("k", "w")]), [("k", ["j"])], True, []),
    "V4 control: no z / ze": (d_noz, org("E_k111_v4", ["w"], [("k", "w")]), [("k", ["j"])], False, []),
}
for label, (d, e, lam, with_z, asm) in cases.items():
    print(f"\n##### {label}")
    t = transport(d, e, lam, with_z)
    co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)
    for mode in MODES:
        try:
            v = check_f2_and_tau(co_d, co_e, t, ["k"], [("1", "b0")], assembly_background=asm, cfs_semantics_mode=mode)
            show_verdict(v, f"{mode}")
        except Exception as ex:
            print(f"  [{mode}] RAISED {type(ex).__name__}: {ex}")
