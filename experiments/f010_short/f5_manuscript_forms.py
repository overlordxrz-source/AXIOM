"""F5. Closed forms printed in adaptive_reading_v2.tex, exact. The first version of Theorem 6.1 had J_{K-2}; this check caught it (negative control below)."""
from fractions import Fraction as Q
J = lambda k: 2 ** (k + 1) // 3 if k >= 0 else 0
S = lambda K: sum(2 ** (k - 1) for k in range(K - 1, 0, -2)); a = b = c = t = 0
for n in range(2, 40):
    for K in range(1, n):
        x = Q(1, 2 ** (n - K)); t += 1; r = 2 ** K / ((1 - x) / 8) + 16 * S(K); a += r == 2 ** (K + 3) / (1 - x) + 16 * J(K - 1); c += r == 2 ** (K + 3) / (1 - x) + 16 * J(K - 2)
        b += K < 2 or 2 ** K / ((1 - x) / (6 - 4 * x)) + 8 * S(K) == 2 ** (K + 1) * (4 - 3 * x) / (1 - x) + 8 * J(K - 3)
s = f'randomised slot, sum = closed form in {a} of {t}; with J_(K-2) in {c} (K = 1 and some small cases only); fixed slot, sum = main theorem in {b} of {t}; ratio at K = n-K = 60: {float((6 * 2 ** 60 + 8 * S(60)) / (8 * 2 ** 60 + 16 * S(60))):.6f}'
print(s); open('results/F010_SHORT/f5.txt', 'w').write(s + '\n')
