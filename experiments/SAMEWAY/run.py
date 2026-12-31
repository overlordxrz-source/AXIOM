"""SAMEWAY, the registered run.  run.py embed SET | run.py score SET [shuffle]     SET = seen or fresh"""
import sys, pickle, pathlib, re, numpy as np
H = pathlib.Path(__file__).resolve(); R = H.parents[2] / "scratch"; sys.path[:0] = [str(H.parent), str(H.parents[3] / "AXIOM-Library")]
from ways import SENT
SET = sys.argv[2]; rng = np.random.default_rng(20270101); D0 = pickle.load(open(R / f"sameway_{SET}.pkl", "rb")); D0 = [D0[i] for i in rng.permutation(len(D0))]
CAP = 600; n = {}; D = []
for r in D0:  # at most 600 papers of one method in one group
    k = r[1], r[2]; n[k] = n.get(k, 0) + 1
    if n[k] <= CAP: D.append((r[0], r[1], r[2], SENT.split(r[3])[0], r[4].split()[0]))
F = R / f"sameway_{SET}_run.npy"
if sys.argv[1] == "embed":
    from build import Model
    m = Model(); T = [r[3] for r in D]; o = sorted(range(len(T)), key=lambda i: len(T[i])); V = np.empty((len(T), 384), np.float32)
    for i in range(0, len(o), 16): V[o[i:i + 16]] = m([T[j] for j in o[i:i + 16]])
    np.save(F, V); print("embedded", V.shape); sys.exit()
import scipy.sparse as sp; from scipy.optimize import minimize; from scipy.stats import rankdata
V = np.load(F); assert len(V) == len(D); g = np.array([r[1] for r in D]); y = np.array([r[2] for r in D]); sub = np.array([r[4] for r in D])
if "shuffle" in sys.argv:  # control: methods exchanged among papers of one subfield
    for x in set(sub): i = np.flatnonzero(sub == x); y[i] = y[rng.permutation(i)]
W = [set(re.findall(r"[a-z]{3,}", r[3].lower())) for r in D]; voc = {}; [voc.setdefault(w, len(voc)) for d in W for w in sorted(d)]
X = sp.csr_matrix((np.ones(sum(map(len, W))), ([i for i, d in enumerate(W) for _ in d], [voc[w] for d in W for w in d])), shape=(len(D), len(voc))); df = np.asarray(X.sum(0)).ravel(); X = (X[:, df >= 3] @ sp.diags(np.log(len(D) / df[df >= 3]))).tocsr(); X = (sp.diags(1 / np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel() + 1e-9)) @ X).tocsr()
def fit(A, t, w, l2):
    def f(p): z = A @ p[:-1] + p[-1]; e = w * (1 / (1 + np.exp(-z)) - t); return (w * (np.logaddexp(0, z) - t * z)).sum() + l2 * (p[:-1] ** 2).sum() / 2, np.append(A.T @ e + l2 * p[:-1], e.sum())
    return minimize(f, np.zeros(A.shape[1] + 1), jac=True, method="L-BFGS-B", options={"maxiter": 60}).x
def weights(gr, t):  # every group that has the method counts the same; inside it, method and rest the same
    w = np.zeros(len(t))
    for h in set(gr):
        if ((gr == h) & t).sum() >= 5:
            for v in (True, False): k = (gr == h) & (t == v); w[k] = 1 / k.sum()
    return w / w.sum() * 200
def pairs(s, t, k):  # right order in how many pairs; pairs from one subfield only
    a = b = 0
    for x in set(k):
        i = k == x; p, q = t[i].sum(), (~t[i]).sum()
        if p and q: r = rankdata(s[i]); a += r[t[i]].sum() - p * (p + 1) / 2; b += p * q
    return a / b if b else np.nan
rows = []
for h in sorted(set(g)):
    te, far = np.flatnonzero(g == h), np.flatnonzero(g != h); half = rng.permutation(te); a, b = half[::2], half[1::2]
    for m in sorted(set(y)):
        t, tf = y[te] == m, y[far] == m
        if t.sum() < 30 or tf.sum() < 60: continue
        w = weights(g[far], tf)
        if not np.isfinite(w).all(): continue
        zs = [A[te] @ fit(A[far], tf.astype(float), w, l)[:-1] for A, l in ((V, 1), (X, .3))]; own = np.empty(len(D))
        for s, u in ((a, b), (b, a)): ts = y[s] == m; own[u] = rankdata(V[u] @ fit(V[s], ts.astype(float), weights(g[s], ts), 1)[:-1])
        rows.append((h, m, int(t.sum()), pairs(zs[0], t, sub[te]), pairs(zs[1], t, sub[te]), pairs(own[te], t, sub[te]), pairs(zs[0], t, g[te]))); r = rows[-1]
        print(f"{h:12}{m:26}{r[2]:5d}  other fields: meaning {r[3]:.3f} words {r[4]:.3f} | own field: meaning {r[5]:.3f} | not held to one subfield {r[6]:.3f}", flush=True)
A = np.array([r[3:] for r in rows]); M = np.array([r[1] for r in rows]); ms = sorted(set(M)); mean = lambda pick: np.concatenate([A[M == m] for m in pick]).mean(0)
B = np.array([mean(rng.choice(ms, len(ms))) for _ in range(4000)]); ci = lambda v: f"[{np.quantile(v, .025):.3f}, {np.quantile(v, .975):.3f}]"; c = A.mean(0)
print(f"\n{SET} {' '.join(sys.argv[3:])}: {len(D)} papers, {len(rows)} cases, {len(ms)} methods"); print("meaning, other fields", c[0].round(3), ci(B[:, 0])); print("words, other fields", c[1].round(3), ci(B[:, 1])); print("meaning minus words", (c[0] - c[1]).round(3), ci(B[:, 0] - B[:, 1])); print("cases above .5:", (A[:, 0] > .5).mean().round(3)); print("own field", c[2].round(3), "share of it reached from other fields", ((c[0] - .5) / (c[2] - .5)).round(3), ci((B[:, 0] - .5) / (B[:, 2] - .5))); [print(h, A[[r[0] == h for r in rows]].mean(0).round(3)) for h in dict.fromkeys(r[0] for r in rows)]
