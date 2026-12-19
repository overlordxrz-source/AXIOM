"""Faster exact solver for the one-unread poset game (independent of W / vertex-cover formulas).
State = for each unread item its feasible interval [l, h] on the grid {0..g}; read values matter only through these
intervals (pairwise consistency with read items suffices for a monotone completion, by transitivity of the closure).
Leaf (one unread item i): lam_i * (h - l) / (2g). A committed batch Y is read first (non-adaptively), then adaptive."""
from fractions import Fraction as Q
from functools import lru_cache
def closure(n, rel):
    lt = [[False] * n for _ in range(n)]
    for a, b in rel: lt[a][b] = True
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if lt[i][k] and lt[k][j]: lt[i][j] = True
    return lt
def solve(n, rel, lam, g, Y=()):
    lt = closure(n, rel); Y = tuple(Y); lam = [Q(x) for x in lam]
    def read(state, i, v):
        out = []
        for j, l, h in state:
            if j == i: continue
            if lt[j][i]: h = min(h, v)
            if lt[i][j]: l = max(l, v)
            out.append((j, l, h))
        return tuple(out)
    @lru_cache(None)
    def V(state, pend):
        if len(state) == 1:
            j, l, h = state[0]; return lam[j] * Q(h - l, 2 * g)
        choices = pend[:1] if pend else tuple(j for j, _, _ in state)
        best = None
        for i in choices:
            l, h = next((l, h) for j, l, h in state if j == i)
            worst = max(V(read(state, i, v), pend[1:] if pend else ()) for v in range(l, h + 1))
            if best is None or worst < best: best = worst
        return best
    return V(tuple((j, 0, g) for j in range(n)), Y)
