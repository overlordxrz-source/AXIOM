"""STOPWORTH: what the formulas foretell, before any exact calculation. Differences d uniform on (-1, 1); a try is a coin, +1 with chance (1 + d)/2."""
import numpy as np
from scipy.integrate import quad
L10 = np.log(10)
def kl(a, b): return sum((1 + s * a) / 2 * np.log((1 + s * a) / (1 + s * b)) for s in (1, -1) if 1 + s * a > 0)  # one try, true a against b
def two(p, q): return sum(x * np.log(x / y) for x, y in ((p, q), (1 - p, 1 - q)) if x > 0)
if __name__ == '__main__':
    lead = lambda k, c: quad(lambda a: two((1 + c * a ** k) / 2, .5) / kl(a, 0), 0, 1, limit=400)[0]
    print('W = E[ KL(answer | d ; answer | 0 on the other side) / KL(one try | d ; one try | 0) ], tries saved in the limit')
    for k in (.75, 1, 2): print(f'  names the leader with chance (1 + .8 d^{k})/2: {lead(k, .8):.3f}')
    print(f'  names the leader 9 in 10 if |d| > 1/2, coin toss below: {quad(lambda a: two(.9, .5) / kl(a, 0), .5, 1)[0]:.3f}')
    print(f'  says whether |d| > 1/2, right 9 in 10: {quad(lambda a: two(.9, .1) / kl(a, 0), .5, 1)[0]:.3f}')
    print(f'  says whether |d| > 1/2, right 7 in 10: {quad(lambda a: two(.7, .3) / kl(a, 0), .5, 1)[0]:.3f}')
    print('growth per tenfold fall of the price')
    print(f'  k = 1/2, c = .8: + {.8 ** 2 / 3 * L10:.3f} tries;  k = 1/4: x {10 ** (1 / 6):.3f};  k = 0: x {10 ** (1 / 3):.3f} (a share)')
    print(f'  says for certain whether |d| > 1/2: + {L10 * quad(lambda a: 1 / kl(a, 0) - 1 / kl(a, -.5), .5, 1)[0]:.3f} tries (reached slowly)')
    # at a finite price: a question with difference a follows its mean path S = a n and stops when the expected loss of stopping has fallen to the price of one try
    from numpy.polynomial.legendre import leggauss
    from scipy.optimize import brentq
    e = np.concatenate([[0], 1e-7 * 1.25 ** np.arange(0, 73)]); e = np.unique(np.concatenate([e[e < 1], [.5, 1]])); x, w = leggauss(16)
    X = np.concatenate([(b - a) / 2 * x + (a + b) / 2 for a, b in zip(e, e[1:])]); W = np.concatenate([(b - a) / 2 * w for a, b in zip(e, e[1:])])
    REL = {'leader, k = 1': lambda d: (1 + .8 * d) / 2, 'leader, k = 2': lambda d: (1 + .8 * d * abs(d)) / 2, 'leader 9 in 10 beyond 1/2': lambda d: .5 + .4 * np.sign(d) * (abs(d) > .5),
           'size, 9 in 10': lambda d: .1 + .8 * (abs(d) > .5), 'size, 7 in 10': lambda d: .3 + .4 * (abs(d) > .5), 'size, certain': lambda d: 1. * (abs(d) > .5)}
    def stop(a, c, p):
        up, un = np.log(1 + X), np.log(1 - X); q, r = p(X), p(-X)
        def g(n):
            h, t = n * (1 + a) / 2, n * (1 - a) / 2; m = h * np.log(1 + a) + t * np.log(1 - a); P, Q = np.exp(h * up + t * un - m) * q * W, np.exp(h * un + t * up - m) * r * W
            return np.log((X * Q).sum() / (P.sum() + Q.sum()) + 1e-300) - np.log(c)
        hi = 1.
        while g(hi) > 0: hi *= 2
        return brentq(g, 0, hi) if g(0) > 0 else 0.
    print('\ntries saved at a finite price, mean path (questions with d above 3 c^(1/3))'); C = (1e-3, 1e-4, 1e-5, 1e-6, 1e-7); print(' ' * 28, *(f'{c:8.0e}' for c in C))
    for n, p in REL.items():
        out = []
        for c in C:
            lo = 3 * c ** (1 / 3); s = 0
            for u, v in ((lo, .5), (.5, 1)):
                for xi, wi in zip(*leggauss(24)):
                    a = (v - u) / 2 * xi + (u + v) / 2; pa = float(p(np.array(a))); no = lambda d: 1 - p(d)
                    s += (v - u) / 2 * wi * (stop(a, c, lambda d: 0 * d + 1) - (pa * stop(a, c, p) if pa > 0 else 0) - ((1 - pa) * stop(a, c, no) if pa < 1 else 0))
            out.append(s)
        print(f'  {n:<26}', *(f'{v:8.3f}' for v in out), flush=True)
