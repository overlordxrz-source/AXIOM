"""usage: size.py name files : exploratory on A and B, registered as P6 for C. where does knowing the build beat trying? ridge on the build (as registered, middle strength) against the trial run, by the number of visible cells in the table"""
import sys, numpy as np, warnings; warnings.filterwarnings('ignore'); 
from load import load; from sklearn.linear_model import Ridge; from sklearn.preprocessing import QuantileTransformer, StandardScaler
sys.dont_write_bytecode = True
for name, files in ((sys.argv[1], sys.argv[2]),):
    meta, Q, G = load(files); G = np.array(G); g = G[Q['t']]; L = Q['L']; M = len(meta); n = np.bincount(Q['t'], minlength=M); B = np.c_[Q['B'], Q['BT']]; Y = L - L.mean(1, keepdims=True); N = np.arange(len(L)); p = np.zeros(len(L), int)
    u, inv = np.unique(Q['t'] * 10 + Q['q'], return_inverse=True); TT = np.stack([np.bincount(inv, Q['T'][:, k]) / np.bincount(inv) for k in range(L.shape[1])], 1)[inv]; tr_pick = (Q['T'] + TT).argmin(1); wn = np.zeros(len(L), int)
    for f in sorted(set(G)):
        te = g == f; tr = np.where(~te)[0]; b = QuantileTransformer(n_quantiles=100).fit(B[tr]).transform(B); A = np.c_[b, np.maximum(b - .5, 0), np.maximum(b - .85, 0)]; s = StandardScaler().fit(A[tr]); w = 1 / n[Q['t'][tr]]; p[te] = Ridge(alpha=1000).fit(s.transform(A[tr]), Y[tr], sample_weight=w / w.mean()).predict(s.transform(A[te])).argmin(1); wn[te] = np.average(Y[tr], 0, w).argmin()
    tab = lambda v: np.bincount(Q['t'], v, minlength=M) / n; lb, lt, lw = tab(L[N, p]), tab(L[N, tr_pick]), tab(L[N, wn]); cells = np.zeros(M); cells[Q['t']] = Q['BT'][:, 14] * Q['BT'][:, 15]; keep = np.array([x != 'small fields' for x in G]); qs = np.quantile(cells[keep], [0, .25, .5, .75, 1])
    r = np.random.default_rng(0); ends = []
    for a, z in zip(qs, qs[1:]):
        k = np.where(keep & (cells >= a) & ((cells < z) | (z == qs[-1])))[0]; d = (lt - lb)[k]; bo = [d[r.integers(len(d), size=len(d))].mean() for _ in range(2000)]; ends.append((d.mean(), np.array(bo))); print(f'{name} tables of {a:.0f} to {z:.0f} cells ({len(k)}): winner {lw[k].mean():.3f} build {lb[k].mean():.3f} trial {lt[k].mean():.3f}; build saves against trial {100 * d.mean() / lt[k].mean():+.1f}% [{100 * np.quantile(bo, .025) / lt[k].mean():+.1f}, {100 * np.quantile(bo, .975) / lt[k].mean():+.1f}]')
    x = ends[0][1] - ends[-1][1]; print(f'{name} P6 smallest quarter minus largest quarter, loss saved by build against trial: {ends[0][0] - ends[-1][0]:+.4f} [{np.quantile(x, .025):+.4f}, {np.quantile(x, .975):+.4f}]')
