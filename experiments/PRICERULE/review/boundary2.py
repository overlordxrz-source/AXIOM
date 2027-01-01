"""EXPLORATORY (reviewer), exact whole numbers. A: unequal things, and things whose yes and no cost differently, compared as IDEAS (tables up to turns). B: xor views only, n = 5, sampled questions, ALL views."""
import itertools, math, random, sys, time, numpy as np
from collections import Counter
from brute import cubes, turns, solve
from boundary import general, verdict
rng = random.Random(3); P = {"d": lambda d: d, "d^2": lambda d: d * d, "2^d": lambda d: 2 ** d, "late": lambda d: d + 1000 * (d > 4)}
for n in (3, 4) if len(sys.argv) < 2 else ():
    N = 1 << n; T = np.arange(1 << N, dtype=np.int64); A = (T[:, None] >> np.arange(N) & 1).astype(np.int8); m = A.sum(1); one = np.ones_like(A, dtype=np.int64); canon = T.copy()
    for p in turns(n): canon = np.minimum(canon, sum((T >> p[w] & 1) << w for w in range(N)))
    for kind in ("things unequal", "yes and no unequal"):
        C, I, many, show = Counter(), Counter(), 0, []
        for _ in range(20 if n == 3 else 4):
            c = [(rng.choice([1, 2, 3, 5]),) * 2 if kind == "things unequal" else (rng.choice([1, 2, 5]), rng.choice([1, 2, 5])) for _ in range(n)]
            R = [general(A, one, n, p, lambda s: sum(c[i][x] for i, x in enumerate(s) if x is not None)) for p in P.values()]
            for k in range(1, N):
                M = m == k; b = [r[M] == r[M].min() for r in R]; C[verdict(b)] += 1; ids = [set(canon[M][x].tolist()) for x in b]; v = "same idea(s)" if all(x == ids[0] for x in ids) else "share an idea" if set.intersection(*ids) else "DIFFERENT IDEAS"; I[v] += 1; many += len(ids[0]) > 1
                if v[0] == "D" and not show: show = [c, k, [sorted(x) for x in ids]]
        print(kind, f"n={n}", "tables:", dict(C), "| ideas:", dict(I), "| several ideas for the average:", many, "| first:", show, flush=True)
B = []                                                       # all unordered bases of F2^5 = all xor views up to turns
def grow(b, span, start):
    if len(b) == 5: B.append(b); return
    for x in range(start, 32):
        if x not in span: grow(b + [x], span | {y ^ x for y in span}, x + 1)
grow([], {0}, 1); B = np.array(B); W = np.zeros((len(B), 32), dtype=np.int64)
for w in range(32):
    for i in range(5):
        if w >> i & 1: W[:, w] ^= B[:, i]
print("xor views of 5 things up to turns:", len(B)); Q = {**P, "sqrt": math.sqrt, "50^d": lambda d: 50 ** d}; C, D, seen, ex = Counter(), Counter(), set(), []
t0 = time.time(); rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
for trial in range(220):
    if time.time() - t0 > 80: break
    terms = rng.sample([s for s in range(1, 32) if s.bit_count() > 1], rng.randint(1, 7)); f = np.array([sum(w & s == s for s in terms) & 1 for w in range(32)])
    if trial % 3 == 0: k = rng.randint(3, 16); f = np.zeros(32, int); f[rng.sample(range(32), k)] = 1
    tab = (f[W] << np.arange(32)).sum(1); r = {k: solve(tab, 5, p) for k, p in Q.items()}; key = (int(f.sum()), tuple(np.unique(r["2^d"], return_counts=True)[1]))
    if key in seen: continue
    seen.add(key); s = {k: x <= x.min() + 1e-9 * (1 + abs(x.min())) for k, x in r.items()}; v = verdict(list(s.values())); C[v] += 1; w = solve(tab, 5, None, True); D["average-best also best in the worst world" if (w[s["d"]] == w.min()).all() else "an average-best view is NOT best in the worst world"] += 1
    if v != "same": ex.append((v, int(f.sum()), "worlds " + str(np.flatnonzero(f).tolist()), {k: (int(x.sum()), float(r[k].min())) for k, x in s.items()}))
print("XOR VIEWS only, n=5: different kinds of question seen", len(seen), dict(C), dict(D)); [print("  ", *e) for e in ex[:12]]
