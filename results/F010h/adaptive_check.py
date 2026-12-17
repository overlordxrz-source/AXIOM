"""Author's separate check of the reviewer's adaptive reader (REVIEW_X3_X3b_F010R, 4b). Exact rationals, grid worlds.
Positive control: the fixed reader of the first K prices must reach U(n,K) on the same grid family."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement as cwr
lam = lambda i: Q(1, 2**(i+1))
def U(n, k): return Q(0) if k >= n else 1/(2**(k+2)+1/sum(lam(i) for i in range(k+1, n+1)))
def V(n, k): return 1/(3*Q(2)**(k+2)-8+1/sum(lam(i) for i in range(k+1, n+1)))
def worst(n, reader, G):
    """reader(a) -> tuple of (index, price) pairs; regret of the best slot for each message and t, worst case over worlds"""
    fib = {}
    for a in cwr([Q(g, G) for g in range(G+1)], n): fib.setdefault(reader(a), []).append(a)
    w = Q(0)
    for ws in fib.values():
        for h in range(2*G+1):
            t = Q(h, 2*G); best = None
            for j in range(n+1):
                c = max(sum(lam(i+1)*max(a[i]-t, 0) for i in range(j))+sum(lam(i+1)*max(t-a[i], 0) for i in range(j, n)) for a in ws)
                best = c if best is None else min(best, c)
            w = max(w, best)
    return w
def adaptive(n, K):
    W = sum(lam(i) for i in range(K+1, n+1)); c = 1+1/(2**(K+2)*W); v0 = 1/(1+2*c)
    def r(a):
        x = K-1 if a[K-1] >= v0 else K+1
        return tuple((i, a[i-1]) for i in (*range(1, K-1), K, x))
    return r, max((1-v0)*U(n, K), U(n, K+1))
if __name__ == '__main__':
    bad = 0
    for n, K, G in ((3, 2, 20), (4, 2, 12), (4, 3, 12), (5, 3, 8)):
        r, b = adaptive(n, K); fixed = lambda a: tuple((i+1, a[i]) for i in range(K))
        wa, wf = worst(n, r, G), worst(n, fixed, G); bad += wa > b or wf > U(n, K)
        print((n, K), 'adaptive worst on grid', wa, '<= bound', b, wa <= b, '| fixed worst on grid', wf, 'U', U(n, K))
    n_bad = sum(adaptive(n, k+1)[1] >= V(n, k) for k in range(1, 25) for n in range(k+2, k+26))
    print('violations', bad, '| pairs where k+1 adaptive reads fail to beat V(n,k), k<=24:', n_bad)
