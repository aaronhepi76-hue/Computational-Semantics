import itertools, random, sys, os
import z3
from fable_harness.ir import (OrganizationIR, PortDecl, CompDecl, EditDecl, EditIdentityTag, EditPortSetTag,
    EditReportingTag, ComposeEntry, RelationEntry, FullRel, ExtRel, BoolSort, IntRangeSort, GroundBool, GroundInt, CFSIRError)
from fable_harness.ir.organization import EditCompositeTag
from fable_harness.kernel import validate_static_and_algebra, derive_roles

def gval(sort_kind, v):
    return GroundBool(kind='bool', value=v) if sort_kind == 'bool' else GroundInt(kind='int', value=v)

def build(rng):
    n = rng.choice([3, 3, 4])
    ports = []
    dom = {}
    kinds = {}
    for i in range(n):
        pid = f'p{i}'
        if rng.random() < 0.6:
            ports.append(PortDecl(port_id=pid, sort=BoolSort(kind='bool'))); dom[pid] = [False, True]; kinds[pid] = 'bool'
        else:
            ports.append(PortDecl(port_id=pid, sort=IntRangeSort(kind='int_range', lo=0, hi=2))); dom[pid] = [0, 1, 2]; kinds[pid] = 'int'
    pids = [p.port_id for p in ports]
    comps = {}
    for i, pid in enumerate(pids):
        others = [q for q in pids if q != pid]
        par = rng.sample(others, rng.randint(0, min(2, len(others))))
        comps[f'c{i}'] = [pid] + par
    # optional extra shared component
    if rng.random() < 0.3:
        comps['cx'] = rng.sample(pids, 2)
    rels = {}  # (comp, edit, b) -> set of rows (tuples)
    def rand_rel(fp, dense=0.6):
        allrows = list(itertools.product(*[dom[q] for q in fp]))
        rows = [r for r in allrows if rng.random() < dense]
        if not rows: rows = [rng.choice(allrows)]
        return rows
    def functional_rel(fp):
        # fp[0] = f(fp[1:]) random function
        rows = []
        for rest in itertools.product(*[dom[q] for q in fp[1:]]):
            rows.append((rng.choice(dom[fp[0]]),) + rest)
        return rows
    bnds = ['b0'] if rng.random() < 0.7 else ['b0', 'b1']
    for b in bnds:
        for cid, fp in comps.items():
            rels[(cid, '1', b)] = functional_rel(fp) if (cid != 'cx' and rng.random() < 0.7) else rand_rel(fp)
    edits = [EditDecl(edit_id='1', repl=[], edit_tag=EditIdentityTag(kind='identity'))]
    single = []
    for i, pid in enumerate(pids):
        if rng.random() < 0.75:
            vals = rng.sample(dom[pid], 1 if rng.random() < 0.8 else 2)
            eid = f'set_{pid}_' + '_'.join(str(v) for v in vals)
            tag = EditPortSetTag(kind='port_set', port_id=pid, assigned_comp_id=f'c{i}', target_values=[gval(kinds[pid], v) for v in vals])
            edits.append(EditDecl(edit_id=eid, repl=[f'c{i}'], edit_tag=tag))
            fp = comps[f'c{i}']
            for b in bnds:
                rels[(f'c{i}', eid, b)] = [r for r in itertools.product(*[dom[q] for q in fp]) if r[0] in vals]
            single.append((eid, f'c{i}', tag))
    compose = []
    for (e1, c1, t1), (e2, c2, t2) in itertools.combinations(single, 2):
        if rng.random() < 0.6:
            eid = f'{e1}+{e2}'
            edits.append(EditDecl(edit_id=eid, repl=[c1, c2], edit_tag=EditCompositeTag(kind='composite', sub_tags=[t1, t2])))
            for b in bnds:
                rels[(c1, eid, b)] = rels[(c1, e1, b)]
                rels[(c2, eid, b)] = rels[(c2, e2, b)]
            compose.append(ComposeEntry(second_edit=e1, first_edit=e2, result_edit=eid))
            compose.append(ComposeEntry(second_edit=e2, first_edit=e1, result_edit=eid))
    # reporting edits
    for i, pid in enumerate(pids):
        fp = comps[f'c{i}']
        if len(fp) >= 2 and rng.random() < 0.5:
            src = rng.choice(fp[1:]) if rng.random() < 0.7 else rng.choice([q for q in pids if q != pid])
            eid = f'rep_{pid}_from_{src}'
            edits.append(EditDecl(edit_id=eid, repl=[f'c{i}'], edit_tag=EditReportingTag(kind='reporting_edit', reported_port_id=pid, source_port_id=src, reporting_comp_id=f'c{i}')))
            for b in bnds:
                rels[(f'c{i}', eid, b)] = functional_rel(fp)
    relations = []
    for (cid, eid, b), rows in rels.items():
        fp = comps[cid]
        relations.append(RelationEntry(comp_id=cid, edit_id=eid, boundary_id=b, spec=ExtRel(kind='ext_rel', rows=[[gval(kinds[q], v) for q, v in zip(fp, r)] for r in rows])))
    org = OrganizationIR(org_id='rf', ports=ports, components=[CompDecl(comp_id=c, footprint=fp) for c, fp in comps.items()],
        boundaries=bnds, identity_edit='1', edits=edits, compose_table=compose, relations=relations)
    eids = [e.edit_id for e in edits]
    C = [('1', b) for b in bnds]
    for e in eids[1:]:
        for b in bnds:
            if rng.random() < 0.75:
                C.append((e, b))
    return org, C, dom, comps, rels, pids

def oracle(org, C, dom, comps, rels, pids, check_source=True, mode='interventional'):
    edits = {e.edit_id: e for e in org.edits}
    allasg = list(itertools.product(*[dom[p] for p in pids]))
    sol_cache = {}
    def eff(cid, a, b):
        if cid in edits[a].repl:
            return rels.get((cid, a, b), None)  # None -> full
        return rels[(cid, '1', b)]
    def sol(a, b):
        if (a, b) in sol_cache: return sol_cache[(a, b)]
        out = []
        for asg in allasg:
            d = dict(zip(pids, asg))
            okk = True
            for cid, fp in comps.items():
                r = eff(cid, a, b)
                if r is not None and tuple(d[q] for q in fp) not in set(r):
                    okk = False; break
            if okk: out.append(d)
        sol_cache[(a, b)] = out
        return out
    def proj(ports, a, b):
        return {tuple(d[p] for p in ports) for d in sol(a, b)}
    def peq(ports, a1, b1, a2, b2):
        return proj(ports, a1, b1) == proj(ports, a2, b2)
    def sets_ports(a):
        t = edits[a].edit_tag
        if isinstance(t, EditPortSetTag): return {t.port_id}
        if isinstance(t, EditCompositeTag): return {st.port_id for st in t.sub_tags if isinstance(st, EditPortSetTag)}
        return set()
    def alone(a, u):
        t = edits[a].edit_tag
        return isinstance(t, EditPortSetTag) and t.port_id == u and edits[a].repl == [t.assigned_comp_id]
    compose = {(c.second_edit, c.first_edit): c.result_edit for c in org.compose_table}
    Cset = set(C)
    inputs = sorted(p for p in pids if any(alone(e.edit_id, p) for e in org.edits))
    down = []; down1 = []
    for w in pids:
        for u in pids:
            if w == u: continue
            aw = [(a, b) for (a, b) in C if w in sets_ports(a) and u not in sets_ports(a)]
            if aw and not all(peq([u], a, b, '1', b) for a, b in aw):
                continue
            cl1 = False
            for (au, b) in C:
                if not alone(au, u): continue
                if not peq([w], au, b, '1', b): cl1 = True; break
                if mode == 'none': continue
                if mode == 'slice':
                    for m in pids:
                        if m in (u, w): continue
                        if not peq([m], au, b, '1', b): continue
                        for c in proj([m], '1', b):
                            s1 = {d[w] for d in sol(au, b) if d[m] == c[0]}
                            s2 = {d[w] for d in sol('1', b) if d[m] == c[0]}
                            if s1 != s2: cl1 = True; break
                        if cl1: break
                    if cl1: break
                    continue
                for (am, bm) in C:
                    if bm != b: continue
                    t = edits[am].edit_tag
                    if not (isinstance(t, EditPortSetTag) and edits[am].repl == [t.assigned_comp_id]): continue
                    m = t.port_id
                    if m in (u, w): continue
                    if not peq([m], au, b, '1', b): continue
                    for ce in (compose.get((au, am)), compose.get((am, au))):
                        if ce is not None and (ce, b) in Cset and not peq([w], ce, b, am, b):
                            cl1 = True; break
                    if cl1: break
                if cl1: break
            if cl1:
                (down if aw else down1).append((w, u))
    dset = set(down)
    outs = []
    for c in org.components:
        if len(c.footprint) < 2: continue
        for w in c.footprint:
            assigns = any(isinstance(e.edit_tag, EditPortSetTag) and e.edit_tag.port_id == w and e.edit_tag.assigned_comp_id == c.comp_id and e.repl == [c.comp_id] for e in org.edits)
            if assigns and all((w, u) in dset for u in c.footprint if u != w):
                outs.append((w, c.comp_id))
    obs = []
    for v, u in sorted(down):
        found = False
        for e in org.edits:
            t = e.edit_tag
            if isinstance(t, EditReportingTag) and t.reported_port_id == v and (not check_source or t.source_port_id == u):
                for b in org.boundaries:
                    if peq([u], e.edit_id, b, '1', b) and not peq([v], e.edit_id, b, '1', b):
                        found = True; break
            if found: break
        if found: obs.append((v, u))
    return dict(inputs=inputs, downstream=sorted(down), downstream_clause1_only=sorted(down1), outputs=sorted(set(outs)), observations=sorted(obs))

MODE = os.environ.get('MODE', 'interventional')
def main(seed0, n):
    stats = dict(valid=0, invalid=0, match=0, mism=0, obs_src_only=0)
    for i in range(n):
        rng = random.Random(seed0 + i)
        org, C, dom, comps, rels, pids = build(rng)
        try:
            co = validate_static_and_algebra(org, timeout_ms=10000)
        except CFSIRError as ex:
            stats['invalid'] += 1
            continue
        stats['valid'] += 1
        res = derive_roles(co, C, timeout_ms=20000, masking_mode_override=MODE)
        want = oracle(org, C, dom, comps, rels, pids, check_source=True, mode=MODE)
        want_ns = oracle(org, C, dom, comps, rels, pids, check_source=False, mode=MODE)
        got = dict(inputs=res.inputs, downstream=[tuple(x) for x in res.downstream], downstream_clause1_only=[tuple(x) for x in res.downstream_clause1_only], outputs=[tuple(x) for x in res.outputs], observations=[tuple(x) for x in res.observations])
        bad = [k for k in want if k != 'observations' and want[k] != got[k]]
        if got['observations'] != want['observations']:
            if got['observations'] == want_ns['observations']:
                stats['obs_src_only'] += 1
                print('OBS-SOURCE seed', seed0 + i, 'got', got['observations'], 'spec', want['observations'])
            else:
                bad.append('observations')
        if bad:
            stats['mism'] += 1
            print('MISMATCH seed', seed0 + i, bad)
            for k in bad: print('  ', k, 'got', got[k], 'want', want[k])
        else:
            stats['match'] += 1
    print(stats)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
