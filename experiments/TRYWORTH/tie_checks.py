"""Second set of checks of research/foundations/H1/WORTH_AT_THE_TIE.md, written after its review (30 December 2026): cases in which the first version FAILS, and the corrected statements. Own formulas and own code, not the reviewer's. usage: tie_checks.py"""
import numpy as np, math
from scipy.special import ndtr
from scipy.optimize import brentq, minimize_scalar
bad = 0; phi = lambda x: np.exp(-x * x / 2) / math.sqrt(2 * math.pi); gl, gw = np.polynomial.legendre.leggauss(160); EZ = lambda p: 2 ** (p / 2) * math.gamma((p + 1) / 2) / math.sqrt(math.pi)
def say(name, ok, extra=''):
    global bad; bad += not ok; print(('ok   ' if ok else 'FAIL ') + name, extra, flush=True)
def nodes(a, b, cuts=()):
    e = sorted({a, b, *[c for c in cuts if a < c < b]}); return np.concatenate([(q - p) / 2 * gl + (q + p) / 2 for p, q in zip(e, e[1:])]), np.concatenate([(q - p) / 2 * gw for p, q in zip(e, e[1:])])
# ---- two ways, normal tries, number of tries fixed. rel(d) = list of chances p(r|d), one array per answer; any number of answers, no symmetry assumed
normal = lambda x: phi((x - .4) / 1.3) / 1.3; mixed = lambda x: .6 * phi((x - .7) / .8) / .8 + .4 * phi((x + .5) / .5) / .5   # two lopsided populations of questions
def loss(n, rel, noise=4., f=normal, cut=1.):
    r = math.sqrt(noise / n); y, wy = nodes(0., 13. ** (1 / 3), [min((cut / r) ** (1 / 3), 13. ** (1 / 3))]); u, wu = y ** 3, wy * 3 * y * y; tot = 0
    for p, q in zip(rel(r * u), rel(-r * u)):
        a, b = f(r * u) * p * u * wu, f(-r * u) * q * u * wu; D = lambda t: float(a @ phi(u - t) - b @ phi(u + t)); g = np.linspace(-12, 12, 97); v = [D(t) for t in g]
        cuts = [brentq(D, x, z, xtol=1e-14) for x, z, i, j in zip(g, g[1:], v, v[1:]) if i * j < 0]; t, w = nodes(-12., 12., [-4., 4.] + cuts); tot += w @ np.minimum(phi(np.subtract.outer(t, u)) @ a, phi(np.add.outer(t, u)) @ b)
    return tot * noise / n
none = lambda d: [1 + 0 * d]
def worth(n, rel, f=normal): L = loss(n, rel, f=f); return brentq(lambda m: loss(m, none, f=f) - L, n * (1 - 1e-6), n * 60, xtol=1e-9, rtol=1e-14) - n
P = lambda k: (lambda d: np.minimum(1, abs(d)) ** k)
N = (100, 1000, 10000)
def size(d): m = (abs(d) > 1) * 1.; return [m, 1 - m]
graded = lambda d: [.5 + .3 * np.minimum(1, abs(d)) ** .25, .5 - .3 * np.minimum(1, abs(d)) ** .25]
for nam, rel in (('"is |d| above 1?"', size), ('graded', graded)):   # f normal: f(x)/f(-x) = exp(const x), so every even relation switches at the same point; the worth is exactly 0 and the check cannot fail. f mixed: it can.
    A, B = [worth(n, rel) for n in N], [worth(n, rel, mixed) for n in (10, 30) + N]; say(f'size only, {nam}: exactly nothing for normal differences, small and falling to 0 for others', max(map(abs, A)) < 1e-6 and max(B) > 1e-4 and abs(B[-1]) < max(B) / 100, f'{[round(x, 7) for x in A]} and {[round(x, 6) for x in B]} at 10, 30, 100, 1000, 10000')
p0, bp, bm = .3, .5, .2; asy = lambda d: [p0 + np.where(d > 0, bp, -bm) * P(1)(d), 1 - p0 - np.where(d > 0, bp, -bm) * P(1)(d)]
want = EZ(2) ** 2 * ((bp + bm) / 2) ** 2 / (p0 * (1 - p0)) * 4; S = [worth(n, asy) for n in N]; say('unequal reliability in the two directions: corrected constant', abs(S[-1] / want - 1) < .01, f'{[round(x, 3) for x in S]}, corrected formula {want:.3f}, first version {EZ(2) ** 2 * (bp + bm) ** 2 * 4:.3f}')
for k in (1., 1.5, 2., 3.):
    b = .4; sil = lambda d: [b * P(k)(d) * (d > 0), b * P(k)(d) * (d < 0), 1 - b * P(k)(d)]; coin = lambda d: [.5 + np.sign(d) * b * P(k)(d) / 2, .5 - np.sign(d) * b * P(k)(d) / 2]
    S, T = [worth(n, sil) for n in N], [worth(n, coin) for n in N]; want = 2 * b * 2 ** k * EZ(k + 2) / (k + 2) * N[-1] ** (1 - k / 2)
    say(f'certain with chance .4|d|^{k:g}, silent otherwise: follows n^{1 - k / 2:g}, against the first version', abs(S[-1] / want - 1) < .03, f'{[round(x, 3) for x in S]}, formula at the last {want:.3f}; the same with a coin toss in place of silence {[round(x, 4) for x in T]}')
# ---- the least total bill, one number of tries for all questions
def bill(w, rel): h = minimize_scalar(lambda l: w * loss(math.exp(l), rel) + math.exp(l), bounds=(0, 14), method='bounded', options=dict(xatol=1e-6)); return h.fun
W = (1e4, 1e6, 1e8, 1e10); B0 = [bill(w, none) for w in W]
for k, nam in ((.5, 'grows like the fourth root of the stakes'), (1., 'fixed')):
    rel = lambda d: [.5 + np.sign(d) * .2 * P(k)(d), .5 - np.sign(d) * .2 * P(k)(d)]; S = [x - bill(w, rel) for w, x in zip(W, B0)]; e = math.log(S[-1] / S[1]) / math.log(W[-1] / W[1]); say(f'fades like distance^{k:g}: saving in tries {nam}', abs(e - (1 - k) / 2) < .02, f'{[round(x, 2) for x in S]} at stakes {W}, exponent {e:.3f}')
# ---- the number of tries may depend on what the relation says: least bill = the old one times the sum of sqrt(P(r) p(r|0))
def part(n, p, noise=4.): z, wz = nodes(0., 9., [1., .05, .3]); return 2 * (wz * phi(z) * p(z) * z) @ ndtr(-z * math.sqrt(n / noise))   # questions symmetric N(0,1), relation about size only
def allot(w, p, mass): return minimize_scalar(lambda l: w * part(math.exp(l), p) + mass * math.exp(l), bounds=(-12, 14), method='bounded', options=dict(xatol=1e-7)).fun
near = lambda z: (z < 1) * 1.; far = lambda z: (z > 1) * 1.; m = 2 * ndtr(1) - 1
for h, nam in ((1., 'always right'), (.9, 'right 9 times in 10')):
    x, y = (lambda z: h * near(z) + (1 - h) * far(z)), (lambda z: h * far(z) + (1 - h) * near(z)); mx = h * m + (1 - h) * (1 - m); want = 1 - math.sqrt(mx * h) - math.sqrt((1 - mx) * (1 - h)); S = [1 - (allot(w, x, mx) + allot(w, y, 1 - mx)) / allot(w, none0, 1.) for none0 in [lambda z: 1 + 0 * z] for w in W]
    say(f'size only ("is |d| above 1?", {nam}), tries allotted by the answer: saves a fixed share of the bill', abs(S[-1] / want - 1) < .02, f'{[round(s, 4) for s in S]}, formula {want:.4f}')
# ---- the solver may stop when it likes. Tries +1/-1 with mean d, d uniform on (-1,1), price c each, loss |d|
def stop(c, H, rel):   # backward over (number of +1, number of -1), only sums within a band; outside the band it stops
    z, wz = nodes(0., 1., [.02, .1, .5]); lp, lm = np.log((1 + z) / 2), np.log((1 - z) / 2); tot = 0; band = int(min(H, 9 * math.sqrt(H)))
    for p, q in zip(rel(z), rel(-z)):
        nxt = None
        for n in range(H, -1, -1):
            j = np.arange(-min(n, band) + (n + min(n, band)) % 2, min(n, band) + 1, 2); up, dn = (n + j) / 2, (n - j) / 2; e = np.exp(np.outer(up, lp) + np.outer(dn, lm)); g = e[::-1]; pa, pb = e @ (wz * p) / 2, g @ (wz * q) / 2; halt = np.minimum(e @ (wz * p * z), g @ (wz * q * z)) / 2
            if nxt is None: V = halt
            else: look = dict(zip(nxt[0].tolist(), nxt[1].tolist())); go = np.array([look.get(i + 1, math.inf) + look.get(i - 1, math.inf) for i in j.tolist()]) + c * (pa + pb); V = np.minimum(halt, go)
            nxt = (j, V)
        tot += float(nxt[1][0])
    return tot
def known(c):   # |d| told exactly: stop at a lead of m, error 1/(1 + odds^m), mean length m(1 - 2 error)/|d|  (gambler's ruin, no backward calculation)
    z, wz = nodes(0., 1., [.001, .01, .05, .2, .5]); M = np.arange(0, 4000)[:, None]; err = 1 / (1 + np.exp(np.minimum(M * np.log((1 + z) / (1 - z)), 700))); return wz @ (c * M * (1 - 2 * err) / z + z * err).min(0)
two = lambda q: (lambda d: [np.where(d > 0, q, 1 - q), np.where(d > 0, 1 - q, q)]); k2 = lambda d: [.5 + np.sign(d) * .5 * d * d, .5 - np.sign(d) * .5 * d * d]; half = lambda d: [(abs(d) > .5) * 1., (abs(d) <= .5) * 1.]
R = {}
for c, H in ((1e-3, 500), (1e-4, 1500)): b = stop(c, H, none); R[c] = dict(bill=b, twice=stop(c, H * 2, none), q7=(b - stop(c, H, two(.7))) / c, k2=(b - stop(c, H, k2)) / c, half=(b - stop(c, H, half)) / c, size=(b - known(c)) / c, free=(b - stop(c, H, lambda d: [(1 + d) / 2, (1 - d) / 2])) / c)
print('     free stopping, tries saved:', {c: {k: round(v, 6 if k in ('bill', 'twice') else 3) for k, v in r.items()} for c, r in R.items()})
a, b = R[1e-3], R[1e-4]; say('free stopping: the length allowed makes no difference; one free try is worth at most one', abs(a['bill'] / a['twice'] - 1) < 1e-4 and abs(b['bill'] / b['twice'] - 1) < 1e-4 and .9 < a['free'] <= 1 + 1e-6)
say('free stopping: a relation about size only keeps a worth, and it grows (the class "nothing" does not survive)', b['size'] > a['size'] > .1 and b['half'] > a['half'] > .1 and b['k2'] > .1, 'told exactly, told whether |d| is above .5, and leader known with (1+d^2)/2'); say('free stopping: right 7 times in 10 even at a tie still saves a share', .05 < b['q7'] * 1e-4 / b['bill'] < .12, f"{a['q7'] * 1e-3 / a['bill']:.3f}, {b['q7'] * 1e-4 / b['bill']:.3f} of the bill")
print('failures', bad)
