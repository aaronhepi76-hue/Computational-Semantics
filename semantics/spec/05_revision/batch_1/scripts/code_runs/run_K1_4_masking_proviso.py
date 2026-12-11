"""K1.4 (Report 04 run 3, D-08): derive_roles on Boolean u, up (a copy of u) and w = u xor up.

LLM-assisted. Components: cu on u (full); cup on (u, up) with up <-> u; cw on (u, up, w) with
w <-> (u xor up). Edits: set_u_1 (replaces cu; u = 1), set_up_0 (replaces cup; up = 0, u free),
their composite set_u1_up0, and set_w_0 (replaces cw; w = 0). Contract: the identity and the four edits at b0.
Both modes, default masking switch; an extra pair of runs with the masking switch off. The copy component
needs u in its footprint, so there is no second reading of the footprint.
"""
import cr_common  # noqa: F401
from cr_common import MODES, show_roles

from fable_harness.ir import (
    CompDecl, ComposeEntry, EditCompositeTag, EditDecl, EditIdentityTag, EditPortSetTag, FullRel,
    OrganizationIR, PortDecl, RelationEntry, SymFiniteRel, bool_val,
)
from fable_harness.ir.builders import ExprBuilder, eq_const_dag
from fable_harness.ir.sorts import BoolSort
from fable_harness.kernel import derive_roles, validate_static_and_algebra


def iff_dag(a, b_):
    b = ExprBuilder()
    b.iff(b.var(a), b.var(b_))
    return b.build()


def xor_dag(out, x, y):
    b = ExprBuilder()
    b.iff(b.var(out), b.xor(b.var(x), b.var(y)))
    return b.build()


def sf(dag):
    return SymFiniteRel(kind="sym_finite_rel", expr=dag)


def ps(port, comp, val):
    return EditPortSetTag(kind="port_set", port_id=port, assigned_comp_id=comp, target_values=[bool_val(val)])


org = OrganizationIR(
    org_id="k14_copy_xor",
    ports=[PortDecl(port_id=p, sort=BoolSort(kind="bool")) for p in ("u", "up", "w")],
    components=[
        CompDecl(comp_id="cu", footprint=["u"]),
        CompDecl(comp_id="cup", footprint=["u", "up"]),
        CompDecl(comp_id="cw", footprint=["u", "up", "w"]),
    ],
    boundaries=["b0"], identity_edit="1",
    edits=[
        EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
        EditDecl(edit_id="set_u_1", repl=["cu"], edit_tag=ps("u", "cu", True)),
        EditDecl(edit_id="set_up_0", repl=["cup"], edit_tag=ps("up", "cup", False)),
        EditDecl(edit_id="set_w_0", repl=["cw"], edit_tag=ps("w", "cw", False)),
        EditDecl(edit_id="set_u1_up0", repl=["cu", "cup"],
                 edit_tag=EditCompositeTag(kind="composite", sub_tags=[ps("u", "cu", True), ps("up", "cup", False)])),
    ],
    compose_table=[
        ComposeEntry(second_edit="set_u_1", first_edit="set_up_0", result_edit="set_u1_up0"),
        ComposeEntry(second_edit="set_up_0", first_edit="set_u_1", result_edit="set_u1_up0"),
    ],
    relations=[
        RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        RelationEntry(comp_id="cup", edit_id="1", boundary_id="b0", spec=sf(iff_dag("up", "u"))),
        RelationEntry(comp_id="cw", edit_id="1", boundary_id="b0", spec=sf(xor_dag("w", "u", "up"))),
        RelationEntry(comp_id="cu", edit_id="set_u_1", boundary_id="b0", spec=sf(eq_const_dag("u", True))),
        RelationEntry(comp_id="cup", edit_id="set_up_0", boundary_id="b0", spec=sf(eq_const_dag("up", False))),
        RelationEntry(comp_id="cw", edit_id="set_w_0", boundary_id="b0", spec=sf(eq_const_dag("w", False))),
        RelationEntry(comp_id="cu", edit_id="set_u1_up0", boundary_id="b0", spec=sf(eq_const_dag("u", True))),
        RelationEntry(comp_id="cup", edit_id="set_u1_up0", boundary_id="b0", spec=sf(eq_const_dag("up", False))),
    ],
)
contract = [("1", "b0"), ("set_u_1", "b0"), ("set_up_0", "b0"), ("set_w_0", "b0"), ("set_u1_up0", "b0")]
co = validate_static_and_algebra(org)
print("contract:", contract)
for mode in MODES:
    print(f"\n=== mode {mode} ===")
    show_roles(derive_roles(co, contract, cfs_semantics_mode=mode), mode)
# Extra: the masking switch set to none, to show what the roles are without any masker comparison.
for mode in MODES:
    print(f"\n=== EXTRA mode {mode}, use_interventional_masking=False (masking none) ===")
    show_roles(derive_roles(co, contract, cfs_semantics_mode=mode, use_interventional_masking=False), mode + " none")
