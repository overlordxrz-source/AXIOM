"""Test side of X12. Every arm must TRANSLATE a reading from a new surface into the known attributes x; the known rule then answers. No arm sees x, h or the surface's definition.
Told to every arm: the population (4,000 items), the rule, 128 unlabelled readings, and k correspondence examples (x, reading) when k > 0."""
import sys, warnings, numpy as np, torch; sys.path.insert(0, 'experiments/x12'); from x12 import *
from scipy.optimize import linear_sum_assignment
from sklearn.decomposition import FastICA
from sklearn.manifold import Isomap
warnings.filterwarnings('ignore'); QG = (np.arange(64) + .5) / 64
class Pop:
    def __init__(s, world, rng): s.x = WORLD[world](rng, 4000); s.q = np.quantile(s.x, QG, 0)
    def canon(s, u, Z):
        """put estimates into the population's frame: choose among the 48 symmetries by the fit of the three marginals, then match quantiles. u: pool estimates, Z: list of arrays to transform"""
        v = np.quantile(u, QG, 0); sd = v.std(0) + 1e-9; v0 = (v - v.mean(0)) / sd; qs = (s.q - s.q.mean(0)) / s.q.std(0); up = np.abs(v0[:, :, None] - qs[:, None]).mean(0); dn = np.abs(-v0[::-1][:, :, None] - qs[:, None]).mean(0)
        i, j = linear_sum_assignment(np.minimum(up, dn)); out = []
        for z in Z:
            o = np.empty_like(z)
            for a, b in zip(i, j): g = 1 if up[a, b] <= dn[a, b] else -1; vv = v[:, a] if g == 1 else -v[::-1, a]; o[:, b] = np.interp(g * z[:, a], vv + np.arange(64) * 1e-9, s.q[:, b])
            out.append(o)
        return out
LG = (1e-3, 1e-2, 1e-1, 1., 10., 100., 1e4)
def ridge(F, Y, G, l):
    """ridge with a free intercept: fitted on (F, Y), applied to G"""
    c, m = F.mean(0), Y.mean(0); A = F - c; return m + (G - c) @ A.T @ np.linalg.solve(A @ A.T + l * np.eye(len(F)), Y - m)
def loo(F, Y, l):
    """leave-one-out residuals of ridge(), exact (checked against explicit refits in tests/test_x12_align.py)"""
    n = len(F); A = F - F.mean(0); K = A @ A.T; Hh = np.ones((n, n)) / n + K @ np.linalg.inv(K + l * np.eye(n)); return (Y - Hh @ Y) / (1 - np.diag(Hh))[:, None]
def turn(E_, drop=None):
    """most likely symmetry given squared errors E_ [48, k]. 'As given' counts as likely as the 47 turned versions together (Gaussian error, variance .03), so one noisy example cannot throw a good guess away"""
    return int(np.argmin(E_.sum(1) / .06 - (0 if drop is None else E_[:, drop] / .06) + np.where(np.arange(48) > 0, np.log(47), 0.)))
def shot(bases, feats, kx, kf, kb):
    """few-correspondence fitter shared by all arms. bases: name -> zero-example estimates for the questions; kb: the same at the k examples; feats/kf: features. Options: a base turned by the symmetry that best fits
    the examples, with or without a ridge correction of its residual; or a ridge fit from scratch. The option with the best leave-one-out error wins. Each fold repeats the whole fit, the choice of symmetry included."""
    best, k = (9e9, None), len(kx); mse = lambda r: float((r ** 2).mean())
    def offer(s, f):
        nonlocal best
        if s < best[0]: best = (s, f)
    for n, b in bases.items():
        T = np.stack([act(h, kb[n]) for h in H]); E_ = ((T - kx) ** 2).sum(2); j = turn(E_); fo = np.array([turn(E_, i) for i in range(k)]); offer(mse(kx - T[fo, np.arange(k)]), (n, j, None, 0))
        if k >= 4:
            for m in feats:
                for l in LG:
                    r = np.empty_like(kx)
                    for q in set(fo.tolist()): r[fo == q] = loo(kf[m], kx - T[q], l)[fo == q]
                    offer(mse(r), (n, j, m, l))
    if k >= 4:
        for m in feats:
            for l in LG: offer(mse(loo(kf[m], kx, l)), (None, 0, m, l))
    n, j, m, l = best[1]
    if n is None: return ridge(kf[m], kx, feats[m], l)
    z = act(H[j], bases[n]); return z if m is None else z + ridge(kf[m], kx - act(H[j], kb[n]), feats[m], l)
def feature(z, U):
    """raw, kernel and hand-made descriptions of readings, scaled on the pool"""
    f = lambda a, b: E.blocks((a, b)); V = np.linalg.svd(U - U.mean(0), full_matrices=False)[2][:3].T; pu = (U - U.mean(0)) @ V; sd = pu.std(0) + 1e-9; ex = lambda q: np.concatenate([(p := (q - U.mean(0)) @ V / sd), p ** 2, p[:, [0]] * p[:, [1]], p[:, [0]] * p[:, [2]], p[:, [1]] * p[:, [2]]], 1)
    return dict(raw=f(z, U), kernel=f(E.rff(z, 1.), E.rff(U, 1.)), kernel_wide=f(E.rff(z, 2.5), E.rff(U, 2.5)), pca2=f(ex(z), ex(U)))
def krr(A, Y, B, l=1e-2):
    """smooth extension of pool estimates Y (at readings A) to readings B"""
    s = np.median(E.Memory.dist(A, A)) + 1e-9; k = lambda a, b: np.exp(-E.Memory.dist(a, b) / s); m = Y.mean(0); return m + k(B, A) @ np.linalg.solve(k(A, A) + l * np.eye(len(A)), Y - m)
def ica(u, Z):
    f = FastICA(3, whiten='unit-variance', max_iter=400, tol=1e-3, random_state=0).fit(u); return f.transform(u), [f.transform(z) for z in Z]
def conventional(U, Z, pop, rng):
    """zero-example translators. Each returns pool estimates and estimates for every array in Z"""
    out = {}; V = np.linalg.svd(U - U.mean(0), full_matrices=False)[2][:3].T; pu = (U - U.mean(0)) @ V
    for n, go in dict(pca=lambda: (pu, [(z - U.mean(0)) @ V for z in Z]), ica=lambda: ica(pu, [(z - U.mean(0)) @ V for z in Z])).items(): out[n] = go()
    try:
        iso = Isomap(n_neighbors=10, n_components=3).fit(U); e = iso.embedding_; out['isomap'] = (e, [iso.transform(z) for z in Z]); out['isomap_ica'] = ica(e, out['isomap'][1])
        D = iso.dist_matrix_
    except Exception: D = np.sqrt(E.Memory.dist(U, U)); out['isomap'] = out['pca']; out['isomap_ica'] = out['ica']
    out = {n: (lambda r: (r[0], r[1:]))(pop.canon(a, [a, *b])) for n, (a, b) in out.items()}
    g = gw(D, pop.x[rng.permutation(4000)[:128]], rng, [out[n][0] for n in ('ica', 'isomap_ica')]); out['gw'] = (g, [krr(U, g, z) for z in Z]); return out
def sink(C, eps, it=60):
    K = np.exp(-(C - C.min()) / eps) + 1e-300; n = len(C); u = np.ones(n); v = np.ones(n)
    for _ in range(it): u = 1 / n / (K @ v); v = 1 / n / (K.T @ u)
    return u[:, None] * K * v
def gw(D, X, rng, starts):
    """entropic Gromov-Wasserstein: match the pool to population items so that distances agree. Started from random couplings and from the other aligners' solutions; lowest distortion wins"""
    A = D / D.mean(); d = np.sqrt(E.Memory.dist(X, X)); B = d / d.mean(); n = len(A); a2, b2 = (A ** 2).mean(1), (B ** 2).mean(1); best = (9e9, None); T0 = [sink(E.Memory.dist(s, X) * 20, .5) for s in starts] + [sink(rng.random((n, n)), .5) for _ in range(6)]
    for T in T0:
        for eps in (.05, .02, .01):
            for _ in range(12): T = sink(a2[:, None] + b2[None] - 2 * A @ T @ B.T, eps, 30)
        c = float(((a2[:, None] + b2[None] - 2 * A @ T @ B.T) * T).sum()); best = min(best, (c, T), key=lambda t: t[0])
    return best[1] @ X * n
class Bank:
    """memory: stored surfaces of every trained kind, each with 1,000 told examples. The stored surface whose unlabelled readings look most like the new pool decodes it (4 nearest neighbours). Channels are compared in order"""
    def __init__(s, makers, world, rng, per=96):
        s.S = [];
        for mk in makers:
            for _ in range(per): I = Surf(mk, world, rng); x = I.w(rng, 1000); s.S.append((I(x), x))
    def translate(s, U, Z):
        g = [np.sqrt(np.maximum(E.Memory.dist(U[:64], r[:256]), 0)).min(1).mean() for r, _ in s.S]; r, x = s.S[int(np.argmin(g))]
        def dec(z): d = E.Memory.dist(z, r); j = np.argpartition(d, 4, 1)[:, :4]; w = 1 / (np.take_along_axis(d, j, 1) + 1e-4); return (x[j] * w[..., None]).sum(1) / w.sum(1, keepdims=True)
        return dec(U), [dec(z) for z in Z]
class Reader:
    """reads x out of a network's description through the reference surface only: fitted on 3,000 population items shown on it (attributes known there)"""
    def __init__(s, net, world, rng):
        s.net = net; P = Surf(plain, world, rng, H[0]); x = P.w(rng, 3000); f = s.phi(P(x), P.U); s.mu, s.sd = f.mean(0), f.std(0).mean() + 1e-9; r = np.random.default_rng(1204); s.O, s.p = r.normal(size=(E.M, 400)) / E.M ** .5 * .7, r.uniform(0, 6.283, 400); F = s.lift(f); s.m = x.mean(0); s.W = np.linalg.solve(F.T @ F + 1. * np.eye(F.shape[1]), F.T @ (x - s.m))
    def phi(s, r, U):
        with torch.no_grad(): return s.net(torch.tensor(r)[None], torch.tensor(U[:NS])[None])[0].numpy().astype(float)
    def lift(s, f): z = (f - s.mu) / s.sd; return np.c_[z, np.cos(z @ s.O + s.p) * 2 ** .5 / 4]
    def __call__(s, U, Z): return np.clip(s.lift(s.phi(U, U)) @ s.W + s.m, 0, 1), [np.clip(s.lift(s.phi(z, U)) @ s.W + s.m, 0, 1) for z in Z]
class Direct(Reader):
    """the told system as it was trained to be used: its own attribute head, no reference surface"""
    def __init__(s, net, hd): s.net, s.O = net, None; s.b, s.w = hd.bias.detach().numpy().astype(float), hd.weight.detach().numpy().astype(float).T
    def read(s, z, U): return np.clip((s.phi(z, U) @ s.w + s.b) / 2 + .5, 0, 1)
    def __call__(s, U, Z): return s.read(U, U), [s.read(z, U) for z in Z]
