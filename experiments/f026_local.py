"""F026: local-shuffle fakes. Loss rows permuted only within blocks floor(x/b) (per coordinate). b=1 is real."""
import sys, json, itertools
import numpy as np
sys.path.insert(0, 'experiments')
from f024_saddle import generic
from f025_fakes import build_full
import f021_f010_decomp as D
from f023_graphs import setup


def cells():
    for grid, build, n in (('full', build_full, 4), ('mid', D.build, 4), ('full', build_full, 5)):
        X, C = build(n, 8)
        yield dict(domain='F010', grid=grid, n=n, K=2, g=8), np.array(X, dtype=np.int64), C, \
            (lambda C: (lambda mk: int(C[mk].max(axis=0).min(axis=1).max()) if mk.any() else 0))
    E, P, Q = setup('G2'); ix = {e: i for i, e in enumerate(E)}; g = 8
    for coupling in ('SUM', 'CAP'):
        W = np.array(list(itertools.product(range(g + 1), repeat=len(E))), dtype=np.int64)
        W = W[W.sum(1) == g * len(E) // 2] if coupling == 'SUM' else W[(W[:, ix['a1']] + W[:, ix['a2']] <= g) & (W[:, ix['b1']] + W[:, ix['b2']] <= g)]
        lens = W @ P.T; reg = lens - lens.min(axis=1, keepdims=True)
        yield dict(domain='SP', coupling=coupling, K=2, g=g), W, reg, (lambda R: (lambda mk: int(R[mk].max(axis=0).min()) if mk.any() else 0))


def local_perm(Xa, b, rng):
    blocks = {}
    for i, key in enumerate(map(tuple, Xa // b)): blocks.setdefault(key, []).append(i)
    perm = np.arange(len(Xa))
    for idx in blocks.values():
        perm[idx] = rng.permutation(idx)
    return perm


if __name__ == '__main__':
    for meta, Xa, T, mk in cells():
        for b in (1, 2, 3, 5, 9):
            for seed in range(20):
                perm = local_perm(Xa, b, np.random.default_rng(seed))
                a, M, N = generic(Xa.shape[1], Xa, mk(T[perm]), 2)
                print(json.dumps(dict(meta, b=b, seed=seed, A=a, M=M, N=N)), flush=True)
