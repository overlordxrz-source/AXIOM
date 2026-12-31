"""STOPWORTH, second round, exact. (A) gap world down to price 1e-60, whole triangle of states, second program; (B) new relations near k = 1/2.   exact2.py control | main"""
import sys, time, numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import gammaln
import exact as E1
G = .2; x, w = leggauss(40); e = np.concatenate([np.linspace(G, .5, 9), np.linspace(.5, 1, 13)[1:]])
X = np.concatenate([(b - a) / 2 * x + (a + b) / 2 for a, b in zip(e, e[1:])]); W = np.concatenate([(b - a) / 2 * w for a, b in zip(e, e[1:])]) / (2 * (1 - G))
def gapbill(j, p, N=6000):
    c = 10. ** -j; h = np.arange(N + 1.); k = (gammaln(N + 1) - gammaln(h + 1) - gammaln(N - h + 1) - N * np.log(2))[:, None]; up, un = np.log1p(X), np.log1p(-X); h_ = h[:, None]
    P, Q = np.exp(k + h_ * up + (N - h_) * un) * (p(X) * W), np.exp(k + h_ * un + (N - h_) * up) * (p(-X) * W); A = np.stack([P @ X, Q @ X, P.sum(1) + Q.sum(1)]); V = np.minimum(A[0], A[1])
    for n in range(N - 1, -1, -1):
        v = np.arange(1., n + 2) / (n + 1); u = v[::-1]; A = A[:, :-1] * u + A[:, 1:] * v; V = np.minimum(np.minimum(A[0], A[1]), c * A[2] + V[:-1] * u + V[1:] * v)
    return float(V[0]) / c
def gapjob(rel, j): return sum(g * gapbill(j, p) for g, p in E1.REL[rel])
NEW = {'flat, k = .5, C = .4': ('flat', .5, .4), 'flat, k = .6, C = .8': ('flat', .6, .8), 'peaked, k = .4, C = .5': ('peaked', .4, .5)}
def newjob(name, c):
    if name in E1.DENS: return E1.bill(c, lambda d: 0 * d + 1., E1.DENS[name])[0] / c
    d, k, C = NEW[name]; return 2 * E1.bill(c, E1.lead(k, C)[0][1], E1.DENS[d])[0] / c
if __name__ == '__main__':
    from multiprocessing import Pool
    import exact2
    t0 = time.time(); main = sys.argv[1] == 'main'; J = (10, 20, 40, 59) if main else (5,); R = ['nothing', 'one free try'] + (['leader, k = 0', 'leader, k = 1/2', 'leader, k = 1', 'leader, k = 2', 'size, 9 in 10', 'size, 7 in 10', 'size, certain'] if main else [])
    a = [(r, j + i / 5) for r in R for j in J for i in range(5)]; b = [(n, c) for c in (1e-7, 1e-6, 1e-5) for n in ('flat', 'peaked', *NEW)] if main else []
    with Pool(6) as P: rb = P.starmap_async(exact2.newjob, b, 1); ga = dict(zip(a, P.starmap(exact2.gapjob, a, 1))); gb = dict(zip(b, rb.get()))
    print('(A) gap world, tries saved, mean of five prices within a tenfold from 1e-' + ', 1e-'.join(map(str, J)))
    for r in R[1:]:
        s = [np.mean([ga['nothing', j + i / 5] - ga[r, j + i / 5] for i in range(5)]) for j in J]; print(f'  {r:<18}', *(f'{v:9.4f}' for v in s), f'  per tenfold, last stretch {(s[-1] - s[-2]) / (J[-1] - J[-2]):.4f}' if main else '')
    if main:
        print('(B) tries saved at 1e-5, 1e-6, 1e-7 and the two steps')
        for n in NEW: d = NEW[n][0]; s = [gb[d, c] - gb[n, c] for c in (1e-5, 1e-6, 1e-7)]; print(f'  {n:<24}', *(f'{v:8.4f}' for v in s), '  steps', *(f'{v:.3f}' for v in np.diff(s)))
    print(f'{time.time() - t0:.0f} s')
