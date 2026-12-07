from fable_harness.ir import (OrganizationIR, PortDecl, CompDecl, EditDecl, EditIdentityTag, EditPortSetTag,
    EditReportingTag, RelationEntry, FullRel, ExtRel, SymFiniteRel, BoolSort, bool_val, eq_const_dag, ExprBuilder)
from fable_harness.kernel import validate_static_and_algebra, derive_roles
from fable_harness.ir.organization import EditCompositeTag
B = BoolSort(kind='bool')
def setedit(eid, port, comp, val):
    return EditDecl(edit_id=eid, repl=[comp], edit_tag=EditPortSetTag(kind='port_set', port_id=port, assigned_comp_id=comp, target_values=[bool_val(val)]))
b = ExprBuilder(); b.iff(b.var('v'), b.and_(b.var('u'), b.var('u2'))); v_and = b.build()
org = OrganizationIR(org_id='obs', ports=[PortDecl(port_id=p, sort=B) for p in ('u', 'u2', 'v')],
    components=[CompDecl(comp_id='cu', footprint=['u']), CompDecl(comp_id='cu2', footprint=['u2']), CompDecl(comp_id='cv', footprint=['v', 'u', 'u2'])],
    boundaries=['b0'], identity_edit='1',
    edits=[EditDecl(edit_id='1', repl=[], edit_tag=EditIdentityTag(kind='identity')),
           setedit('set_u_0', 'u', 'cu', False), setedit('set_u2_0', 'u2', 'cu2', False), setedit('set_v_0', 'v', 'cv', False),
           EditDecl(edit_id='rep_v_from_u2', repl=['cv'], edit_tag=EditCompositeTag(kind='composite', sub_tags=[EditReportingTag(kind='reporting_edit', reported_port_id='v', source_port_id='u2', reporting_comp_id='cv')]))],
    compose_table=[],
    relations=[RelationEntry(comp_id='cu', edit_id='1', boundary_id='b0', spec=FullRel(kind='full_rel')),
               RelationEntry(comp_id='cu2', edit_id='1', boundary_id='b0', spec=FullRel(kind='full_rel')),
               RelationEntry(comp_id='cv', edit_id='1', boundary_id='b0', spec=SymFiniteRel(kind='sym_finite_rel', expr=v_and)),
               RelationEntry(comp_id='cu', edit_id='set_u_0', boundary_id='b0', spec=SymFiniteRel(kind='sym_finite_rel', expr=eq_const_dag('u', False))),
               RelationEntry(comp_id='cu2', edit_id='set_u2_0', boundary_id='b0', spec=SymFiniteRel(kind='sym_finite_rel', expr=eq_const_dag('u2', False))),
               RelationEntry(comp_id='cv', edit_id='set_v_0', boundary_id='b0', spec=SymFiniteRel(kind='sym_finite_rel', expr=eq_const_dag('v', False))),
               RelationEntry(comp_id='cv', edit_id='rep_v_from_u2', boundary_id='b0', spec=SymFiniteRel(kind='sym_finite_rel', expr=eq_const_dag('v', False)))])
co = validate_static_and_algebra(org)
C = [('1', 'b0'), ('set_u_0', 'b0'), ('set_u2_0', 'b0'), ('set_v_0', 'b0'), ('rep_v_from_u2', 'b0')]
r = derive_roles(co, C)
print('downstream   ', r.downstream)
print('observations ', r.observations, " (spec 03 s2.3 item 4 requires source_port_id == u, so only ('v','u2'))")
