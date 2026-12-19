# Check ALTERNATIVES programs vs proven F.milp (n = 6,7,8 x 5 seeds, same seeds as check_reference), and that
# the T5 alternative uses only MINIMAL_SET primitives.
import numpy as np, dsl
from train_families import FAMILIES
def ops_of(p, out=None):
    out = set() if out is None else out
    if dsl._is_lit(p) or p[0] in ('attr',): return out
    if p[0] == 'lib': return ops_of(p[1], out)
    out.add(p[0]); [ops_of(a, out) for a in p[1:]]; return out
for key, p in dsl.ALTERNATIVES.items():
    fid = key[:2]; F = FAMILIES[fid]; ok = 0; tot = 0
    for n in (6, 7, 8):
        for sd in range(5):
            I = F.gen(n, np.random.default_rng(1000 * n + sd)); r = F.milp(I, 60)
            tot += 1; ok += bool(r['proven'] and abs(F.cost(I, dsl.run(p, I)) - r['obj']) <= dsl.TOL)
    print(key, 'size', dsl.size(p), 'matched', ok, '/', tot, 'ops', sorted(ops_of(p)), 'within MINIMAL_SET:', ops_of(p) <= set(dsl.MINIMAL_SET))
for fid, p in dsl.REFERENCE.items():
    print('REFERENCE', fid, 'ops', sorted(ops_of(p)), 'within MINIMAL_SET:', ops_of(p) <= set(dsl.MINIMAL_SET))
