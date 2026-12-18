"""F027: blind test of H-robust. Phase 'AMN': A, M, N for new gap-candidate cells (real problems only).
Phase 'shuffle': local-shuffle fakes at b=2 (20 seeds) for the gap cells.
Cells: G2 and G1 under new couplings at g=8 and g=6, plus F010 K=3 cells (4,3,8) full and (5,3,8) mid."""
import sys, json, itertools
import numpy as np
sys.path.insert(0, 'experiments')
from f024_saddle import generic
from f025_fakes import build_full
from f026_local import local_perm
import f021_f010_decomp as D
from f023_graphs import setup


def sp(name, coupling, g):
    E, P, Q = setup(name); ix = {e: i for i, e in enumerate(E)}
    W = np.array(list(itertools.product(range(g + 1), repeat=len(E))), dtype=np.int64)
    a1, a2, b1, b2 = (W[:, ix[k]] for k in ('a1', 'a2', 'b1', 'b2'))
    cond = {'CAP34': (4 * (a1 + a2) <= 3 * g) & (4 * (b1 + b2) <= 3 * g),
            'SUMA': (a1 + a2 == g),
            'BAL': (a1 + b1 == g),
            'TOT34': (4 * W.sum(1) <= 3 * g * len(E) // 2 * 2) & (W.sum(1) >= g * len(E) // 4)}[coupling]
    W = W[cond]; lens = W @ P.T; reg = lens - lens.min(axis=1, keepdims=True)
    return W, reg, (lambda R: (lambda mk: int(R[mk].max(axis=0).min()) if mk.any() else 0)), 2


def f010(n, K, g, grid):
    X, C = (build_full if grid == 'full' else D.build)(n, g)
    return np.array(X, dtype=np.int64), C, (lambda C: (lambda mk: int(C[mk].max(axis=0).min(axis=1).max()) if mk.any() else 0)), K


CELLS = [dict(domain='SP', graph=gname, coupling=c, g=g) for gname in ('G1', 'G2') for c in ('CAP34', 'SUMA', 'BAL', 'TOT34') for g in (6, 8)] + \
        [dict(domain='F010', n=4, K=3, g=8, grid='full'), dict(domain='F010', n=5, K=3, g=8, grid='mid')]


def load(c):
    return sp(c['graph'], c['coupling'], c['g']) if c['domain'] == 'SP' else f010(c['n'], c['K'], c['g'], c['grid'])


if __name__ == '__main__':
    phase = sys.argv[1]
    for c in CELLS:
        Xa, T, mk, K = load(c)
        if phase == 'AMN':
            a, M, N = generic(Xa.shape[1], Xa, mk(T), K); print(json.dumps(dict(c, A=a, M=M, N=N)), flush=True)
        else:
            sel = json.loads(sys.argv[2])
            if not any(all(c.get(k) == v for k, v in s.items()) for s in sel): continue
            for seed in range(20):
                perm = local_perm(Xa, 2, np.random.default_rng(seed))
                a, M, N = generic(Xa.shape[1], Xa, mk(T[perm]), K)
                print(json.dumps(dict(c, b=2, seed=seed, A=a, M=M, N=N)), flush=True)
