import random, sys, os, time
import z3
from common import *
from fable_harness.kernel.roles import projections_equal

SPECS = [
    ('i', IntSort(kind='int', lower_bound=None, upper_bound=None)),
    ('j', IntSort(kind='int', lower_bound=0, upper_bound=None)),
    ('a', BoolSort(kind='bool')),
    ('x', IntRangeSort(kind='int_range', lo=0, hi=2)),
]
def gen(rng, d):
    if d <= 0 or rng.random() < 0.3:
        k = rng.randrange(8)
        I = lambda: rng.choice(['i', 'j', 'x'])
        if k == 0: return ('le', I(), rng.randint(-3, 3))
        if k == 1: return ('sum', I(), I(), rng.randint(-3, 3))
        if k == 2: return ('mod', I(), rng.choice([2, 3, -2, -3]), rng.randint(0, 2))
        if k == 3: return ('lin', I(), I(), rng.choice([2, -1, 3]), rng.randint(-2, 2))
        if k == 4: return ('lt', I(), I())
        if k == 5: return ('b',)
        if k == 6: return ('ite', gen(rng, d - 1), I(), I(), rng.randint(-2, 2))
        return ('eq', I(), rng.randint(-2, 3))
    k = rng.randrange(4)
    if k == 0: return ('not', gen(rng, d - 1))
    if k == 1: return ('and', gen(rng, d - 1), gen(rng, d - 1))
    if k == 2: return ('or', gen(rng, d - 1), gen(rng, d - 1))
    return ('xor', gen(rng, d - 1), gen(rng, d - 1))
def toz(f, V):
    t = f[0]
    if t == 'le': return V[f[1]] <= f[2]
    if t == 'sum': return V[f[1]] + V[f[2]] == f[3]
    if t == 'mod': return V[f[1]] % f[2] == f[3]
    if t == 'lin': return V[f[1]] == f[3] * V[f[2]] + f[4]
    if t == 'lt': return V[f[1]] < V[f[2]]
    if t == 'b': return V['a']
    if t == 'ite': return z3.If(toz(f[1], V), V[f[2]], V[f[3]]) == f[4]
    if t == 'eq': return V[f[1]] == f[2]
    if t == 'not': return z3.Not(toz(f[1], V))
    if t == 'and': return z3.And(toz(f[1], V), toz(f[2], V))
    if t == 'or': return z3.Or(toz(f[1], V), toz(f[2], V))
    return z3.Xor(toz(f[1], V), toz(f[2], V))

def oracle(f1, f2, proj):
    ctx = z3.Context()
    names = [p for p, _ in SPECS]
    def mk(prefix):
        V = {'i': z3.Int(prefix + 'i', ctx), 'j': z3.Int(prefix + 'j', ctx), 'a': z3.Bool(prefix + 'a', ctx), 'x': z3.Int(prefix + 'x', ctx)}
        dom = z3.And(V['j'] >= 0, V['x'] >= 0, V['x'] <= 2)
        return V, dom
    P, _ = mk('P_')
    res = []
    for k, f in enumerate((f1, f2)):
        V, dom = mk(f'O{k}_')
        others = [V[n] for n in names]
        body = z3.And(dom, toz(f, V), *[V[n] == P[n] for n in proj])
        res.append(z3.Exists(others, body) if others else body)
    s = z3.Solver(ctx=ctx)
    s.set('timeout', 30000)
    s.add(res[0] != res[1])
    r = s.check()
    if r == z3.unknown:
        # try qe tactic route
        g = z3.Goal(ctx=ctx); g.add(res[0] != res[1])
        try:
            out = z3.Then(z3.Tactic('qe', ctx), z3.Tactic('smt', ctx))(g)
            if len(out) == 1 and len(out[0]) == 1 and z3.is_false(out[0][0]): return True
        except Exception:
            pass
        return None
    return r == z3.unsat

def main(seed0, n):
    D = int(os.environ.get('DEPTH', '3'))
    st = dict(ok=0, bad=0, err=0, unk=0)
    for k in range(n):
        rng = random.Random(seed0 + k)
        f1 = gen(rng, D); f2 = gen(rng, D)
        if rng.random() < 0.4: f2 = ('or', f1, ('and', f2, ('not', f2)))
        names = [p for p, _ in SPECS]
        proj = rng.sample(names, rng.randint(1, 2))
        truth = oracle(f1, f2, proj)
        if truth is None: st['unk'] += 1; continue
        for cap in (64, 0):
            co = make_co(SPECS)
            V = {n: co.port_vars[n][0] for n in names}
            dom = co.all_domain_constraints()
            try:
                got = projections_equal(co, proj, z3.And(dom, toz(f1, V)), z3.And(dom, toz(f2, V)), max_qf_proj_enum=cap, timeout_ms=20000)
            except Exception as ex:
                st['err'] += 1; print('ERR', seed0 + k, cap, type(ex).__name__, str(ex)[:100]); continue
            if got != truth:
                st['bad'] += 1; print('MISMATCH', seed0 + k, cap, proj, 'truth', truth, 'got', got); print('  ', f1); print('  ', f2)
            else:
                st['ok'] += 1
    print(st)
main(int(sys.argv[1]), int(sys.argv[2]))
