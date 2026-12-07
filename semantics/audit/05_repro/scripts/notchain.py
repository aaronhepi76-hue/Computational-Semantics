import sys, time
sys.path.insert(0, sys.argv[1] + "/src"); sys.path.insert(0, sys.argv[1])
import z3
from tests.fable_harness.test_track1_m1_ir_solver import _simple_org
from fable_harness.ir import *  # noqa
from fable_harness.kernel.z3_compiler import CompiledOrg
from fable_harness.kernel.roles import projections_equal
import tests.fable_harness.test_track1_m1_ir_solver as T
res = []
for trial in range(10):
    co = CompiledOrg(T._simple_org(
        [T.PortDecl(port_id="bv", sort=T.FiniteSetSort(kind="finite_set", universe_size=10)),
         T.PortDecl(port_id="u", sort=T.BoolSort(kind="bool"))],
        [T.CompDecl(comp_id="c", footprint=["bv", "u"])],
        [T.RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=T.FullRel(kind="full_rel"))]))
    bv, u = co.port_vars["bv"][0], co.port_vars["u"][0]
    ch = z3.And(u, z3.Extract(0, 0, bv) == 1)
    for _ in range(20000):
        ch = z3.Not(ch)
    t = time.perf_counter()
    try:
        r = projections_equal(co, ["u"], ch, ch, max_qf_proj_enum=0, timeout_ms=50)
        out = f"returned {r!r}"
    except TimeoutError as e:
        out = "TimeoutError"
    res.append(((time.perf_counter() - t) * 1000, out))
for ms, out in res:
    print(f"{ms:8.1f} ms  {out}")
