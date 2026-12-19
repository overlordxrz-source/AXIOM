"""Prop 1 under other weights (discretised, full t grid, assumption-free generic minimax from F024).
(a) ratio 1/3 (lambda_i ∝ 3^-i, inside the decay condition): openings should be P = {K, K-2, ...}.
(b) equal weights at n=6, K=2 (outside it): the note says the openings are exactly {3, 4}. Also n=5, K=2 and n=6, K=3 as extra rows."""
import sys, json, numpy as np
sys.path.insert(0, 'experiments')
from itertools import combinations_with_replacement
from f024_saddle import generic
def build(n, g, w):
    X = [tuple(c) for c in combinations_with_replacement(range(g + 1), n)]
    C = np.zeros((len(X), 2 * g + 1, n + 1), dtype=np.int64)
    for ai, a in enumerate(X):
        for m in range(2 * g + 1):
            for j in range(n + 1):
                C[ai, m, j] = sum(w[i - 1] * (max(2 * a[i - 1] - m, 0) if i <= j else max(m - 2 * a[i - 1], 0)) for i in range(1, n + 1))
    return np.array(X, dtype=np.int64), C
leaf_of = lambda C: (lambda m: int(C[m].max(axis=0).min(axis=1).max()) if m.any() else 0)
def openings(n, K, g, w):
    X, C = build(n, g, w); A, M, N = generic(n, X, leaf_of(C), K); vals = []
    for p in range(n):
        worst = 0
        for v in range(g + 1):
            sel = X[:, p] == v
            if sel.any(): worst = max(worst, generic(n, X[sel], leaf_of(C[sel]), K - 1)[0])
        vals.append(int(worst))
    return int(A), vals, [p + 1 for p in range(n) if vals[p] == A]

cells = [('ratio1/3', n, K, 8, [3 ** (n - i) for i in range(1, n + 1)]) for n, K in [(4, 2), (4, 3), (5, 2), (5, 3), (5, 4), (6, 4), (6, 5)]]
cells += [('equal', n, K, g, [1] * n) for n, K, g in [(6, 2, 8), (6, 2, 12), (5, 2, 8), (6, 3, 8)]]
for name, n, K, g, w in (cells if __name__ == '__main__' else []):
    A, vals, op = openings(n, K, g, w); P = sorted(set(range(K, 0, -2)))
    print(json.dumps(dict(weights=name, n=n, K=K, g=g, A=A, forced=vals, openings=op, P=P, equals_P=op == P)), flush=True)
