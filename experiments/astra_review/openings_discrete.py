"""Assumption-free check of Prop 1 openings: discretised F010 (full t grid, original weights), exact adaptive minimax
by the repo's generic() solver (F024, reviewed), with the first read forced to p. Discretisation may create extra
ties; the test is whether P = {K, K-2, ...} attains the minimum and how non-P openings compare."""
import sys, json, numpy as np
sys.path.insert(0, 'experiments')
from f024_saddle import generic
from f025_fakes import build_full
leaf_of = lambda C: (lambda m: int(C[m].max(axis=0).min(axis=1).max()) if m.any() else 0)
for n, K, g in [(4, 2, 8), (4, 3, 8), (5, 2, 8), (5, 3, 8), (5, 4, 8), (4, 2, 16), (5, 3, 12), (6, 4, 8)]:
    X, C = build_full(n, g); X = np.array(X, dtype=np.int64)
    A, M, N = generic(n, X, leaf_of(C), K); vals = []
    for p in range(n):
        worst = 0
        for v in range(g + 1):
            sel = X[:, p] == v
            if not sel.any(): continue
            Xs, Cs = X[sel], C[sel]
            a, _, _ = generic(n, Xs, leaf_of(Cs), K - 1) if K > 1 else (leaf_of(Cs)(np.ones(len(Xs), bool)), 0, 0)
            worst = max(worst, a)
        vals.append(int(worst))
    P = sorted(set(range(K, 0, -2))); opens = [p + 1 for p in range(n) if vals[p] == A]
    print(json.dumps(dict(n=n, K=K, g=g, A=int(A), forced=vals, openings=opens, P=P, P_attain=all(vals[p - 1] == A for p in P), extra_ties=[p for p in opens if p not in P])), flush=True)
