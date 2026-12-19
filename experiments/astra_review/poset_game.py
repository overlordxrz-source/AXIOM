"""My own exact solver for the one-unread game on a poset (independent of Astra's checker and formulas).
Labels on grid {0..g}/g, monotone in the order. Reader reads n-1 items adaptively (optionally a committed batch Y
first). Adversary reveals values consistent with a monotone completion. Leaf: the single missing item i costs
lam_i * (h - l) / 2 (midpoint estimate), l = max read predecessor label (0 if none), h = min read successor (1 if none).
Also computes Astra's formula quantities (W, W_Y, minimum vertex covers) separately, for comparison only."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
import sys

def closure(n, rel):
    lt = [[False] * n for _ in range(n)]
    for a, b in rel: lt[a][b] = True
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if lt[i][k] and lt[k][j]: lt[i][j] = True
    return lt

def solve(n, rel, lam, g, Y=()):
    lt = closure(n, rel); Y = tuple(Y)
    def consistent(assign, item, v):
        for u, w in assign:
            if lt[u][item] and w > v: return False
            if lt[item][u] and w < v: return False
        return True
    def leaf(assign):
        read = dict(assign); miss = [i for i in range(n) if i not in read][0]
        l = max([read[u] for u in range(n) if lt[u][miss]], default=0)
        h = min([read[u] for u in range(n) if lt[miss][u]], default=g)
        return Q(lam[miss]) * Q(h - l, g) / 2
    @lru_cache(None)
    def V(assign):
        read = {u for u, _ in assign}
        if len(read) == n - 1: return leaf(assign)
        pend = [y for y in Y if y not in read]
        choices = pend[:1] if pend else [i for i in range(n) if i not in read]
        best = None
        for i in choices:
            worst = max(V(tuple(sorted(assign + ((i, v),)))) for v in range(g + 1) if consistent(assign, i, v))
            if best is None or worst < best: best = worst
        return best
    return V(())

def forced_first(n, rel, lam, g, p):
    return solve(n, rel, lam, g, Y=(p,))

def astra_W(n, rel, lam, Y=()):
    lt = closure(n, rel); b = [Q(2) / Q(l) for l in lam]
    prec2 = [[any(lt[i][z] and lt[z][j] for z in range(n)) for j in range(n)] for i in range(n)]
    best = Q(0)
    for r in range(1, n + 1):
        for S in combinations([v for v in range(n) if v not in Y], r):
            if all(prec2[a][c] or prec2[c][a] for a, c in combinations(S, 2)):
                best = max(best, sum(b[v] for v in S))
    return best
