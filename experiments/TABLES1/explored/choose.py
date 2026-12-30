"""usage: choose.py scored.pkl[,more] [seed] : choosers trained on other fields only, judged on the field left out"""
import sys, pickle, time, warnings, numpy as np; warnings.filterwarnings('ignore'); sys.dont_write_bytecode = True
from collections import Counter
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from ways import WAYS, BUILD, LOOK
R = [r for f in sys.argv[1].split(',') for r in pickle.load(open(f, 'rb'))]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0; t0 = time.time()
R = [r for r in R if r['L'].shape[1] == len(WAYS)]; G = np.array([r['group'] for r in R]); small = {g for g, c in Counter(G).items() if c < 15}; G = np.array(['small fields' if g in small else g for g in G]); groups = sorted(set(G)); n = len(R)
L = np.stack([r['L'] for r in R]); T = np.stack([r['T'] for r in R]); B = np.stack([r['B'] for r in R]); K = np.stack([r['look'] for r in R]); words = [r['words'].lower() for r in R]; M = L.shape[1]   # tables x masks x ways
Y = L.mean(1); Yc = Y - Y.mean(1, keepdims=True); rng = np.random.default_rng(seed)
w8 = lambda g: 1 / np.array([np.sum(g == x) for x in g])   # each field counts the same
def trees(A, Yt, w): return ExtraTreesRegressor(300, min_samples_leaf=5, max_features=.5, n_jobs=2, random_state=seed).fit(A, Yt, sample_weight=w)
def wordspace(tr, te):
    v = TfidfVectorizer(min_df=3, sublinear_tf=True, token_pattern=r'[a-z]{3,}'); a = v.fit_transform([words[i] for i in tr]); s = TruncatedSVD(min(30, a.shape[1] - 1), random_state=seed); return s.fit_transform(a), s.transform(v.transform([words[i] for i in te]))
def picks(tr, te, shuffle=False):
    w = w8(G[tr]); mean = (Yc[tr] * w[:, None]).sum(0) / w.sum(); a, b = wordspace(tr, te); out = {}
    out['always the winner'] = np.tile(mean, (len(te), M, 1))
    m = trees(np.c_[K[tr], a], Yc[tr], w); out['look'] = np.repeat(m.predict(np.c_[K[te], b])[:, None], M, 1)
    s = np.array(tr)[rng.permutation(len(tr))] if shuffle else tr
    m = trees(B[s].mean(1), Yc[tr], w); out['build'] = np.stack([m.predict(B[te][:, q]) for q in range(M)], 1)
    m = trees(np.c_[K[tr], a, B[s].mean(1)], Yc[tr], w); out['look and build'] = np.stack([m.predict(np.c_[K[te], b, B[te][:, q]]) for q in range(M)], 1)
    return out
def run(shuffle=False):
    P = {}
    for g in groups:
        te = np.where(G == g)[0]; tr = np.where(G != g)[0]
        for k, v in picks(tr, te, shuffle).items(): P.setdefault(k, np.zeros((n, M), int))[te] = v.argmin(2)
    return P
take = lambda p: np.take_along_axis(L, p[..., None], 2)[..., 0].mean(1)
P = run(); P['trial run'] = T.argmin(2); S = {k: take(v) for k, v in P.items()}; S['best way, known afterwards'] = L.min(2).mean(1); S['a way at random'] = Y.mean(1)
E_ = run(True); S['build, shuffled (control)'] = take(E_['build'])
fm = lambda v, i=None: np.mean([v[(G == g)].mean() for g in groups])
def ci(d, N=4000):
    r = np.random.default_rng(1); ix = [np.where(G == g)[0] for g in groups]; b = np.mean([d[i[r.integers(len(i), size=(N, len(i)))]].mean(1) for i in ix], 0); return d_ if (d_ := (fm(d), *np.quantile(b, [.025, .975]))) else None
print(n, 'tables', Counter(G)); print('mean loss of each way (fields equal):'); [print(f'  {w:24s} {fm(Y[:, i]):.4f}  best in {np.mean([np.mean(Y[G == g].argmin(1) == i) for g in groups]):.3f}') for i, w in enumerate(WAYS)]
print('chooser, loss'); [print(f'  {k:30s} {fm(v):.4f}') for k, v in S.items()]
for a, b in [('build', 'always the winner'), ('build', 'look'), ('look', 'always the winner'), ('build', 'trial run'), ('look and build', 'build'), ('look and build', 'trial run'), ('build, shuffled (control)', 'always the winner')]:
    d = S[b] - S[a]; m, lo, hi = ci(d); print(f'{a} better than {b} by {m:.4f} [{lo:.4f}, {hi:.4f}], {100 * m / fm(S[b]):.1f}%')
print('by field: winner, look, build, trial run'); [print(f'  {g:14s} {np.sum(G == g):5d}', *(f'{S[k][G == g].mean():.3f}' for k in ('always the winner', 'look', 'build', 'trial run'))) for g in groups]
dis = P['look'] != P['build']; lk = np.take_along_axis(L, P['look'][..., None], 2)[..., 0]; bd = np.take_along_axis(L, P['build'][..., None], 2)[..., 0]
print('look and build name different ways in', dis.mean().round(3), 'of cases; there build wins', np.mean(bd[dis] < lk[dis]).round(3), 'look wins', np.mean(bd[dis] > lk[dis]).round(3), 'mean gain', (lk[dis] - bd[dis]).mean().round(4))
print('ways named by build', Counter(WAYS[i] for i in P['build'].ravel()).most_common()); print('ways named by look', Counter(WAYS[i] for i in P['look'].ravel()).most_common()); print(round(time.time() - t0, 1), 's')
