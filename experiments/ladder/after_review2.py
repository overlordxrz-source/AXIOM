"""Own check of the new theory figures in REVIEW_LIMIT_AND_RANDOM.md (24 December 2026)."""
import numpy as np
r = np.random.default_rng(8)
print('1. No newcomer can be much faster than the simple one. N ways with V candidates each; until the first find all replies are "wrong", so the tries are a fixed plan, and each planned try is right with prior probability 1/(N V).')
def first(N, V, B, plan, lives=20000):
    q = B / V; way = r.integers(N, size=lives)
    if plan == 'one way per problem, in turn': return np.mean((r.geometric(q, lives) - 1) * N + way + 1)
    return np.mean(r.geometric(B / (N * V), lives))          # tries spread evenly over all ways
for N, V, B in ((90, 720, 72), (90, 720, 360), (1024, 100, 50)): q = B / V; print(f'   N={N} q={q:.1f}: lower limit N/(2q) = {N / (2 * q):.0f} problems; one way per problem, in turn {first(N, V, B, "one way per problem, in turn"):.0f}; spread evenly {first(N, V, B, "even"):.0f}')
print('2. Length not known. Rounds with limits 1, 2, 3, ... (round b costs 2^b problems) against drawing a way with probability 2^-length on each problem. Way of 6 bits:')
for q in (.1, .4, .6, .9): b = np.minimum(r.geometric(q, 10 ** 6), 900); m = np.mean(2. ** (6 + np.minimum(b, 60))); print(f'   q={q}: rounds, mean of 10^6 lives {m:.3g} (finite only if q > 1/2) | drawing: exact mean 2^6/q = {64 / q:.0f}')
print('3. S7, the wrong wording. Four equally likely cases, tries of two stores (signal 0: (10, inf), (10.1, 10); signal 1: (inf, 10), (10, 10.1)).')
inf = float('inf'); C = {0: [(10, inf), (10.1, 10)], 1: [(inf, 10), (10, 10.1)]}; cost = lambda cs, w: np.mean([np.log2(min(a / w, b / (1 - w))) for a, b in cs]); W = np.linspace(.001, .999, 999)
best = {f: min(W, key=lambda w: cost(C[f], w)) for f in C}; blind = min(cost(C[0] + C[1], w) for w in W); told = np.mean([cost(C[f], best[f]) for f in C]); fast = {f: [int(a > b) for a, b in C[f]] for f in C}; ends = {f: [int(a / best[f] > b / (1 - best[f])) for a, b in C[f]] for f in C}
print(f'   store that is faster, by signal {fast}: the signal says nothing about it. Store that ends the search under the best shares, by signal {ends}: 1 bit. Saved {blind - told:.2f} doublings. So the bound holds with the second meaning, not with the first.')
print('4. The control of observed.py with longer lives: a newcomer that lacks the right way; problems until its lead deficit passes the limit, misses only')
F, V = 90, 720
for B, n in ((72, 12000), (360, 3000)):
    when, tried = [], 0
    for _ in range(40):
        true = r.integers(F); p = np.full(F, 1 / F); p[true] = 0; p /= p.sum(); g = 0.; w = n
        for k in range(n):
            o = np.lexsort((r.random(F), -p)); left, t = B, np.zeros(F)
            for f in o:
                t[f] = min(left, V); left -= t[f]
                if left <= 0: break
            tried += t[true] > 0; like = 1 - t / V; g += np.log2(1 / (p @ like)); p *= like; p /= p.sum()
            if g > np.log2(F): w = k; break
        when.append(w)
    print(f'   {B} tries per problem: passed in {sum(x < n for x in when)} of 40 lives, median problem {np.median(when):.0f}, right way ever tried: {tried}')
s = lambda e, se: 6202 * (se * 3.24 / e) ** 2
print(f'5. Outline: problems for 90% power, strict measure (error .23): lead .29: {s(.29, .23):.0f}, .45: {s(.45, .23):.0f}; files if the error shrinks with files (317 for 6,202): {317 * s(.29, .23) / 6202:.0f} and {317 * s(.45, .23) / 6202:.0f}')
