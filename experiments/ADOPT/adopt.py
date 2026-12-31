"""ADOPT: do papers of OTHER fields, all from before a cut, foretell which method a subfield that hardly uses it takes up later?   adopt.py CUT FROM TO
Control in the same run: the reader's scores exchanged between subfields of one group, 500 times.
Reader: plain words, fitted only on texts up to CUT from other groups of fields. It scores papers of a subfield that name none of the 24 methods."""
import warnings; warnings.filterwarnings('ignore', message='Mean of empty slice|Degrees of freedom')
import sys, pathlib, pickle, sqlite3, re, collections, numpy as np, scipy.sparse as sp
from scipy.optimize import minimize; from scipy.stats import rankdata
H = pathlib.Path(__file__).resolve(); sys.path.insert(0, str(H.parents[1] / "SAMEWAY")); from ways import WAYS, SENT, DB, group
CUT, FROM, TO = map(int, sys.argv[1:4]); rng = np.random.default_rng(20270101); W, U, base = pickle.load(open(H.parents[2] / "scratch/adopt_uses.pkl", "rb"))
G = lambda s: group(s) or None; ne, nl = collections.Counter(), collections.Counter()
for (s, y), v in base.items():
    if y <= CUT: ne[s] += v
    elif FROM <= y <= TO: nl[s] += v
S = sorted(s for s in ne if ne[s] >= 500 and nl[s] >= 500 and G(s)); at = {s: i for i, s in enumerate(S)}; ke, kl = np.zeros((len(S), len(W))), np.zeros((len(S), len(W))); pos = collections.defaultdict(list); named = set()
for n, s, y, h in U:
    if y <= CUT:
        named.add(n)
        for m in h:
            if s in at: ke[at[s], m] += 1
            if G(s): pos[m, G(s)].append(n)
    elif FROM <= y <= TO and s in at:
        for m in h: kl[at[s], m] += 1
Ne, Nl = np.array([ne[s] for s in S])[:, None], np.array([nl[s] for s in S])[:, None]
c = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True); early = collections.defaultdict(list); cross = np.zeros((len(S), len(S)))
for n, cats in c.execute("select n, cats from papers where year <= ?", (CUT,)):
    x = cats.split()
    if x[0] in at:
        if n not in named: early[x[0]].append(n)
        for o in x[1:]:
            if o in at and o != x[0]: cross[at[x[0]], at[o]] += 1; cross[at[o], at[x[0]]] += 1
def text(n):  # the first two sentences; a sentence that names one of the methods is left out
    s = SENT.split(c.execute("select abstract from papers where n = ?", (int(n),)).fetchone()[0])[:2]; return " ".join(x for x in s if not any(r.search(x) for r in WAYS.values()))
pick = lambda v, k: [v[i] for i in rng.permutation(len(v))[:k]]
docs, tag = [], []
for s in S: docs += (p := pick(early[s], 400)); tag += [("s", at[s])] * len(p)
for (m, g), v in pos.items(): docs += (p := pick(v, 500)); tag += [("m", m, g)] * len(p)
T = [set(re.findall(r"[a-z]{3,}", text(n).lower())) for n in docs]; voc = {}; [voc.setdefault(w, len(voc)) for d in T for w in sorted(d)]
X = sp.csr_matrix((np.ones(sum(map(len, T))), ([i for i, d in enumerate(T) for _ in d], [voc[w] for d in T for w in d])), shape=(len(T), len(voc))); df = np.asarray(X.sum(0)).ravel(); X = (X[:, df >= 5] @ sp.diags(np.log(len(T) / df[df >= 5]))).tocsr(); X = (sp.diags(1 / np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel() + 1e-9)) @ X).tocsr()
kind = np.array([t[0] for t in tag]); sub = np.array([t[1] if t[0] == "s" else -1 for t in tag]); gs = np.array([G(S[t[1]]) if t[0] == "s" else t[2] for t in tag]); meth = np.array([t[1] if t[0] == "m" else -1 for t in tag]); sg = np.array([G(s) for s in S])
def fit(A, t, w, l2=.3):
    def f(p): z = A @ p[:-1] + p[-1]; e = w * (1 / (1 + np.exp(-z)) - t); return (w * (np.logaddexp(0, z) - t * z)).sum() + l2 * (p[:-1] ** 2).sum() / 2, np.append(A.T @ e + l2 * p[:-1], e.sum())
    return minimize(f, np.zeros(A.shape[1] + 1), jac=True, method="L-BFGS-B", options={"maxiter": 60}).x
A = np.full((len(S), len(W)), np.nan)
for g in sorted(set(sg)):
    I = np.flatnonzero((kind == "s") & (gs == g)); z0 = X[I]
    for m in range(len(W)):
        p = np.flatnonzero((meth == m) & (gs != g)); q = np.flatnonzero((kind == "s") & (gs != g)); w = np.zeros(len(p) + len(q)); t = np.r_[np.ones(len(p)), np.zeros(len(q))]; gg = np.r_[gs[p], gs[q]]
        for h in set(gs[p]):
            if (gs[p] == h).sum() >= 10:
                for v in (0, 1): k = (gg == h) & (t == v); w[k] = 1 / max(k.sum(), 1)
        if w.sum() == 0: continue
        z = z0 @ fit(X[np.r_[p, q]], t, w / w.sum() * 200)[:-1]
        for i in np.flatnonzero(sg == g): A[i, m] = z[sub[I] == i].mean()
early_rate = (ke + .5) / (Ne + 1); late_rate = (kl + .5) / (Nl + 1); C = cross / np.maximum(cross.sum(1, keepdims=True), 1); nb = np.log((C @ ke + .5) / (C @ Ne + 1)); allrate = ke.sum(0) / Ne.sum()
low = (early_rate <= allrate / 2) & np.isfinite(A) & (kl.sum(0) >= 100)  # hardly used there so far
E, L = np.log(early_rate), np.log(late_rate)
P = []  # pairs: same method, same group, both hardly use it, early rates within a factor 1.5
for m in range(len(W)):
    for g in set(sg):
        i = np.flatnonzero(low[:, m] & (sg == g)); P += [(i[a], i[b], m) for a in range(len(i)) for b in range(a) if abs(E[i[a], m] - E[i[b], m]) <= np.log(1.5) and L[i[a], m] != L[i[b], m]]
P = np.array(P); x, y, m = P.T; up = np.sign(L[x, m] - L[y, m]); hit = lambda M: np.where(M[x, m] == M[y, m], .5, np.sign(M[x, m] - M[y, m]) == up).astype(float)
def z(M):  # standard within the method, over the cells that count; a method with no spread gives 0
    v = np.where(low, M, np.nan); sd = np.nanstd(v, 0); ok = np.isfinite(sd) & (sd > 1e-9); return np.nan_to_num((M - np.nanmean(v, 0)) / np.where(ok, sd, 1)) * ok
def words(A): B = A - np.nanmean(A, 0); return B - np.nanmean(B, 1, keepdims=True)  # a subfield that looks open to every method gets no credit for it
habit = z(E) + z(nb); A2 = words(A); R = {"words of other fields": hit(A2), "neighbour subfields": hit(nb), "own early use": hit(E), "habit (own + neighbours)": hit(habit), "habit + words": hit(habit + z(A2))}
print(*sys.argv[1:], ":", len(S), "subfields,", int(low.sum()), "cells,", len(P), "pairs; groups", dict(collections.Counter(sg))); cnt = rng.multinomial(len(S), np.ones(len(S)) / len(S), 4000); w = cnt[:, x] * cnt[:, y]; q = lambda b: f"[{np.quantile(b, .025):+.3f}, {np.quantile(b, .975):+.3f}]"
for k, h in R.items(): print(f"{k:28} {h.mean():.3f} {q((w @ h) / w.sum(1))}")
b = R["habit + words"] - R["habit (own + neighbours)"]; print(f"words add to habit {b.mean():+.3f} {q((w @ b) / w.sum(1))}")
c0, c1 = [], []
for _ in range(500):
    o = np.arange(len(S))
    for g in set(sg): i = np.flatnonzero(sg == g); o[i] = i[rng.permutation(len(i))]
    B = words(A[o]); c0.append(hit(B).mean()); c1.append((hit(habit + z(B)) - R["habit (own + neighbours)"]).mean())
print(f"control: words {np.mean(c0):.3f} {q(c0)}, as good as the real one in {np.mean(np.array(c0) >= R['words of other fields'].mean()):.3f}; added {np.mean(c1):+.3f} {q(c1)}, as good in {np.mean(np.array(c1) >= b.mean()):.3f}")
for g in sorted(set(sg)): k = sg[x] == g; k.any() and print("  ", g, k.sum(), {n: round(float(h[k].mean()), 3) for n, h in R.items()})
for j, n in enumerate(W): k = m == j; k.sum() >= 20 and print("     ", n, k.sum(), round(float(R["words of other fields"][k].mean()), 2))
