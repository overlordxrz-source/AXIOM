"""Checks of research/foundations/H1/LAW_AT_THE_TIE.md. Every limit is compared with the worth got from the expected losses themselves.
A relation = list of joint densities q_r(d) (how often the question has difference d and the answer is r)."""
import numpy as np, math
from scipy.special import ndtr
from scipy.optimize import brentq, minimize
phi = lambda x: np.exp(-x * x / 2) / math.sqrt(2 * math.pi); A = lambda t: t * ndtr(t) + phi(t)
g, w = np.polynomial.legendre.leggauss(40); E = np.array([0, .25, .5, 1, 1.5, 2, 3, 4, 5, 6.5, 8, 10.]); U = np.concatenate([(b - a) / 2 * g + (a + b) / 2 for a, b in zip(E, E[1:])]); WU = np.concatenate([(b - a) / 2 * w for a, b in zip(E, E[1:])])
T = np.linspace(-11, 11, 8801); H = T[1] - T[0]; UP = phi(T[:, None] - U) * (U * WU); DN = phi(T[:, None] + U) * (U * WU); bad = 0


def loss(n, q, s):
    v = s * s / n; r = math.sqrt(v); a, b = np.array([(f(r * U), f(-r * U)) for f in q]).transpose(1, 2, 0); return v * np.minimum(UP @ a, DN @ b).sum() * H


def worth(n, q, s, f):
    L = loss(n, q, s); return brentq(lambda m: loss(m, [f], s) - L, n * (1 - 1e-5), n * 400, xtol=1e-10, rtol=1e-14) - n


def share(a, b): return 1 / (2 * np.minimum(np.outer(A(T), a), np.outer(A(-T), b)).sum() * H) - 1


def say(name, got, want, tol):
    global bad; ok = abs(got[-1] - want) <= tol * max(abs(want), 1e-9) if want else abs(got[-1]) <= tol; bad += not ok
    print(('ok   ' if ok else 'FAIL ') + f'{name}: {[float(f"{x:.4g}") for x in got]}, formula {want:.4g}', flush=True)


N = (100, 1000, 10000); nd = lambda x, m, t: phi((x - m) / t) / t
# 3. trade-off, normal: law against measurement
for a, t, s in ((1, .7, 2), (.5, 1, 1), (2, 1, 1.5)):
    q = [lambda d, m=m: .5 * nd(d, m, t) for m in (a, -a)]; f = lambda d: q[0](d) + q[1](d)
    say(f'added law a={a} spread {t}', [worth(n, q, s, f) for n in N], s * s * a * a / t ** 4, .02)
    x = np.linspace(-6, 6, 241); px = phi(x); px /= px.sum(); q = [lambda d, m=a * z, c=c: c * nd(d, m, t) for z, c in zip(x, px)]
    say('   measured quantity of the same spread', [worth(n, q, s, lambda d: nd(d, 0, math.hypot(a, t))) for n in N], s * s * a * a / (t * t * (a * a + t * t)), .02)
# 4. three tables
tri = lambda x: np.maximum(1 - abs(x), 0); s = .5
def part(d, lo, hi, m=24):                                     # integral over x in (lo,hi) of tri(x) tri(d-x), exact: cut at every kink
    d = np.atleast_1d(np.asarray(d, float)); out = np.zeros_like(d); gx, gw = np.polynomial.legendre.leggauss(4)
    for i, e in enumerate(d):
        c = sorted({min(max(k, lo), hi) for k in (lo, hi, -1., 0., 1., e - 1, e, e + 1)})
        for p, r in zip(c, c[1:]): X = (r - p) / 2 * gx + (r + p) / 2; out[i] += (r - p) / 2 * gw @ (tri(X) * tri(e - X))
    return out
f = lambda d: part(d, -1, 1); print('f(0) =', f(0.)[0], '(2/3)')
say('sign of x', [worth(n, [lambda d: part(d, 0, 1), lambda d: part(d, -1, 0)], s, f) for n in N], 9 / 4 * s * s, .02)
xs = (np.arange(800) + .5) / 400 - 1; say('x exactly', [worth(n, [lambda d, c=c: tri(c) * tri(d - c) / 400 for c in xs], s, lambda d: sum(tri(c) * tri(d - c) / 400 for c in xs)) for n in N], 3 * s * s, .03)
both = lambda d: np.where(d > 0, part(d, 0, 1) - np.array([part(e, e, 1)[0] if 0 < e < 1 else 0 for e in np.atleast_1d(d)]), 0); two = lambda d: both(np.abs(d))
say('same way, not which', [worth(n, [two, lambda d: f(d) - two(d)], s, f) for n in N], 0, 1e-3)
say('same way and which', [worth(n, [lambda d: two(d) * (d > 0), lambda d: two(d) * (d < 0), lambda d: f(d) - two(d)], s, f) for n in N + (100000,)], math.sqrt(8 / math.pi) * s * math.sqrt(1e5), .03)
Z = np.concatenate([(b - a) / 2 * g + (a + b) / 2 for a, b in zip((0, .001, .01, .05, .2, .5, 1), (.001, .01, .05, .2, .5, 1, 2))]); WZ = np.concatenate([(b - a) / 2 * w for a, b in zip((0, .001, .01, .05, .2, .5, 1), (.001, .01, .05, .2, .5, 1, 2))])
fz, tz = f(Z), two(Z); part_loss = lambda n, h: 2 * (WZ * Z * h) @ ndtr(-Z * math.sqrt(n) / s); R = []
for W in (1e4, 1e6, 1e8, 1e10):
    o = minimize(lambda l: W * part_loss(math.exp(l[0]), fz) + math.exp(l[0]), [math.log(math.sqrt(W) * s * .5)], method='Nelder-Mead', options=dict(xatol=1e-8, fatol=1e-10, maxiter=4000)).fun
    R.append(min(minimize(lambda l: W * (part_loss(math.exp(l[0]), tz) + part_loss(math.exp(l[1]), fz - tz)) + .5 * (math.exp(l[0]) + math.exp(l[1])), [i, math.log(math.sqrt(W) * s)], method='Nelder-Mead', options=dict(xatol=1e-8, fatol=1e-10, maxiter=4000)).fun for i in (1., 4., 7.)) / o)
say('tries follow "same way?": bill, stakes 1e4 to 1e10', R, 1 / math.sqrt(2), .03)
# 1. border along the tie surface on part of it, crossing elsewhere; question (x,y) uniform on the square, d = y - c(x)
X = (np.arange(4000) + .5) / 2000 - 1; c = .4 * np.sin(3 * X) + .1; s = 1.
def sq(law): return lambda d: np.array([np.mean((np.abs(e + c) <= 1) * law(X, e + c, e)) / 2 for e in np.atleast_1d(d)])
f = sq(lambda x, y, d: 1.)
for z in (-.4, .3, .8):
    law = lambda x, y, d: np.where(x < z, d > 0, y > .9 * x); q = [sq(law), lambda d, h=sq(law): f(d) - h(d)]
    a, b = q[0](1e-9)[0] / f(1e-9)[0], q[0](-1e-9)[0] / f(1e-9)[0]; say(f'border along T for x < {z}: jump', [a - b], (z + 1) / 2, .002); say('   worth per try', [worth(n, q, s, f) / n for n in N + (100000,)], share([a, 1 - a], [b, 1 - b]), .02)
cr = lambda x, y, d: y > .9 * x; q = [sq(cr), lambda d, h=sq(cr): f(d) - h(d)]; h = .02; a, b = [q[0](e)[0] / f(e)[0] for e in (h, -h)]; p0 = q[0](0.)[0] / f(0.)[0]; say('border only crosses T', [worth(n, q, s, f) for n in N], s * s * ((a - b) / 2 / h) ** 2 / p0 / (1 - p0), .05)
ca = lambda x, y, d: np.where(x < 0, d > 0, d < 0); q = [sq(ca), lambda d, h=sq(ca): f(d) - h(d)]; say('border is T everywhere, but the halves cancel: worth per try', [worth(n, q, s, f) / n for n in N], 0, 1e-3)
# 2. switch d = x*w, x in +-(1,2), w in (0,1): f(d) = integral of density of x over |x| for |x| > |d|
xx = 1 + (np.arange(400) + .5) / 400; half = lambda d, sg, ext=1.: np.array([np.mean((np.sign(e) == sg) * (abs(e) < xx) / xx * ext) / 2 for e in np.atleast_1d(d)]); f = lambda d: half(d, 1) + half(d, -1)
for e in (.1, .3): say(f'switch, law misprinted with chance {e}: worth per try', [worth(n, [lambda d: (1 - e) * half(d, 1) + e * half(d, -1), lambda d: e * half(d, 1) + (1 - e) * half(d, -1)], 1., f) / n for n in N], {.1: .9565, .3: .1181}[e], .01)
for sg in (1., 2.):
    rr = np.linspace(-9, 9, 181); dr = rr[1] - rr[0]; q = [lambda d, r=r: half(d, 1, nd(r, xx, sg) * dr) + half(d, -1, nd(r, -xx, sg) * dr) for r in rr]; a = np.array([k(1e-9)[0] for k in q]); b = np.array([k(-1e-9)[0] for k in q])
    say(f'switch, x measured with error {sg}: worth per try', [worth(n, q, 1., f) / n for n in N], share(a / a.sum(), b / b.sum()), .02)
# 5. sign of d read with an error, f nearly flat
S, sg = 2., .1; f = lambda d: nd(d, 0, 3.); q = [lambda d: f(d) * ndtr(d / sg), lambda d: f(d) * ndtr(-d / sg)]
say('sign read with error .1', [worth(n, q, S, f) for n in (10, 100, 1000, 10000, 100000)], 2 / math.pi * S * S / sg ** 2, .02)
# a check that must fail: the guess itself, "a yes-or-no law keeps a share", on the added law
q = [lambda d, m=m: .5 * nd(d, m, 1.) for m in (1, -1)]; f = lambda d: q[0](d) + q[1](d); k = [worth(n, q, 1., f) / n for n in N]; print('the guess, added law, worth per try:', [round(x, 5) for x in k], 'REFUTED' if k[-1] < k[0] / 50 else 'NOT REFUTED'); bad += not k[-1] < k[0] / 50
print('all checks passed' if not bad else f'{bad} FAILED')
