"""F010 manuscript check: every identity the manuscript's proofs use, plus exact replays.

Run: .venv/bin/python experiments/f010_paper_check.py > results/F010_paper/check.stdout
Exit code 0 iff every positive check passes AND every negative control fails as it should.
Exact rationals (fractions.Fraction) and sympy only; no floating point decides anything.
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
import sys

import sympy as sp

FAIL = []
NCHECK = [0]


def check(name, ok):
    NCHECK[0] += 1
    if not ok:
        FAIL.append(name)
        print("FAIL", name)


def J(k):
    """Lichtenberg sequence A000975 with J_{-1} = 0."""
    if k == -1:
        return 0
    assert k >= 0
    return (2 ** (k + 1)) // 3


def lam(i):
    return Fr(1, 2 ** (i + 1))


def U_cover(m):
    """No-information value by the covering formula max_j 1/(1/T_j + 1/P_{j+1})."""
    if m == 0:
        return Fr(0)
    W = sum(lam(i) for i in range(1, m + 1))
    best = Fr(0)
    for j in range(m):
        P1 = sum(lam(i) for i in range(1, j + 2))
        T = W - sum(lam(i) for i in range(1, j + 1))
        best = max(best, 1 / (1 / T + 1 / P1))
    return best


def U(m):
    """Closed form (2^m - 1) / (2 (3 2^m - 2))."""
    if m == 0:
        return Fr(0)
    return Fr(2 ** m - 1, 2 * (3 * 2 ** m - 2))


def B(n, K):
    x = Fr(1, 2 ** (n - K))
    return Fr(1, 2 ** (K + 1)) * (1 - x) / (4 - 3 * x)


def F(n, K, gain=None):
    g = 8 * J(K - 3) if gain is None else gain(K)
    return 1 / (1 / B(n, K) + g)


def F_closed(n, K):
    M = 2 ** K
    x = Fr(1, 2 ** (n - K))
    e = 8 if K % 2 == 0 else 16
    return 3 * (1 - x) / (26 * M - e - (20 * M - e) * x)


# ---------------------------------------------------------------- Lemma 2: U(m)
for m in range(0, 41):
    check(f"U cover = closed form, m={m}", U_cover(m) == U(m))
    if m >= 1:
        W = sum(lam(i) for i in range(1, m + 1))
        check(f"U = 1/(4+1/W), m={m}", U(m) == 1 / (4 + 1 / W))
check("U increasing to 1/6", all(U(m) < U(m + 1) < Fr(1, 6) for m in range(0, 40)))
check("U(1)=1/8, U(2)=3/20", U(1) == Fr(1, 8) and U(2) == Fr(3, 20))

# ---------------------------------------------------------------- closed form of F, facts (i)-(iii)
for n in range(3, 61):
    for K in range(2, n):
        check(f"F closed form ({n},{K})", F(n, K) == F_closed(n, K))
for k in range(1, 80):
    check(f"(i) k={k}", J(k) - J(k - 2) == 2 ** (k - 1))
for a in range(-1, 40):
    for b in range(-1, 40):
        check(f"(ii) {a},{b}", 3 * (J(a) - J(b)) >= 2 ** (a + 1) - 2 ** (b + 1) - 1)
for n in range(3, 61):
    for K in range(2, n):
        s = 8 * F(n, K)
        check(f"(iii) ({n},{K})", 1 / s == J(K - 1) + Fr(2 ** K, 8) / U(n - K))
        check(f"w* in [0,1] ({n},{K})", s * J(K) <= 1)

# ---------------------------------------------------------------- symbolic induction steps
M, x = sp.symbols("M x", positive=True)
Bs = (1 - x) / (2 * M * (4 - 3 * x))            # B(n,K) with M = 2^K, x = 2^-(n-K)
Jeven = (M / 4 - 1) / 3                          # J_{K-3}, K even (K-3 odd)
Jodd = (M / 4 - 2) / 3                           # J_{K-3}, K odd  (K-3 even)
Fe = 1 / (1 / Bs + 8 * Jeven)
Fo = 1 / (1 / Bs + 8 * Jodd)
check("sym F even closed", sp.simplify(Fe - 3 * (1 - x) / (26 * M - 8 - (20 * M - 8) * x)) == 0)
check("sym F odd closed", sp.simplify(Fo - 3 * (1 - x) / (26 * M - 16 - (20 * M - 16) * x)) == 0)
# odd step: F(n,K) = F(n-1,K-1)/2  (K-1 even: M -> M/2, x unchanged)
check("sym odd step", sp.simplify(Fo - Fe.subs(M, M / 2) / 2) == 0)
# even step: F(n,K) = y/(1+8y), y = F(n-2,K-2)/4  (K-2 even: M -> M/4, x unchanged)
y = Fe.subs(M, M / 4) / 4
check("sym even step (y-branch)", sp.simplify(Fe - y / (1 + 8 * y)) == 0)
# even step: xi = F(n-2,K-1)/4 <= F(n,K)  (K-1 odd: M -> M/2, x -> 2x)
xi_full = Fo.subs({M: M / 2}).subs(x, 2 * x)
num = sp.factor(sp.together(4 * Fe - xi_full))
nnum, nden = sp.fraction(num)
Q = (26 * M - 56) - (60 * M - 168) * x + (40 * M - 112) * x ** 2
ratio = sp.simplify(nnum / Q)
print("even-step numerator / Q =", ratio, "; denominator =", sp.factor(nden))
check("sym even step quadratic: ratio is a positive constant", ratio.is_number and ratio > 0)
f1, f2 = [fa for fa, _ in sp.factor_list(nden)[1]]
for xv in (sp.Rational(1, 128), sp.Rational(1, 4), sp.Rational(1, 2)):
    for Mv in (16, 64, 2 ** 20):
        check(f"denominator factors negative at M={Mv}, x={xv}",
              f1.subs({M: Mv, x: xv}) < 0 and f2.subs({M: Mv, x: xv}) < 0)
check("quadratic vertex at 3/4", sp.simplify((60 * M - 168) / (2 * (40 * M - 112)) - sp.Rational(3, 4)) == 0)
check("quadratic at x=1/2 is 6M", sp.expand(Q.subs(x, sp.Rational(1, 2)) - 6 * M) == 0)
# exact spot-check of the inequality itself for M = 16..2^20, x on a grid in (0,1/2]
for KK in range(4, 21, 2):
    for q in range(1, 65):
        xv = Fr(q, 128)
        Mv = 2 ** KK
        lhs = 3 * (1 - 2 * xv) / (13 * Mv - 16 - (20 * Mv - 32) * xv)
        rhs = 4 * 3 * (1 - xv) / (26 * Mv - 8 - (20 * Mv - 8) * xv)
        check(f"xi <= F grid K={KK} x={xv}", lhs <= rhs)
# K = 2 base: y = U(n-2)/4, xi <= U(n-3)/8
Ux = (1 - x) / (6 - 4 * x)
y2 = Ux / 4
check("sym K=2 base y-branch = B(n,2)", sp.simplify(y2 / (1 + 8 * y2) - Bs.subs(M, 4)) == 0)
gap2 = sp.factor(sp.together(Bs.subs(M, 4) - Ux.subs(x, 2 * x) / 8))
print("K=2 base: B(n,2) - U(n-3)/8 =", gap2)
for q in range(1, 65):
    xv = Fr(q, 128)
    check(f"K=2 xi grid {xv}", (1 - xv) / (8 * (4 - 3 * xv)) >= (1 - 2 * xv) / (8 * (6 - 8 * xv)))

# ---------------------------------------------------------------- parity reader recursion g(n,K)
g = {}
for n in range(0, 41):
    for K in range(0, n + 1):
        if K == 0:
            g[n, K] = U(n)
        elif K == n:
            g[n, K] = Fr(0)
        elif K % 2 == 1:
            g[n, K] = g[n - 1, K - 1] / 2
        else:
            yy = g[n - 2, K - 2] / 4
            g[n, K] = max(yy / (1 + 8 * yy), g[n - 2, K - 1] / 4)
for n in range(3, 41):
    for K in range(2, n):
        check(f"g = F ({n},{K})", g[n, K] == F(n, K))

# prefix reader: R1 applied K-2 times, then the K=2 reader; value B(n,K)
for n in range(3, 41):
    for K in range(2, n):
        pre = g[n - K + 2, 2] / 2 ** (K - 2)
        check(f"prefix = B ({n},{K})", pre == B(n, K))
        check(f"B >= F, strict iff K>=4 ({n},{K})", (B(n, K) > F(n, K)) == (K >= 4) and B(n, K) >= F(n, K))
        check(f"B/F < 13/12 ({n},{K})", B(n, K) / F(n, K) < Fr(13, 12))
print("largest B/F for n<=40:", max(B(n, K) / F(n, K) for n in range(3, 41) for K in range(2, n)))

# ---------------------------------------------------------------- run formula and OW(w*)


def run_regret(n, S, w):
    """Leaf regret by the run formula: max over maximal unread runs of (hi-lo) 2^-i U(m)."""
    best = Fr(0)
    read = sorted(S)
    bounds = [0] + read + [n + 1]
    for a, b in zip(bounds, bounds[1:]):
        m = b - a - 1
        if m <= 0:
            continue
        lo = Fr(0) if a == 0 else w[a - 1]
        hi = Fr(1) if b == n + 1 else w[b - 1]
        best = max(best, (hi - lo) * Fr(1, 2 ** a) * U(m))
    return best


def wstar(n, K, scale=Fr(1)):
    s = 8 * F(n, K) * scale
    return [s * J(min(i - 1, K)) for i in range(1, n + 1)]


def adjacent_unread_free(n, K, S):
    unread = [i for i in range(1, K + 2) if i not in S]
    return all(b - a > 1 for a, b in zip(unread, unread[1:]))


for n in range(3, 14):
    for K in range(2, n):
        w = wstar(n, K)
        vals = {S: run_regret(n, S, w) for S in combinations(range(1, n + 1), K)}
        ow = min(vals.values())
        check(f"OW(w*) = F ({n},{K})", ow == F(n, K))
        binding = [S for S, v in vals.items() if v == ow]
        check(f"binding sets = no two adjacent unread chain coords ({n},{K})",
              set(binding) == {S for S in vals if adjacent_unread_free(n, K, set(S))})
        cnt = sum(comb(K + 2 - u, u) * comb(n - K - 1, u - 1) for u in range(1, K + 2))
        check(f"binding count formula ({n},{K})", len(binding) == cnt)

# ---------------------------------------------------------------- negative controls (must fail)
neg = []
# wrong gain 8 J_{K-2} breaks the recursion somewhere
neg.append(("wrong gain 8J_{K-2}", all(g[n, K] == F(n, K, gain=lambda K: 8 * J(K - 2))
                                         for n in range(5, 20) for K in range(2, n))))
# scaled w* drops below F at every pair tested
for sc in (Fr(99, 100), Fr(101, 100)):
    ok_all = True
    for n in range(4, 11):
        for K in range(2, n):
            w = wstar(n, K, sc)
            if max(w) > 1:
                continue
            ow = min(run_regret(n, S, w) for S in combinations(range(1, n + 1), K))
            ok_all &= (ow == F(n, K))
    neg.append((f"w* scaled by {sc}", ok_all))
# threshold c moved by 10% in the even step no longer gives F
ok_all = True
for n in range(5, 20):
    for K in range(4, n, 2):
        yy = g[n - 2, K - 2] / 4
        c = 8 * yy / (1 + 8 * yy) * Fr(11, 10)
        val = max(c / 8, g[n - 2, K - 1] / 4, (1 - c) * yy)
        ok_all &= (val == F(n, K))
neg.append(("threshold c * 1.1", ok_all))
for name, passed in neg:
    NCHECK[0] += 1
    if passed:
        FAIL.append("NEGATIVE CONTROL DID NOT FAIL: " + name)
        print("FAIL negative control passed:", name)
    else:
        print("negative control fails as it should:", name)

print(f"checks run: {NCHECK[0]}; failures: {len(FAIL)}")
sys.exit(1 if FAIL else 0)
