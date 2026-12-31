"""Own code on the kept tables: scores, ranges, ceiling, fairer measures. Rules: RULES.md."""
import pickle, pathlib, numpy as np, warnings, collections; warnings.filterwarnings("ignore")
from scipy.optimize import minimize
D = pickle.load(open(pathlib.Path(__file__).resolve().parent / "tables.pkl", "rb")); S, W, A, ke, kl, Ne, Nl, nb, sg = (D[k] for k in "S W A ke kl Ne Nl nb sg".split()); n, M = A.shape; rng = np.random.default_rng(7)
er, lr = (ke + .5) / (Ne + 1), (kl + .5) / (Nl + 1); E, L = np.log(er), np.log(lr); low = (er <= ke.sum(0) / Ne.sum() / 2) & np.isfinite(A) & (kl.sum(0) >= 100)
assert (low == D["low"]).all()
P = np.array([(a, b, m) for m in range(M) for a in range(n) for b in range(a) if sg[a] == sg[b] and low[a, m] and low[b, m] and abs(E[a, m] - E[b, m]) <= np.log(1.5)]); 
def Z(V): v = np.where(low, V, np.nan); s = np.nanstd(v, 0); s[~(s > 1e-9)] = np.inf; return np.nan_to_num((V - np.nanmean(v, 0)) / s)
def words(A): B = A - np.nanmean(A, 0); return B - np.nanmean(B, 1, keepdims=True)
H = Z(E) + Z(nb); F = {"words": words(A), "words, subfield mean kept": A, "own": E, "neighbours": nb, "habit": H, "habit+words": H + Z(words(A))}
def hits(V, T, P): x, y, m = P.T; a, b = V[x, m] - V[y, m], T[x, m] - T[y, m]; return np.where(np.isclose(a, 0, atol=1e-12), .5, a * b > 0).astype(float)
ci = lambda b: f"[{np.nanquantile(b, .025):.3f}, {np.nanquantile(b, .975):.3f}]"
def draws(k, how, P):
    x, y, m = P.T
    if how == "product": c = rng.multinomial(n, np.ones(n) / n, k)
    else:
        c = np.zeros((k, n), int)
        for g in set(sg): i = np.flatnonzero(sg == g); c[:, i] = rng.multinomial(len(i), np.ones(len(i)) / len(i), k)
    w = c[:, x] * c[:, y]
    if how == "both": w = w * rng.multinomial(M, np.ones(M) / M, k)[:, m]
    return w
def table(name, T, P, k=4000):
    P = P[T[P[:, 0], P[:, 2]] != T[P[:, 1], P[:, 2]]]; w = draws(k, "product", P); s = w.sum(1); print(f"-- {name}: {len(P)} pairs, {len(set(P[:, :2].ravel()))} subfields"); r = {}
    for f, V in F.items(): r[f] = h = hits(V, T, P); print(f"   {f:28}{h.mean():.3f} {ci(w @ h / s)}")
    b = r["habit+words"] - r["habit"]; print(f"   {'words added to habit':28}{b.mean():+.3f} {ci(w @ b / s)}"); return P, r
P0, r0 = table("registered", L, P); h = r0["words"]; x, y, m = P0.T
print("== intervals for words"); 
for how in ("product", "group", "both"):
    for rep in range(3): w = draws(8000, how, P0); b = w @ h / w.sum(1); print(f"   {how:9}{ci(b)} se {b.std():.4f} share<=.5 {np.mean(b <= .5):.3f}")
c = rng.multinomial(M, np.ones(M) / M, 8000)[:, m]; b = c @ h / c.sum(1); print(f"   methods only {ci(b)} se {b.std():.4f}")
J = np.array([h[(x != i) & (y != i)].mean() for i in range(n)]); se = np.sqrt((n - 1) / n * ((J - J.mean()) ** 2).sum()); print(f"   jackknife se {se:.4f}: [{h.mean() - 1.96 * se:.3f}, {h.mean() + 1.96 * se:.3f}]; leave-one-out {J.min():.3f} ({S[J.argmin()]}) to {J.max():.3f} ({S[J.argmax()]})")
cn = np.bincount(np.r_[x, y], minlength=n); print("   pairs per subfield, top:", [(S[i], int(cn[i])) for i in np.argsort(-cn)[:6]], "top ten in", f"{np.mean(np.isin(x, np.argsort(-cn)[:10]) | np.isin(y, np.argsort(-cn)[:10])):.2f}", "of pairs")
mg = collections.defaultdict(list); [mg[k].append(v) for k, v in zip(zip(m, sg[x]), h)]; print(f"   every method x group equal: {np.mean([np.mean(v) for v in mg.values()]):.3f}; every method equal: {np.mean([h[m == j].mean() for j in set(m)]):.3f}")
print("== ceiling"); kl = kl.astype(int); Ni = Nl.astype(int); acc = collections.defaultdict(list)
def shrink():  # gamma prior per method and group, by moments, over the cells that count
    R = lr.copy()
    for j in range(M):
        for g in set(sg):
            i = np.flatnonzero(low[:, j] & (sg == g))
            if len(i) < 3: continue
            r = kl[i, j] / Ni[i, 0]; mu = kl[i, j].sum() / Ni[i, 0].sum(); mu = max(mu, 1e-7); v = max(np.average((r - mu) ** 2 - mu / Ni[i, 0], weights=Ni[i, 0]), (.1 * mu) ** 2); a = mu * mu / v; R[i, j] = (kl[i, j] + a) / (Ni[i, 0] + a / mu)
    return R
R = shrink()
for _ in range(200):
    a = rng.binomial(kl, .5); La, Lb = (np.log((q + .5) / (Nl / 2 + 1)) for q in (a, kl - a)); Q = P[Lb[P[:, 0], P[:, 2]] != Lb[P[:, 1], P[:, 2]]]; acc["half orders, half judges"].append(hits(La, Lb, Q).mean())
    q = rng.poisson(R * Nl); Lq = np.log((q + .5) / (Nl + 1)); Q = P[Lq[P[:, 0], P[:, 2]] != Lq[P[:, 1], P[:, 2]]]; acc["CEILING true rate orders, redrawn counts judge"].append(hits(R, Lq, Q).mean())
for k, v in acc.items(): print(f"   {k:48}{np.mean(v):.3f}")
kx, ky = kl[x, m], kl[y, m]; print("   later papers naming the method, per cell, quartiles:", np.quantile(kl[low], [.1, .25, .5, .75, .9]), "; early:", np.quantile(ke[low], [.25, .5, .75]))
print("== fairer (exploratory)"); d = np.abs(L[P[:, 0], P[:, 2]] - L[P[:, 1], P[:, 2]]); s = np.sqrt(1 / (kl[P[:, 0], P[:, 2]] + .5) + 1 / (kl[P[:, 1], P[:, 2]] + .5)); print("share of pairs with clearly different later rates", round(np.mean(d >= 2 * s), 3))
Pc, rc = table("clear pairs (MAIN exploratory)", L, P[d >= 2 * s]); table("growth", L - E, P)
print("== weights fitted, judged on held-out subfields"); zz = [Z(E), Z(nb), Z(words(A))]
def go(P, name):
    x, y, m = P.T; X = np.array([q[x, m] - q[y, m] for q in zz]).T; t = np.sign(L[x, m] - L[y, m]); out = []; co = []
    for _ in range(50):
        f = rng.integers(0, 5, n)
        for k in range(5):
            tr, te = (f[x] != k) & (f[y] != k), (f[x] == k) & (f[y] == k)
            if te.sum() < 5: continue
            o = []
            for cols in ([0, 1], [0, 1, 2]):
                B = X[tr][:, cols] * t[tr, None]; p = minimize(lambda p: np.logaddexp(0, -B @ p).mean() + 1e-3 * p @ p, np.zeros(len(cols))).x; o.append((X[te][:, cols] @ p * t[te] > 0).sum())
            out.append((*o, te.sum())); co.append(p)
    o = np.array(out).sum(0); print(f"   {name}: habit {o[0] / o[2]:.3f}, with words {o[1] / o[2]:.3f}; weights own, neighbours, words {np.mean(co, 0).round(3)}")
go(P0, "all pairs"); go(Pc, "clear pairs")
w = draws(400, "product", P0); X = np.array([q[x, m] - q[y, m] for q in zz]).T * np.sign(L[x, m] - L[y, m])[:, None]; co = [minimize(lambda p: (v * np.logaddexp(0, -X @ p)).sum() / v.sum() + 1e-3 * p @ p, np.zeros(3)).x for v in w]; print("   weight ranges, subfields drawn:", [ci(q) for q in np.array(co).T])
