"""Engine controls on TRAINING families: (a) plain enumeration (no library) finds an exact program for the
families whose reference size is small (T1, T2, T3, T4, T6) within size 6; (b) negative control: with tol=0 and a
corrupted optimum list (all optima lowered by 1), nothing is accepted."""
import sys, numpy as np, time
sys.path.insert(0, 'experiments/x8')
from train_families import FAMILIES
import engine
rng = np.random.default_rng(31)
for name in ('T1', 'T2', 'T3', 'T4', 'T6'):
    F = FAMILIES[name]; val = [F.gen(7, rng) for _ in range(5)]; opt = [F.milp(I, 60)['obj'] for I in val]
    t = time.perf_counter(); r = engine.discover(F, val, opt, max_size=6)
    print(name, 'found', r['found'], 'prog', r['prog'], 'evals', r['evals'], 'cands', r['candidates'], '%.1fs' % (time.perf_counter() - t), flush=True)
    neg = engine.discover(F, val, [o - 1 for o in opt], max_size=4)
    print(name, 'NEGATIVE (impossible optima): found', neg['found'], flush=True)
