"""Positive control: S-train recognises an exact rule for each training family (validation n=7, 5 instances)."""
import sys, numpy as np
sys.path.insert(0, 'experiments/x8')
from train_families import FAMILIES
from specialists import recognise
rng = np.random.default_rng(21)
for name, F in FAMILIES.items():
    val = [F.gen(7, rng) for _ in range(5)]; opt = [F.milp(I, 60)['obj'] for I in val]
    c, t, e = recognise(F, val, opt); print(name, 'accepted', c, 'tries', t, 'execs', e, flush=True)
