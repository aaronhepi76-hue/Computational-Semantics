import sys, time
import z3
from tests.fable_harness.test_track1_m1_ir_solver import _simple_org
from fable_harness.ir import PortDecl, CompDecl, RelationEntry, FiniteSetSort, BoolSort
from fable_harness.ir.organization import FullRel
from fable_harness.kernel import CompiledOrg
from fable_harness.kernel.roles import projections_equal
co = CompiledOrg(_simple_org(
    [PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=10)),
     PortDecl(port_id="u", sort=BoolSort(kind="bool"))],
    [CompDecl(comp_id="c", footprint=["bv","u"])],
    [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))]))
bv, u = co.port_vars["bv"][0], co.port_vars["u"][0]
ch = z3.And(u, z3.Extract(0,0,bv)==1)
for _ in range(20000):
    ch = z3.Not(ch)
tm = int(sys.argv[1]) if len(sys.argv)>1 else 50
for i in range(8):
    t=time.perf_counter()
    try:
        r = projections_equal(co, ["u"], ch, ch, max_qf_proj_enum=0, timeout_ms=tm); out=r
    except TimeoutError as e:
        out = "TimeoutError: "+str(e)
    print(f"{(time.perf_counter()-t)*1000:.1f} ms", out)
