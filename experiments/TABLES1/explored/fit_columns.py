"""usage: fit_columns.py half halves out.pkl scored.pkl[,more] : for each field left out, choosers trained on all other fields. half/halves only splits the fields between two processes"""
import sys, pickle, time, warnings, numpy as np; warnings.filterwarnings('ignore'); sys.dont_write_bytecode = True
from collections import Counter
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from load import load
half, halves, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; meta, Q, G = load(sys.argv[4]); t0 = time.time(); trees_n = int(sys.argv[5]) if len(sys.argv) > 5 else 120
tg = np.array([m[3] for m in meta]); g = np.array(G)[Q['t']]; L = Q['L']; Y = L - L.mean(1, keepdims=True); rng = np.random.default_rng(0)
def weight(ix):   # each field the same, inside a field each table the same
    t = Q['t'][ix]; per = np.bincount(t, minlength=len(meta)); ng = Counter(np.array(G)[np.unique(t)]); return np.array([1 / per[a] / ng[b] for a, b in zip(t, g[ix])])
def trees(A, ix, w): return ExtraTreesRegressor(trees_n, min_samples_leaf=20, max_features=.4, n_jobs=1, random_state=0, max_samples=.5, bootstrap=True).fit(A[ix], Y[ix], sample_weight=w * len(w) / w.sum())
P = {}; fields = sorted(set(G))
tw = [m[1].lower() for m in meta]; cw = [str(meta[t][2][j]).lower() for t, j in zip(Q['t'], Q['j'])]
build = np.c_[Q['B'], Q['BT']]; trial = Q['T'] - Q['T'].mean(1, keepdims=True); trial = np.c_[trial, Q['T'].min(1)]
for f in fields[half::halves]:
    te = np.where(g == f)[0]; tr = np.where(g != f)[0]; w = weight(tr); used = np.unique(Q['t'][tr]); new = np.unique(Q['t'][te])
    v = TfidfVectorizer(min_df=3, sublinear_tf=True, token_pattern=r'[a-z]{3,}'); a = v.fit_transform([tw[i] for i in used]); s = TruncatedSVD(20, random_state=0).fit(a); W = np.zeros((len(meta), 20)); W[used] = s.transform(a); W[new] = s.transform(v.transform([tw[i] for i in new]))
    v = TfidfVectorizer(min_df=3, sublinear_tf=True, token_pattern=r'[a-z]{2,}'); a = v.fit_transform([cw[i] for i in tr]); s = TruncatedSVD(10, random_state=0).fit(a); H = np.zeros((len(g), 10)); H[tr] = s.transform(a); H[te] = s.transform(v.transform([cw[i] for i in te]))
    look = np.c_[Q['K'], W[Q['t']], H]; mean = (Y[tr] * w[:, None]).sum(0) / w.sum(); sh = tr.copy(); sh = sh[rng.permutation(len(sh))]
    put = lambda k, v: P.setdefault(k, np.full(L.shape, np.nan)).__setitem__(te, v)
    put('always the winner', np.tile(mean, (len(te), 1))); put('look', trees(look, tr, w).predict(look[te])); put('build', trees(build, tr, w).predict(build[te])); put('trial run', Q['T'][te])
    put('trial run, read by a learner', trees(np.c_[build, trial], tr, w).predict(np.c_[build, trial][te])); put('look and build', trees(np.c_[look, build], tr, w).predict(np.c_[look, build][te]))
    m = ExtraTreesRegressor(trees_n, min_samples_leaf=20, max_features=.4, n_jobs=1, random_state=0, max_samples=.5, bootstrap=True).fit(build[sh], Y[tr], sample_weight=w * len(w) / w.sum()); put('build, shuffled (control)', m.predict(build[te]))
pickle.dump(P, open(out, 'wb')); print(half, fields[half::halves], round(time.time() - t0, 1), 's')
