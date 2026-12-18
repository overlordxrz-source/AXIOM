"""F024: one-input bound M = max_x min_S L(fibre_S(x)) versus adaptive A and fixed N, worst case, three families.
Usage: python f024_saddle.py B | F | S      (prints one JSON line per cell/instance)"""
import sys, json, random, itertools
from itertools import combinations, combinations_with_replacement
from functools import lru_cache
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, 'experiments')


def generic(n_coords, inputs, leaf_of_mask, K):
    """inputs: integer array (m, n_coords); leaf_of_mask(bool mask) -> int. Returns A, M, N."""
    m = len(inputs)
    keys = {}
    for S in combinations(range(n_coords), K):
        sub = inputs[:, list(S)]
        uniq, inv = np.unique(sub, axis=0, return_inverse=True)
        vals = np.array([leaf_of_mask(inv.reshape(-1) == u) for u in range(len(uniq))])
        keys[S] = vals[inv.reshape(-1)]            # loss of fixed set S on each input's fibre
    stack = np.stack(list(keys.values()))          # (sets, inputs)
    N = int(stack.max(axis=1).min()); M = int(stack.min(axis=0).max())

    memo = {}
    def A(mask_bytes, unread, k):
        key = (mask_bytes, unread, k)
        if key in memo: return memo[key]
        mask = np.frombuffer(mask_bytes, dtype=bool)
        best = leaf_of_mask(mask)
        if k > 0 and best > 0:
            for c in range(n_coords):
                if unread >> c & 1:
                    vals = np.unique(inputs[mask, c])
                    v = max(A((mask & (inputs[:, c] == x)).tobytes(), unread & ~(1 << c), k - 1) for x in vals)
                    best = min(best, v)
        memo[key] = best; return best
    a = A(np.ones(m, dtype=bool).tobytes(), (1 << n_coords) - 1, K)
    return a, M, N


def fam_B():
    from itertools import product
    C3 = [tuple(t) for t in product((0, 1), repeat=3)]
    def cells():
        for mask in range(1, 256):
            X = [C3[i] for i in range(8) if mask >> i & 1]
            for fm in range(2 ** len(X)):
                yield 3, X, [(fm >> j) & 1 for j in range(len(X))], 2, dict(n=3, mask=mask, fm=fm)
        rng = random.Random(20260218); C4 = [tuple(t) for t in product((0, 1), repeat=4)]
        for i in range(2000):
            mask = rng.randrange(1, 1 << 16); X = [C4[j] for j in range(16) if mask >> j & 1]
            f = [rng.randrange(2) for _ in X]
            for K in (2, 3):
                yield 4, X, f, K, dict(n=4, i=i, mask=mask, K=K)
    for n, X, f, K, meta in cells():
        Xa = np.array(X, dtype=np.int64); fa = np.array(f)
        leaf = lambda mk: 0 if len(set(fa[mk].tolist())) <= 1 else 1
        a, M, N = generic(n, Xa, leaf, K)
        meta.update(fam='B', K=K, A=a, M=M, N=N); yield meta


def fam_F():
    import f021_f010_decomp as D

    def build_full(n, g):   # same as f021_fullt_check.build_full (that file runs on import, so not imported)
        X = [tuple(c) for c in combinations_with_replacement(range(g + 1), n)]
        C = np.zeros((len(X), 2 * g + 1, n + 1), dtype=np.int64)
        for ai, a in enumerate(X):
            for m in range(2 * g + 1):
                for j in range(n + 1):
                    C[ai, m, j] = sum(2 ** (n - i) * (max(2 * a[i - 1] - m, 0) if i <= j else max(m - 2 * a[i - 1], 0)) for i in range(1, n + 1))
        return X, C
    builds = {'mid': D.build, 'full': build_full}
    for grid, build in builds.items():
        for n, K, g in [(3, 2, 4), (3, 2, 8), (4, 2, 4), (4, 2, 8), (4, 3, 4), (4, 3, 8), (5, 2, 4), (5, 3, 4), (5, 2, 8), (5, 3, 8)]:
            X, C = build(n, g); Xa = np.array(X, dtype=np.int64)
            leaf = lambda mk, C=C: int(C[mk].max(axis=0).min(axis=1).max()) if mk.any() else 0
            a, M, N = generic(n, Xa, leaf, K)
            yield dict(fam='F', grid=grid, n=n, K=K, g=g, A=a, M=M, N=N)


def fam_S():
    from f023_graphs import GRAPHS, setup
    for name in ('G1', 'G2'):
        E, P, Q = setup(name)
        for coupling in ('BOX', 'ORD', 'SUM'):
            for g in (2, 4, 8):
                W = np.array(list(itertools.product(range(g + 1), repeat=len(E))), dtype=np.int64)
                if coupling == 'ORD':
                    for route in GRAPHS[name][1][:2]:
                        for x, y in zip(route, route[1:]): W = W[W[:, E.index(x)] <= W[:, E.index(y)]]
                elif coupling == 'SUM':
                    W = W[W.sum(1) == g * len(E) // 2]
                lens = W @ P.T; reg = lens - lens.min(axis=1, keepdims=True)
                leaf = lambda mk, reg=reg: int(reg[mk].max(axis=0).min()) if mk.any() else 0
                a, M, N = generic(len(E), W, leaf, 2)
                yield dict(fam='S', graph=name, coupling=coupling, g=g, A=a, M=M, N=N)


if __name__ == '__main__':
    for r in {'B': fam_B, 'F': fam_F, 'S': fam_S}[sys.argv[1]]():
        print(json.dumps(r), flush=True)
