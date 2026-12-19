"""Positive control: natural MILP optimum == brute force optimum for every training family at small n."""
import sys, itertools, numpy as np
sys.path.insert(0, 'experiments/x8')
from train_families import FAMILIES
rng = np.random.default_rng(11); bad = 0; tot = 0
for name, F in FAMILIES.items():
    for rep in range(5):
        n = 6; I = F.gen(n, rng)
        if F.sol_type == 'perm': cands = [list(q) for q in itertools.permutations(range(n))]
        elif F.sol_type == 'subset': cands = [list(q) for q in itertools.product([0, 1], repeat=n)]
        else:
            cands = []
            for lab in itertools.product(range(I['m']), repeat=n):
                qs = [[j for j in range(n) if lab[j] == i] for i in range(I['m'])]
                for perms in itertools.product(*[itertools.permutations(q) for q in qs]): cands.append([list(x) for x in perms])
        bf = min(F.cost(I, s) for s in cands); r = F.milp(I, 30); tot += 1
        ok = r['proven'] and abs(r['obj'] - bf) < 1e-6; bad += not ok
        if not ok: print('MISMATCH', name, rep, bf, r)
    print(name, 'ok so far, bad =', bad, flush=True)
print('TOTAL', tot, 'mismatches', bad)
