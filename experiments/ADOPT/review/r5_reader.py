"""Own reader, new draws of papers. r5_reader.py SEED plain|strict|plant
strict: texts for training may not be cross-listed into the scored group. plant: a made-up word per method, rule in RULES.md."""
import sys, re, sqlite3; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2] / "SAMEWAY")); from base import *; from ways import WAYS, SENT, DB, group
import scipy.sparse as sp; from scipy.stats import rankdata
seed, how = int(sys.argv[1]), sys.argv[2]; rng = np.random.default_rng(1000 + seed); c = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True); at = {s: i for i, s in enumerate(S)}
_, U, _ = pickle.load(open(pathlib.Path(__file__).resolve().parents[3] / "scratch/adopt_uses.pkl", "rb")); gr = lambda s: group(s); named = set(); pos = collections.defaultdict(list)
for i, s, yr, hh in U:
    if yr <= 2015:
        named.add(i)
        for j in hh:
            if gr(s): pos[j, gr(s)].append(i)
free = collections.defaultdict(list)
for i, cats in c.execute("select n, cats from papers where year <= 2015"):
    s = cats.split()[0]
    if s in at and i not in named: free[at[s]].append(i)
D_ = []; sub = []; me = []; g_ = []
for i in range(n):
    for d in rng.permutation(free[i])[:400]: D_.append(int(d)); sub.append(i); me.append(-1); g_.append(sg[i])
for (j, g), v in sorted(pos.items()):
    for d in rng.permutation(v)[:500]: D_.append(int(d)); sub.append(-1); me.append(j); g_.append(g)
sub, me, g_ = map(np.array, (sub, me, g_)); toks = []; cg = []
for d in D_:
    a, cats, yr = c.execute("select abstract, cats, year from papers where n = ?", (d,)).fetchone(); assert yr <= 2015
    toks.append(set(re.findall(r"[a-z]{3,}", " ".join(q for q in SENT.split(a)[:2] if not any(r.search(q) for r in WAYS.values())).lower()))); cg.append({group(q) for q in cats.split()})
if how == "plant":
    rk = np.zeros((n, M))
    for j in range(M):
        for g in set(sg): i = np.flatnonzero((sg == g) & low[:, j]); rk[i, j] = (rankdata(L[i, j]) - 1) / max(len(i) - 1, 1)
    for t, s, j in zip(toks, sub, me):
        if s < 0:
            if rng.random() < .3: t.add(f"zz{j}")
        else: t.update(f"zz{q}" for q in np.flatnonzero(rng.random(M) < .05 + .25 * rk[s]))
voc = {}; r_, c_ = [], []
for i, t in enumerate(toks):
    for w in t: r_.append(i); c_.append(voc.setdefault(w, len(voc)))
X = sp.csr_matrix((np.ones(len(r_)), (r_, c_)), shape=(len(toks), len(voc))); df = np.asarray(X.sum(0)).ravel(); X = X[:, df >= 5] @ sp.diags(np.log(len(toks) / df[df >= 5])); X = sp.csr_matrix(sp.diags(1 / np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel() + 1e-9)) @ X); A = np.full((n, M), np.nan)
for g in np.unique(sg):
    ok = g_ != g
    if how == "strict": ok = ok & np.array([g not in q for q in cg])
    I = np.flatnonzero(sub >= 0); I = I[sg[sub[I]] == g]
    for j in range(M):
        a, b = np.flatnonzero(ok & (me == j)), np.flatnonzero(ok & (sub >= 0)); w = []; idx = []; t = []
        for h in np.unique(g_[a]):
            p, q = a[g_[a] == h], b[g_[b] == h]
            if len(p) >= 10 and len(q): idx += [p, q]; w += [np.full(len(p), 1 / len(p)), np.full(len(q), 1 / len(q))]; t += [np.ones(len(p)), -np.ones(len(q))]
        if not idx: continue
        idx, w, t = map(np.concatenate, (idx, w, t)); w *= 200 / w.sum(); B = X[idx]
        def f(p): u = t * (B @ p[:-1] + p[-1]); e = -w * t / (1 + np.exp(u)); return (w * np.logaddexp(0, -u)).sum() + .15 * p[:-1] @ p[:-1], np.r_[B.T @ e + .3 * p[:-1], e.sum()]
        p = minimize(f, np.zeros(X.shape[1] + 1), jac=True, method="L-BFGS-B", options={"maxiter": 60}).x; A[:, j] = np.where(sg == g, np.bincount(sub[I], X[I] @ p[:-1], n) / np.maximum(np.bincount(sub[I], minlength=n), 1), A[:, j])
pickle.dump(A, open(pathlib.Path(__file__).resolve().parent / f"A_{how}_{seed}.pkl", "wb")); F.clear(); V = words(A); F.update({"words": V, "habit": H, "habit+words": H + Z(V)}); print("#", *sys.argv[1:])
x, y, m = P.T; s = np.sqrt(1 / (kl[x, m] + .5) + 1 / (kl[y, m] + .5)); table("registered", L, P); table("plain rates", kl / Nl, P); table("clear", L, P[np.abs(L[x, m] - L[y, m]) >= 2 * s])
