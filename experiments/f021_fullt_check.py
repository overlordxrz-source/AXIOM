"""F021 check after REVIEW_F021 (item 4): same model but t ranges over grid points AND midpoints, m/(2g), m=0..2g."""
import sys, numpy as np
sys.path.insert(0, 'experiments')
import f021_f010_decomp as M
from itertools import combinations_with_replacement


def build_full(n, g):
    X = [tuple(c) for c in combinations_with_replacement(range(g + 1), n)]
    C = np.zeros((len(X), 2 * g + 1, n + 1), dtype=np.int64)
    for ai, a in enumerate(X):
        for m in range(2 * g + 1):
            for j in range(n + 1):
                C[ai, m, j] = sum(2 ** (n - i) * (max(2 * a[i - 1] - m, 0) if i <= j else max(m - 2 * a[i - 1], 0)) for i in range(1, n + 1))
    return X, C


M.build = build_full
for c in [(3, 2, 4), (4, 3, 4), (4, 2, 4), (3, 2, 8), (4, 2, 8), (4, 3, 8)]:
    r = M.solver(*c)
    print(c, 'A', r['A'], 'N', r['N'], 'opt', r['opt_all'], 'none=N', r['opt_none'] == r['N'], 'rem_share', r['remainder_share'], flush=True)
