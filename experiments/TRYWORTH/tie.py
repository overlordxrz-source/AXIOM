"""What is a relation worth when the ways nearly tie? Checks of research/foundations/H1/WORTH_AT_THE_TIE.md, by exact integrals (no simulation). usage: tie.py"""
import numpy as np, math
from scipy.special import ndtr
from scipy.optimize import brentq
bad = 0; phi = lambda x: np.exp(-x * x / 2) / math.sqrt(2 * math.pi); gl, gw = np.polynomial.legendre.leggauss(160)
def say(name, ok, extra=''):
    global bad; bad += not ok; print(('ok   ' if ok else 'FAIL ') + name, extra)
def nodes(a, b, cuts=()):   # quadrature on [a,b], cut at the kinks, finer near 0
    e = sorted({a, b, *[c for c in cuts if a < c < b]}); x = np.concatenate([(q - p) / 2 * gl + (q + p) / 2 for p, q in zip(e, e[1:])]); w = np.concatenate([(q - p) / 2 * gw for p, q in zip(e, e[1:])]); return x, w
# ---- two ways. Difference d ~ N(mu, s2) over the population; n tries give its mean with variance v = noise/n; the relation names the better way, right with chance (1 + g(|d|))/2
def loss(v, g, mu=.4, s=1.3, cut=1.):   # expected loss against always taking the better way, divided by v
    r = math.sqrt(v); y, wy = nodes(0., 13. ** (1 / 3), [min((cut / r) ** (1 / 3), 13. ** (1 / 3))]); u, wu = y ** 3, wy * 3 * y * y; f = lambda x: phi((x - mu) / s) / s; h = g(r * u); tot = 0
    up = f(r * u) * u * wu; dn = f(-r * u) * u * wu; A = lambda t, e: (up * (1 + e * h) / 2) @ phi(np.subtract.outer(u, t)); B = lambda t, e: (dn * (1 - e * h) / 2) @ phi(np.add.outer(u, t))
    for e in (1, -1):   # the relation says "first" or "second"
        t0 = brentq(lambda t: float((A(np.array([t]), e) - B(np.array([t]), e))[0]), -12, 12, xtol=1e-14); a, wa = nodes(-12., t0, [-4.]); b, wb = nodes(t0, 12., [4.]); tot += wa @ A(a, e) + wb @ B(b, e)
    return tot
none = lambda x: 0 * x; power = lambda c, k: (lambda x: c * np.minimum(1, x) ** k)
def saved(n, g, noise=4.): L = loss(noise / n, g) / n; return brentq(lambda m: loss(noise / m, none) / m - L, n * .999, n * 60, xtol=1e-9, rtol=1e-13) - n
EZ = lambda p: 2 ** (p / 2) * math.gamma((p + 1) / 2) / math.sqrt(math.pi); c = .4; N = (300, 1000, 3000, 10000)
for k in (.25, .5, .75, 1.):
    S = [saved(n, power(c, k)) for n in N]; ex = math.log(S[-1] / S[1]) / math.log(N[-1] / N[1]); want = EZ(1 + k) ** 2 * c * c * 4. ** k * N[-1] ** (1 - k)
    say(f'reliability at a near-tie fades like distance^{k}: tries saved grow like n^{1 - k}', abs(ex - 1 + k) < .05 and abs(S[-1] / want - 1) < .1, f'saved {[round(x, 2) for x in S]} at {N}, exponent {ex:.3f}, formula at the last {want:.2f}')
S = [saved(n, power(c, 2.)) for n in N]; say('fades like distance^2: tries saved go to 0', S[-1] < S[0] / 10, f'{[round(x, 4) for x in S]}')
a = lambda t: t * ndtr(t) + phi(t)
def K(q): t0 = brentq(lambda t: q * a(t) - (1 - q) * a(-t), -12, 12, xtol=1e-14); x, w = nodes(-12., t0, [-4.]); y, z = nodes(t0, 12., [4.]); return 2 * (q * (w @ a(x)) + (1 - q) * (z @ a(-y)))
for q in (.6, .7, .9, .99):
    g = (lambda q: (lambda x: 0 * x + 2 * q - 1))(q); S = [saved(n, g) for n in (100, 1000, 10000)]; want = .5 / K(q) - 1
    say(f'right with chance {q} even at a tie: a fixed share', abs(S[-1] / 10000 / want - 1) < .01, f'{[round(x / n, 4) for x, n in zip(S, (100, 1000, 10000))]} more tries per try in hand, formula {want:.4f}')
even = lambda n: 0.   # a relation about the size of the difference only
def loss2(v, mu=0., s=1.3):   # says "far" when |d| > 1, exact: even relation, no kink at 0
    r = math.sqrt(v); u, wu = nodes(0., 13., [min(1 / r, 13.), .5, 3.]); f = lambda x: phi((x - mu) / s) / s; tot = 0
    for far in (0, 1): m = (r * u > 1) == far; a1 = (f(r * u) * u * wu * m) @ phi(np.subtract.outer(u, x0)); b1 = (f(-r * u) * u * wu * m) @ phi(np.add.outer(u, x0)); tot += w0 @ np.minimum(a1, b1)
    return tot
x0, w0 = nodes(-12., 12., [-4., 0., 4.]); say('a relation that tells only how far apart the ways are, not which leads: worth 0', abs(loss2(.01) - loss(.01, none, mu=0.)) < 1e-9, f'losses {loss2(.01):.10f} and {loss(.01, none, mu=0.):.10f}')
# ---- three ways, everything normal: exact change of the expected best along a path of covariances
C = {(0, 1): 2, (0, 2): 1, (1, 2): 0}; con = lambda i, j: np.eye(3)[i] - np.eye(3)[j]
def ties(mu, V):   # density that i and j are equal and both above the third
    o = {}
    for (i, j), k in C.items(): l, q = con(i, j), con(i, k); s2 = l @ V @ l; b = q @ V @ l / s2; m = q @ mu - b * (l @ mu); v = q @ V @ q - b * b * s2; o[i, j] = phi(l @ mu / math.sqrt(s2)) / math.sqrt(s2) * ndtr(m / math.sqrt(v))
    return o
tx, tw = np.polynomial.legendre.leggauss(12); tx = (tx + 1) / 2; tw = tw / 2
def step(mu, V0, V1): D = V1 - V0; return sum(w * .5 * sum(d * (con(*p) @ D @ con(*p)) for p, d in ties(mu, V0 + t * D).items()) for t, w in zip(tx, tw))
rng = np.random.default_rng(5); inv = np.linalg.inv; worst = 0; out = 0; seen = []
def spd(a): m = rng.normal(size=(3, 5)); return a * m @ m.T / 5 + .05 * a * np.eye(3)
def worth(mu, P, Si, R, n): V = lambda m, r: inv(P) - inv(P + m * Si + r); T = V(n, R); hi = np.linalg.eigvals(inv(Si) @ R).real.max(); return brentq(lambda m: step(mu, T, V(m, 0 * R)), n * (1 - 1e-7), n + hi * 1.01 + 1e-6, xtol=1e-10, rtol=1e-15) - n
for _ in range(12):
    mu = rng.normal(0, .5, 3); P = inv(spd(1.)); Si = inv(spd(2.)); v = rng.normal(size=3); R = np.outer(v, v) * rng.uniform(.2, 3) if _ % 2 else spd(1.5); S = inv(Si); w = ties(mu, inv(P)); num = sum(d * con(*p) @ S @ R @ S @ con(*p) for p, d in w.items()); den = sum(d * con(*p) @ S @ con(*p) for p, d in w.items()); lim = num / den; e = np.linalg.eigvals(S @ R).real
    for n in (1., 10., 100.): x = worth(mu, P, Si, R, n); out += not (e.min() - 1e-5 <= x <= e.max() + 1e-5)
    x = worth(mu, P, Si, R, 3e4); worst = max(worst, abs(x / lim - 1)); seen.append((round(e.min(), 2), round(e.max(), 2), round(x, 2)))
say('three ways: worth near the tie formula at 30,000 tries, 12 random cases', worst < .01, f'largest gap {100 * worst:.2f}%'); say('three ways: worth always between the smallest and largest ratio of information', out == 0, f'smallest, largest, worth: {seen[:4]}')
# a relation that explains nearly all of the differences between ways, but only about a hopeless one
mu = np.array([0., 0., -6.]); P = inv(np.diag([.05, .05, 4.])); I = np.eye(3); u3, u1 = np.outer(I[2], I[2]) * 25, np.outer(con(0, 1), con(0, 1)) * .5; ex = lambda R: np.trace(inv(P) - inv(P + R)) / np.trace(inv(P))
lose, top = worth(mu, P, I, u3, 1000.), worth(mu, P, I, u1, 1000.); say('explains most of the variation, about a way that never leads: worth almost nothing', lose < .05 < .5 < top, f'explains {100 * ex(u3):.0f}% and is worth {lose:.4f} tries; one about the two leaders explains {100 * ex(u1):.2f}% and is worth {top:.3f}')
print('failures', bad)
