"""F010 adaptive reader on grids: exact minimax value A_G(n,K), reviewer's reader and the fixed reader on the same grid. python -m experiments.f010_adaptive OUT"""
import json, sys
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement as cwr
lam = lambda i: Q(1, 2**(i+1))                                   # i is 1-based

def U(n, k): return Q(0) if k >= n else 1/(2**(k+2)+1/sum(lam(i) for i in range(k+1, n+1)))
def B(n, K):
    W = sum(lam(i) for i in range(K+1, n+1)); c = 1+1/(2**(K+2)*W); v0 = 1/(1+2*c); return max((1-v0)*U(n, K), U(n, K+1)), v0

def game(n, K, G):
    worlds = list(cwr(range(G+1), n)); ts = [Q(h, 2*G) for h in range(2*G+1)]
    cost = {}
    def regret(ws):                                              # worst over t of best slot's worst cost over the fibre
        ws = tuple(ws); w = Q(0)
        for t in ts:
            best = None
            for j in range(n+1):
                c = max(sum(lam(i+1)*max(Q(a[i], G)-t, 0) for i in range(j))+sum(lam(i+1)*max(t-Q(a[i], G), 0) for i in range(j, n)) for a in ws)
                best = c if best is None or c < best else best
            w = max(w, best)
        return w
    @lru_cache(None)
    def val(known, left):                                        # known: tuple of (index, grid value), sorted
        ws = [a for a in worlds if all(a[i] == v for i, v in known)]
        if left == 0 or len(ws) == 1: return regret(ws)
        read = {i for i, _ in known}; best = None
        for i in range(n):
            if i in read: continue
            w = max(val(tuple(sorted(known+((i, v),))), left-1) for v in sorted({a[i] for a in ws}))
            best = w if best is None or w < best else best
        return best
    def run_reader(choose):                                      # choose(known) -> next index
        def go(known, left):
            ws = [a for a in worlds if all(a[i] == v for i, v in known)]
            if left == 0 or len(ws) == 1: return regret(ws)
            i = choose(known); return max(go(tuple(sorted(known+((i, v),))), left-1) for v in sorted({a[i] for a in ws}))
        return go((), K)
    fixed = run_reader(lambda known: len(known))                 # read a_1, ..., a_K
    b, v0 = B(n, K)
    def reviewer(known):                                         # a_1..a_{K-2}, then a_K, then a_{K-1} if a_K >= v0 else a_{K+1}  (0-based indices below)
        r = len(known)
        if r < K-2: return r
        if r == K-2: return K-1
        aK = dict(known)[K-1]; return K-2 if Q(aK, G) >= v0 else K
    rev = run_reader(reviewer) if K >= 2 and K < n else None
    return dict(n=n, K=K, G=G, A_G=str(val((), K)), A_G_float=float(val((), K)), reviewer=None if rev is None else float(rev), fixed=float(fixed), B=float(b), U=float(U(n, K)))

if __name__ == '__main__':
    out = []
    for n, K, Gs in ((3, 1, (6, 12, 24)), (4, 1, (6, 10)), (3, 2, (6, 12, 24)), (4, 2, (6, 10, 14)), (4, 3, (6, 10, 14))):
        for G in Gs: r = game(n, K, G); out.append(r); print(json.dumps(r), flush=True)
    json.dump(out, open(sys.argv[1], 'x'), indent=1)
