"""F2. Where packing (one list) and recursion disagree, which is off? Exact play on a grid of prices: the adversary may only use g+1 price levels for values that are read, so this is a true LOWER bound on the best adaptive regret; the recursion is a true upper bound; packing is a lower bound from one list.
Forecast: in at least one case the grid value exceeds packing strictly (.75): then one list is not always enough and F010's equality is a fact about its weights."""
import sys, itertools; from functools import lru_cache; from fractions import Fraction as Q
src = open('experiments/f010_short/f1_principle.py').read(); exec(src[src.index('from fractions'):src.index('part = sys.argv[1]')])
def play(n, K, c, g):
    C = {k: float(v) for k, v in c.items()}
    @lru_cache(None)
    def v(st, k):   # st: known levels, None = unread, with ends 0 and g
        idx = [0] + [i + 1 for i, x in enumerate(st) if x is not None] + [n + 1]; val = [0] + [x for x in st if x is not None] + [g]
        runs = [(a, b, x, y) for a, b, x, y in zip(idx, idx[1:], val, val[1:]) if b - a > 1]; now = max((C[a, b - a - 1] * (y - x) / g for a, b, x, y in runs), default=0.)
        if k == 0 or now == 0: return now
        best = now
        for a, b, x, y in runs:
            if x == y: continue
            for p in range(a + 1, b):
                w = 0.
                for z in range(x, y + 1):
                    w = max(w, v(st[:p - 1] + (z,) + st[p:], k - 1))
                    if w >= best: break
                best = min(best, w)
        return best
    return v((None,) * n, K)
cases = [(4, K, q) for q in (Q(3, 4), Q(1), Q(4, 5)) for K in (1, 2, 3)]
for n, K, q in cases:
    c = costs([q ** k for k in range(n)], False); lo, hi = packing(n, K, c)[0], recursion(n, K, c)
    if lo != hi: gs = [play(n, K, c, g) for g in (12, 20)]; say(f'n={n}, K={K}, q={q}: one list {float(lo):.5f}, grid play {gs[0]:.5f} (12 levels), {gs[1]:.5f} (20), recursion {float(hi):.5f}')
c = costs(geo(4), False); say(f'control, F010 weights n=4 K=2: F {float(F(4, 2)):.5f}, grid play {play(4, 2, c, 12):.5f}, {play(4, 2, c, 20):.5f}, {play(4, 2, c, 26):.5f}')
open('results/F010_SHORT/f2.txt', 'w').write('\n'.join(out) + '\n')
