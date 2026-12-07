import sys, collections
import fable_harness.kernel.roles as R
cnt = collections.Counter()
def wrap(name):
    orig = getattr(R, name)
    def w(*a, **k):
        cnt[name] += 1
        r = orig(*a, **k)
        cnt[f'{name}->{r if isinstance(r, (bool, type(None))) else type(r).__name__}'] += 1
        return r
    setattr(R, name, w)
for n in ['_mixed_real_discrete_projections_equal', '_pure_discrete_proj_eq', '_real_check_equiv', '_nlqsat_sat', '_real_is_sat', '_split_mixed_formula']:
    wrap(n)
import fuzz_mixed
fuzz_mixed.projections_equal = R.projections_equal
fuzz_mixed.main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3].split(','), nonlin=(len(sys.argv) > 4))
for k, v in sorted(cnt.items()): print(k, v)
