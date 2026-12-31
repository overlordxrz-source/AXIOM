"""After r3: pairs judged without any later paper; ceiling with plain rates; attainable from 2016-2020; control for clear pairs."""
import sys; from base import *
x, y, m = P.T; kx, ky = kl[x, m], kl[y, m]; P0 = P[L[x, m] != L[y, m]]; x, y, m = P0.T; kx, ky = kl[x, m], kl[y, m]; z0 = (kx == 0) & (ky == 0)
print("pairs with no later paper on either side:", int(z0.sum()), f"{z0.mean():.3f}; at most 2 papers together {np.mean(kx + ky <= 2):.3f}; at most 5 {np.mean(kx + ky <= 5):.3f}; no EARLY paper on either side {np.mean((ke[x, m] == 0) & (ke[y, m] == 0)):.3f}")
F["size only: fewer later papers"] = -np.repeat(np.log(Nl), M, 1); F["size only: fewer early papers"] = -np.repeat(np.log(Ne), M, 1); F["plain early rate"] = ke / Ne
r = {f: hits(V, L, P0) for f, V in F.items()}; print("inside the no-paper pairs:", {f: round(h[z0].mean(), 3) for f, h in r.items()})
table("registered, with size", L, P); table("without the no-paper pairs", L, P0[~z0]); T = kl / Nl; table("plain rates k/N", T, P)
R = lr.copy(); kl = kl.astype(int); Ni = Nl.astype(int)
for j in range(M):
    for g in set(sg):
        i = np.flatnonzero(low[:, j] & (sg == g))
        if len(i) < 3: continue
        rr = kl[i, j] / Ni[i, 0]; mu = max(kl[i, j].sum() / Ni[i, 0].sum(), 1e-7); v = max(np.average((rr - mu) ** 2 - mu / Ni[i, 0], weights=Ni[i, 0]), (.1 * mu) ** 2); a = mu * mu / v; R[i, j] = (kl[i, j] + a) / (Ni[i, 0] + a / mu)
G0 = {}; 
for j in range(M):
    for g in set(sg):
        i = np.flatnonzero(low[:, j] & (sg == g))
        if len(i) >= 3: rr = max(kl[i, j].sum() / Ni[i, 0].sum(), 1e-7); G0[j, g] = (rr, max((np.average((kl[i, j] / Ni[i, 0] - rr) ** 2 - rr / Ni[i, 0], weights=Ni[i, 0])), (.1 * rr) ** 2))
def one(T, V): Q = P[T[P[:, 0], P[:, 2]] != T[P[:, 1], P[:, 2]]]; return hits(V, T, Q).mean()
a = collections.defaultdict(list)
for _ in range(200):
    q = rng.poisson(R * Nl); a["shrunk rates order, redrawn plain rates judge"].append(one(q / Nl, R)); a["  same, judged the registered way"].append(one((q + .5) / (Nl + 1), R))
    t = R.copy()
    for (j, g), (mu, v) in G0.items(): i = np.flatnonzero(low[:, j] & (sg == g)); t[i, j] = rng.gamma(mu * mu / v, v / mu, len(i)) + 1e-12
    q = rng.poisson(t * Nl); a["CEILING fresh true rates order, plain rates judge"].append(one(q / Nl, t)); a["  same, judged the registered way "].append(one((q + .5) / (Nl + 1), t))
    b = rng.binomial(kl, .5); a["half orders, half judges, plain rates"].append(one((kl - b) / Nl, b / Nl))
for k, v in a.items(): print(f"   {k:50}{np.mean(v):.3f}")
import pickle as pk; Wn, U, base = pk.load(open(pathlib.Path(__file__).resolve().parents[3] / "scratch/adopt_uses.pkl", "rb")); at = {s: i for i, s in enumerate(S)}; k1, k2, n1, n2 = np.zeros((n, M)), np.zeros((n, M)), np.zeros((n, 1)), np.zeros((n, 1)); ch = np.zeros((n, M))
for _, s, yr, hh in U:
    if s in at:
        for j in hh: (ch if yr <= 2015 else k1 if yr <= 2020 else k2)[at[s], j] += 1
for (s, yr), v in base.items():
    if s in at and yr > 2015: (n1 if yr <= 2020 else n2)[at[s]] += v
print("own recount equal:", (ch == ke).all(), (k1 + k2 == kl).all(), (n1 + n2 == Nl).all()); print(f"   2016-2020 orders, 2021-2026 judges, plain: {one(k2 / n2, k1 / n1):.3f}; registered way {one((k2 + .5) / (n2 + 1), (k1 + .5) / (n1 + 1)):.3f}")
Pa, Pb, Pm = P.T; d = np.abs(L[Pa, Pm] - L[Pb, Pm]) >= 2 * np.sqrt(1 / (kl[Pa, Pm] + .5) + 1 / (kl[Pb, Pm] + .5)); Q = P[d]; real = hits(F["words"], L, Q).mean(); real0 = hits(F["words"], T, P[T[Pa, Pm] != T[Pb, Pm]]).mean(); c, c0 = [], []
for _ in range(1000):
    o = np.arange(n)
    for g in np.unique(sg): i = np.flatnonzero(sg == g); o[i] = i[rng.permutation(len(i))]
    B = words(A[o]); c.append(hits(B, L, Q).mean()); c0.append(hits(B, T, P[T[Pa, Pm] != T[Pb, Pm]]).mean())
print(f"control, clear pairs: {np.mean(c):.3f} {ci(c)}, as good as {real:.3f} in {np.mean(np.array(c) >= real):.3f}; plain rates: {np.mean(c0):.3f}, as good as {real0:.3f} in {np.mean(np.array(c0) >= real0):.3f}")
for th in (1, 1.5, 2, 2.5, 3):
    s_ = np.sqrt(1 / (kl[Pa, Pm] + .5) + 1 / (kl[Pb, Pm] + .5)); q = P[np.abs(L[Pa, Pm] - L[Pb, Pm]) >= th * s_]; h = hits(F["words"], L, q); w = draws(4000, "product", q); wb = draws(4000, "both", q); print(f"   threshold {th}: {len(q)} pairs {h.mean():.3f} {ci(w @ h / w.sum(1))}, methods drawn too {ci(wb @ h / wb.sum(1))}")
h = hits(F["words"], L, Q); print("   clear pairs by group", {str(g): (int((sg[Q[:, 0]] == g).sum()), round(h[sg[Q[:, 0]] == g].mean(), 2)) for g in np.unique(sg[Q[:, 0]])}, "by method", {W[j]: (int((Q[:, 2] == j).sum()), round(h[Q[:, 2] == j].mean(), 2)) for j in np.unique(Q[:, 2])})
