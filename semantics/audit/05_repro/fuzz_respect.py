import itertools, random, sys
from fuzz_roles import build, oracle
from fable_harness.ir import CFSIRError
from fable_harness.ir.question import QProd
from fable_harness.ir.organization import EditCompositeTag, EditPortSetTag, EditRelationReplaceTag, EditCompDeleteTag
from fable_harness.kernel import validate_static_and_algebra, derive_roles, infer_respect, CompiledOrg

def truth_qprod(org, C, dom, comps, rels, pids, targets):
    edits = {e.edit_id: e for e in org.edits}
    allasg = list(itertools.product(*[dom[p] for p in pids]))
    def eff(cid, a, b):
        if cid in edits[a].repl:
            return rels.get((cid, a, b), None)
        return rels[(cid, '1', b)]
    def proj(ports, a, b):
        out = set()
        for asg in allasg:
            d = dict(zip(pids, asg))
            if all(eff(cid, a, b) is None or tuple(d[q] for q in fp) in set(eff(cid, a, b)) for cid, fp in comps.items()):
                out.add(tuple(d[p] for p in ports))
        return out
    def sets_ports(a):
        t = edits[a].edit_tag
        if isinstance(t, EditPortSetTag): return {t.port_id}
        if isinstance(t, EditCompositeTag): return {st.port_id for st in t.sub_tags if isinstance(st, EditPortSetTag)}
        return set()
    for a, b in C:
        if sets_ports(a) - set(targets) and proj(targets, a, b) != proj(targets, '1', b):
            return 'production'
    return 'misposed'

def main(seed0, n):
    st = dict(valid=0, ok=0, bad=0)
    for i in range(n):
        rng = random.Random(seed0 + i)
        org, C, dom, comps, rels, pids = build(rng)
        try:
            validate_static_and_algebra(org, timeout_ms=10000)
        except CFSIRError:
            continue
        st['valid'] += 1
        for order in ('fresh', 'after_roles'):
            co = CompiledOrg(org)
            if order == 'after_roles':
                derive_roles(co, C, timeout_ms=20000)
            tsets = [[p] for p in pids] + [list(x) for x in itertools.combinations(pids, 2)]
            for ts in tsets:
                got, _ = infer_respect(QProd(kind='production', target_ports=ts, partition_map=None), co, C)
                want = truth_qprod(org, C, dom, comps, rels, pids, ts)
                if got != want:
                    st['bad'] += 1
                    print('MISMATCH seed', seed0 + i, order, ts, 'got', got, 'want', want)
                else:
                    st['ok'] += 1
    print(st)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
