"""DO NOT READ BEFORE X14 IS SCORED.  Are the 24 readings just a linear image of a few fixed functions of x?
Usage: rank_check.py seed_base.  Per family, 10 instances, 4000 uniform items, channels standardised:
 rank  = number of singular values above 1e-8 of the largest;  r99.9 = directions needed for 99.9% of the variance."""
import sys
import numpy as np
import blind
for k, mk in blind.FAMILIES.items():
    R, P = [], []
    for i in range(10):
        g = np.random.default_rng(int(sys.argv[1]) + i)
        A = mk(g)(g.uniform(.05, .95, (4000, 3))); s = np.linalg.svd((A - A.mean(0)) / A.std(0), compute_uv=False)
        R.append(int((s > 1e-8 * s[0]).sum())); P.append(int((np.cumsum(s ** 2) / (s ** 2).sum() < .999).sum()) + 1)
    print(f"{k:14s} rank min {min(R)} max {max(R)} | r99.9 min {min(P)} max {max(P)}")
