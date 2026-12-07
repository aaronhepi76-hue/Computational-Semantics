"""Unbudgeted cost of the Or2k projections_equal call that test_r5 expects to exceed timeout_ms=200."""
import sys, time, importlib
sys.path.insert(0, "/home/user/Computational-Semantics/src"); sys.path.insert(0, "/home/user/Computational-Semantics")
import z3
from fable_harness.kernel import CompiledOrg, projections_equal
from fable_harness.ir import PortDecl, EnumSort, IntSort, CompDecl, RelationEntry, FullRel
m1 = importlib.import_module("tests.fable_harness.test_track1_m1_ir_solver")
co = CompiledOrg(m1._simple_org(
    [PortDecl(port_id="e", sort=EnumSort(kind="enum", symbols=[f"s{k}" for k in range(64)])),
     PortDecl(port_id="i", sort=IntSort(kind="int", lower_bound=0, upper_bound=None))],
    [CompDecl(comp_id="c", footprint=["e", "i"])],
    [RelationEntry(comp_id="c", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))]))
ev, iv = co.port_vars["e"][0], co.port_vars["i"][0]
s0 = co.enum_constructors["e"]["s0"]
or2k = z3.And(ev == s0, (iv % -3) == 1)
for k in range(2000):
    or2k = z3.Or(or2k, iv < -100 - k)
for budget in (200, 30000):
    t = time.perf_counter()
    try:
        r = projections_equal(co, ["i"], or2k, or2k, timeout_ms=budget); out = f"returned {r}"
    except TimeoutError as e:
        out = f"TimeoutError({e})"
    print(budget, round((time.perf_counter()-t)*1000, 1), out)
