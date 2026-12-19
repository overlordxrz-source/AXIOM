"""(a) 4/13 limit at q=1/2 from the REPO's proven F(n,K) and the fixed reader N = 2^-K U(n-K,0) (F010 block formula).
(b) Symbolic check of the general-q algebra: N/u = (1-q^d)/(2-q-q^d), Lu = 2 sum_{j<=K/2} q^{2j}; 1-A/N = LN/(1+LN)
    -> 2q^2/(2-q+q^3); Gamma limit at q=1/2 = 52/49 with W_I = L + 1/N, W_R = L + 2/u.
(c) The first-crossing claim for N: C(block) = max_r (P_r^-1 + S_r^-1)^-1 is attained at r = first, for q in {1/2, 1/3, 1/5}, d <= 12."""
import sys; sys.path.insert(0, '.')
from fractions import Fraction as Q
from experiments.f010k_family import F
from experiments.f010_adaptive import U
for K, d in [(4, 4), (8, 8), (16, 16), (24, 24), (32, 32)]:
    n = K + d; N = Q(1, 2 ** K) * U(d, 0); A = F(n, K)
    print(f'K={K} d={d}: 1 - F/N = {float(1 - A / N):.6f}   (4/13 = {4/13:.6f})', flush=True)
import sympy as sp
q, u = sp.symbols('q u', positive=True)
lim = sp.simplify((2*q**2/(1-q**2)) * (1/(2-q)) / (1 + (2*q**2/(1-q**2)) * (1/(2-q))))
print('limit 1-A/N =', sp.factor(lim), ' equals 2q^2/(2-q+q^3):', sp.simplify(lim - 2*q**2/(2-q+q**3)) == 0, ' at q=1/2:', lim.subs(q, sp.Rational(1, 2)))
L = 2*q**2/(1-q**2) / u; N = u/(2-q); WI = L + 1/N; WR = L + 2/u
G = sp.simplify(1/(1 - L*(1/WI - 1/WR)))
print('Gamma limit at q=1/2:', sp.nsimplify(G.subs(q, sp.Rational(1, 2))))
for qq in (Q(1, 2), Q(1, 3), Q(1, 5)):
    ok = True
    for dd in range(1, 13):
        w = [qq ** k for k in range(dd)]
        Cs = [1 / (1 / sum(w[:r + 1]) + 1 / sum(w[r:])) for r in range(dd)]
        ok &= max(Cs) == Cs[0] and Cs[0] == (1 - qq ** dd) / (2 - qq - qq ** dd)
    print(f'first crossing attains C and N/u formula holds, q={qq}, d<=12:', ok)
