"""Exact check of the three inequality families in the all-n lower-bound proof (F010_ADAPTIVE_LOWER.md), normalised by s = 8F:
(a) interior chain run i+1..i+m (right neighbour i+m+1 <= K+1 read): (J_{i+m} - J_{i-1}) 2^-i U(m,0) >= 1/8, equality iff m = 1;
(b) block ending in the tail at a read tail coordinate, u >= 2: (J_K - J_{i-1}) 2^-i U(m,0) >= 1/8 for i = K+1-u, m >= u;
(c) u = 1, no tail reads: (1/s - J_{K-1}) 2^-K U(n-K,0) = 1/8 exactly; and the top coordinate of w* is <= 1 (sortedness holds by construction).
python -m experiments.f010k_lower_check"""
from fractions import Fraction as Q
from experiments.f010_adaptive import U
from experiments.f010k_family import F, J as J0

J = lambda k: 0 if k < 0 else J0(k)
bad = {'a': 0, 'a_eq_not_m1': 0, 'b': 0, 'c': 0, 'top_le_1': 0}; cnt = {'a': 0, 'b': 0, 'c': 0}
for K in range(2, 41):
    for i in range(0, K):
        for m in range(1, K - i + 1):
            v = Q(J(i + m) - J(i - 1), 2 ** i) * U(m, 0); cnt['a'] += 1; bad['a'] += v < Q(1, 8); bad['a_eq_not_m1'] += (v == Q(1, 8)) != (m == 1)
    for u in range(2, K + 2):
        i = K + 1 - u
        for m in range(u, u + 25):
            cnt['b'] += 1; bad['b'] += Q(J(K) - J(i - 1), 2 ** i) * U(m, 0) < Q(1, 8)
    for n in range(K + 1, K + 30):
        s = 8 * F(n, K); cnt['c'] += 1; bad['c'] += (1 / s - J(K - 1)) * Q(1, 2 ** K) * U(n - K, 0) != Q(1, 8); bad['top_le_1'] += s * J(K) > 1
print('cases', cnt, 'failures', bad)
