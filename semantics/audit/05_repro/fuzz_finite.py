import itertools, random, sys, time
import z3
from common import *
from fable_harness.kernel.roles import projections_equal

SPECS = [
    ('a', BoolSort(kind='bool')),
    ('b', BoolSort(kind='bool')),
    ('x', IntRangeSort(kind='int_range', lo=0, hi=3)),
    ('y', IntRangeSort(kind='int_range', lo=-1, hi=2)),
    ('e', EnumSort(kind='enum', symbols=['r', 'g', 'bl'])),
    ('s', FiniteSetSort(kind='finite_set', universe_size=3)),
]
DOM = {'a': [False, True], 'b': [False, True], 'x': [0,1,2,3], 'y': [-1,0,1,2], 'e': ['r','g','bl'], 's': list(range(8))}
INTS = ['x', 'y']

AVAIL = None
def gen(rng, depth):
    if depth <= 0 or rng.random() < 0.3:
        while True:
            k = rng.randrange(8)
            need = {0: 'a', 1: 'x', 2: 'x', 3: 'y', 4: 'x', 5: 'e', 6: 's', 7: 'y'}[k]
            if need in AVAIL: break
        if k == 0: return ('bvar', rng.choice([n for n in ['a', 'b'] if n in AVAIL]))
        if k == 1: return ('eqc', rng.choice([n for n in INTS if n in AVAIL]), rng.randint(-1, 3))
        if k == 2: return ('le', rng.choice([n for n in INTS if n in AVAIL]), rng.randint(-1, 3))
        if k == 3: return ('sumeq', 'x', 'y', rng.randint(-1, 5))
        if k == 4: return ('mod', rng.choice([n for n in INTS if n in AVAIL]), rng.choice([2, 3, -2]), rng.randint(0, 2))
        if k == 5: return ('eeq', 'e', rng.choice(['r', 'g', 'bl']))
        if k == 6: return ('bit', 's', rng.randrange(3))
        return ('lt', 'x', 'y')
    k = rng.randrange(5)
    if k == 0: return ('not', gen(rng, depth - 1))
    if k == 1: return ('and', gen(rng, depth - 1), gen(rng, depth - 1))
    if k == 2: return ('or', gen(rng, depth - 1), gen(rng, depth - 1))
    if k == 3: return ('xor', gen(rng, depth - 1), gen(rng, depth - 1))
    return ('iteq', gen(rng, depth - 1), 'x', rng.choice([n for n in INTS if n in AVAIL]), rng.randint(-1, 3))

def ev(f, asg):
    t = f[0]
    if t == 'bvar': return asg[f[1]]
    if t == 'eqc': return asg[f[1]] == f[2]
    if t == 'le': return asg[f[1]] <= f[2]
    if t == 'sumeq': return asg[f[1]] + asg[f[2]] == f[3]
    if t == 'mod': return asg[f[1]] % abs(f[2]) == f[3]
    if t == 'eeq': return asg[f[1]] == f[2]
    if t == 'bit': return bool((asg[f[1]] >> f[2]) & 1)
    if t == 'lt': return asg[f[1]] < asg[f[2]]
    if t == 'not': return not ev(f[1], asg)
    if t == 'and': return ev(f[1], asg) and ev(f[2], asg)
    if t == 'or': return ev(f[1], asg) or ev(f[2], asg)
    if t == 'xor': return ev(f[1], asg) != ev(f[2], asg)
    if t == 'iteq': return (asg[f[2]] if ev(f[1], asg) else asg[f[3]]) == f[4]
    raise ValueError(t)

def toz(f, co):
    V = lambda n: co.port_vars[n][0]
    ctx = co.ctx
    t = f[0]
    if t == 'bvar': return V(f[1])
    if t == 'eqc': return V(f[1]) == f[2]
    if t == 'le': return V(f[1]) <= f[2]
    if t == 'sumeq': return V(f[1]) + V(f[2]) == f[3]
    if t == 'mod': return V(f[1]) % f[2] == f[3]
    if t == 'eeq': return V(f[1]) == co.enum_constructors[f[1]][f[2]]
    if t == 'bit': return z3.Extract(f[2], f[2], V(f[1])) == z3.BitVecVal(1, 1, ctx=ctx)
    if t == 'lt': return V(f[1]) < V(f[2])
    if t == 'not': return z3.Not(toz(f[1], co))
    if t == 'and': return z3.And(toz(f[1], co), toz(f[2], co))
    if t == 'or': return z3.Or(toz(f[1], co), toz(f[2], co))
    if t == 'xor': return z3.Xor(toz(f[1], co), toz(f[2], co))
    if t == 'iteq': return z3.If(toz(f[1], co), V(f[2]), V(f[3])) == f[4]
    raise ValueError(t)

def main(seed0, n, subset_names=None):
    global AVAIL
    names = [p for p, _ in SPECS] if subset_names is None else subset_names
    AVAIL = set(names)
    specs = [sp for sp in SPECS if sp[0] in names]
    co = make_co(specs)
    allasg = [dict(zip(names, vals)) for vals in itertools.product(*[DOM[nm] for nm in names])]
    dom = co.all_domain_constraints()
    mism = 0; errs = 0; ok = 0
    for i in range(n):
        rng = random.Random(seed0 + i)
        f1 = gen(rng, 3); f2 = gen(rng, 3)
        if rng.random() < 0.4:
            f2 = ('or', f1, ('and', f2, ('not', f2)))  # equal-by-construction variant
        proj = rng.sample(names, rng.randint(1, min(3, len(names))))
        def projset(f):
            return {tuple(asg[p] for p in proj) for asg in allasg if ev(f, asg)}
        truth = projset(f1) == projset(f2)
        for cap in (64, 2, 0):
            try:
                got = projections_equal(co, proj, z3.And(dom, toz(f1, co)), z3.And(dom, toz(f2, co)), max_qf_proj_enum=cap, timeout_ms=20000)
            except Exception as ex:
                errs += 1
                print('ERR', i, cap, type(ex).__name__, str(ex)[:120])
                continue
            if got != truth:
                mism += 1
                print('MISMATCH seed', seed0 + i, 'cap', cap, 'proj', proj, 'truth', truth, 'got', got)
                print('  f1', f1); print('  f2', f2)
            else:
                ok += 1
    print('ok', ok, 'mismatch', mism, 'errors', errs)

if __name__ == '__main__':
    sub = sys.argv[3].split(',') if len(sys.argv) > 3 else None
    main(int(sys.argv[1]), int(sys.argv[2]), sub)
