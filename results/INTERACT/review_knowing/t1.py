import sys; sys.dont_write_bytecode = True
from own import *
# 1 ports counted by forbidden minors
for m in (2, 3, 4, 5):
    A = antichains(m); fb = forbidden(m); print(m, len(A), "patterns, without forbidden minor:", sum(bad_minor(a, m, fb) is None for a in A), flush=True)
# 2 Fano port and dual Fano port, facts a b c a' b' c' = 0..5
b = lambda *a: sum(1 << i for i in a); N = "abcABC"
fan = [b(0,3), b(1,4), b(2,5), b(0,1,2), b(0,4,5), b(3,1,5), b(3,4,2)]; dual = [b(0,1,2), b(0,4,5), b(3,1,5), b(3,4,2)]
for nm, M in (("Fano", fan), ("dual Fano", dual)):
    rows = [[K >> i & 1 for i in range(6)] + [1] for K in M]; h = price(rows, 6); F = up(M, 6)
    print(nm, "forbidden minor:", bad_minor(M, 6, forbidden(6)), "| max price on F", max(h[K] for K in F), "| prices outside", sorted((h[K], name(K, 6, N)) for K in range(64) if K not in F and h[K] is not None)[:8])
