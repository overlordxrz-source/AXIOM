"""F1. Why the short lower bound of F010 works. Exact fractions.
Unread run {i+1..i+m} between known ends lo, hi costs c(i,m)(hi-lo) (paper's run formula; c = 2^-i U(m), or for any positive weights c = max_j 1/(1/T_j + 1/P_{j+1}); with a decoder that may randomise c = (sum of the run's weights)/4, derived by me).
P1 (duality at one list w): reads must hit every interval whose cost is >= D; for intervals the least number of points hitting all equals the most pairwise disjoint ones (Gallai), so OW_K(w) = max over K+1 disjoint intervals of their least cost. Forecast: holds on every random w (.98).
P2 (best list for given disjoint intervals): D = 1 / (largest sum of 1/c over a chain of intervals that do not touch). So max_w OW_K(w) = max over packings of that. For F010 the packing {1},...,{K},{K+1..n} gives 1/F = 2^K/U(n-K) + 2^(K+1) + 2^(K-1) + ... Forecast: equals F for all n <= 9 (.95), and no packing does better (.9).
P3 (is one list always enough?): a matching upper bound by recursion on the first read (values rescale, budget split between the two sides). For random other weights the two agree in under half of cases (.6): F010's equality would then be special.
P4 (deterministic reads, randomising decoder): same recursion and packing with c = weights/4 agree for all 2 <= K < n <= 7 (.7), value below F and above F/2."""
from fractions import Fraction as Q; from functools import lru_cache; import itertools, random, sys, time
out = []; say = lambda s: (out.append(s), print(s, flush=True)); rnd = random.Random(5)
def costs(lam, dec):
    n = len(lam); c = {}
    for i in range(n):
        for m in range(1, n - i + 1):
            L = lam[i:i + m]; W = sum(L); P = [sum(L[:j]) for j in range(m + 1)]; c[i, m] = W / 4 if dec else max(1 / (1 / (W - P[j]) + 1 / P[j + 1]) for j in range(m))
    return c
def packing(n, K, c):      # max over K+1 disjoint intervals of 1/longest chain; dynamic programme over (end of last interval, chain values)
    best = [Q(0), None]
    def go(pos, k, G, pic):  # G[v] = longest path value (in units 1/D) reaching boundary point v, for v = 0..pos ; points v are list positions, value w_v
        if k == 0:
            d = 1 / max(G); 
            if d > best[0]: best[:] = [d, pic]
            return
        for i in range(pos, n):
            for m in range(1, n - i - (k - 1) + 1):
                H = G + [max(G)] * 0; H = list(H)
                while len(H) <= i: H.append(H[-1])
                base = H[i]; end = i + m + 1
                while len(H) < end: H.append(H[-1])
                H = H[:end] + [max(H[end - 1], base + 1 / c[i, m])]
                if best[0] and H[-1] >= 1 / best[0]: continue
                go(i + m, k - 1, H, pic + [(i + 1, i + m)])
    go(0, K + 1, [Q(0)], []); return best
def recursion(n, K, c):
    @lru_cache(None)
    def g(i, m, k):        # best guaranteed value for the run i+1..i+m with unit gap and k reads
        if m <= k: return Q(0)
        if k == 0: return c[i, m]
        b = None
        for p in range(1, m + 1):
            opt = [(g(i, p - 1, a), g(i + p, m - p, k - 1 - a)) for a in range(k)]; cand = {Q(0), Q(1)} | {y / (x + y) for x, _ in opt for _, y in opt if x + y}
            v = max(min(max(z * x, (1 - z) * y) for x, y in opt) for z in cand); b = v if b is None else min(b, v)
        return b
    return g(0, n, K)
geo = lambda n: [Q(1, 2 ** (k + 1)) for k in range(1, n + 1)]; J = lambda k: 2 ** (k + 1) // 3 if k >= 0 else 0
def F(n, K): x = Q(1, 2 ** (n - K)); B = (1 - x) / (2 ** (K + 1) * (4 - 3 * x)); return 1 / (1 / B + 8 * J(K - 3))
def harm(n, K, dec): x = Q(1, 2 ** (n - K)); U = (1 - x) / 8 if dec else (1 - x) / (6 - 4 * x); return 1 / (2 ** K / U + sum((8 if dec else 4) * 2 ** k for k in range(K - 1, 0, -2)))   # chain: tail, then {K-1}, {K-3}, ... ; the first version had the wrong exponents (equal in 0 of 15)
part = sys.argv[1]
if part == '1':
    bad = tot = 0
    for _ in range(400):
        n = rnd.randint(3, 7); K = rnd.randint(1, n - 1); w = [Q(0)] + sorted(Q(rnd.randint(0, 24), 24) for _ in range(n)) + [Q(1)]; c = costs(geo(n) if rnd.random() < .5 else [Q(rnd.randint(1, 9)) for _ in range(n)], rnd.random() < .5); I = [(i, m, c[i, m] * (w[i + m + 1] - w[i])) for i in range(n) for m in range(1, n - i + 1)]
        ow = min(max((v for i, m, v in I if not any(i < s <= i + m for s in S)), default=Q(0)) for S in itertools.combinations(range(1, n + 1), K))
        def disj(D): e, k = 0, 0; H = sorted((i + m, i) for i, m, v in I if v >= D); return sum(1 for _ in greedy(H))
        def greedy(H):
            e = 0
            for b, a in H:
                if a >= e: e = b; yield 1
        pk = max((D for *_, D in I if disj(D) >= K + 1), default=Q(0)); tot += 1; bad += ow != pk
    say(f'P1 one list: least regret over read sets equals best packing of K+1 disjoint intervals in {tot - bad} of {tot} random lists and weights')
if part == '2':
    N = int(sys.argv[2]); t = ok = h = 0
    for n in range(3, N + 1):
        for K in range(2, n): b = packing(n, K, costs(geo(n), False)); t += 1; ok += b[0] == F(n, K); h += harm(n, K, False) == F(n, K); last = (n, K, b)
    say(f'P2 F010 weights, 2 <= K < n <= {N}: best packing over all lists equals F in {ok} of {t}; harmonic form equals F in {h} of {t}; example {last[0], last[1]}: {last[2][0]} with intervals {last[2][1]}')
if part == '3':
    for n, reps in ((3, 60), (4, 60), (5, 40)):
        eq = tot = 0; gap = []
        for _ in range(reps):
            lam = [Q(rnd.randint(1, 20)) for _ in range(n)]
            for K in range(1, n): c = costs(lam, False); lo, hi = packing(n, K, c)[0], recursion(n, K, c); assert lo <= hi; tot += 1; eq += lo == hi; gap.append(float(lo / hi))
        say(f'P3 random weights, n = {n}: packing equals recursion in {eq} of {tot}; smallest ratio {min(gap):.3f}')
    for q in (Q(1, 3), Q(1, 2), Q(2, 3), Q(3, 4), Q(1), Q(3, 2), Q(2)):
        r_ = [(n, K, packing(n, K, c)[0], recursion(n, K, c)) for n in range(3, 7) for c in [costs([q ** k for k in range(n)], False)] for K in range(1, n)]; say(f'   weights q^k, q = {q}: equal in {sum(a == b for *_, a, b in r_)} of {len(r_)} (n <= 6), smallest ratio {float(min(a / b for *_, a, b in r_)):.3f}')
if part == '4':
    r_ = [(n, K, packing(n, K, costs(geo(n), True))[0], recursion(n, K, costs(geo(n), True)), harm(n, K, True), F(n, K)) for n in range(3, 8) for K in range(2, n)]; say(f'P4 deterministic reads, randomising decoder: packing = recursion in {sum(a == b for _, _, a, b, _, _ in r_)} of {len(r_)}; harmonic form too in {sum(a == b == h for _, _, a, b, h, _ in r_)}; value / F from {float(min(b / f for *_, b, h, f in r_)):.3f} to {float(max(b / f for *_, b, h, f in r_)):.3f}'); say('   ' + ', '.join(f'({n},{K}) {b}' for n, K, a, b, h, f in r_[:6]) + ' | not equal: ' + str([(n, K, str(a), str(b)) for n, K, a, b, h, f in r_ if a != b][:6]))
    e = [recursion(n, K, costs(geo(n), False)) == F(n, K) for n in range(3, 8) for K in range(2, n)]; say(f'   control: the recursion gives the known F for deterministic decoders in {sum(e)} of {len(e)}')
open(f'results/F010_SHORT/f1_{part}.txt', 'w').write('\n'.join(out) + '\n')
