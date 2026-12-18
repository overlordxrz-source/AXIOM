"""F021: the F020 decomposition on a discretised F010 (preregistration F021.md).
Inputs: nondecreasing a in {0..g}^n (value A_i/g). Queries t_m = (2m+1)/(2g), m < g. Integer cost scaled by
2^(n+1)*2g:  C(a,j,m) = sum_{i<=j} 2^(n-i) pos(2a_i-2m-1) + sum_{i>j} 2^(n-i) pos(2m+1-2a_i)   (i is 1-based).
Leaf loss L(S) = max_m min_j max_{a in S} C. Worst case over leaves. Exact (integers).
Usage: python f021_f010_decomp.py n K g"""
import sys, json, time
from itertools import combinations_with_replacement, combinations, permutations
from functools import lru_cache
from fractions import Fraction as Fr
import numpy as np


def build(n, g):
    X = [tuple(c) for c in combinations_with_replacement(range(g + 1), n)]
    C = np.zeros((len(X), g, n + 1), dtype=np.int64)
    for ai, a in enumerate(X):
        for m in range(g):
            for j in range(n + 1):
                s = 0
                for i in range(1, n + 1):
                    d = 2 * a[i - 1] - 2 * m - 1
                    s += 2 ** (n - i) * (max(d, 0) if i <= j else max(-d, 0))
                C[ai, m, j] = s
    return X, C


def solver(n, K, g):
    X, C = build(n, g)
    scale = 2 ** (n + 1) * 2 * g

    @lru_cache(maxsize=None)
    def L(S):
        return int(C[list(S)].max(axis=0).min(axis=1).max())

    def split(S, k):
        out = {}
        for i in S:
            out.setdefault(X[i][k], []).append(i)
        return [tuple(v) for v in out.values()]

    @lru_cache(maxsize=None)
    def kind(S, k):
        if len({X[i][k] for i in S}) == 1:
            return 'a'
        fib = {}
        for i in S:
            fib.setdefault(X[i][:k] + X[i][k + 1:], []).append(i)
        big = [tuple(v) for v in fib.values() if len(v) >= 2]
        if not big:
            return 'a2'
        if all(L(F) == 0 for F in big):
            return 'b'
        return None

    @lru_cache(maxsize=None)
    def A(S, unread, k_left):
        best = L(S)
        if k_left == 0 or best == 0:
            return best
        for k in range(n):
            if unread >> k & 1:
                best = min(best, max(A(c, unread & ~(1 << k), k_left - 1) for c in split(S, k)))
        return best

    def opt(pi, rule):
        @lru_cache(maxsize=None)
        def V(S, unread, k_left):
            best = L(S)
            if k_left == 0 or best == 0:
                return best
            for k in pi:
                if not unread >> k & 1:
                    continue
                best = min(best, max(V(c, unread & ~(1 << k), k_left - 1) for c in split(S, k)))
                if kind(S, k) not in rule:
                    break
            return best
        return V

    full = tuple(range(len(X)))
    a = A(full, (1 << n) - 1, K)
    N = min(max(L(tuple(i for i in full if tuple(X[i][k] for k in S) == key))
                for key in {tuple(X[i][k] for k in S) for i in full}) for S in combinations(range(n), K))
    o_all = min(opt(pi, {'a', 'a2', 'b'})(full, (1 << n) - 1, K) for pi in permutations(range(n)))
    o_none = min(opt(pi, set())(full, (1 << n) - 1, K) for pi in permutations(range(n)))  # control: equals N
    kinds = {'a': 0, 'a2': 0, 'b': 0, None: 0}
    # census of skip types over all histories reachable by reading up to K coordinates
    seen = set()

    def census(S, unread, k_left):
        if (S, unread) in seen:
            return
        seen.add((S, unread))
        for k in range(n):
            if unread >> k & 1:
                kinds[kind(S, k)] += 1
                if k_left > 0:
                    for c in split(S, k):
                        census(c, unread & ~(1 << k), k_left - 1)
    census(full, (1 << n) - 1, K)
    return dict(n=n, K=K, g=g, inputs=len(X), A=str(Fr(a, scale)), N=str(Fr(N, scale)), opt_all=str(Fr(o_all, scale)),
                opt_none=str(Fr(o_none, scale)), A_f=a / scale, N_f=N / scale, opt_f=o_all / scale,
                gap=str(Fr(N - a, scale)), remainder_share=(o_all - a) / (N - a) if N > a else None,
                skip_census={str(k): v for k, v in kinds.items()})


if __name__ == '__main__':
    n, K, g = map(int, sys.argv[1:4])
    t = time.time(); r = solver(n, K, g); r['secs'] = round(time.time() - t, 1)
    print(json.dumps(r), flush=True)
