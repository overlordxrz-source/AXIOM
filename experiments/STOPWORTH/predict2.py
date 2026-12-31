"""STOPWORTH, second round: predictions made after k = 1/2 missed, for cases not yet run. (A) gap world: |d| flat on (.2, 1), no ties: limits reachable; (B) mean path growth for k near 1/2"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from predict import kl, two, L10
G = .2
def gap(p):  # p(d) = chance of answer 1
    f = lambda a: two(p(a), p(-G)) / kl(a, -G); return (quad(f, G, .5)[0] + quad(f, .5, 1)[0]) / (1 - G)
e = np.concatenate([[0], 1e-9 * 1.25 ** np.arange(0, 93)]); e = np.unique(np.concatenate([e[e < 1], [1]])); x, w = leggauss(16)
X = np.concatenate([(b - a) / 2 * x + (a + b) / 2 for a, b in zip(e, e[1:])]); W = np.concatenate([(b - a) / 2 * w for a, b in zip(e, e[1:])])
def stop(a, lc, p, f):
    up, un, q, r = np.log1p(X), np.log1p(-X), p(X) * f(X) * W, p(-X) * f(X) * W
    def g(n):
        h, t = n * (1 + a) / 2, n * (1 - a) / 2; m = h * np.log1p(a) + t * np.log1p(-a); P, Q = np.exp(h * up + t * un - m) * q, np.exp(np.clip(h * un + t * up - m, -700, 700)) * r
        return np.log((X * Q).sum() / (P.sum() + Q.sum()) + 1e-300) - lc
    hi = 1.
    while g(hi) > 0: hi *= 2
    return brentq(g, 0, hi) if g(0) > 0 else 0.
def saved(k, C, j, f):
    p = lambda s: (lambda d: (1 + s * C * np.sign(d) * np.abs(d) ** k) / 2); lc = -j * L10; lo = np.log(3) - j * L10 / 3; s = 0
    for v, wi in zip(*leggauss(60)):  # flat in log a
        a = np.exp((v + 1) / 2 * (0 - lo) + lo); pa = p(1)(a); s += wi * (0 - lo) / 2 * a * 2 * f(a) * (stop(a, lc, lambda d: 0 * d + 1, f) - pa * stop(a, lc, p(1), f) - (1 - pa) * stop(a, lc, p(-1), f))
    return s
flat, peak = (lambda d: 0 * d + .5), (lambda d: 1 - np.abs(d))
if __name__ == '__main__':
    print('(A) gap world, limits:', *(f'leader k = {k}: {gap(lambda d: (1 + .8 * np.sign(d) * abs(d) ** k) / 2):.4f};' for k in (0, .5, 1, 2)), f'size 9 in 10: {gap(lambda d: .1 + .8 * (abs(d) > .5)):.4f}; size 7 in 10: {gap(lambda d: .3 + .4 * (abs(d) > .5)):.4f}')
    print(f'    size certain, per tenfold: {L10 * quad(lambda a: 1 / kl(a, -G) - 1 / kl(a, -.5), .5, 1)[0] / (1 - G):.4f}')
    print('(B) mean path, tries added per tenfold fall of the price, at 1e-6, 1e-7, then far beyond any exact run')
    for n, k, C, f, lim in (('flat, k = .5, C = .8 (seen: .741 .727)', .5, .8, flat, .64 / 3 * L10), ('peaked, k = .5, C = .8 (seen: 1.420 1.446)', .5, .8, peak, 1.28 / 3 * L10), ('flat, k = .5, C = .4 (new)', .5, .4, flat, .16 / 3 * L10), ('flat, k = .6, C = .8 (new)', .6, .8, flat, 0), ('peaked, k = .4, C = .5 (new)', .4, .5, peak, np.nan)):
        s = {j: saved(k, C, j, f) for j in (5, 6, 7, 11, 12, 17, 18)}; print(f'    {n:<44} {s[6] - s[5]:.3f} {s[7] - s[6]:.3f} | 1e-12 {s[12] - s[11]:.3f} | 1e-18 {s[18] - s[17]:.3f} | limit {lim:.3f}', flush=True)
