import sys, numpy as np, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, '/Users/overlord/Projects/AXIOM-claude/experiments/TABLES1')
from load import load; from ways import WAYS
from sklearn.linear_model import Ridge; from sklearn.preprocessing import QuantileTransformer, StandardScaler; from sklearn.pipeline import make_pipeline
from collections import Counter
meta, Q, G = load('devc0.pkl,devc1.pkl'); G = np.array(G); g = G[Q['t']]; L = Q['L']; Y = L - L.mean(1, keepdims=True); fields = sorted(set(G)); M = len(meta)
key = Q['t'] * 10 + Q['q']; u, inv = np.unique(key, return_inverse=True); TT = np.stack([np.bincount(inv, Q['T'][:, k]) / np.bincount(inv) for k in range(L.shape[1])], 1)[inv]
rel = lambda A: A - A.mean(1, keepdims=True); tc, tt = rel(Q['T']), rel(TT)
B = np.c_[Q['B'], Q['BT']]; n = np.bincount(Q['t'], minlength=M)
def wt(ix):
    t = Q['t'][ix]; per = np.bincount(t, minlength=M); ng = Counter(G[np.unique(t)].tolist()); return np.array([1 / per[a] / ng[b] for a, b in zip(t, g[ix].tolist())])
def feats(name, tr):
    q = QuantileTransformer(n_quantiles=100, output_distribution='uniform').fit(B[tr]); b = q.transform(B); hinge = np.c_[b, np.maximum(b - .5, 0), np.maximum(b - .85, 0)]
    return {'build': hinge, 'trial': np.c_[tc, tt], 'both': np.c_[tc, tt, hinge], 'both x': np.c_[tc, tt, hinge, tc * b[:, [0]], tc * b[:, [8]]]}[name]
table = lambda v: np.bincount(Q['t'], v, minlength=M) / n; fm = lambda v: np.mean([v[G == f].mean() for f in fields]); base = fm(table(L[:, 7])); ix = [np.where(G == f)[0] for f in fields]; r = np.random.default_rng(1); dr = [i[r.integers(len(i), size=(1000, len(i)))] for i in ix]
def show(name, p):
    v = table(L[np.arange(len(L)), p]); d = table(L[:, 7]) - v; b = np.mean([d[i].mean(1) for i in dr], 0) / base * 100; print(f'{name:28s} {fm(v):.4f} saves {100 * fm(d) / base:+.1f}% [{np.quantile(b, .025):+.1f}, {np.quantile(b, .975):+.1f}] fields {sum(d[i].mean() > 0 for i in ix)}/{len(ix)}', Counter(WAYS[i] for i in p.tolist()).most_common(5))
show('trial, column', Q['T'].argmin(1)); show('trial, table', TT.argmin(1)); show('trial, half and half', (Q['T'] + TT).argmin(1))
for name in ('build', 'trial', 'both', 'both x'):
    for a in (3.,):
        p = np.zeros(len(L), int)
        for f in fields:
            te = g == f; tr = np.where(~te)[0]; w = wt(tr); A = feats(name, tr); s = StandardScaler().fit(A[tr]); m = Ridge(alpha=a * 100).fit(s.transform(A[tr]), Y[tr], sample_weight=w * len(w) / w.sum()); p[te] = m.predict(s.transform(A[te])).argmin(1)
        show(f'learned: {name}', p)
