"""After border.py missed four lines: wrong formulas, or slow limits and a coarse grid? Each explanation predicts a number that can fail."""
import numpy as np, math, sys; GRID = int(sys.argv[1]) if len(sys.argv) > 1 else 1
from scipy.special import ndtr
from scipy.optimize import brentq, minimize
phi = lambda x: np.exp(-x * x / 2) / math.sqrt(2 * math.pi); A = lambda t: t * ndtr(t) + phi(t)
g, w = np.polynomial.legendre.leggauss(40); E = np.array([0, .25, .5, 1, 1.5, 2, 3, 4, 5, 6.5, 8, 10.]); U = np.concatenate([(b - a) / 2 * g + (a + b) / 2 for a, b in zip(E, E[1:])]); WU = np.concatenate([(b - a) / 2 * w for a, b in zip(E, E[1:])])
T = np.linspace(-11, 11, 8800 * GRID + 1); H = T[1] - T[0]; UP = phi(T[:, None] - U) * (U * WU); DN = phi(T[:, None] + U) * (U * WU); bad = 0


def loss(n, q, s):
    v = s * s / n; r = math.sqrt(v); a, b = np.array([(f(r * U), f(-r * U)) for f in q]).transpose(1, 2, 0); return v * np.minimum(UP @ a, DN @ b).sum() * H


def worth(n, q, s, f):
    L = loss(n, q, s); return brentq(lambda m: loss(m, [f], s) - L, n * (1 - 1e-5), n * 400, xtol=1e-10, rtol=1e-14) - n


def share(a, b): return 1 / (2 * np.minimum(np.outer(A(T), a), np.outer(A(-T), b)).sum() * H) - 1


def say(name, got, want, tol):
    global bad; ok = abs(got[-1] - want) <= tol * max(abs(want), 1e-9) if want else abs(got[-1]) <= tol; bad += not ok
    print(('ok   ' if ok else 'FAIL ') + f'{name}: {[float(f"{x:.4g}") for x in got]}, formula {want:.4g}', flush=True)



nd = lambda x, m, t: phi((x - m) / t) / t
# (a) grid: for normal everything the worth is s^2 J exactly at every n. If the grid is to blame, the miss at n = 10,000 falls with the square of the step
a, t, s = .5, 1., 1.; x = np.linspace(-6, 6, 241); px = phi(x); px /= px.sum(); q = [lambda d, m=a * z, c=c: c * nd(d, m, t) for z, c in zip(x, px)]; f0 = lambda d: nd(d, 0, math.hypot(a, t))
say(f'grid x{GRID}: measured quantity, n = 10,000', [worth(10000, q, s, f0)], .2, .02)
if GRID > 1: sys.exit(bad)
# (b) border partly along T: the crossing part adds a first-order term, so worth per try = limit + c / sqrt(n). Limit from n = 10^5 and 10^6, tested on 10^4
X = (np.arange(8000) + .5) / 4000 - 1; c = .4 * np.sin(3 * X) + .1; s = 1.
sq = lambda law: (lambda d: np.array([np.mean((np.abs(e + c) <= 1) * law(X, e + c, e)) / 2 for e in np.atleast_1d(d)])); f = sq(lambda x, y, d: 1.)
for z in (-.4, .3):
    law = lambda x, y, d: np.where(x < z, d > 0, y > .9 * x); h = sq(law); q = [h, lambda d: f(d) - h(d)]; u, v = h(1e-9)[0] / f(1e-9)[0], h(-1e-9)[0] / f(1e-9)[0]
    W3, W5, W6 = [worth(n, q, s, f) / n for n in (10 ** 4, 10 ** 5, 10 ** 6)]; r = math.sqrt(10); lim = (r * W6 - W5) / (r - 1); say(f'border along T for x < {z}: limit from 10^5 and 10^6', [W3, W5, W6, lim], share([u, 1 - u], [v, 1 - v]), .003)
    say('   and the value at 10^4 it foretells', [lim + (W5 - lim) * r], W3, .01)
# (c) tries follow "same way?": the questions with "yes" (density |d| near 0) cost about W^(2/5) against W^(1/2), so the excess over 1/sqrt 2 must fall like W^(-1/10)
tot = lambda W, lo: None
from scipy.special import erfc
s = .5; Y = np.concatenate([np.linspace(0, .02, 4001), np.geomspace(.02, 2, 6001)[1:]]); wt = np.gradient(Y)
fy = np.where(Y < 1, 2 / 3 - Y ** 2 + Y ** 3 / 2, (2 - Y) ** 3 / 6); ty = np.where(Y < 1, Y - Y ** 2 + Y ** 3 / 6, (2 - Y) ** 3 / 6); L = lambda n, h: 2 * np.sum(wt * Y * h * ndtr(-Y * math.sqrt(n) / s))
print('densities: total mass', round(2 * np.sum(wt * fy), 4), 'same way', round(2 * np.sum(wt * ty), 4), '(1 and .5)'); G = np.geomspace(1e-2, 1e8, 6001); lf, lt, lo = [np.array([L(n, h) for n in G]) for h in (fy, ty, fy - ty)]
Ws = 10. ** np.arange(4, 13); ex = np.array([(np.min(W * lt + .5 * G) + np.min(W * lo + .5 * G)) / np.min(W * lf + G) for W in Ws]) - 1 / math.sqrt(2)
print('bill at stakes 1e4 .. 1e12:', np.round(ex + 1 / math.sqrt(2), 4)); say('power with which the excess falls', [math.log10(b / a) for a, b in zip(ex, ex[1:])], -.1, .1)
print('all checks passed' if not bad else f'{bad} FAILED')
