"""K1.3 and K1.3b: derive_roles on build_collider_trap with an added boundary b1 fixing v to 0.

LLM-assisted. The organization returned by build_collider_trap is copied into a new
OrganizationIR with a second boundary b1. At b1 every relation entry of b0 is repeated, except that
component cv (port v) has the relation v = 0 at the identity edit. K1.3: contract = the builder's five
pairs b0 plus (1,b1) and (set_u_1,b1). K1.3b: the same without (1,b1).
Variant (K1.3c, a second reading of the hand-off): the contract also holds (set_up_0,b1), (set_w_0,b1)
and (set_u1_up0,b1), so every b0 pair is repeated at b1.
Both modes are run with the default masking switch (use_interventional_masking=True).
"""
import cr_common  # noqa: F401
from cr_common import MODES, show_roles

from fable_harness.ir import OrganizationIR, RelationEntry, SymFiniteRel
from fable_harness.ir.builders import eq_const_dag
from fable_harness.kernel import derive_roles, validate_static_and_algebra
from tests.fable_harness.witness_builders import build_collider_trap

org0, c_col = build_collider_trap()
print("builder contract:", c_col)

rels = list(org0.relations)
for r in org0.relations:
    if r.comp_id == "cv" and r.edit_id == "1":
        spec = SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v", False))
    else:
        spec = r.spec
    rels.append(RelationEntry(comp_id=r.comp_id, edit_id=r.edit_id, boundary_id="b1", spec=spec))

org1 = OrganizationIR(
    org_id="collider_trap_b1", ports=org0.ports, components=org0.components,
    boundaries=["b0", "b1"], identity_edit=org0.identity_edit, edits=org0.edits,
    compose_table=org0.compose_table, relations=rels)
print("relation of cv at (1,b1):", [r.spec.model_dump() for r in org1.relations if r.comp_id == "cv" and r.edit_id == "1" and r.boundary_id == "b1"])

cases = {
    "K1.3  contract = b0 pairs + (1,b1) + (set_u_1,b1)": c_col + [("1", "b1"), ("set_u_1", "b1")],
    "K1.3b contract = b0 pairs + (set_u_1,b1)  [no (1,b1)]": c_col + [("set_u_1", "b1")],
    "K1.3c (second reading) every b0 pair repeated at b1": c_col + [(a, "b1") for a, _ in c_col],
}
for title, contract in cases.items():
    print(f"\n=== {title} ===\n contract={contract}")
    co = validate_static_and_algebra(org1)
    for mode in MODES:
        try:
            r = derive_roles(co, contract, cfs_semantics_mode=mode)
            show_roles(r, mode)
        except Exception as ex:  # report what the code raises
            print(f"  [{mode}] RAISED {type(ex).__name__}: {ex}")
            print(f"  [{mode}] details={getattr(ex, 'details', None)}")

# Extra rows (public argument masking_mode_override; no code is patched): what strict_baseline returns when
# interventional masking or no masking is requested explicitly. Shown to say whether the boundary b1 is used by
# the strict mode's default (slice) path.
for title, contract in list(cases.items())[:2]:
    print(f"\n=== EXTRA {title} ===")
    co = validate_static_and_algebra(org1)
    for ov in ("interventional", "none"):
        try:
            r = derive_roles(co, contract, cfs_semantics_mode="strict_baseline", masking_mode_override=ov)
            show_roles(r, f"strict_baseline override={ov}")
        except Exception as ex:
            print(f"  [strict_baseline override={ov}] RAISED {type(ex).__name__}: {ex}")
