"""K1.9: the R1.3 propagation case: outputs and observations through derive_roles, both modes.

LLM-assisted. Boolean ports u, v, w, y. Components cu on u (full), cv on v (full), j on (u, v, y, w) with
w <-> (u xor v) (y free in j, as in the analysis's script b1_roles_cases.py), k on (w, y) with y <-> w.
Edits: set_u_1 (replaces cu), set_w_0 (replaces j; assigns w), set_y_0 (replaces k; assigns y). Contract: the
identity and those three edits at b0. j's output is the pair ('w','j') in DerivedRolesResult.outputs.
Variant V2 (observations): adds a reporting edit blind_y (reported port y, source port w, reporting component k,
relation y = 0 at k) to the organization and the contract, because the first case holds no reporting edit and its
observations list is empty by construction.
"""
import cr_common  # noqa: F401
from cr_common import MODES, show_roles

from fable_harness.ir import (
    CompDecl, EditDecl, EditIdentityTag, EditPortSetTag, EditReportingTag, FullRel, OrganizationIR,
    PortDecl, RelationEntry, SymFiniteRel, bool_val,
)
from fable_harness.ir.builders import ExprBuilder, eq_const_dag
from fable_harness.ir.sorts import BoolSort
from fable_harness.kernel import derive_roles, validate_static_and_algebra


def sf(dag):
    return SymFiniteRel(kind="sym_finite_rel", expr=dag)


def ps(port, comp, val):
    return EditPortSetTag(kind="port_set", port_id=port, assigned_comp_id=comp, target_values=[bool_val(val)])


def w_xor():
    b = ExprBuilder()
    b.iff(b.var("w"), b.xor(b.var("u"), b.var("v")))
    return b.build()


def y_copy():
    b = ExprBuilder()
    b.iff(b.var("y"), b.var("w"))
    return b.build()


def build(with_report):
    edits = [
        EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
        EditDecl(edit_id="set_u_1", repl=["cu"], edit_tag=ps("u", "cu", True)),
        EditDecl(edit_id="set_w_0", repl=["j"], edit_tag=ps("w", "j", False)),
        EditDecl(edit_id="set_y_0", repl=["k"], edit_tag=ps("y", "k", False)),
    ]
    rels = [
        RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        RelationEntry(comp_id="cv", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        RelationEntry(comp_id="j", edit_id="1", boundary_id="b0", spec=sf(w_xor())),
        RelationEntry(comp_id="k", edit_id="1", boundary_id="b0", spec=sf(y_copy())),
        RelationEntry(comp_id="cu", edit_id="set_u_1", boundary_id="b0", spec=sf(eq_const_dag("u", True))),
        RelationEntry(comp_id="j", edit_id="set_w_0", boundary_id="b0", spec=sf(eq_const_dag("w", False))),
        RelationEntry(comp_id="k", edit_id="set_y_0", boundary_id="b0", spec=sf(eq_const_dag("y", False))),
    ]
    contract = [("1", "b0"), ("set_u_1", "b0"), ("set_w_0", "b0"), ("set_y_0", "b0")]
    if with_report:
        edits.append(EditDecl(edit_id="blind_y", repl=["k"],
                              edit_tag=EditReportingTag(kind="reporting_edit", reported_port_id="y",
                                                        source_port_id="w", reporting_comp_id="k")))
        rels.append(RelationEntry(comp_id="k", edit_id="blind_y", boundary_id="b0", spec=sf(eq_const_dag("y", False))))
        contract.append(("blind_y", "b0"))
    org = OrganizationIR(
        org_id="k19_prop" + ("_rep" if with_report else ""),
        ports=[PortDecl(port_id=p, sort=BoolSort(kind="bool")) for p in ("u", "v", "w", "y")],
        components=[CompDecl(comp_id="cu", footprint=["u"]), CompDecl(comp_id="cv", footprint=["v"]),
                    CompDecl(comp_id="j", footprint=["u", "v", "y", "w"]), CompDecl(comp_id="k", footprint=["w", "y"])],
        boundaries=["b0"], identity_edit="1", edits=edits, compose_table=[], relations=rels)
    return org, contract


for label, rep in (("V1 (hand-off case, no reporting edit)", False), ("V2 (reporting edit blind_y added)", True)):
    org, contract = build(rep)
    co = validate_static_and_algebra(org)
    print(f"\n##### {label}; contract={contract}")
    for mode in MODES:
        print(f"\n=== {mode}, default masking switch ===")
        show_roles(derive_roles(co, contract, cfs_semantics_mode=mode), mode)
    for mode in MODES:
        print(f"\n=== {mode}, use_interventional_masking=False ===")
        show_roles(derive_roles(co, contract, cfs_semantics_mode=mode, use_interventional_masking=False), mode + " none")
