"""F022 zoom test (preregistration F022.md). K = 2 only. For a cell (n, 2, g) and query grid ('mid' or 'full'):
optimal first read, A, N, and the branch threshold theta = largest v/g such that, on the branch x2 = v/g, a non-x1
second read is strictly better than reading x1, for every value 0..v. Usage: python f022_zoom.py n g grid"""
import sys, json, time
from fractions import Fraction as Fr
from itertools import combinations_with_replacement, combinations
import numpy as np


def build(n, g, grid):
    X = np.array(list(combinations_with_replacement(range(g + 1), n)), dtype=np.int64)
    ms = np.arange(g) * 2 + 1 if grid == 'mid' else np.arange(2 * g + 1)   # 2*g*t
    w = 2 ** (n - np.arange(1, n + 1))                                    # 2^(n-i), i 1-based
    d = 2 * X[:, None, :] - ms[None, :, None]                              # (inputs, t, i)
    pos, neg = np.maximum(d, 0) * w, np.maximum(-d, 0) * w
    C = np.stack([pos[:, :, :j].sum(-1) + neg[:, :, j:].sum(-1) for j in range(n + 1)], axis=-1)
    return X, C


def run(n, g, grid):
    X, C = build(n, g, grid)
    scale = 2 ** (n + 1) * 2 * g
    L = lambda idx: int(C[idx].max(axis=0).min(axis=1).max()) if len(idx) else 0

    def after(idx, k):  # best worst-case loss after one more read k
        return max(L(idx[X[idx, k] == v]) for v in np.unique(X[idx, k]))

    allidx = np.arange(len(X))
    roots = {}
    branches = {}
    for r in range(n):
        worst = 0; br = {}
        for v in range(g + 1):
            idx = allidx[X[:, r] == v]
            if len(idx) == 0:
                continue
            opts = {k: after(idx, k) for k in range(n) if k != r}
            br[v] = opts; worst = max(worst, min(opts.values()))
        roots[r] = worst; branches[r] = br
    A = min(roots.values()); first = [r for r in roots if roots[r] == A]
    N = min(max(L(allidx[(X[:, list(S)] == key).all(1)]) for key in {tuple(x) for x in X[:, list(S)]}) for S in combinations(range(n), 2))
    br = branches[1]
    theta = None; ties = []; pattern = []
    for v in sorted(br):
        o = br[v]; best_other = min(val for k, val in o.items() if k != 0)
        s = 'skip' if best_other < o[0] else ('tie' if best_other == o[0] else 'read_x1')
        pattern.append(s)
    for v, s in enumerate(pattern):
        if s == 'skip':
            theta = Fr(v, g)
        else:
            break
    return dict(n=n, K=2, g=g, grid=grid, inputs=len(X), A=str(Fr(A, scale)), N=str(Fr(N, scale)), A_f=A / scale, N_f=N / scale,
                first_read=[f'x{r+1}' for r in first], theta=str(theta) if theta is not None else None,
                theta_f=float(theta) if theta is not None else None, pattern_x2_branch=''.join({'skip': 'S', 'tie': 'T', 'read_x1': 'r'}[p] for p in pattern))


if __name__ == '__main__':
    n, g = int(sys.argv[1]), int(sys.argv[2]); grid = sys.argv[3]
    t = time.time(); r = run(n, g, grid); r['secs'] = round(time.time() - t, 1)
    print(json.dumps(r), flush=True)
