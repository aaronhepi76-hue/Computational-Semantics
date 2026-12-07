import sys
sys.path.insert(0, "/home/user/Computational-Semantics/src"); sys.path.insert(0, "/home/user/Computational-Semantics")
from tests.fable_harness.witness_builders import build_derivation10_P
from fable_harness.kernel.algebra_checks import validate_static_and_algebra
from fable_harness.kernel.roles import derive_roles
org, c_ext, _ = build_derivation10_P(include_set_occ=True)
co = validate_static_and_algebra(org)
spec_varB = [("1","b0"),("displace(1,0)","b0"),("occlude(2)","b0"),("occlude(3)","b0"),("set_occ2_empty","b0")]
r = derive_roles(co, spec_varB)
print("spec varB (5 pairs): inputs", len(r.inputs), "downstream", len(r.downstream), r.downstream, "observations", len(r.observations))
