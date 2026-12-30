"""Independent check of LAW_AT_THE_TIE.md. Own method: normal tries have a monotone likelihood ratio, so for every answer r the best
rule is a threshold t on the mean; loss_r = min_t [ int_{d>0} d q_r(d) P(mean<t) + int_{d<0} |d| q_r(d) P(mean>t) ].  Nothing imported from the author."""
import os
for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[k] = '4'
import numpy as np
from math import sqrt, pi, log, exp
from scipy.special import ndtr
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
ph = lambda x: np.exp(-np.asarray(x, float) ** 2 / 2) / sqrt(2 * pi)
def panels(cuts, m):
    x, w = np.polynomial.legendre.leggauss(m); c = np.array(cuts, float); h = np.diff(c) / 2
    return (h[:, None] * x + (c[:-1] + h)[:, None]).ravel(), (h[:, None] * w).ravel()
U, WU = panels([0, 1e-6, 1e-4, 1e-3, .01, .03, .1, .2, .4, .7, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 12], 16)
def loss(Q, n, s):
    """Q(d) -> array (answers, len d) of joint densities"""
    r = s / sqrt(n); a = Q(r * U) * U * WU; b = Q(-r * U) * U * WU
    lo = np.full(len(a), -14.); hi = -lo
    for _ in range(50):
        t = (lo + hi) / 2; g = (a * ph(t[:, None] - U)).sum(1) - (b * ph(t[:, None] + U)).sum(1)   # >0: threshold too high
        hi = np.where(g > 0, t, hi); lo = np.where(g > 0, lo, t)
    F = lambda t: (a * ndtr(t[:, None] - U)).sum(1) + (b * ndtr(-t[:, None] - U)).sum(1)
    return r * r * np.minimum(F(t), np.minimum(a.sum(1), b.sum(1))).sum()
def worth(Q, n, s, base=None):
    base = base or (lambda d: Q(d).sum(0)[None]); L = loss(Q, n, s)
    h = lambda l: log(loss(base, exp(l), s) / L); l0 = log(n)
    return exp(brentq(h, l0 - .01, l0 + 40, xtol=1e-14, rtol=1e-15)) - n
def Lam(a, b):
    A = lambda t: t * ndtr(t) + ph(t); t, w = panels(np.linspace(-14, 14, 401), 8)
    return 2 * sum((np.minimum(x * A(t), y * A(-t)) * w).sum() for x, y in zip(a, b))
S = lambda *x: ' '.join(f'{v:.5g}' for v in x)
def row(name, *v): print(f'{name:<78}', *[S(*x) if isinstance(x, (list, tuple, np.ndarray)) else x for x in v], flush=True)
two = lambda p, f=lambda d: 1 + 0 * d: (lambda d: np.array([f(d) * p(d), f(d) * (1 - p(d))]))
N = [1e2, 1e3, 1e4, 1e5, 1e6]

print('--- 1. jump formula: Monte Carlo shells, D = (y - .3 sin 2x)(1 + x^2/2), x,y normal; law = {D>0} for x<.2, {y>x} elsewhere')
rng = np.random.default_rng(5); c = lambda x: .3 * np.sin(2 * x); cnt = np.zeros((2, 2)); dl = .01; M = 0
for _ in range(20):
    x, y = rng.standard_normal((2, 1500000)); d = (y - c(x)) * (1 + x * x / 2); law = np.where(x < .2, d > 0, y > x); M += len(x)
    for i, m in enumerate((( d > 0) & (d < dl), (d < 0) & (d > -dl))): cnt[i] += m.sum(), (m & law).sum()
wt = lambda x: ph(x) * ph(c(x)) / (1 + x * x / 2); f0 = quad(wt, -9, 9)[0]
row('  f(0): shells / formula', [cnt[:, 0].sum() / M / 2 / dl, f0]); row('  jump: shells / formula', [cnt[0, 1] / cnt[0, 0] - cnt[1, 1] / cnt[1, 0], quad(wt, -9, .2)[0] / f0])
print('--- 1. counterexamples and edge cases (s = 1; worths at n = 1e2..1e6)')
W = lambda Q, s=1.: [worth(Q, n, s) for n in N]
w = W(two(lambda d: np.where(d > 0, .8, .2))); row('  rho jumps across T, f flat; law "x>0" crosses T at a right angle: worth/n', [a / n for a, n in zip(w, N)], 'limit', [1 / Lam([.8, .2], [.2, .8]) - 1])
E43 = quad(lambda z: 2 * z ** (4 / 3) * ph(z), 0, 12)[0]
w = W(two(lambda d: .5 + .5 * np.sign(d) * np.minimum(abs(d), 1) ** (1 / 3))); row('  tangent border y>x^3 (one point of T): worth', w, '/n^(2/3)', [a / n ** (2 / 3) for a, n in zip(w, N)], 'WORTH formula', [E43 ** 2])
w = W(two(lambda d: np.clip(d, 0, 1))); row('  wedge y>|x| (straight lines, one point of T): worth/sqrt n', [a / sqrt(n) for a, n in zip(w, N)], 'b s E|Z|^3/3 =', [2 * sqrt(2 / pi) / 3])
p = lambda d: np.where(d > 0, 1 / (1 - np.log(np.clip(d, 1e-300, 1))), 0); w = W(two(p)); row('  border y>exp(-x), never meets T, x density (1+x)^-2: worth', w, '/n', [a / n for a, n in zip(w, N)])
w = W(two(lambda d: .5 + np.where(d > 0, .3, .1) * np.clip(d, -1, 1))); row('  kink, slopes .3/.1 (not differentiable): worth', w, '4*.2^2 =', [.16])
w = W(two(lambda d: np.where(d > 0, .5 + .3 * np.clip(d, -1, 1) + .1 * np.clip(d, -1, 1) ** 2, .5 - .3 * np.clip(d, -1, 1) - .1 * np.clip(d, -1, 1) ** 2))); row('  cancelling halves, lopsided smooth rho: worth', w)
w = [worth(two(lambda d: .5 + .4 * np.sign(d) * np.sin(np.log(np.abs(d) + 1e-300))), n, 1.) / n for n in np.geomspace(1e4, 1e4 * exp(2 * pi), 7)]; row('  infinitely many pieces piling up at T: worth/n over one period', w)

print('--- 2. Lambda: 3 and 4 answers, unequal a, b')
for a, b in (([.5, .3, .2], [.1, .3, .6]), ([.7, .05, .05, .2], [.25, .35, 0, .4])):
    Q = lambda d: np.array([np.where(d > 0, x, y) for x, y in zip(a, b)]); d = rng.uniform(-6, 6, 4000000); u = rng.random(d.size)
    r = np.where(d > 0, np.searchsorted(np.cumsum(a)[:-1], u), np.searchsorted(np.cumsum(b)[:-1], u)); m = d + rng.standard_normal(d.size); L = 0
    for k in range(len(a)):
        if b[k] == 0: th = -99
        else: A = lambda t: t * ndtr(t) + ph(t); th = brentq(lambda t: a[k] * A(t) - b[k] * A(-t), -9, 9)
        L += (abs(d) * (r == k) * ((m > th) != (d > 0))).sum()
    row('  worth/n: own loss, formula, simulated tries', [worth(Q, 100., 1.) / 100, 1 / Lam(a, b) - 1, .5 / (L / d.size * 12) - 1])

print('--- 3. d = x + y')
g = lambda y: .5 * (abs(y) < 1); Q = lambda d: np.array([.5 * g(d - 1), .5 * g(d + 1)]); D = np.array([-.5, -1e-3, 1e-3, .5]); row('  x=+-1, y uniform(-1,1), independent: f and P(x>0|d) at -.5,-.001,.001,.5', Q(D).sum(0), (Q(D)[0] / Q(D).sum(0)))
g = lambda y: .5 * .5 * (abs(y) < 1) + .5 * ph(y); Q = lambda d: np.array([.5 * g(d - 1), .5 * g(d + 1)]); w = W(Q); row('  same, y half uniform half normal: worth/n', [a / n for a, n in zip(w, N)])
pa = .3; Q = lambda d: np.array([pa * ph(d) * (d > 0) + (1 - pa) * ph(d / sqrt(2)) / sqrt(2) * ndtr(d / sqrt(2)), pa * ph(d) * (d < 0) + (1 - pa) * ph(d / sqrt(2)) / sqrt(2) * ndtr(-d / sqrt(2))]); w = W(Q); row('  y = 0 with chance .3, else normal; x normal; sign x: worth/n', [a / n for a, n in zip(w, N)])
Q = lambda d: np.array([ndtr(d + 1) - ndtr(np.maximum(d - 1, 0)), .5 - ndtr(np.minimum(d - 1, 0)) - (.5 - ndtr(np.minimum(d + 1, 0)))]) / 2; q0 = ndtr(1) - .5; row('  y uniform(-1,1), x normal (jumps harmless): sign x, worth', W(Q), 's^2 J =', [float(ph(1)) ** 2 / q0 ** 2])
Q = lambda d: np.array([np.clip(d, 0, 2) / 8, np.clip(-d, 0, 2) / 8, .25 - np.clip(abs(d), 0, 2) / 8]); w = W(Q); row('  y uniform(-1,1), x uniform(-2,2), asked "x>1, x<-1 or between": worth/sqrt n', [a / sqrt(n) for a, n in zip(w, N)], 'formula', [2 * .5 * 2 * sqrt(2 / pi) / 3])
print('--- 3. switch d = x w, w uniform(0,1)')
def sw(lo1, hi1, lo2, hi2, e, R):
    X, WX = panels(np.linspace(0, 1, 9), 8); rr = np.linspace(-R, R, 161); h = rr[1] - rr[0]
    def Q(d):
        out = np.zeros((161, d.size))
        for lo, hi, sg in ((lo1, hi1, 1), (lo2, hi2, -1)):
            x = lo + (hi - lo) * X; out += ((ph((rr[:, None] - sg * x) / e) / e * h * WX * .5) @ (((np.abs(d) < x[:, None]) & (np.sign(d) == sg)) / x[:, None]))
        return out
    return Q
row('  x in +-(1,2) read with error 1: worth/n', [worth(sw(1, 2, 1, 2, 1., 9), n, 1.) / n for n in N])
Q = sw(1, 2, 2, 4, 1., 11); a, b = Q(np.array([1e-9]))[:, 0], Q(np.array([-1e-9]))[:, 0]; row('  x in (1,2) or (-4,-2): f(0+), f(0-)', [a.sum(), b.sum()], 'worth/n', [worth(Q, n, 1.) / n for n in N], 'Lambda formula', [1 / Lam(a / a.sum(), b / b.sum()) - 1])
T, WT = panels(np.linspace(0, 1, 41), 6); rr = np.linspace(-3, 3, 121)
def Q(d):
    l = np.log(1 / np.clip(np.abs(d), 1e-300, 1)); out = np.zeros((121, d.size)); e = .3
    for j in range(d.size): out[:, j] = l[j] / 2 * ((ph((rr[:, None] - np.sign(d[j]) * np.abs(d[j]) ** T) / e) / e * (rr[1] - rr[0])) @ WT)
    return out
NN = [1e3, 1e5, 1e7, 1e9]; row('  x uniform(-1,1) (goes through 0), error .3: worth/n at 1e3,1e5,1e7,1e9', [worth(Q, n, 1.) / n for n in NN])
eps = .01; X, WX = panels([1, 2], 24)
def Q(d): k = lambda sg: np.array([(WX / X * .5 * (ndtr((d_ * sg) / eps) - ndtr((d_ * sg - X) / eps))).sum() for d_ in d]); return np.array([k(1), k(-1)])
w = W(Q); row('  switch plus a small addend of spread .01, sign x: worth', w, '(2/pi)/eps^2 =', [2 / pi / eps ** 2])

print('--- 4. law +-a against measured x ~ N(0,a^2), J for different y (s = 1)')
def compare(g, dg, a):
    qq = lambda h: quad(h, -12 * a, 12 * a, points=[-1, 0, 1], limit=400)[0]; r = lambda x: float(ph(x / a)) / a; f = qq(lambda x: r(x) * g(-x))
    JM = qq(lambda x: r(x) * dg(-x) ** 2 / max(g(-x), 1e-300)) / f; JL = (dg(a) / g(a)) ** 2; return [JL, JM, JL / JM, JL * g(a) / (JM * f)]
nor = (lambda y: float(ph(y)), lambda y: -y * float(ph(y))); lap = (lambda y: exp(-abs(y)) / 2, lambda y: -np.sign(y) * exp(-abs(y)) / 2); cau = (lambda y: 1 / pi / (1 + y * y), lambda y: -2 * y / pi / (1 + y * y) ** 2)
for nme, (g, dg) in (('normal', nor), ('Laplace', lap), ('Cauchy', cau)):
    for a in (.5, 1, 2, 3): row(f'  y {nme}, a = {a}: law, measured, ratio of worths, ratio of loss saved', compare(g, dg, a))
z = brentq(lambda r: 1.5 * log(1 + r * r) - r * r / 2, 1.6, 4); row('  normal: loss-saved ratio (1+k)^1.5 exp(-k/2), k=a^2/tau^2, falls below 1 at a/tau =', [z])
c1 = lambda x: 1 / pi / (1 + x * x); a = 3.; row('  y Cauchy, a=3, from losses: law', W(lambda d: np.array([c1(d - a), c1(d + a)]) / 2)[:4], 'measured', W(lambda d: ph(np.linspace(-8, 8, 321))[:, None] * .05 * c1(d - a * np.linspace(-8, 8, 321)[:, None]))[:4])
t, a = .7, 1.; z = np.linspace(-8, 8, 321)[:, None]; row('  y normal .7, a=1: law', W(lambda d: np.array([ph((d - a) / t), ph((d + a) / t)]) / 2 / t), 'measured', W(lambda d: ph(z) * .05 * ph((d - a * z) / t) / t), 'formulas', [a * a / t ** 4, a * a / t ** 2 / (a * a + t * t)])

print('--- 5. three tables'); p, q, t_, u_ = 1 / rng.random((4, 6)); row('  cost1-cost2 over pqtu minus stated d (max abs)', [np.abs((p * q * t_ + p * t_ * u_ - q * t_ * u_ - p * q * u_) / (p * q * t_ * u_) - (1 / q - 1 / p) - (1 / u_ - 1 / t_)).max()])
tri = lambda x: np.clip(1 - abs(x), 0, None)
def seg(d, lo, hi):          # int_lo^hi tri(x) tri(d-x) dx, integrand piecewise quadratic: Simpson between all kinks is exact
    K = np.sort(np.clip(np.stack([np.broadcast_to(v, d.shape) for v in (lo, hi, 0., d - 1, d, d + 1)]), lo, np.maximum(hi, lo)), 0); h = np.diff(K, axis=0); k = lambda x: tri(x) * tri(d - x)
    return (h * (k(K[:-1]) + 4 * k((K[:-1] + K[1:]) / 2) + k(K[1:])) / 6).sum(0)
f = lambda d: seg(d, -1., 1.); same = lambda d: seg(np.abs(d), 0., np.abs(d)); f1 = np.array([0.]); row('  f(0)', f(f1)); s = .5; mc = rng.random((4, 8000000)); dm = mc[0] - mc[1] + mc[2] - mc[3]; row('  f(0) and P(same way | |d|<.02) simulated', [(abs(dm) < .02).mean() / .04, (((mc[0] - mc[1]) * (mc[2] - mc[3]) > 0) & (abs(dm) < .02)).sum() / (abs(dm) < .02).sum()], 'expected', [2 / 3, 1.5 * .01])
row('  sign of x: worth/s^2', [v / s / s for v in W(lambda d: np.array([seg(d, 0., 1.), seg(d, -1., 0.)]), s)], '9/4'); xg, xw = panels(np.linspace(-1, 1, 41), 6); row('  x exactly: worth/s^2', [v / s / s for v in W(lambda d: (xw * tri(xg))[:, None] * tri(d - xg[:, None]), s)], '3')
row('  same way, not which: worth', W(lambda d: np.array([same(d), f(d) - same(d)]), s)); row('  same way and which: worth/(s sqrt n)', [v / s / sqrt(n) for v, n in zip(W(lambda d: np.array([same(d) * (d > 0), same(d) * (d < 0), f(d) - same(d)]), s), N)], [sqrt(8 / pi)])
def bill(h, P, w, s): return minimize_scalar(lambda l: w * loss(lambda d: h(d)[None], exp(l), s) + P * exp(l), bounds=(-4, log(w)), method='bounded', options=dict(xatol=1e-9)).fun
for s in (.5, 1.): row(f'  tries follow "same way?", s = {s}, price 1: bill ratio at 1e4,1e6,1e8,1e10,1e14', [(bill(same, .5, w, s) + bill(lambda d: f(d) - same(d), .5, w, s)) / bill(f, 1, w, s) for w in (1e4, 1e6, 1e8, 1e10, 1e14)])

print('--- 6. reading d with an error (s = 2, sigma = .1; s^2/sigma^2 = 400)'); s, e = 2., .1; NM = [1., 10., 100., 1e4, 1e6]
row('  sign, normal error, flat f, n = 1..1e6', [worth(two(lambda d: ndtr(d / e)), n, s) for n in NM], '2/pi*400 =', [800 / pi])
b = e / sqrt(2); row('  sign, Laplace error of the same spread', [worth(two(lambda d: .5 + .5 * np.sign(d) * -np.expm1(-abs(d) / b)), n, s) for n in NM], '4h(0)^2 s^2 =', [s * s / b ** 2])
fl = lambda d: ph(d - .3) * .5 + ph((d + .2) / .3) / .6; r2 = np.linspace(-6, 6, 4801)[:, None]
row('  reading itself, normal error, lumpy f, n = 1e2, 1e4', [worth(lambda d: fl(d) * ph((r2 - d) / e) / e * .0025, n, s, lambda d: fl(d)[None]) for n in (1e2, 1e4)], '400')
for e in (.1, .3): row(f'  misprint {e}: worth/n', [worth(two(lambda d: np.where(d > 0, 1 - e, e)), 1e4, 1.) / 1e4])
print('--- the example of point 1: square, d = y - .4 sin 3x - .1, law = {d>0} for x<-.4, {y>.9x} elsewhere (s = 1)')
xs, wx = panels(np.linspace(-1, 1, 1501), 4); cs = .4 * np.sin(3 * xs) + .1
def Q(d):
    y = cs + d[:, None]; ins = abs(y) <= 1; l = np.where(xs < -.4, d[:, None] > 0, y > .9 * xs); return np.array([(ins & l) @ wx, (ins & ~l) @ wx]) / 4
q = Q(np.array([1e-10, -1e-10])); f0 = q[:, 0].sum(); row('  worth/n at 1e3..1e6', [worth(Q, n, 1.) / n for n in N[1:]], 'limit', [1 / Lam(q[:, 0] / f0, q[:, 1] / f0) - 1])
