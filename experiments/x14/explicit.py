"""Part B's conventional rival, for fixed surfaces only: no network. Fit one kernel-ridge map per link on paired readings (1-2, 2-3, 3-4, as the chains are paired), apply them one after the other, compare in the last surface's own readings.
NP pairs per link, the middle stops drawn at random; the link across the middle follows the twist."""
import sys; sys.path.insert(0, 'experiments/x14'); from x14 import *; NP = 1024
def fit(X, Y, rng):
    """kernel ridge with a Gaussian kernel; width and penalty by 4-fold error"""
    mx, sx, my, sy = X.mean(0), X.std(0).mean() + 1e-9, Y.mean(0), Y.std(0).mean() + 1e-9; X, Y = (X - mx) / sx, (Y - my) / sy; D = E.Memory.dist(X, X); md = np.median(D); fo = rng.integers(4, size=len(X)); best = (9e9,)
    for g in (.1, .3, 1., 3.):
        K = np.exp(-g * D / md)
        for l in (1e-6, 1e-4, 1e-2, 1.):
            e = np.mean([((K[np.ix_(fo == k, fo != k)] @ np.linalg.solve(K[np.ix_(fo != k, fo != k)] + l * np.eye((fo != k).sum()), Y[fo != k]) - Y[fo == k]) ** 2).mean() for k in range(4)])
            if e < best[0]: best = (e, g, l)
    _, g, l = best; a = np.linalg.solve(np.exp(-g * D / md) + l * np.eye(len(X)), Y); return lambda z: np.exp(-g * E.Memory.dist((z - mx) / sx, X) / md) @ a * sy + my
class Explicit:
    def __init__(s, seed, world='asym'): s.seed, s.W, s.w, s.G, s.N, s.c = seed, WORLD[world], world, groups(seed), nodes(seed), {}
    def link(s, a, p, b, q, k):
        """map from surface p of group a to surface q of group b; k = 1 or 2 is the twist used if the link crosses the middle"""
        t = k if a < 2 <= b else 0; key = (a, p, b, q, t)
        if key not in s.c:
            r = np.random.default_rng([s.seed, 1415, a, p, b, q]); I, J = show(s.N[s.G[a][p]], s.w, r, True), show(s.N[s.G[b][q]], s.w, r, True); x = s.W(r, NP); s.c[key] = fit(I(x), J(twist(s.seed, t)(x) if t else x), r)
        return s.c[key]
    def __call__(s, ZI, a, p, b, q, k):
        r = np.random.default_rng([s.seed, 1416, a, p, b, q]); stops = [(a, p)] + [(g, int(r.integers(4))) for g in range(a + 1, b)] + [(b, q)]
        for u, v in zip(stops, stops[1:]): ZI = s.link(*u, *v, k)(ZI)
        return ZI
if __name__ == '__main__':          # check on the pilot seed: percentile of twist 1's, twist 2's and the natural partner at the endpoints
    from test14 import pct; t = time.time(); X = Explicit(90); T = twist(90, 1), twist(90, 2); o = []
    for p in range(4):
        for q in range(4):
            r = np.random.default_rng([90, 1417, p, q]); I, J = show(X.N[X.G[0][p]], 'asym', r, True), show(X.N[X.G[3][q]], 'asym', r, True); x = X.W(r, 64); o.append([[pct(X(I(x), 0, p, 3, q, k), J(f(x))) for f in (T[0], T[1], lambda v: v)] for k in (1, 2)])
    print('explicit chain, seed 90, endpoints; rows: fitted with twist 1, twist 2; columns: partner by twist 1, twist 2, natural'); print(np.mean(o, 0).round(1), round(time.time() - t), 's')
