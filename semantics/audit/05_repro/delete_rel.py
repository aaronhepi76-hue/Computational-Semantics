import z3
from fable_harness.ir import (OrganizationIR, PortDecl, CompDecl, EditDecl, EditIdentityTag, RelationEntry, FullRel, ExtRel, BoolSort)
from fable_harness.ir.organization import EditCompDeleteTag
from fable_harness.kernel import validate_static_and_algebra
org = OrganizationIR(org_id='del', ports=[PortDecl(port_id='u', sort=BoolSort(kind='bool'))],
    components=[CompDecl(comp_id='c', footprint=['u'])], boundaries=['b0'], identity_edit='1',
    edits=[EditDecl(edit_id='1', repl=[], edit_tag=EditIdentityTag(kind='identity')),
           EditDecl(edit_id='del_c', repl=['c'], edit_tag=EditCompDeleteTag(kind='comp_delete', deleted_comp_ids=['c']))],
    compose_table=[],
    relations=[RelationEntry(comp_id='c', edit_id='1', boundary_id='b0', spec=FullRel(kind='full_rel')),
               RelationEntry(comp_id='c', edit_id='del_c', boundary_id='b0', spec=ExtRel(kind='ext_rel', rows=[]))])
co = validate_static_and_algebra(org)
print('accepted; effective spec for deleted comp:', co.get_effective_rel_spec('c', 'del_c', 'b0'))
s = z3.Solver(ctx=co.ctx); s.add(co.sol_formula('del_c', 'b0')); print('Sol_D(del_c, b0) satisfiable?', s.check(), '(CFS Part II: a deleted component imposes the full relation, so expected sat)')
# Relation entry for a component the edit does not replace is accepted and silently ignored.
from fable_harness.ir import EditPortSetTag, bool_val, SymFiniteRel, eq_const_dag
org2 = OrganizationIR(org_id='ign', ports=[PortDecl(port_id='u', sort=BoolSort(kind='bool')), PortDecl(port_id='w', sort=BoolSort(kind='bool'))],
    components=[CompDecl(comp_id='cu', footprint=['u']), CompDecl(comp_id='cw', footprint=['w'])], boundaries=['b0'], identity_edit='1',
    edits=[EditDecl(edit_id='1', repl=[], edit_tag=EditIdentityTag(kind='identity')),
           EditDecl(edit_id='set_u', repl=['cu'], edit_tag=EditPortSetTag(kind='port_set', port_id='u', assigned_comp_id='cu', target_values=[bool_val(True)]))],
    compose_table=[],
    relations=[RelationEntry(comp_id='cu', edit_id='1', boundary_id='b0', spec=FullRel(kind='full_rel')),
               RelationEntry(comp_id='cw', edit_id='1', boundary_id='b0', spec=FullRel(kind='full_rel')),
               RelationEntry(comp_id='cu', edit_id='set_u', boundary_id='b0', spec=SymFiniteRel(kind='sym_finite_rel', expr=eq_const_dag('u', True))),
               RelationEntry(comp_id='cw', edit_id='set_u', boundary_id='b0', spec=SymFiniteRel(kind='sym_finite_rel', expr=eq_const_dag('w', False)))])
co2 = validate_static_and_algebra(org2)
print('accepted; declared (cw, set_u) relation ignored -> effective:', co2.get_effective_rel_spec('cw', 'set_u', 'b0'))
