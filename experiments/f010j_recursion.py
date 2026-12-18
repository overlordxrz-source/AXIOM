"""F010j: the read-a2-first recursion. R(n,K) = min_c max(c/8, A(n-2,K-1)/4, (1-c) A(n-2,K-2)/4), with A(m,0) = U(m,0)
(no reads), A(m,m) = 0, A(m,1) = U(m,1), A = B for K = 2, 3 (reviewed theorem), and for K >= 4 the best of B and R.
Exact rationals. python -m experiments.f010j_recursion OUT"""
import json, sys
from fractions import Fraction as Q
from functools import lru_cache
from experiments.f010_adaptive import B, U


@lru_cache(None)
def best(n, K):  # best known upper bound on A(n,K)
    if K >= n: return Q(0)
    if K == 0: return U(n, 0) if n > 0 else Q(0)
    if K == 1: return U(n, 1)
    b = B(n, K)[0]
    if K <= 3: return b
    r = rec(n, K)
    return min(b, r) if r is not None else b


def rec(n, K):
    if n < 3 or K < 2: return None
    x, y = best(n - 2, K - 1) / 4, best(n - 2, K - 2) / 4   # skip-a1 tail, read-a1 tail
    c = 8 * y / (1 + 8 * y)                                   # balance c/8 = (1 - c) y
    return max(c / 8, x)


if __name__ == '__main__':
    assert U(2, 1) == Q(1, 16) and B(5, 4)[0] == Q(1, 160)
    assert rec(5, 4) == Q(1, 168)
    out = open(sys.argv[1], 'x')
    for n in range(4, 11):
        for K in range(4, n):
            r = rec(n, K); b = B(n, K)[0]
            print(json.dumps(dict(n=n, K=K, B=str(b), rec=str(r), best=str(best(n, K)), improves=r < b, ratio=float(r / b))), file=out)
