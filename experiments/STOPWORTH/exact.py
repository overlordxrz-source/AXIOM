"""STOPWORTH: exact worth of a relation when a solver may stop at any time (backward calculation, no simulation).
d on (-1, 1) with density f; tries +1 with chance (1 + d)/2, price c each; loss |d| if the worse way is taken. Joint chances of (n tries, h heads) are carried, not posteriors.
exact.py control | main"""
import sys, time, numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import gammaln
e = np.concatenate([[0], 1e-8 * 1.25 ** np.arange(0, 83)]); e = np.unique(np.concatenate([e[e < 1], [.5, 1]])); x, w = leggauss(16)
X = np.concatenate([(b - a) / 2 * x + (a + b) / 2 for a, b in zip(e, e[1:])]); W = np.concatenate([(b - a) / 2 * w for a, b in zip(e, e[1:])])
FLAT, PEAK = (lambda d: 0 * d + .5), (lambda d: 1 - np.abs(d))
def at(n, h, p, f):
    k = gammaln(n + 1) - gammaln(h + 1) - gammaln(n - h + 1) - n * np.log(2); up, un = np.log1p(X), np.log1p(-X); A = np.zeros((3, len(h)))
    for i in range(0, len(h), 400):
        hh, kk = h[i:i + 400, None], k[i:i + 400, None]
        P = np.exp(kk + hh * up + (n - hh) * un) * (p(X) * f(X) * W); Q = np.exp(kk + hh * un + (n - hh) * up) * (p(-X) * f(X) * W)
        A[0, i:i + 400] = P @ X; A[1, i:i + 400] = Q @ X; A[2, i:i + 400] = P.sum(1) + Q.sum(1)
    return A
def bill(c, p, f, far=8, wide=7):
    """least expected loss + price of tries for one answer of the relation"""
    n1 = int(far * c ** (-2 / 3)); V = None; near = 0
    while n1 > 0:
        H = int(wide * np.sqrt(n1)) + 4; m = min(n1, max(8, H // 2)); lo, hi = max(0, n1 // 2 - H // 2 - m // 2 - 2), min(n1, n1 // 2 + H // 2 + m // 2 + 2); h = np.arange(lo, hi + 1.)
        A = at(n1, h, p, f); new = np.minimum(A[0], A[1])
        if V is not None: a, b = max(lo, vlo), min(hi, vlo + len(V) - 1); new[a - lo:b - lo + 1] = V[a - vlo:b - vlo + 1]
        V = new
        for n in range(n1 - 1, n1 - m - 1, -1):
            u = (n + 1 - h[:-1]) / (n + 1); v = h[1:] / (n + 1); A = A[:, :-1] * u + A[:, 1:] * v; go = c * A[2] + V[:-1] * u + V[1:] * v; st = np.minimum(A[0], A[1]); h = h[:-1]
            if h[0] > 0 and n > 0 and (go[0] < st[0] or go[-1] < st[-1]): near += 1
            V = np.minimum(st, go)
        vlo = int(h[0]); n1 -= m
    return float(V[0]), near
def lead(k, C): return [(2, lambda d: (1 + C * np.sign(d) * np.abs(d) ** k) / 2)]  # the two answers mirror each other
def size(q): return [(1, lambda d: 1 - q + (2 * q - 1) * (np.abs(d) > .5)), (1, lambda d: q - (2 * q - 1) * (np.abs(d) > .5))]
NONE = [(1, lambda d: 0 * d + 1.)]
REL = {'nothing': NONE, 'coin toss': [(2, lambda d: 0 * d + .5)], 'one free try': lead(1, 1.), 'leader, k = 0': lead(0, .8), 'leader, k = 1/4': lead(.25, .8), 'leader, k = 1/2': lead(.5, .8), 'leader, k = 3/4': lead(.75, .8),
       'leader, k = 1': lead(1, .8), 'leader, k = 2': lead(2, .8), 'leader 9 in 10 beyond 1/2': [(2, lambda d: .5 + .4 * np.sign(d) * (np.abs(d) > .5))], 'size, 9 in 10': size(.9), 'size, 7 in 10': size(.7), 'size, certain': size(1.)}
DENS = {'flat': FLAT, 'peaked': PEAK}
def job(dens, rel, c, far=8, wide=7):
    r = [bill(c, p, DENS[dens], far, wide) for _, p in REL[rel]]; return sum(g * v for (g, _), (v, _) in zip(REL[rel], r)), sum(n for _, n in r)
if __name__ == '__main__':
    from multiprocessing import Pool
    import exact
    t0 = time.time(); main = sys.argv[1] == 'main'; C = (1e-3, 1e-4, 1e-5, 1e-6, 1e-7) if main else (1e-2, 1e-3, 1e-4)
    todo = [('flat', r) for r in (REL if main else ('nothing', 'coin toss', 'one free try'))] + ([('peaked', r) for r in ('nothing', 'one free try', 'leader, k = 1/2', 'leader, k = 1', 'size, 9 in 10', 'size, certain')] if main else [])
    jobs = sorted(((d, r, c) for d, r in todo for c in C), key=lambda j: j[2])
    with Pool(6) as P: got = dict(zip(jobs, P.starmap(exact.job, jobs, 1)))
    print('tries saved (bill without minus bill with, divided by the price of a try)'); print(' ' * 36, *(f'{c:9.0e}' for c in C), '  last step: minus, times')
    for d, r in todo:
        s = [(got[d, 'nothing', c][0] - got[d, r, c][0]) / c for c in C]
        if r == 'nothing': print(f'{d:<8}whole bill in tries        ', *(f'{got[d, r, c][0] / c:9.3f}' for c in C)); continue
        print(f'{d:<8}{r:<28}', *(f'{v:9.4f}' for v in s), f'  {s[-1] - s[-2]:+.3f}  {s[-1] / s[-2] if s[-2] else 0:.3f}')
    print('window touched:', sum(v[1] for v in got.values()), 'times')
    if main:
        for c in (1e-4,): print('twice the horizon, wider window, c = 1e-4:', *(f"{r}: {(job('flat', 'nothing', c, 16, 9)[0] - job('flat', r, c, 16, 9)[0]) / c:.4f}" for r in ('leader, k = 1', 'size, certain')))
    print(f'{time.time() - t0:.0f} s')
