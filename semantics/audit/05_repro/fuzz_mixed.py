import itertools, random, sys, time, traceback
import z3
from common import *
from fable_harness.kernel.roles import projections_equal

SPECS = [
    ('r', RealSort(kind='real', nonnegative=False, strictly_positive=False)),
    ('q', RealSort(kind='real', nonnegative=True, strictly_positive=False)),
    ('a', BoolSort(kind='bool')),
    ('x', IntRangeSort(kind='int_range', lo=0, hi=2)),
    ('e', EnumSort(kind='enum', symbols=['p', 'k'])),
]
DDOM = {'a': [False, True], 'x': [0, 1, 2], 'e': ['p', 'k']}
REALS = ['r', 'q']
AVAIL = None
NONLIN = False

def gen(rng, depth):
    if depth <= 0 or rng.random() < 0.3:
        while True:
            k = rng.randrange(11 if NONLIN else 10)
            need = {0: 'a', 1: 'x', 2: 'x', 3: 'e', 4: 'r', 5: 'r', 6: 'q', 7: 'r', 8: 'r', 9: 'x', 10: 'q'}[k]
            if need in AVAIL: break
        rs = [n for n in REALS if n in AVAIL]
        if k == 0: return ('bvar', 'a')
        if k == 1: return ('eqc', 'x', rng.randint(0, 2))
        if k == 2: return ('le', 'x', rng.randint(0, 2))
        if k == 3: return ('eeq', 'e', rng.choice(['p', 'k']))
        if k == 4: return ('rle', rng.choice(rs), rng.randint(-2, 2))
        if k == 5: return ('rlin', rng.choice(rs), rng.choice(rs), rng.choice([1, 2, -1]), rng.randint(-2, 2), rng.choice(['le', 'lt', 'eq']))
        if k == 6: return ('rlt', rng.choice(rs), rng.choice(rs))
        if k == 7: return ('rite', ('bvar', 'a') if 'a' in AVAIL else ('rle', rs[0], 0), rng.choice(rs), rng.choice(rs), rng.randint(-1, 2))
        if k == 8: return ('rxint', rng.choice(rs), 'x' if 'x' in AVAIL else None, rng.randint(-1, 1))
        if k == 9: return ('lt', 'x', 'x')
        return ('rmul', rng.choice(rs), rng.choice(rs), rng.randint(-1, 2))
    k = rng.randrange(4)
    if k == 0: return ('not', gen(rng, depth - 1))
    if k == 1: return ('and', gen(rng, depth - 1), gen(rng, depth - 1))
    if k == 2: return ('or', gen(rng, depth - 1), gen(rng, depth - 1))
    return ('xor', gen(rng, depth - 1), gen(rng, depth - 1))

def toz(f, V, co, dval=None):
    # V maps names -> z3 exprs (reals vars, discrete either vars or values)
    t = f[0]
    ctx = co.ctx
    R = lambda c: z3.RealVal(c, ctx=ctx)
    if t == 'bvar': return V['a']
    if t == 'eqc': return V['x'] == f[2]
    if t == 'le': return V['x'] <= f[2]
    if t == 'lt': return V['x'] < V['x']
    if t == 'eeq': return V['e'] == co.enum_constructors['e'][f[2]]
    if t == 'rle': return V[f[1]] <= R(f[2])
    if t == 'rlin':
        lhs = V[f[1]] + R(f[3]) * V[f[2]]
        if f[5] == 'le': return lhs <= R(f[4])
        if f[5] == 'lt': return lhs < R(f[4])
        return lhs == R(f[4])
    if t == 'rlt': return V[f[1]] < V[f[2]]
    if t == 'rite': return z3.If(toz(f[1], V, co), V[f[2]], V[f[3]]) <= R(f[4])
    if t == 'rxint':
        if f[2] is None: return V[f[1]] <= R(f[3])
        return V[f[1]] == z3.ToReal(V['x']) + R(f[3])
    if t == 'rmul': return V[f[1]] * V[f[2]] <= R(f[3])
    if t == 'not': return z3.Not(toz(f[1], V, co))
    if t == 'and': return z3.And(toz(f[1], V, co), toz(f[2], V, co))
    if t == 'or': return z3.Or(toz(f[1], V, co), toz(f[2], V, co))
    if t == 'xor': return z3.Xor(toz(f[1], V, co), toz(f[2], V, co))
    raise ValueError(t)

def oracle(co, f1, f2, proj, names):
    ctx = co.ctx
    discs = [n for n in names if n in DDOM]
    reals = [n for n in names if n in REALS]
    pd = [n for n in proj if n in DDOM]
    pr = [n for n in proj if n in REALS]
    od = [n for n in discs if n not in pd]
    orr = [n for n in reals if n not in pr]
    rv = {n: co.port_vars[n][0] for n in reals}
    def val(n, v):
        if n == 'a': return z3.BoolVal(v, ctx=ctx)
        if n == 'x': return z3.IntVal(v, ctx=ctx)
        return co.enum_constructors['e'][v]
    dom_r = z3.And([co.domain_constraint_for_port(n) for n in reals] + [z3.BoolVal(True, ctx=ctx)])
    fresh = {n: z3.Real('__orc_' + n, ctx) for n in orr}
    for dp in itertools.product(*[DDOM[n] for n in pd]):
        gs = []
        for f in (f1, f2):
            disj = []
            for do in itertools.product(*[DDOM[n] for n in od]):
                V = dict(rv)
                for n, v in zip(pd, dp): V[n] = val(n, v)
                for n, v in zip(od, do): V[n] = val(n, v)
                body = z3.And(dom_r, toz(f, V, co))
                if orr:
                    body = z3.substitute(body, [(rv[n], fresh[n]) for n in orr])
                    g = z3.Goal(ctx=ctx); g.add(z3.Exists([fresh[n] for n in orr], body))
                    res = z3.Tactic('qe', ctx=ctx)(g)
                    body = z3.Or([z3.And(list(sg)) if len(sg) else z3.BoolVal(True, ctx=ctx) for sg in res] + [z3.BoolVal(False, ctx=ctx)])
                disj.append(body)
            gs.append(z3.Or(disj + [z3.BoolVal(False, ctx=ctx)]))
        s = z3.Solver(ctx=ctx)
        s.add(gs[0] != gs[1])
        r = s.check()
        if r == z3.unknown:
            return None
        if r == z3.sat:
            return False
    return True

def main(seed0, n, subset, nonlin=False, timeout=20000):
    global AVAIL, NONLIN
    NONLIN = nonlin
    names = subset
    AVAIL = set(names)
    specs = [sp for sp in SPECS if sp[0] in names]
    mism = errs = ok = unk = 0
    for i in range(n):
        co = make_co(specs)
        rng = random.Random(seed0 + i)
        import os; D = int(os.environ.get("DEPTH", "3")); f1 = gen(rng, D); f2 = gen(rng, D)
        if rng.random() < 0.4:
            f2 = ('or', f1, ('and', f2, ('not', f2)))
        if rng.random() < 0.2:
            f2 = ('and', f1, ('or', f2, ('not', f2)))
        proj = rng.sample(names, rng.randint(1, min(3, len(names))))
        try:
            truth = oracle(co, f1, f2, proj, names)
        except Exception as ex:
            print('ORACLE ERR', ex); continue
        if truth is None:
            unk += 1; continue
        dom = co.all_domain_constraints()
        V = {nm: co.port_vars[nm][0] for nm in names}
        for cap in (64, 0):
            co2 = make_co(specs)
            V2 = {nm: co2.port_vars[nm][0] for nm in names}
            p1 = z3.And(co2.all_domain_constraints(), toz(f1, V2, co2))
            p2 = z3.And(co2.all_domain_constraints(), toz(f2, V2, co2))
            t0 = time.time()
            try:
                got = projections_equal(co2, proj, p1, p2, max_qf_proj_enum=cap, timeout_ms=timeout)
            except TimeoutError as ex:
                errs += 1
                print('TIMEOUT seed', seed0 + i, 'cap', cap, round(time.time() - t0, 2), str(ex)[:100])
                continue
            except Exception as ex:
                errs += 1
                print('ERR seed', seed0 + i, cap, type(ex).__name__, str(ex)[:200])
                continue
            if got != truth:
                mism += 1
                print('MISMATCH seed', seed0 + i, 'cap', cap, 'proj', proj, 'truth', truth, 'got', got)
                print('  f1', f1); print('  f2', f2)
            else:
                ok += 1
    print('ok', ok, 'mismatch', mism, 'errors', errs, 'oracle-unknown', unk)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3].split(','), nonlin=(len(sys.argv) > 4 and sys.argv[4] == 'nl'))
