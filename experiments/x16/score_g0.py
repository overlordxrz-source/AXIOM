"""Scores X16 gate 0 by the rules fixed in research/preregistrations/X16_G0.md. python score_g0.py. Intervals: 95% t over the six seeds unless stated."""
import json, os, sys, itertools, math, numpy as np; from scipy import stats
D = os.environ.get('X16_OUT', 'results/X16'); S = [int(a) for a in sys.argv[1:]] or list(range(6)); P = {}
L = lambda n: json.load(open(f'{D}/{n}.json')); ci = lambda v: (np.mean(v), stats.t.ppf(.975, max(len(v) - 1, 1)) * np.std(v, ddof=1 if len(v) > 1 else 0) / len(v) ** .5); f = lambda v: '%+.1f ± %.1f' % ci(v); one = lambda v: round(float(np.mean(v)), 1)
W = {s: L(f'swap_{s}') for s in S}; lv = lambda g, fn: np.array([np.mean([fn(e) for e in W[s] if e['grp'] == g]) for s in S])
print('## 1. POPULATION. matching level: practised population -> changed one (all four parts changed)'); NET = ('true', 'none', 'same', 'met', 'ref', 'untrained'); CONV = ('gw', 'isomap', 'pca'); loss = {}
for g in ('old', 'new'):
    for m in NET + CONV: a, b = (lv(g, lambda e: e['cell'][m][0][0][0][0] if m in NET else e['cell'][m][0][0][0]), lv(g, lambda e: e['cell'][m][1][1][1][1] if m in NET else e['cell'][m][1][1][1])); loss[g, m] = a - b; print(f'  {dict(old="trained kinds", new="unfamiliar")[g]:14s}{m:10s}{one(a):6.1f} ->{one(b):6.1f}   loss {f(a - b)}')
print('  partners shuffled (50 expected):', {m: one(np.concatenate([e['item']['twin_' + m] for s in S for e in W[s]])) for m in ('true', 'none', 'met')})
def shap(m, g):
    c = np.array([np.mean([e['cell'][m] for e in W[s] if e['grp'] == g], 0) for s in S]); o = np.zeros((len(S), 4))
    for k in range(4):
        for rest in itertools.product((0, 1), repeat=3): w = 1 / (4 * math.comb(3, sum(rest))); i0, i1 = [list(rest[:k]) + [v] + list(rest[k:]) for v in (0, 1)]; o[:, k] += w * (c[(slice(None), *i0)] - c[(slice(None), *i1)])
    return o
print('  where the loss comes from (Shapley shares of statistics, context pool, items asked, candidate list; they sum to the loss)')
for g in ('old', 'new'):
    for m in ('true', 'none', 'met', 'ref'): o = shap(m, g); P['shap', g, m] = o; print(f'  {g} {m:6s}', ' | '.join(f'{n} {f(o[:, k])}' for k, n in enumerate(('statistics', 'context', 'items', 'list'))), f'| share of pool (statistics + context) {o[:, :2].sum(1).mean() / o.sum(1).mean():.2f}, items {o[:, 2].mean() / o.sum(1).mean():.2f}, list {o[:, 3].mean() / o.sum(1).mean():.2f}')
print('  wrong orientation? level on the second half of the items: natural orientation / the best of 48 chosen on the first half'); OR = {}
for g in ('old', 'new'):
    for m in ('true', 'none', 'met', 'gw'):
        q = [lv(g, lambda e: e['ori'][m][p][k]) for p in (0, 1) for k in ('natural', 'chosen')]; sw = [100 * lv(g, lambda e: e['ori'][m][p]['best'] != 0 and e['ori'][m][p]['chosen'] > e['ori'][m][p]['natural'] + 5) for p in (0, 1)]; OR[g, m] = 1 - (q[1] - q[3]).mean() / (q[0] - q[2]).mean(); print(f'  {g} {m:5s} practised {one(q[0])} / {one(q[1])}   changed {one(q[2])} / {one(q[3])}   loss {f(q[0] - q[2])} -> {f(q[1] - q[3])}   pairs turned (better by 5) {one(sw[0])}% -> {one(sw[1])}%')
print('  information still in the description: items decoded with 256 known items per surface (as ranks), then matched'); DEC = {}
for g in ('old', 'new'):
    for m in ('raw', 'true', 'none', 'met', 'gw', 'isomap', 'pca'): q = {(p, K): lv(g, lambda e: [d['match'] for d in e['dec'][m] if d['p'] == p and d['K'] == K][0]) for p in (0, 1) for K in (64, 256)}; DEC[g, m] = q; print(f'  {g} {m:7s} practised {one(q[0, 64])} (64) {one(q[0, 256])} (256)   changed {one(q[1, 64])} (64) {one(q[1, 256])} (256)')
print('  size of the unlabelled pool'); SZ = {}
for g in ('old', 'new'):
    for m in ('true', 'none', 'met', 'gw'): q = {(p, k): lv(g, lambda e: np.mean([d['match'] for d in e['size'][m] if d['p'] == p and d['n'] == k])) if m != 'gw' else np.array([np.mean([d['match'] for e in W[s] if e['grp'] == g for d in e['size'].get('gw', []) if d['p'] == p and d['n'] == k]) for s in S]) for p in (0, 1) for k in ((16, 64, 256, 1024) if m != 'gw' else (64, 256))}; SZ[g, m] = q; print(f'  {g} {m:5s} practised', {k: one(v) for (p, k), v in q.items() if p == 0}, ' changed', {k: one(v) for (p, k), v in q.items() if p == 1})
print('  changed population, single items, by how common they are under the practised one (quarters, rare to common)')
for m in ('true', 'none', 'met', 'gw'): X = [(c, v) for s in S for e in W[s] if e['grp'] == 'new' for c, v in zip(e['item']['cover'][1], e['item'][m][1])]; X = np.array(X); q = np.quantile(X[:, 0], (.25, .5, .75)); k = np.digitize(X[:, 0], q); print(f'  {m:5s}', [one(X[k == j, 1]) for j in range(4)])

R = {s: L(f'rules_{s}') for s in S}; SETS = ('practised', 'near', 'far', 'proto', 'band'); CS = ('16', '64', '256', '1024')
acc = lambda m, C, w, j, g, p: np.array([np.mean([e['r'][m][C][w][10 * j:10 * j + 10] for e in R[s]['rec'] if e['grp'] == g and e['p'] == p]) for s in S]); share = lambda m, *a: (acc(m, *a) - 50) / (acc('oracle', *a) - 50)
print('\n## 2. STRUCTURE. closest agreement with any of the 256 practised rules, by set:', {n: [round(float(np.median([R[s]['agree']['asym'][10 * j:10 * j + 10] for s in S])), 1), round(float(np.median([R[s]['agree'][f'new{k}'][10 * j:10 * j + 10] for s in S for k in range(6)])), 1)] for j, n in enumerate(SETS[:4])}, '(practised population, changed ones)')
for g, p in itertools.product(('old', 'new'), (0, 1)):
    print(f'  {dict(old="trained kinds", new="unfamiliar kinds")[g]}, {("practised", "changed")[p]} population: accuracy after 64 / 1,024 answers; first on the same surface, then on the other one')
    for j, n in enumerate(SETS): print(f'    {n:10s}', ' | '.join(f'{m} {one(acc(m, "64", 0, j, g, p))}/{one(acc(m, "1024", 0, j, g, p))}, {one(acc(m, "64", 1, j, g, p))}/{one(acc(m, "1024", 1, j, g, p))}' for m in ('true', 'none', 'met', 'gw', 'isomap')), f'| raw {one(acc("raw", "64", 0, j, g, p))}/{one(acc("raw", "1024", 0, j, g, p))} | true attributes {one(acc("oracle", "64", 0, j, g, p))}/{one(acc("oracle", "1024", 0, j, g, p))}')
print('  share of the true-attribute score above chance, unfamiliar kinds, practised population'); SH = {}
for j, n in enumerate(SETS):
    for m in ('true', 'none', 'met', 'gw', 'raw'): SH[n, m] = {(w, C): share(m, C, w, j, 'new', 0) for w in (0, 1) for C in CS}; print(f'    {n:10s}{m:6s} same surface', [round(float(SH[n, m][0, C].mean()), 2) for C in CS], ' other surface', [round(float(SH[n, m][1, C].mean()), 2) for C in CS])
TN = {(n, C, p): acc('true', C, 1, j, 'new', p) - acc('none', C, 1, j, 'new', p) for j, n in enumerate(SETS) for C in CS for p in (0, 1)}; print('  true - none on the other surface, unfamiliar kinds:'); [print(f'    {n:10s}', ' '.join(f'{("practised", "changed")[p]} {C}: {f(TN[n, C, p])};' for p in (0, 1) for C in ('64', '1024'))) for n in SETS]
ag = np.concatenate([R[s]['agree']['asym'] for s in S]); gain = np.concatenate([np.mean([(np.array(e['r']['true']['64'][1][:40]) - np.array(e['r']['none']['64'][1][:40])) for e in R[s]['rec'] if e['grp'] == 'new' and e['p'] == 0], 0) / (np.mean([np.array(e['r']['oracle']['64'][1][:40]) for e in R[s]['rec'] if e['grp'] == 'new' and e['p'] == 0], 0) - 50) for s in S]); k = np.tile(np.repeat([0, 1, 1, 1], 10), len(S)) == 1; rho = stats.spearmanr(ag[k], gain[k]); print(f'  over the {k.sum()} unpractised rules: rank correlation of closeness with the gain (as a share of the room): {rho[0]:.2f} (p {rho[1]:.1e})')

Q = {s: L(f'dist_{s}') for s in S}; ds = lambda m, k, p: np.array([np.mean([e['r'][m][k] for e in Q[s]['rec'] if e['p'] == p]) for s in S]); print('\n## 3. DISTANCE. true / none / true - none, unfamiliar kinds; practised population, then changed'); DI = {}
for k in [k for k in Q[S[0]]['rec'][0]['r']['true'] if k != 'corr']: DI[k] = ds('true', k, 0) - ds('none', k, 0); print(f'  {k:14s}{one(ds("true", k, 0)):6.1f} {one(ds("none", k, 0)):6.1f}  {f(DI[k])}    {one(ds("true", k, 1)):6.1f} {one(ds("none", k, 1)):6.1f}  {f(ds("true", k, 1) - ds("none", k, 1))}')
for m in ('true', 'none'): print(f'  {m}: spread of the first 12 directions', np.mean([Q[s]['fixed'][m]['sd'][:12] for s in S], 0).round(3).tolist(), '\n        agreement between two surfaces, trained kinds', np.mean([Q[s]['fixed'][m]['corr'][:12] for s in S], 0).round(2).tolist(), '\n        unfamiliar kinds', np.mean([np.abs([e['r'][m]['corr'][:12] for e in Q[s]['rec'] if e['p'] == 0]).mean(0) for s in S], 0).round(2).tolist())

OBS = ('clouds', 'novel', 'dims', 'agree', 'stable', 'gwcost', 'far'); STR = ('gap', 'asymmetry', 'spread', 'balance', 'coverage'); A, B = L('pred_fit'), L('pred_test'); T = dict(level=lambda e: e['true'], gain=lambda e: e['true'] - e['none'], over_gw=lambda e: e['true'] - e['gw']); print('\n## 4. FORECASTING success from unlabelled pools. Fitted on 30 populations and 12 families, tested on 30 other populations and 12 other families'); g_ = np.random.default_rng(1699); PR = {}
def table(R_, K, pop=False):
    X = np.array([[e[k] for k in K] for e in R_]); Y = {t: np.array([h(e) for e in R_]) for t, h in T.items()}
    if pop: j = np.array([e['pop'] for e in R_]); u = np.unique(j); X = np.array([X[j == q].mean(0) for q in u]); Y = {t: np.array([v[j == q].mean() for q in u]) for t, v in Y.items()}
    return X, Y
for pop in (False, True):
    print('  single pairs of surfaces' if not pop else '  averages per population'); fams = np.array([[e['a'], e['b']] for e in B]); pj = np.array([e['pop'] for e in B]); FN = sorted(set(fams.ravel()))
    for t in T:
        for name, K in dict(observable=OBS, structural=STR, both=OBS + STR).items():
            X, Y = table(A, K, pop); X2, Y2 = table(B, K, pop); m, s = X.mean(0), X.std(0) + 1e-9; Z, Z2 = (X - m) / s, (X2 - m) / s; y, y2 = Y[t], Y2[t]; w = np.linalg.solve(Z.T @ Z + .01 * len(Z) * np.eye(len(K)), Z.T @ (y - y.mean())); pr = y.mean() + Z2 @ w; nnp = np.array([y[np.argsort(((Z - q) ** 2).sum(1))[:10 if not pop else 3]].mean() for q in Z2]); r2 = lambda h, i=slice(None), wt=1.: 1 - (wt * (y2[i] - h[i]) ** 2).sum() / (wt * (y2[i] - y.mean()) ** 2).sum(); bs = []
            for _ in range(1000):
                wp = np.bincount(g_.integers(30, size=30), minlength=30)
                if pop: wt = wp[:len(y2)]
                else: wf = dict(zip(FN, np.bincount(g_.integers(12, size=12), minlength=12))); wt = wp[pj - pj.min()] * np.array([wf[a] * wf[b] for a, b in fams])
                bs.append(r2(pr, wt=wt) if np.sum(wt) else np.nan)
            PR[pop, t, name] = (r2(pr), np.nanpercentile(bs, 2.5), np.nanpercentile(bs, 97.5), r2(nnp), dict(zip(K, w.round(2)))); single = sorted(((abs(np.corrcoef(Z[:, k], y)[0, 1]), K[k]) for k in range(len(K))), reverse=True)[0]; print(f'    {t:8s}{name:11s} R² on new ones {PR[pop, t, name][0]:+.2f} [{PR[pop, t, name][1]:+.2f}, {PR[pop, t, name][2]:+.2f}]; nearest neighbours {PR[pop, t, name][3]:+.2f}; best single predictor in the fit half {single[1]} (r {single[0]:.2f}); weights', PR[pop, t, name][4])
X, Y = table(A, OBS); X2, Y2 = table(B, OBS); m, s = X.mean(0), X.std(0) + 1e-9; w = np.linalg.solve(((X - m) / s).T @ ((X - m) / s) + .01 * len(X) * np.eye(len(OBS)), ((X - m) / s).T @ (Y['over_gw'] - Y['over_gw'].mean())); pick = Y['over_gw'].mean() + (X2 - m) / s @ w > 0; tr, gw = np.array([e['true'] for e in B]), np.array([e['gw'] for e in B]); SEL = np.where(pick, tr, gw).mean() - tr.mean(); print(f'  choosing per pair between the network and Gromov-Wasserstein: always network {tr.mean():.1f}, always GW {gw.mean():.1f}, forecast {np.where(pick, tr, gw).mean():.1f}, best possible {np.maximum(tr, gw).mean():.1f}')

Lnew = loss['new', 'true'].mean(); sh = P['shap', 'new', 'true']; G_ = [ci(TN['far', '1024', 0])[0], ci(TN['proto', '64', 0])[0]]
E_ = dict(A1=(sh[:, :2].sum(1).mean() > sh[:, 2].mean(), .50), A2=(DEC['new', 'true'][0, 256].mean() - DEC['new', 'true'][1, 256].mean() <= 3, .55), A3=(SZ['new', 'true'][1, 1024].mean() - SZ['new', 'true'][1, 64].mean() >= 3, .25), A4=(OR['new', 'true'] >= .5, .35), A5=(loss['old', 'true'].mean() >= 8, .70),
    A6=(abs((lv('old', lambda e: e['cell']['true'][0][0][0][0]) - lv('new', lambda e: e['cell']['true'][0][0][0][0])).mean() + loss['old', 'true'].mean() - (lv('old', lambda e: e['cell']['true'][0][0][0][0]) - lv('new', lambda e: e['cell']['true'][1][1][1][1])).mean()) <= 3, .45), A7=(loss['old', 'true'].mean() > (lv('old', lambda e: e['cell']['true'][0][0][0][0]) - lv('new', lambda e: e['cell']['true'][0][0][0][0])).mean(), .65),
    B1=(SH['far', 'true'][0, '1024'].mean() >= .9, .40), B2=(G_[0] >= 5, .55), B3=(rho[0] > .3, .70), B4=(G_[1] >= 3, .70), C1=(DI['fixed 0.0001'].mean() >= 8, .40), C2=(DI['own top4'].mean() >= 8, .60), C3=(DI['shared 0.0001'].mean() >= 8, .25), D1=(PR[False, 'level', 'observable'][0] >= .3, .50), D2=(PR[False, 'level', 'observable'][1] > 0, .75), D3=(PR[True, 'gain', 'structural'][1] > 0, .45), D4=(PR[False, 'level', 'observable'][0] > PR[False, 'level', 'observable'][3], .55), D5=(SEL >= 1, .20))
print('\n## FORECASTS'); [print(f'  {k} p {p:.2f} {"true " if b else "false"} Brier {(p - bool(b)) ** 2:.3f}') for k, (b, p) in E_.items()]; print(f'  mean Brier {np.mean([(p - bool(b)) ** 2 for b, p in E_.values()]):.3f} (always one half: 0.250)')
