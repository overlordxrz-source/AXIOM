"""PRICERULE, exploratory: number of best ideas (tables up to order and flips of the things) by number of yes worlds, every renaming allowed, for several price rules.
Price of a way = sum over worlds of phi(questions asked there); 'worst' = most questions asked. n <= 4: all tables, by orbits."""
import itertools, sys; from functools import lru_cache; from fractions import Fraction as Q
RULES = {"average": lambda d: d, "square": lambda d: d * d, "2^d": lambda d: 2 ** d, "3^d": lambda d: 3 ** d, "root-like 1-2^-d": lambda d: 1 - Q(1, 2 ** d), "1-1.5^-d": lambda d: 1 - Q(2, 3) ** d, "any question (d>0)": lambda d: int(d > 0), "1.5^d": lambda d: Q(3, 2) ** d, "d+d^2/10": lambda d: d + Q(d * d, 10), "worst": None}
for n in (2, 3, 4):
    N = 1 << n; T = [[sum((((w >> o[i]) & 1) ^ ((f >> i) & 1)) << i for i in range(n)) for w in range(N)] for o in itertools.permutations(range(n)) for f in range(N)]
    seen, reps = bytearray(1 << N), []
    for t in range(1 << N):
        if not seen[t]:
            reps.append(t)
            for p in T: seen[sum((t >> p[w] & 1) << w for w in range(N))] = 1
    cube = {(fx, v): sum(1 << w for w in range(N) if w & fx == v) for fx in range(N) for v in range(N) if v & ~fx == 0}
    for name, phi in RULES.items():
        @lru_cache(None)
        def go(t, fx, v, d):
            c = cube[fx, v]; x = t & c
            if x == 0 or x == c: return d if phi is None else phi(d) * (N >> d)
            r = [(go(x, fx | 1 << i, v, d + 1), go(x, fx | 1 << i, v | 1 << i, d + 1)) for i in range(n) if not fx >> i & 1]; return min(max(a) if phi is None else a[0] + a[1] for a in r)
        by = {}
        for t in reps: by.setdefault(t.bit_count(), []).append(go(t, 0, 0, 0))
        print(n, f"{name:20}", " ".join(f"{m}:{c.count(min(c))}" for m, c in sorted(by.items()) if m <= N // 2), flush=True)
