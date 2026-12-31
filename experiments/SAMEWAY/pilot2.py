"""Exploratory, seen slice only.  pilot2.py embed | pilot2.py look.  As pilot.py, but only the FIRST sentence is read, and a second score compares papers of the same subfield only."""
import sys, pickle, pathlib, re, numpy as np
H = pathlib.Path(__file__).resolve(); R = H.parents[2] / "scratch"; sys.path.insert(0, str(H.parents[3] / "AXIOM-Library"))
sys.path.insert(0, str(H.parent)); from ways import SENT
D = [r[:3] + (SENT.split(r[3])[0],) + r[4:] for r in pickle.load(open(R / "sameway_seen.pkl", "rb"))]
if sys.argv[1] == "embed":
    from build import Model
    m = Model(); T = [r[3] for r in D]; o = sorted(range(len(T)), key=lambda i: len(T[i])); V = np.empty((len(T), 384), np.float32)
    for i in range(0, len(o), 16): V[o[i:i + 16]] = m([T[j] for j in o[i:i + 16]])
    np.save(R / "sameway_seen_first.npy", V); print(V.shape); sys.exit()
import scipy.sparse as sp; from scipy.optimize import minimize; from scipy.stats import rankdata
V = np.load(R / "sameway_seen_first.npy"); g = np.array([{"life": "life+economy", "economy": "life+economy"}.get(r[1], r[1]) for r in D]); y = np.array([r[2] for r in D]); rng = np.random.default_rng(0)
W = [re.findall(r"[a-z]{3,}", r[3].lower()) for r in D]; voc = {}; [voc.setdefault(w, len(voc)) for d in W for w in set(d)]
X = sp.csr_matrix((np.ones(sum(len(set(d)) for d in W)), ([i for i, d in enumerate(W) for _ in set(d)], [voc[w] for d in W for w in set(d)])), shape=(len(D), len(voc))).tocsr(); df = np.asarray(X.sum(0)).ravel(); X = X[:, df >= 3] @ sp.diags(np.log(len(D) / df[df >= 3])); X = sp.diags(1 / np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel() + 1e-9)) @ X; X = X.tocsr()
def fit(A, t, w, l2):
    def f(p):
        z = A @ p[:-1] + p[-1]; q = 1 / (1 + np.exp(-z)); e = w * (q - t); return (w * (np.logaddexp(0, z) - t * z)).sum() + l2 * (p[:-1] ** 2).sum() / 2, np.append(A.T @ e + l2 * p[:-1], e.sum())
    return minimize(f, np.zeros(A.shape[1] + 1), jac=True, method="L-BFGS-B", options={"maxiter": 60}).x
def auc(s, t): r = rankdata(s); n = t.sum(); return (r[t].sum() - n * (n + 1) / 2) / (n * (~t).sum())
sub = np.array([r[4].split()[0] for r in D])
def inside(s, t, k):  # pairs from one subfield only, every pair the same weight
    n = d = 0
    for x in set(k):
        i = k == x; a, b = s[i & t], s[i & ~t]
        if len(a) and len(b): n += (a[:, None] > b).sum() + (a[:, None] == b).sum() / 2; d += len(a) * len(b)
    return n / d if d else np.nan
def weights(tr, t):  # every group the same weight, inside it method and rest the same
    w = np.zeros(len(tr))
    for h in set(g[tr]):
        for v in (True, False): k = (g[tr] == h) & (t == v); w[k] = 1 / max(k.sum(), 1) if (((g[tr] == h) & t).sum() >= 5) else 0
    return w / w.sum() * 200
rows = []
for h in ("physics", "computing", "math", "statistics", "life+economy"):
    te = np.flatnonzero(g == h); far = np.flatnonzero(g != h); half = rng.permutation(te); a, b = half[: len(half) // 2], half[len(half) // 2:]
    for m in sorted(set(y)):
        if (y[te] == m).sum() < 15 or (y[far] == m).sum() < 20: continue
        t = y[far] == m; r = [h, m, int((y[te] == m).sum())]
        for A, l in ((V, 1), (X, .3)): p = fit(A[far], t.astype(float), weights(far, t), l); z = A[te] @ p[:-1]; r += [auc(z, y[te] == m), inside(z, y[te] == m, sub[te])]
        rows.append(r); print(f"{h:13}{m:26}{r[2]:5d}  meaning {r[3]:.2f}, same subfield {r[4]:.2f}   words {r[5]:.2f}, same subfield {r[6]:.2f}", flush=True)
A = np.array([r[3:] for r in rows]); print("mean over cases: meaning, same subfield, words, same subfield", np.nanmean(A, 0).round(3)); [print(h, np.nanmean(A[[r[0] == h for r in rows]], 0).round(3)) for h in dict.fromkeys(r[0] for r in rows)]
