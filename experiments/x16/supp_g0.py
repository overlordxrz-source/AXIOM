"""EXPLORATORY additions to gate 0's scores (after they were read): forecasts per population on the 15 test populations that were NOT pulled toward the practised one; additivity; pairs of readings per turn. > results/X16/supp_g0.txt"""
import json, numpy as np
A, B = [json.load(open(f'results/X16/pred_{s}.json')) for s in ('fit', 'test')]; STR = ('gap', 'asymmetry', 'spread', 'balance', 'coverage'); OWN = ('stable',); POOL = ('clouds', 'novel', 'dims', 'agree', 'gwcost', 'far')
def tab(R, K, t): u = sorted({e['pop'] for e in R}); m = lambda f: np.array([np.mean([f(e) for e in R if e['pop'] == j]) for j in u]); return np.stack([m(lambda e: e[k]) for k in K], 1), m(dict(level=lambda e: e['true'], gain=lambda e: e['true'] - e['none'], gw=lambda e: e['gw'])[t]), np.array(u) % 2 == 1
r = np.random.default_rng(0)
for t in ('level', 'gain'):
    for n, K in (('five properties of the population', STR), ('coverage alone', ('coverage',)), ("the network's own stability alone", OWN), ('the other six pool measures', POOL)):
        for who in ('all', 'unpulled'):
            X, y, o = tab(A, K, t); X2, y2, o2 = tab(B, K, t)
            if who == 'unpulled': X, y, X2, y2 = X[o], y[o], X2[o2], y2[o2]
            m, s = X.mean(0), X.std(0); Z, Z2 = (X - m) / s, (X2 - m) / s; w = np.linalg.solve(Z.T @ Z + .01 * len(Z) * np.eye(len(K)), Z.T @ (y - y.mean())); p = y.mean() + Z2 @ w; R2 = lambda i: 1 - ((y2[i] - p[i]) ** 2).sum() / ((y2[i] - y.mean()) ** 2).sum(); b = [R2(r.integers(len(y2), size=len(y2))) for _ in range(2000)]; print(f'{t:5s} {n:36s} {who:8s} fitted on {len(y)}, tested on {len(y2)} populations: R2 {R2(np.arange(len(y2))):+.2f} [{np.quantile(b, .025):+.2f}, {np.quantile(b, .975):+.2f}]   spread of the target (sd) {y2.std():.1f}')
W = [json.load(open(f'results/X16/swap_{s}.json')) for s in range(6)]; L = lambda g, p: np.array([np.mean([e['cell']['true'][p][p][p][p] for e in w if e['grp'] == g]) for w in W]); lo, ln, co, cn = L('old', 0), L('new', 0), L('old', 1), L('new', 1)
print(f'\ntrue: trained kinds {lo.mean():.1f} -> {co.mean():.1f} with the population; unfamiliar {ln.mean():.1f} -> {cn.mean():.1f}. Cost of unfamiliar families {(lo - ln).mean():.1f}, of the population {(lo - co).mean():.1f}, of both {(lo - cn).mean():.1f}, sum of the two {(lo - ln + lo - co).mean():.1f}')
for p in range(6): v = lambda f: np.mean([f(e) for w in W for e in w if e['grp'] == 'new' and e['pop'] == f'new{p}']); print(f'new{p}: true {v(lambda e: e["cell"]["true"][1][1][1][1]):.1f}, none {v(lambda e: e["cell"]["none"][1][1][1][1]):.1f}, gw {v(lambda e: e["cell"]["gw"][1][1][1]):.1f}; second half of items, natural {v(lambda e: e["ori"]["true"][1]["natural"]):.1f}, best turn {v(lambda e: e["ori"]["true"][1]["chosen"]):.1f}')
