"""F028 POST HOC (not preregistered): what do certified transferred trees look like, and does a 'regular tree'
null (one switch point in the branch map, passed through the same map class) certify as often as real sources?"""
import sys, json, itertools
import numpy as np
sys.path.insert(0, 'experiments')
from f028_transfer import CELLS, table, M_and_witness, optimal_tree, tree_value, G
data = {}
for name in ('S_F', 'S_C', 'S_S', 'T1', 'T2', 'T3'):
    X, leaf = CELLS[name](); L, cnt = table(X, leaf); M, lb, wc = M_and_witness(X, L, cnt)
    data[name] = (X, L, M, optimal_tree(L))
for s in ('S_F', 'S_C', 'S_S'):
    print(s, 'optimal tree: first read', data[s][3][1], 'branch', data[s][3][2])
def orbit_rate(src_tree, ns, t):
    X, L, M, _ = data[t]; nt = X.shape[1]; i0s, brs = src_tree; c = 0; k = 0
    for sig in itertools.permutations(range(nt), ns):
        for flip in (0, 1):
            br = [sig[brs[(G - w) if flip else w]] for w in range(G + 1)]
            c += tree_value(L, sig[i0s], br)[0] == M; k += 1
    return c, k
rng = np.random.default_rng(7)
for t in ('T1', 'T2', 'T3'):
    for shape in ('switch', 'uniform'):
        tot = 0; n_ok = 0; K = 0
        for _ in range(100):
            ns = 4 if t == 'T3' and rng.random() < .5 else 5
            i0 = int(rng.integers(ns)); others = [j for j in range(ns) if j != i0]
            if shape == 'switch':
                a, b = rng.choice(others, 2, replace=False); cut = int(rng.integers(1, G + 1)); br = [int(a) if w < cut else int(b) for w in range(G + 1)]
            else:
                br = [int(rng.choice(others)) for _ in range(G + 1)]
            c, k = orbit_rate((i0, br), ns, t); tot += c; K += k; n_ok += c > 0
        print(json.dumps(dict(target=t, null=shape, source_trees=100, certified_rate=round(tot / K, 4), trees_with_any=n_ok)))
X, L, M, _ = data['T2']
print('T2 certified optimal trees (first read, branch) among all single-switch trees:')
sols = set()
for i0 in range(5):
    for a in range(5):
        for b in range(5):
            if i0 in (a, b): continue
            for cut in range(G + 2):
                br = [a if w < cut else b for w in range(G + 1)]
                if tree_value(L, i0, br)[0] == M: sols.add((i0, tuple(br)))
print(len(sols), sorted(sols)[:6])
