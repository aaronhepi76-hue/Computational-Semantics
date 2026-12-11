"""K1.8: the A-09 second-half case: independent Boolean ports u and w, an edit that sets both.

LLM-assisted. Components cu on u (full) and cw on w (full). Edits: set_u1_w0, a composite that replaces cu and cw
and sets u = 1 and w = 0. Case A (as the hand-off states it): contract {(1,b0), (set_u1_w0,b0)}; no edit sets u
alone. Case B (control): the single edits set_u_1 and set_w_0 and the compose table are added to the contract,
so an edit setting u alone exists. Both modes, default masking switch, and the masking switch off.
"""
import cr_common  # noqa: F401
from cr_common import MODES, show_roles

from fable_harness.ir import (
    CompDecl, ComposeEntry, EditCompositeTag, EditDecl, EditIdentityTag, EditPortSetTag, FullRel,
    OrganizationIR, PortDecl, RelationEntry, SymFiniteRel, bool_val,
)
from fable_harness.ir.builders import eq_const_dag
from fable_harness.ir.sorts import BoolSort
from fable_harness.kernel import derive_roles, validate_static_and_algebra


def sf(port, val):
    return SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(port, val))


def ps(port, comp, val):
    return EditPortSetTag(kind="port_set", port_id=port, assigned_comp_id=comp, target_values=[bool_val(val)])


def build(with_singles):
    edits = [
        EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
        EditDecl(edit_id="set_u1_w0", repl=["cu", "cw"],
                 edit_tag=EditCompositeTag(kind="composite", sub_tags=[ps("u", "cu", True), ps("w", "cw", False)])),
    ]
    rels = [
        RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        RelationEntry(comp_id="cw", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        RelationEntry(comp_id="cu", edit_id="set_u1_w0", boundary_id="b0", spec=sf("u", True)),
        RelationEntry(comp_id="cw", edit_id="set_u1_w0", boundary_id="b0", spec=sf("w", False)),
    ]
    compose = []
    contract = [("1", "b0"), ("set_u1_w0", "b0")]
    if with_singles:
        edits += [
            EditDecl(edit_id="set_u_1", repl=["cu"], edit_tag=ps("u", "cu", True)),
            EditDecl(edit_id="set_w_0", repl=["cw"], edit_tag=ps("w", "cw", False)),
        ]
        rels += [
            RelationEntry(comp_id="cu", edit_id="set_u_1", boundary_id="b0", spec=sf("u", True)),
            RelationEntry(comp_id="cw", edit_id="set_w_0", boundary_id="b0", spec=sf("w", False)),
        ]
        compose = [ComposeEntry(second_edit="set_u_1", first_edit="set_w_0", result_edit="set_u1_w0"),
                   ComposeEntry(second_edit="set_w_0", first_edit="set_u_1", result_edit="set_u1_w0")]
        contract += [("set_u_1", "b0"), ("set_w_0", "b0")]
    org = OrganizationIR(
        org_id="k18_indep_" + ("with_singles" if with_singles else "joint_only"),
        ports=[PortDecl(port_id="u", sort=BoolSort(kind="bool")), PortDecl(port_id="w", sort=BoolSort(kind="bool"))],
        components=[CompDecl(comp_id="cu", footprint=["u"]), CompDecl(comp_id="cw", footprint=["w"])],
        boundaries=["b0"], identity_edit="1", edits=edits, compose_table=compose, relations=rels)
    return org, contract


for label, ws in (("Case A (hand-off): only the joint edit sets u", False), ("Case B (control): single edits also in C", True)):
    org, contract = build(ws)
    co = validate_static_and_algebra(org)
    print(f"\n##### {label}; contract={contract}")
    for mode in MODES:
        print(f"\n=== {mode}, default masking switch ===")
        show_roles(derive_roles(co, contract, cfs_semantics_mode=mode), mode)
    for mode in MODES:
        print(f"\n=== {mode}, use_interventional_masking=False ===")
        show_roles(derive_roles(co, contract, cfs_semantics_mode=mode, use_interventional_masking=False), mode + " none")
