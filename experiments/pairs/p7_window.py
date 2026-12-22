"""P7. Is the 'narrow window' in P4 real? P4 used ONE library of 40 stored problems, so its intervals did not cover the choice of library, and the arm I highlighted (conflict order, ties by general quality) was picked after seeing the scores.
Fresh: 24 libraries x 60 targets, 6 lists seen, one comparison fixed here: general quality alone minus (inversion, ties by general); intervals over libraries. Also trial+general minus the same arm, and the parameter match at 6 and 12.
Forecast: general minus inversion+general above 0 with its interval, all lists (.65); trial+general minus it above 0 (.65); parameter match better than it at 6 and at 12 (.8)."""
import numpy as np
src = open('experiments/pairs/p2_transfer.py').read(); i = src.index('import numpy'); j = src.index('n, g = 4, 4; w1 = 0'); exec(src[i:j]); r = np.random.default_rng(4242); n, g = 4, 4; nw = lambda: r.exponential(size=n) + .05
def mk(share, lam): G = grid(n, g); k = max(8, int(share * len(G))); return task(G[np.sort(r.choice(len(G), k, False))], g, lam)
R = {(k, m): [] for k in ('all', 'part') for m in (6, 12)}
for _ in range(24):
    LL = [nw() for _ in range(40)]; lib = [mk(r.uniform(.3, 1), l) for l in LL]; LT = [table(T, g)[0] for T in lib]; LP = [solve(T, g)[1:] for T in lib]; gen = np.array([np.mean([value(T, *p) / T[2].max() for k, T in enumerate(lib) if k != j]) for j, p in enumerate(LP)]); ln = np.array([l / l.sum() for l in LL]); acc = {k: [] for k in R}
    for z in range(60):
        lam = nw(); kind = ('all', 'part')[z % 2]; B = mk(1. if kind == 'all' else r.uniform(.4, .9), lam); opt = solve(B, g)[0]; ex = np.array([value(B, *p) - opt for p in LP]) / B[2].max(); best = lambda *K: ex[np.lexsort([np.round(a, 10) for a in K[::-1]])[0]]
        for m in (6, 12): k = r.choice(len(B[0]), min(m, len(B[0])), False); S = (B[0][k], B[1][k], B[2][np.ix_(k, k)]); Wt, rt = table(S, g); acc[kind, m].append([best(gen), best(np.array([value(S, *p) for p in LP]), gen), best(np.array([inversion(Wa, Wt, rt) for Wa in LT]), gen), best(abs(ln - lam / lam.sum()).sum(1))])
    for k in R: R[k].append(np.mean(acc[k], 0))
h = lambda v: f'{v.mean():+.4f} [{v.mean() - 2.07 * v.std(ddof=1) / 24 ** .5:+.4f}, {v.mean() + 2.07 * v.std(ddof=1) / 24 ** .5:+.4f}]'
for (k, m), a in R.items(): a = np.array(a); say(f'{k} lists, {m} seen: general {a[:, 0].mean():.3f} | trial+general {a[:, 1].mean():.3f} | inversion+general {a[:, 2].mean():.3f} | parameter match {a[:, 3].mean():.3f} || general - inversion+general {h(a[:, 0] - a[:, 2])} | trial+general - inversion+general {h(a[:, 1] - a[:, 2])} | parameter match - inversion+general {h(a[:, 3] - a[:, 2])}')
open('results/PAIRS/p7.txt', 'w').write('\n'.join(out) + '\n')
