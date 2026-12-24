"""Own check of ChatGPT's two bounds (AXIOM-119040-review, 24 Dec 2026). Exact fractions; small worlds solved completely. No code taken from the review."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import math
# ---- lower bound for one domain: N equally likely keys, B fair bits; stop at the first yes or right proposal
def lower(N, B):
    inc = sorted([F(1, N * 2 ** j) for j in range(1, B + 1) for _ in range(N)] + [F(1, 2 ** B)] * 2 ** B, reverse=True); left, t = F(1), F(0)
    for g in inc:
        if left <= 0: break
        t += left; left -= g
    return t
def optimum(N, B):                                          # the true optimum, by going through every state: which bits of each key were asked (all no), which strings were proposed (all wrong)
    objs = range(2 ** B)
    @lru_cache(None)
    def mass(asked, prop): return sum(1 for k in range(N) for o in objs if not o & asked[k] and not prop >> o & 1)
    @lru_cache(None)
    def V(asked, prop):
        m = mass(asked, prop)
        if m == 0: return 0
        best = None
        for k in range(N):
            if k and asked[k] == asked[k - 1]: continue     # keys are interchangeable
            for b in range(B):
                if not asked[k] >> b & 1:
                    a = tuple(sorted(asked[:k] + (asked[k] | 1 << b,) + asked[k + 1:]))
                    if mass(a, prop) < m: v = V(a, prop); best = v if best is None or v < best else best
        for o in objs:
            if not prop >> o & 1 and mass(asked, prop | 1 << o) < m: v = V(asked, prop | 1 << o); best = v if best is None or v < best else best
        return m + best
    return F(V((0,) * N, 0), N * 2 ** B)
for N, B in ((2, 2), (3, 2), (4, 2), (6, 2), (2, 3), (3, 3)): print(f'small world N={N} B={B}: true optimum {float(optimum(N, B)):.4f}  >=  bound {float(lower(N, B)):.4f}', 'ok' if optimum(N, B) >= lower(N, B) else 'BOUND BROKEN')
L1, L2 = lower(961, 12), lower(900, 12); assert L1 == F(9 * 961, 8) + F(257, 2) and L2 == F(9 * 900, 8) + F(257, 2)
print('lower bound per domain', float(L1), float(L2), '| life', float(L1 + L2 + 120))
# ---- upper bound with s stored rules
p = [F(2 ** (11 - r), 4095) for r in range(12)]; fin = lambda r: max(F(1), F(23, 2) - r); a = sum(q * (r + F(1, 2)) for r, q in enumerate(p)); b = sum(q * (F(1, 2) + fin(r)) for r, q in enumerate(p))
def surv(s): return F(30, 31) * (2 + (2 * s - 2) * F(30, 31)) + F(1, 31) * (60 + (s - 1) * F(60, 31))
def tail():
    t, q = F(0), F(1)
    for d in range(10): t += 1 + q; q /= 29 - d
    return t
def upper(s): return 12 + 12 * b + a * (961 + surv(s) + tail())
print('upper bound, 64 rules', float(upper(64)), '| distance', float(L1 + L2 + 120 - upper(64)), '| largest number of rules for which upper < lower:', max(s for s in range(1, 2000) if upper(s) < L1 + L2 + 120))
# counting DIFFERENT predicted keys instead of links (mean of a concave count: an estimate, not a bound)
est = lambda s: 12 + 12 * b + a * (961 + 961 * (1 - math.exp(-float(surv(s)) / 961)) + tail()); print('with different keys counted (estimate), 64 rules', round(float(est(64)), 1), '; stays below the lower bound up to', max(s for s in range(1, 3000) if est(s) < L1 + L2 + 120), 'rules')
print('one isolated domain without keeping the key: two sweeps, then 1024 strings', .5 * (481 + 11.5) + .25 * (961 + 481 + 10.5) + .25 * (1922 + 512.5), 'against 1452.03; twelve of them', 12 * 1218)
