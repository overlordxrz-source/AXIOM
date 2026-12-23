"""R4. (a) one read, many prices: does the value tend to 1/24? (b) check of the strictness proof: mixing a little of R' into the best reader R lowers the regret, exact play over a price grid plus the critical prices.
Forecast: (a) limit 1/24 = .041667 within 1e-5 at n = 13 (.75), single threshold 1/2 enough for large n (.5); (b) regret below A* in all cases (.9). 
First run: for K = 1 my R' read position 2 and used the symmetric slot for position 1; the regret ROSE (1.020, 1.007, 1.003). The proof had the same gap: reading price 2 does not reveal price 1. Repaired: R' assumes price 1 = 0. The old R' stays as control for K = 1. For K > 1 the control 'last K positions' may help or hurt; it is shown for information."""
import sys; src = open('experiments/f010_random/r3_general.py').read(); exec(src[src.index('import sys'):src.index("if part == 'a'")].replace('part = sys.argv[1]', "part = 'x'"))
for n in (4, 7, 10, 13):
    f = sets(n, 1, [.5], 1)[0]; g = sets(n, 1, [.42, .44, .46, .48, .5, .52, .54, .56, .58], 1)[0]; say(f'n={n}, one read: threshold 1/2 alone {f:.7f}, nine thresholds {g:.7f}, 1/24 = {1 / 24:.7f}, value / (1 - 2^-(n-1)) = {g / (1 - 2. ** -(n - 1)):.7f}, 1/24 - value times 2^n = {(1 / 24 - g) * 2 ** n:.4f}')
def Hs(n, K): return 0. if K >= n else Ustar(n) if K == 0 else Astar(n, K)
def best(a, K, lo=0., known=()):   # R: which positions it reads on list a (deterministic, adaptive), prices scaled to [lo, 1]
    n = len(a); s = 1 - lo
    if K == 0 or n == 0 or s <= 0: return set()
    if K >= n: return set(range(n))
    if K % 2: return {0} | {i + 1 for i in best(a[1:], K - 1, a[0])}
    y = Hs(n - 2, K - 2) / 4; c = y / (Ustar(1) + y); v = (a[1] - lo) / s
    return {1} | ({i + 2 for i in best(a[2:], K - 1, a[1])} if v < c else {0} | {i + 2 for i in best(a[2:], K - 2, a[1])})
def alt(a, K, lo=0.):   # R'
    if K == 1: return {1}
    if K % 2: return {0} | {i + 1 for i in alt(a[1:], K - 1, a[0])}
    return {0} | {i + 2 for i in best(a[2:], K - 1, a[1])}   # as if position 2 stood at its critical value; its true value is NOT seen
def exp_cost(L, a, S, t, believed):   # expected cost when the decoder uses 'believed' values at S and the mixed slot inside the run containing t
    n = len(a); kn = [(-1, 0.)] + [(i, believed[i]) for i in sorted(S)] + [(n, 1.)]
    for (l, x), (r, y) in zip(kn, kn[1:]):
        if x < t <= y or (r == n and t > x):
            if r == l + 1 or y <= x: return cost(L, a, t, l + 1)
            th = (t - x) / (y - x); Pp = [0.]; 
            for i in range(l + 1, r): Pp.append(Pp[-1] + L[i])
            X = Pp[-1] * th; j = max(k for k in range(len(Pp)) if Pp[k] <= X + 1e-15); j = min(j, len(Pp) - 2); q = (X - Pp[j]) / (Pp[j + 1] - Pp[j]); return (1 - q) * cost(L, a, t, l + 1 + j) + q * cost(L, a, t, l + 2 + j)
    return cost(L, a, t, 0)
def crit(n, K, lo=0.):  # critical second price for even K
    y = Hs(n - 2, K - 2) / 4; return lo + (1 - lo) * y / (Ustar(1) + y)
import bisect
for n, K in ((2, 1), (3, 1), (4, 1), (3, 2), (4, 2), (5, 2), (4, 3), (5, 3)):
    L = Lm(n); odd = K % 2; c = crit(n, K) if not odd else crit(n - 1, K - 1) if K > 1 else 0.; rng = np.random.default_rng(0); eps = .02
    pts = sorted({0., 1., c, c * .5, c * .97, min(1, c * 1.03 + .01), .25, .5, .75}); lists = list(itertools.combinations_with_replacement(pts, n)); base = mix = bad = 0.
    for a in lists:
        S = best(a, K); 
        if K == 1: S2, b2 = set(range(n)), (0.,) + (a[1],) * (n - 1)   # reads position 2 only; ASSUMES price 1 is 0 and the rest equal price 2
        elif not odd: S2 = {0, 1} | {i + 2 for i in best(a[2:], K - 1, c)}; b2 = (a[0], c) + a[2:]
        else: cc = a[0] + (1 - a[0]) * c; S2 = {0, 1, 2} | {i + 3 for i in best(a[3:], K - 2, cc)}; b2 = (a[0], a[1], cc) + a[3:]
        assert len(S) <= K and (K == 1 or len(S2) - 1 <= K); S3 = {1} if K == 1 else set(range(n - K, n))
        ts = sorted({(x + y) / 2 for x, y in itertools.combinations((0.,) + a + (1.,), 2)} | {.01, .3, .6, .99}); 
        for t in ts: r = exp_cost(L, a, S, t, a); q = exp_cost(L, a, S2, t, b2); z = exp_cost(L, a, S3, t, a); base = max(base, r); mix = max(mix, (1 - eps) * r + eps * q); bad = max(bad, (1 - eps) * r + eps * z)
    say(f'n={n}, K={K}: best deterministic reader on {len(lists)} lists {base / Astar(n, K):.5f} of A*, with 2% of R\' {mix / Astar(n, K):.5f}, with 2% of a reader that assumes nothing ({'position 2' if K == 1 else 'last K positions'}) {bad / Astar(n, K):.5f}')
open('results/F010_RANDOM/r4.txt', 'w').write('\n'.join(out) + '\n')
