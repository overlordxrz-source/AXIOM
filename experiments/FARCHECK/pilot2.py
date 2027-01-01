"""FARCHECK: links "word in the problem -> method" proposed from PROPOSE papers of one subfield. Which check tells best whether a link carries over to THIRD fields?   check.py seen|fresh [shuffle]
Checks: K more papers of the home subfield; K papers of a near subfield (same group); K papers of a far subfield (another group). Judge: all papers of the groups that are neither home's nor the checker's."""
import sys, pickle, re, zlib, pathlib, collections, numpy as np, scipy.sparse as sp
ROOT = pathlib.Path(__file__).resolve().parents[2]; SET = sys.argv[1]; rng = np.random.default_rng(20270101); PROPOSE, KS, DRAWS = 300, (100, 200, 400, 800), 4
D = pickle.load(open(ROOT / "scratch/sameway_fresh.pkl", "rb")) + pickle.load(open(ROOT / "scratch/sameway_seen.pkl", "rb"))
grp = np.array([r[1] for r in D]); way = np.array([r[2] for r in D]); sub = np.array([r[4].split()[0] for r in D]); W, y = np.unique(way, return_inverse=True)
T = [set(re.findall(r"[a-z]{4,}", r[3].lower())) for r in D]; c = collections.Counter(w for t in T for w in t); voc = {w: i for i, w in enumerate(sorted(w for w, k in c.items() if 60 <= k <= len(D) // 5))}
X = sp.csr_matrix((np.ones(sum(w in voc for t in T for w in t), np.float32), ([i for i, t in enumerate(T) for w in t if w in voc], [voc[w] for t in T for w in t if w in voc])), shape=(len(D), len(voc)))
if "shuffle" in sys.argv:  # control: methods dealt out again inside each subfield
    for s in np.unique(sub): i = np.flatnonzero(sub == s); y[i] = y[i[rng.permutation(len(i))]]
Y = sp.csr_matrix((np.ones(len(D), np.float32), (np.arange(len(D)), y)), shape=(len(D), len(W)))
def parts(i):  # seen together, expected if unrelated, spread: one table words x methods
    i = np.asarray(i); n = len(i); O = np.asarray((X[i].T @ Y[i]).todense()); a = np.asarray(X[i].sum(0)).ravel()[:, None]; b = np.asarray(Y[i].sum(0)).ravel()[None]; E = a * b / n; return O - E, E * (1 - a / n) * (1 - b / n) * n / max(n - 1, 1)
z = lambda p: p[0] / np.sqrt(p[1] + .5)
S = {s: np.flatnonzero(sub == s) for s in np.unique(sub)}; G = {s: grp[i[0]] for s, i in S.items() if len(set(grp[i])) == 1}; BIG = [s for s in S if s in G and len(S[s]) >= PROPOSE + KS[-1]]; CHECK = [s for s in S if s in G and len(S[s]) >= KS[0] * 4]
JUDGE = {}  # each subfield apart, then added up, so that the judge sees no mere differences between subfields
for s, i in S.items():
    if s in G and len(i) >= 30: p = parts(i); g = JUDGE.setdefault(G[s], [0, 0]); g[0] = g[0] + p[0]; g[1] = g[1] + p[1]
def auc(v, t): r = np.argsort(np.argsort(v, kind="stable"), kind="stable") + 1.; u, inv, k = np.unique(v, return_inverse=True, return_counts=True); m = np.bincount(inv, r) / k; r = m[inv]; a = t.sum(); return (r[t].sum() - a * (a + 1) / 2) / (a * (len(t) - a))
def rows():
    for h in BIG:
        if (zlib.crc32(h.encode()) % 2 == 0) != (SET == "seen"): continue
        for draw in range(DRAWS):
            i = S[h][rng.permutation(len(S[h]))]; first = parts(i[:PROPOSE]); zz = z(first); links = np.argwhere((zz >= 2) & (first[0] + 0 >= 2)); a, b = links.T; prior = zz[a, b]; more = {K: z(parts(i[PROPOSE:PROPOSE + K]))[a, b] for K in KS}
            for c_ in CHECK:
                if c_ == h: continue
                J = [JUDGE[g] for g in JUDGE if g not in (G[h], G[c_])]; j = (sum(x[0] for x in J), sum(x[1] for x in J)); ok = j[1][a, b] >= 2; zj = z(j)[a, b]; yes, no = ok & (zj >= 2), ok & (zj <= 0); use = yes | no
                if yes.sum() < 10 or no.sum() < 10: continue
                # can the checker speak? expected hits from how common word and method are THERE (never how often together), for 100 papers
                m_ = len(S[c_]); e = lambda s_: np.asarray(X[S[s_]].sum(0)).ravel()[a] * np.asarray(Y[S[s_]].sum(0)).ravel()[b] / len(S[s_]) ** 2 * 100
                e1, e0 = e(c_), e(h); q = S[c_][rng.permutation(m_)[:KS[0]]]; v = z(parts(q))[a, b]
                for band, lo, hi in (("silent", 0, .3), ("some", .3, 1), ("speaks", 1, 1e9)):
                    k = use & (e1 >= lo) & (e1 < hi); t = yes[k]
                    if t.sum() >= 5 and (~t).sum() >= 5: yield dict(home=h, check=c_, far=G[c_] != G[h], band=band, n=int(k.sum()), e1=float(e1[k].mean()), e0=float(e0[k].mean()), true=float(t.mean()), first=auc(prior[k], t), other=auc((prior + v)[k], t), **{f"home{K}": auc((prior + more[K])[k], t) for K in KS})
R = list(rows()); cols = ["first", "other"] + [f"home{K}" for K in KS]
for far in (False, True):
    for band in ("silent", "some", "speaks"):
        Q = [r for r in R if r["far"] == far and r["band"] == band]; H = sorted({r["home"] for r in Q})
        if len(H) < 3: print(far, band, "too few homes", len(H)); continue
        M = np.array([[np.mean([r[k] for r in Q if r["home"] == h]) for k in cols] for h in H]); B = M[rng.integers(0, len(M), (4000, len(M)))].mean(1); d = B[:, 1] - B[:, 2]
        print("far " if far else "near", f"{band:7} homes {len(H):2} cases {len(Q):4} links {np.mean([r['n'] for r in Q]):4.0f} carry {np.mean([r['true'] for r in Q]):.2f} expected hits there {np.mean([r['e1'] for r in Q]):.2f} at home {np.mean([r['e0'] for r in Q]):.2f} |", " ".join(f"{k} {m:.3f}" for k, m in zip(cols, M.mean(0))), f"| there - home100 {d.mean():+.3f} [{np.quantile(d, .025):+.3f}, {np.quantile(d, .975):+.3f}]")
