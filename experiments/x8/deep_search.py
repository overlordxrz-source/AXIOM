"""Plain search WITHOUT the size-7 cap: are T5, T7, H3 (subset type) reachable by size order, at what cost, and does
5-instance acceptance hold up? H4 to size 8 (the known near-miss has size 8). Forecasts (before running): T7 found by
size 10 p=.95, within 200k evals p=.7; H3 found p=.95; H6 (NP-hard) accepts some wrong program on 5 validation
instances p=.5; T5 not found by size 11 p=.8; H4 accepts a wrong size-8 program on 5 instances p=.8.
Every accepted program is tested on 200 fresh instances (n = 5..12) against a proven optimum; search continues past
rejected acceptances, so 'false accepts' before the first survivor are counted."""
import sys, time, numpy as np
sys.path.insert(0, 'experiments/x8'); sys.path.insert(0, 'experiments/x8/heldout')
import dsl, engine, fast_enum
from train_families import FAMILIES
from heldout_families import HELDOUT
ALL = {**FAMILIES, **HELDOUT}
def opt(F, I): r = F.milp(I, 60); return round(r['obj']) if r['proven'] else None
def test(F, p, T):
    ok = 0
    for I, o in T:
        try: ok += F.cost(I, dsl.run(p, I)) <= o + 1e-6
        except Exception: pass
    return ok
for fid, S in (('T7', 10), ('H3', 10), ('H6', 10), ('T5', 11), ('H4', 8)):
    F = ALL[fid]; rng = np.random.default_rng(555); t0 = time.time()
    val = [F.gen(7, rng) for _ in range(5)]; vo = [opt(F, I) for I in val]; assert None not in vo
    T = []; hi = 8 if fid == 'H4' else 12
    while len(T) < (60 if fid == 'H4' else 200):
        I = F.gen(int(rng.integers(5, hi + 1)), rng); o = opt(F, I)
        if o is not None: T.append((I, o))
    ev = n = 0; false = []; good = None; lvl = {}
    for p in fast_enum.enumerate_programs(val[0], S):
        n += 1; ok, u, _ = engine.evaluate_candidate(p, F, val, vo, 0.0); ev += u; lvl[dsl.size(p)] = lvl.get(dsl.size(p), 0) + 1
        if ok:
            k = test(F, p, T)
            if k == len(T): good = (p, ev, n); break
            false.append((dsl.size(p), k, ev, str(p)))
    print(fid, 'size cap', S, '| programs tried', n, 'evals', ev, f'[{time.time()-t0:.0f}s] per size', lvl)
    print('   exact on all', len(T), 'test instances:', good and dict(prog=str(good[0]), size=dsl.size(good[0]), evals=good[1]))
    print('   accepted on 5 validation instances but wrong on test:', len(false), false[:4], flush=True)
