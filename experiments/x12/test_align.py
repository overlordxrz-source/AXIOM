"""Check of the test side on TRAINING kinds only, no trained network: the oracle must reach ~100 in the lopsided world and the ceiling in the symmetric one."""
import sys, time, numpy as np; sys.path.insert(0, 'experiments/x12'); from evaluate import *
ids = E.rules(90, E.blind().RULES)[0][:10]; K = list(KINDS)
import torch
for w in ('asym', 'sym'):
    rng = np.random.default_rng(5); pop = Pop(w, rng); bank = Bank([KINDS[k] for k in K], w, rng, per=24); torch.manual_seed(0); rd = {'untrained': Reader(E.Phi().eval(), w, rng)}; t = time.time(); T = [task(KINDS[k], w, rng, pop, ids, rd, bank) for k in K[::2]]; print(w, 's per task', round((time.time() - t) / len(T), 2))
    for k in KS: print(k, {n: round(np.mean([q[n, k][0] for q in T]), 1) for n, kk in T[0] if kk == k})
    print('match', {n: round(np.mean([q[n, 0][1] for q in T]), 1) for n, kk in T[0] if kk == 0})
