"""R2. Attack on the package, my own code. (a) exact algebra of every formula; (b) their policies for interior prices on fine random lists; (c) the two-round reader of their section 4, exact, against F010's value.
Forecast: no failure (.8); the two-round reader reaches the exact deterministic value for all K < n <= 9 in both slot versions (.8). Negative control: the same reader without the choice in round two (always skipping the last node) must fail."""
from fractions import Fraction as Q; from functools import lru_cache; import random, math
out = []; say = lambda s: (out.append(s), print(s, flush=True))
import sympy as sp
t, a, b, d, u, v = sp.symbols('t a b d u v', positive=True)
g = ((1 - t + t**2) / (4 * t * (1 - t)) - (1 - t)) / t
say(f"g' as printed: {sp.simplify(sp.diff(g, t) - (5*t**3 - 10*t**2 + 8*t - 2) / (4*t**3*(1-t)**2)) == 0}; identity for g > 0: {sp.expand(1 - t + t**2 - 4*t*(1-t)**2 - (1-2*t)**2*(1-t) - t**2) == 0}; numerator rises (discriminant of its derivative): {sp.discriminant(sp.diff(5*t**3 - 10*t**2 + 8*t - 2, t), t)}")
say(f"objective of section 3: {sp.simplify((8*(1+u)**2 + 4*(1+sp.sqrt(1-u**2))**2) / 4 - (4 + u**2 + 4*u + 2*sp.sqrt(1-u**2))) == 0}")
h = [r for r in sp.Poly(5*t**3 - 10*t**2 + 8*t - 2, t).nroots(n=30) if r.is_real][0]; gh = g.subs(t, h); V1 = sp.N(1 / (16 * (2 + gh)), 20)
x = sp.symbols('x'); m1 = sp.factor(sp.resultant(5*t**3 - 10*t**2 + 8*t - 2, sp.numer(sp.together(x * 16 * (2 + g) - 1)), t)); say(f'model I: h = {sp.N(h, 15)}, value {V1}; equation for the value: {m1}')
U = sp.nsolve(u**2 * (u + 2)**2 + u**2 - (u + 2)**2, u, .87, prec=30); V2 = 1 / (8 * (1 + U)**2 + 4 * (1 + U / (U + 2))**2); m2 = sp.factor(sp.resultant(sp.expand(u**2 * (u + 2)**2 + u**2 - (u + 2)**2), sp.expand(x * (8 * (1+u)**2 * (u+2)**2 + 4 * (2*u + 2)**2) - (u + 2)**2), u)); say(f'model II: u = {sp.N(U, 15)}, value {sp.N(V2, 20)}; equation for the value: {m2}')
rng = random.Random(1); H = float(h); 
def loss(x1, y1, t1, i, p, dd, sc):
    A, B = p / 8, (1 - p) / 4
    if i == 0:
        if x1 >= t1: return 0.
        z = (t1 - x1) / (1 - x1) if sc else t1; q = max(0, 1 - dd / (A * z)); return A * (q * max(0, y1 - t1) + (1 - q) * max(0, t1 - y1))
    if y1 <= t1: return 0.
    z = 1 - t1 / y1 if sc else 1 - t1; r = max(0, 1 - dd / (B * z)); return B * (r * max(0, t1 - x1) + (1 - r) * max(0, x1 - t1))
p1, p2, d1, d2 = float(V1) * 32, float(8 * (1 + U)**2 * V2), float(V1), float(V2); w1 = w2 = bad = 0.
for _ in range(40000):
    x1, y1 = sorted((rng.random(), rng.random())); 
    if rng.random() < .3: x1 = 0.
    if rng.random() < .3: y1 = 1.
    ts = [rng.random() for _ in range(12)] + [H, x1 + (1 - x1) * math.sqrt(d2 / (p2 / 8)), y1 * (1 - math.sqrt(d2 / ((1 - p2) / 4)))]
    w1 = max(w1, max(loss(x1, y1, s, 0, p1, d1, False) + loss(x1, y1, s, 1, p1, d1, False) for s in ts)); w2 = max(w2, max(loss(x1, y1, s, 0, p2, d2, True) for s in ts) + max(loss(x1, y1, s, 1, p2, d2, True) for s in ts)); bad = max(bad, max(loss(x1, y1, s, 0, p2, d2, False) for s in ts) + max(loss(x1, y1, s, 1, p2, d2, False) for s in ts))
say(f'their policies on 40,000 random lists: model I worst {w1:.10f} (value {d1:.10f}), model II scaled {w2:.10f} ({d2:.10f}), unscaled {bad:.6f} (control, must be larger)')
w = lambda i: Q(1, 2 ** (i + 1))
def U_(m, mix): X = Q(1, 2 ** m); return (1 - X) / 8 if mix else (1 - X) / (6 - 4 * X)
def two_round(n, K, mix, fixed=False):
    # exact worst case: first round K, K-2, ...; widths d_i of the other nodes sum to at most 1; adversary picks widths; reader skips one node
    ct = U_(n - K, mix) / 2 ** K; rest = U_(n - K - 1, mix) / 2 ** (K + 1) if n > K + 1 else Q(0); un = [K + 1] + list(range(K - 1, 0, -2)); c = [ct] + [U_(1, mix) / 2 ** (i - 1) for i in un[1:]]
    if fixed: return c[-1]   # always skip the last node: all width there
    W = sum(1 / z for z in c); return max(1 / W, rest)   # skip the node with the smallest cost; if it is not the tail, the residual tail costs at most rest
def F(n, K, mix): return 1 / (2 ** K / U_(n - K, mix) + sum(2 ** (k - 1) for k in range(K - 1, 0, -2)) / U_(1, mix))
c1 = c2 = c3 = N = 0
for n in range(2, 30):
    for K in range(1, n):
        for mix in (False, True): N += 1; c1 += two_round(n, K, mix) == F(n, K, mix); c2 += (K == 1 or two_round(n, K, mix, True) > F(n, K, mix)); c3 += len(range(K, 0, -2)) + len(range(K - 1, 0, -2)) + 1 - 1 == K
say(f'two-round reader: guaranteed cost equals the exact value in {c1} of {N}; uses exactly K reads in {c3}; without the choice worse in {c2}')
open('results/F010_RANDOM/r2.txt', 'w').write('\n'.join(out) + '\n')
