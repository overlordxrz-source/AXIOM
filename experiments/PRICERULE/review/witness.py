"""EXPLORATORY (reviewer): one question on 5 things where, with xor views only, the best view for d^2 and for sqrt(d) are different; second code (plain recursion over depth profiles) on the two views."""
import math, numpy as np
from functools import lru_cache
from brute import solve
Y = [1, 4, 6, 10, 13, 14, 15, 17, 18, 19, 21]; B = []
def grow(b, sp, st):
    if len(b) == 5: B.append(b); return
    for x in range(st, 32):
        if x not in sp: grow(b + [x], sp | {y ^ x for y in sp}, x + 1)
grow([], {0}, 1); f = np.isin(np.arange(32), Y); W = np.zeros((len(B), 32), dtype=np.int64)
for w in range(32):
    for i in range(5):
        if w >> i & 1: W[:, w] ^= np.array(B)[:, i]
tab = (f[W].astype(np.int64) << np.arange(32)).sum(1); sq, rt, av = solve(tab, 5, lambda d: d * d), solve(tab, 5, math.sqrt), solve(tab, 5, lambda d: d)
i, j = int(np.argmin(sq)), int(np.argmin(rt)); print("views best for both:", int(((sq == sq.min()) & (rt <= rt.min() + 1e-9)).sum()), "| least average", av.min())
def profiles(t):                                             # every possible (worlds with 0..5 questions) of a way, for one table
    @lru_cache(None)
    def go(fx, v, d):
        c = [w for w in range(32) if w & fx == v]; k = {t >> w & 1 for w in c}
        if len(k) == 1: return frozenset([tuple(len(c) * (e == d) for e in range(6))])
        return frozenset(tuple(x + y for x, y in zip(a, b)) for i in range(5) if not fx >> i & 1 for a in go(fx | 1 << i, v, d + 1) for b in go(fx | 1 << i, v | 1 << i, d + 1))
    return go(0, 0, 0)
for name, k in (("d^2", i), ("sqrt", j)):
    p = profiles(int(tab[k])); q = {n: min(p, key=lambda a: sum(x * g(d) for d, x in enumerate(a))) for n, g in (("d", lambda d: d), ("d^2", lambda d: d * d), ("sqrt", math.sqrt))}
    print("view best for", name, "xors", B[k], {n: (a, round(sum(x * g(d) for d, x in enumerate(a)), 4)) for (n, a), g in zip(q.items(), (lambda d: d, lambda d: d * d, math.sqrt))})
