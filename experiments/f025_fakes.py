"""F025: real cells vs fakes with per-input loss profiles permuted among inputs (observation structure kept).
Usage: python f025_fakes.py   (prints one JSON line per real cell and per fake)"""
import sys, json, itertools
import numpy as np
sys.path.insert(0, 'experiments')
from f024_saddle import generic
import f021_f010_decomp as D
from itertools import combinations_with_replacement
from f023_graphs import setup


def build_full(n, g):
    X = [tuple(c) for c in combinations_with_replacement(range(g + 1), n)]
    C = np.zeros((len(X), 2 * g + 1, n + 1), dtype=np.int64)
    for ai, a in enumerate(X):
        for m in range(2 * g + 1):
            for j in range(n + 1):
                C[ai, m, j] = sum(2 ** (n - i) * (max(2 * a[i - 1] - m, 0) if i <= j else max(m - 2 * a[i - 1], 0)) for i in range(1, n + 1))
    return X, C


def f010_cells():
    for grid, build in (('mid', D.build), ('full', build_full)):
        for n, K, g in [(4, 2, 8), (5, 2, 8), (4, 3, 8), (5, 3, 8)]:
            X, C = build(n, g)
            yield dict(domain='F010', grid=grid, n=n, K=K, g=g), np.array(X, dtype=np.int64), C, K, \
                (lambda C: (lambda mk: int(C[mk].max(axis=0).min(axis=1).max()) if mk.any() else 0))


def sp_cells():
    E, P, Q = setup('G2'); ix = {e: i for i, e in enumerate(E)}
    for coupling in ('CAP', 'SUM'):
        for g in (4, 8):
            W = np.array(list(itertools.product(range(g + 1), repeat=len(E))), dtype=np.int64)
            if coupling == 'CAP': W = W[(W[:, ix['a1']] + W[:, ix['a2']] <= g) & (W[:, ix['b1']] + W[:, ix['b2']] <= g)]
            else: W = W[W.sum(1) == g * len(E) // 2]
            lens = W @ P.T; reg = lens - lens.min(axis=1, keepdims=True)
            yield dict(domain='SP', coupling=coupling, g=g), W, reg, 2, \
                (lambda R: (lambda mk: int(R[mk].max(axis=0).min()) if mk.any() else 0))


def rho(A, M, N):
    return (N - A) / (N - M) if N > M else None


if __name__ == '__main__':
    for gen in (f010_cells, sp_cells):
        for meta, Xa, T, K, mk_leaf in gen():
            a, M, N = generic(Xa.shape[1], Xa, mk_leaf(T), K)
            print(json.dumps(dict(meta, kind='real', A=a, M=M, N=N, rho=rho(a, M, N))), flush=True)
            for seed in range(20):
                perm = np.random.default_rng(seed).permutation(len(Xa))
                a, M, N = generic(Xa.shape[1], Xa, mk_leaf(T[perm]), K)
                print(json.dumps(dict(meta, kind='fake', seed=seed, A=a, M=M, N=N, rho=rho(a, M, N))), flush=True)
