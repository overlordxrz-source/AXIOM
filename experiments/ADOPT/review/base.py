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
