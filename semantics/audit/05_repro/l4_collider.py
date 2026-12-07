import sys
sys.path.insert(0, "/home/user/Computational-Semantics/src"); sys.path.insert(0, "/home/user/Computational-Semantics")
from tests.fable_harness.witness_builders import build_collider_trap
from fable_harness.kernel.algebra_checks import validate_static_and_algebra
from fable_harness.kernel.roles import derive_roles
import z3
org, c = build_collider_trap()
co = validate_static_and_algebra(org)
for mode in ("none", "slice", "interventional"):
    r = derive_roles(co, c, masking_mode_override=mode)
    print(mode, "downstream:", r.downstream)
# Ground truth by brute force: does up depend on u for some fixed v? (up = u xor v)
dep = any(((1 ^ v) != (0 ^ v)) for v in (0, 1))
print("up = u xor v depends on u for fixed v:", dep)
