import sys
sys.path.insert(0, "/home/user/Computational-Semantics/src"); sys.path.insert(0, "/home/user/Computational-Semantics")
from tests.fable_harness.witness_builders import build_derivation10_P
from fable_harness.kernel.algebra_checks import validate_static_and_algebra
from fable_harness.kernel.roles import derive_roles
org, c_ext, _ = build_derivation10_P(include_set_occ=False)
co = validate_static_and_algebra(org)
print("test contract size:", len(c_ext))
spec_varA = [("1","b0"),("displace(1,0)","b0"),("occlude(2)","b0"),("occlude(3)","b0")]
r = derive_roles(co, spec_varA)
print("spec varA (4 pairs): inputs", r.inputs, "\n downstream", r.downstream, "\n outputs", r.outputs, "\n obs", r.observations, "\n clause1_only", len(r.downstream_clause1_only))
r2 = derive_roles(co, c_ext)
print("C_ext (test): downstream", r2.downstream, "clause1_only", len(r2.downstream_clause1_only))
