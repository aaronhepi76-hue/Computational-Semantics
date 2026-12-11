"""K2.10: derive_roles with two port-setting edits naming one component as assigner of u and of x, and w
copying x.

Organization J (from claim A1 of b2_roles_composites_assigns.py): Boolean ports u, x, w. Component j has
footprint (u, x) and relation u=0, x=0 (so it assigns both u and x). Component k has footprint (x, w) and
relation w = x. Edits:
  j_u  port_set u=1, assigned_comp_id j (replaces j; x is then free)
  j_x  port_set x=1, assigned_comp_id j (replaces j; u is then free)      [the second edit the hand-off names]
  k_w  port_set w=0, assigned_comp_id k (replaces k)
One boundary b0. Run A: contract {1, j_u, j_x, k_w}. Run B (extra, the script's A1 case): contract {1, j_u, k_w}
without j_x. The kernel lists (w, u) for 'w is downstream of u'; the IR has no 'unknown' field. Both modes.
LLM-assisted.
"""
from k2_common import banner, MODES

from fable_harness.ir import (
    BoolSort, CompDecl, EditDecl, EditIdentityTag, EditPortSetTag, ExtRel, OrganizationIR, PortDecl,
    RelationEntry, SymFiniteRel, bool_val, eq_const_dag,
)
from fable_harness.kernel import derive_roles, validate_static_and_algebra

B = "b0"


def ps(port, comp, val):
    return EditPortSetTag(kind="port_set", port_id=port, assigned_comp_id=comp, target_values=[bool_val(val)])


def eqc(comp, edit, port, val):
    return RelationEntry(comp_id=comp, edit_id=edit, boundary_id=B,
                         spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(port, val)))


org = OrganizationIR(
    org_id="J", ports=[PortDecl(port_id=p, sort=BoolSort(kind="bool")) for p in ("u", "x", "w")],
    components=[CompDecl(comp_id="j", footprint=["u", "x"]), CompDecl(comp_id="k", footprint=["x", "w"])],
    boundaries=[B], identity_edit="1",
    edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
           EditDecl(edit_id="j_u", repl=["j"], edit_tag=ps("u", "j", True)),
           EditDecl(edit_id="j_x", repl=["j"], edit_tag=ps("x", "j", True)),
           EditDecl(edit_id="k_w", repl=["k"], edit_tag=ps("w", "k", False))],
    compose_table=[],
    relations=[
        RelationEntry(comp_id="j", edit_id="1", boundary_id=B,
                      spec=ExtRel(kind="ext_rel", rows=[[bool_val(False), bool_val(False)]])),
        RelationEntry(comp_id="k", edit_id="1", boundary_id=B,
                      spec=ExtRel(kind="ext_rel", rows=[[bool_val(False), bool_val(False)], [bool_val(True), bool_val(True)]])),
        eqc("j", "j_u", "u", True), eqc("j", "j_x", "x", True), eqc("k", "k_w", "w", False)],
)
for label, edits in (("Run A: contract {1, j_u, j_x, k_w}", ["1", "j_u", "j_x", "k_w"]),
                     ("Run B (extra): contract {1, j_u, k_w}", ["1", "j_u", "k_w"])):
    banner(label)
    pairs = [(e, B) for e in edits]
    for mode in MODES:
        try:
            co = validate_static_and_algebra(org)
            r = derive_roles(co, pairs, cfs_semantics_mode=mode)
            print(f"[{mode}] DerivedRolesResult: {r.model_dump(mode='json')}")
            print(f"[{mode}] w downstream of u, i.e. ('w','u') listed: {('w','u') in [tuple(x) for x in r.downstream]}")
        except Exception as exc:
            print(f"[{mode}] RAISED {type(exc).__name__}: {exc}")
