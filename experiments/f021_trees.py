"""F021 check (advisor-requested): print the optimal adaptive first two levels for a cell, and for the second read,
whether the skipped candidate x1 is exactly determined. Usage: python f021_trees.py n K g"""
import sys
sys.path.insert(0, 'experiments')
import f021_f010_decomp as M
from functools import lru_cache
n, K, g = map(int, sys.argv[1:4])
X, C = M.build(n, g)
@lru_cache(maxsize=None)
def L(S): return int(C[list(S)].max(axis=0).min(axis=1).max())
def split(S, k):
    o = {}
    for i in S: o.setdefault(X[i][k], []).append(i)
    return {v: tuple(s) for v, s in o.items()}
@lru_cache(maxsize=None)
def A(S, unread, kl):
    b = L(S)
    if kl == 0 or b == 0: return b
    return min([b] + [max(A(c, unread & ~(1 << k), kl - 1) for c in split(S, k).values()) for k in range(n) if unread >> k & 1])
full = tuple(range(len(X))); U = (1 << n) - 1
root = min(range(n), key=lambda k: max(A(c, U & ~(1 << k), K - 1) for c in split(full, k).values()))
print(f'cell {n,K,g}: A={A(full,U,K)} first read x{root+1}')
for v, S in sorted(split(full, root).items()):
    un = U & ~(1 << root)
    opts = {k: max(A(c, un & ~(1 << k), K - 2) for c in split(S, k).values()) for k in range(n) if un >> k & 1}
    best = min(opts.values()); chosen = [f'x{k+1}' for k, w in opts.items() if w == best]
    x1det = len({X[i][0] for i in S}) == 1
    print(f'  x{root+1}={v}/{g}: optimal next {chosen} (worst {best}); x1 range on branch {sorted({X[i][0] for i in S})[0]}..{sorted({X[i][0] for i in S})[-1]}; x1 determined: {x1det}')
