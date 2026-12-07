import sys, time, json
from fable_harness.ir import *
from fable_harness.kernel import KernelResourceCaps, validate_static_and_algebra, verify_f1_portfolio
n = int(sys.argv[1])
r01 = IntRangeSort(kind="int_range", lo=0, hi=1)
def org(oid, port, pref):
    return OrganizationIR(org_id=oid, ports=[PortDecl(port_id=port, sort=r01)],
        components=[CompDecl(comp_id=f"{pref}{i}", footprint=[port]) for i in range(n)],
        boundaries=["b0"], identity_edit="1", edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[], relations=[RelationEntry(comp_id=f"{pref}{i}", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")) for i in range(n)])
d = org("D", "u0", "j"); e = org("E", "w0", "k")
b = ExprBuilder(); b.var("u0")
t = TransportIR(transport_id="t", src_org_id="D", dst_org_id="E", tau=[EditMapEntry(src_edit="1", dst_edit="1")],
    sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
    lam=[AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n)],
    pi=[PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=b.build())])
caps = KernelResourceCaps(per_call_timeout_ms=200, per_loop_timeout_ms=500)
t0 = time.perf_counter()
v = verify_f1_portfolio(validate_static_and_algebra(d), validate_static_and_algebra(e), t, [f"k{i}" for i in range(n)], [("1","b0")], caps=caps)
el = (time.perf_counter()-t0)*1000
dj = json.loads(v.details_json)
print(n, v.status, f"elapsed_ms={el:.0f}", "per_loop_timeout_ms=500", "subsets_checked=", dj.get("subsets_checked"), dj.get("stages_used"))
