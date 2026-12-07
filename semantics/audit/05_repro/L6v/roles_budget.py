import time, itertools
from fable_harness.ir import (OrganizationIR, PortDecl, CompDecl, EditDecl, EditIdentityTag, EditPortSetTag,
    RelationEntry, FullRel, SymFiniteRel, IntRangeSort, int_val, eq_const_dag, ExprBuilder)
from fable_harness.kernel import validate_static_and_algebra, derive_roles
N = 10
S = IntRangeSort(kind='int_range', lo=0, hi=6)
ports = [PortDecl(port_id=f'p{i}', sort=S) for i in range(N)]
comps = [CompDecl(comp_id='c0', footprint=['p0'])] + [CompDecl(comp_id=f'c{i}', footprint=[f'p{i}', f'p{i-1}']) for i in range(1, N)]
rels = [RelationEntry(comp_id='c0', edit_id='1', boundary_id='b0', spec=FullRel(kind='full_rel'))]
for i in range(1, N):
    b = ExprBuilder(); b.eq(b.var(f'p{i}'), b.var(f'p{i-1}')); rels.append(RelationEntry(comp_id=f'c{i}', edit_id='1', boundary_id='b0', spec=SymFiniteRel(kind='sym_finite_rel', expr=b.build())))
edits = [EditDecl(edit_id='1', repl=[], edit_tag=EditIdentityTag(kind='identity'))]
for i in range(N):
    for v in (0, 3):
        eid = f'set_p{i}_{v}'
        edits.append(EditDecl(edit_id=eid, repl=[f'c{i}'], edit_tag=EditPortSetTag(kind='port_set', port_id=f'p{i}', assigned_comp_id=f'c{i}', target_values=[int_val(v)])))
        rels.append(RelationEntry(comp_id=f'c{i}', edit_id=eid, boundary_id='b0', spec=SymFiniteRel(kind='sym_finite_rel', expr=eq_const_dag(f'p{i}', int_val(v)))))
org = OrganizationIR(org_id='chain', ports=ports, components=comps, boundaries=['b0'], identity_edit='1', edits=edits, compose_table=[], relations=rels)
co = validate_static_and_algebra(org)
C = [(e.edit_id, 'b0') for e in edits]
for budget in (20, 50):
    from fable_harness.kernel import CompiledOrg
    co = CompiledOrg(org)
    t = time.perf_counter()
    r = derive_roles(co, C, timeout_ms=budget)
    print(f'timeout_ms={budget}: derive_roles returned after {round((time.perf_counter()-t)*1000)} ms; |downstream|={len(r.downstream)}')
