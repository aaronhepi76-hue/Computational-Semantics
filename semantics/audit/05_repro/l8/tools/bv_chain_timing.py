"""Measure the BV(10) 20k-Not projections_equal call from test_r5 section 8 with a generous budget."""
import sys, time, statistics
sys.path.insert(0, "/home/user/Computational-Semantics/src")
sys.path.insert(0, "/home/user/Computational-Semantics")
import z3
from fable_harness.kernel import CompiledOrg, projections_equal
from fable_harness.ir import PortDecl, FiniteSetSort, BoolSort, CompDecl, RelationEntry, FullRel
import importlib
m1 = importlib.import_module("tests.fable_harness.test_track1_m1_ir_solver")
_simple_org = m1._simple_org
co = CompiledOrg(_simple_org(
    [PortDecl(port_id="bv", sort=FiniteSetSort(kind="finite_set", universe_size=10)),
     PortDecl(port_id="u", sort=BoolSort(kind="bool"))],
    [CompDecl(comp_id="c", footprint=["bv", "u"])],
    [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))]))
bv10, u10 = co.port_vars["bv"][0], co.port_vars["u"][0]
chain = z3.And(u10, z3.Extract(0, 0, bv10) == 1)
for _ in range(20000):
    chain = z3.Not(chain)
for budget in (50, 10000):
    times=[]; outcomes=[]
    for _ in range(5):
        t=time.perf_counter()
        try:
            r = projections_equal(co, ["u"], chain, chain, max_qf_proj_enum=0, timeout_ms=budget)
            outcomes.append(f"returned {r}")
        except TimeoutError:
            outcomes.append("TimeoutError")
        times.append((time.perf_counter()-t)*1000)
    print(f"timeout_ms={budget}: times_ms={[round(x,1) for x in times]} outcomes={outcomes}")
