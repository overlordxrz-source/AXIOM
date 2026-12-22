"""T3. Among strategies that are EQUALLY good on the present problem, can the later-useful one be picked? Plan and forecasts: research/ideas/WHICH_OPTIMA_TRANSFER.md, section 3 (stamped before this was written).
Problems: four prices, four levels, two reads, a random 60 to 100% of the 35 lists, integer position weights (so that exact ties exist). 324 strategies. Score: loss above the best possible, in units of the largest conflict, averaged over 60 later problems.
Sources: at least 8 tied best strategies. Intervals: 95% over 200 sources."""
import numpy as np, sys
src = open('experiments/pairs/p6_certificate.py').read(); a = src.index('import numpy'); b = src.index("for n, g in ((3, 3)"); exec(src[a:b]); r = np.random.default_rng(31415); n, g = 4, 4; POL = policies(n, g); G = grid(n, g); E = 1e-12
_, ROWS = table(task(G, g, np.ones(n)), g); PP = (ROWS[:, None] // (g + 1) ** np.arange(n)) % (g + 1); SV = np.stack([survive(PP, g, p) for p in POL]).astype(float)
def problem(lam):
    k = r.integers(21, 36); W = table(task(G[np.sort(r.choice(35, k, False))], g, np.asarray(lam, float)), g)[0][ROWS]; L = SV * W; return W, L.max(1), L
TILT = np.array([1., .35, -.35, -1.]); lamb = lambda tilt: np.maximum(1, np.round(np.exp(.7 + tilt + .35 * r.normal(size=n))))
def exc(L, W): return (L - L.min()) / W.max()
worlds = dict(a='changed versions of the present problem', b='fresh problems, stable tilt', c='fresh problems, stable tilt, track record of shuffled strategies', d='fresh problems, tilt reversed after the experience')
past = [problem(lamb(TILT)) for _ in range(120)]; PE = np.stack([exc(L, W) for W, L, _ in past]); res = {w: [] for w in worlds}; ties = []
later = {t: np.stack([exc(L, W) for W, L, _ in (problem(lamb(s * TILT)) for _ in range(400))]) for t, s in (('b', 1), ('d', -1))}; ES = (1, 3, 10, 30, 100)
while len(res['a']) < 200:
    lam = lamb(TILT); W, L, LL = problem(lam)
    O = np.flatnonzero(L <= L.min() + E)
    if L.min() < E or len(O) < 8 or len(O) > 300: continue
    ties.append(len(O)); S = np.sort(np.round(LL[O], 9), 1)[:, ::-1]; slack = O[np.lexsort(S.T[::-1])[0]]; mean = O[np.argmin(LL[O].sum(1) + 1e-9 * r.random(len(O)))]; order = np.lexsort(S.T[::-1]); rank = np.empty(len(O)); rank[order] = np.arange(len(O)); perm = r.permutation(324)
    near = np.stack([exc(l, w) for w, l, _ in (problem(lam * np.exp(r.uniform(-1, 1, n) * np.log(1.5))) for _ in range(60))]); 
    for w in worlds:
        F = (near if w == 'a' else later['b' if w == 'c' else w][r.choice(400, 60, False)]).mean(0); P = PE[r.permutation(120)]; P = P[:, perm] if w == 'c' else P; row = [F[O].mean(), F[slack], F[mean]]
        for e in ES: t = P[:e].mean(0)[O]; row.append(F[O[np.argmin(t + 1e-9 * r.random(len(O)))]])
        for e in ES: t = np.round(P[:e].mean(0)[O], 9); row.append(F[O[np.lexsort([rank, t])[0]]])
        res[w].append(row + [F[O].min(), F[O].max(), F.min()])
out.clear(); say(f'tied best strategies per source: median {np.median(ties):.0f} (from {min(ties)} to {max(ties)}) of 324'); nm = ['random', 'slack', 'lightest total'] + [f'record {e}' for e in ES] + [f'record {e}, then slack' for e in ES] + ['best of the tied', 'worst of the tied', 'best of all']
h = lambda v: f'{v.mean():+.4f} [{v.mean() - 1.97 * v.std(ddof=1) / len(v) ** .5:+.4f}, {v.mean() + 1.97 * v.std(ddof=1) / len(v) ** .5:+.4f}]'
for w, t in worlds.items(): R = np.array(res[w]); m = R.mean(0); say(f'{w}) {t}: ' + ', '.join(f'{x} {y:.3f}' for x, y in zip(nm, m)) + f' || random - slack {h(R[:, 0] - R[:, 1])}; share of the gap to the best tied that slack closes {(m[0] - m[1]) / (m[0] - m[13]):.0%}; slack - record 10 {h(R[:, 1] - R[:, 5])}; slack - record 100 {h(R[:, 1] - R[:, 7])}; slack - (record 100, then slack) {h(R[:, 1] - R[:, 12])}')
D = []
for _ in range(60):
    T, V_ = PE[r.permutation(120)[:40]], later['b'][r.choice(400, 100, False)]; top = np.argsort(T.mean(0))[:3]; gr = []
    for _k in range(3): cur = T[:, gr].min(1) if gr else np.full(40, 9.); gr.append(int(np.argmin(np.minimum(cur[:, None], T).mean(0))))
    rn = r.choice(324, 3, False); D.append([V_[:, top[0]].mean(), V_[:, top].min(1).mean(), V_[:, gr].min(1).mean(), V_[:, rn].min(1).mean(), V_.min(1).mean()])
D = np.array(D); say(f'three kept strategies, later problems of world b: best single {D[:, 0].mean():.4f}, three individually best {D[:, 1].mean():.4f}, three that cover for each other {D[:, 2].mean():.4f}, three at random {D[:, 3].mean():.4f}; individually best - covering {h(D[:, 1] - D[:, 2])}')
open('results/TRANSFER/t3.txt', 'w').write('\n'.join(out) + '\n')
