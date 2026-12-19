"""Independent check of Astra Prop 1 (original weights) using the REPO's F010k divide-and-conquer recursion D(n,K)
(experiments/f010k_dc.py, written before the note). For every forced first read r, value_r = the recursion's value
with r fixed; openings = argmin set. Compare with P = {K, K-2, ...} ∩ [1, K]. Also compare min value with F010's F(n,K)."""
import sys, json
sys.path.insert(0, '.')
from fractions import Fraction as Q
from experiments.f010k_dc import D
from experiments.f010k_family import F
def forced(n, K, r):
    P = [D(r - 1, k)[0] for k in range(K)]
    T = [Q(1, 2 ** r) * D(n - r, K - 1 - k)[0] for k in range(K)]
    g = lambda v: min(max(v * P[k], (1 - v) * T[k]) for k in range(K))
    cands = {Q(0), Q(1)} | {T[b] / (P[a] + T[b]) for a in range(K) for b in range(K) if P[a] + T[b] > 0}
    return max(g(v) for v in cands if 0 <= v <= 1)
agree = dis = 0
for n in range(3, 17):
    for K in range(2, n):
        vals = {r: forced(n, K, r) for r in range(1, n + 1)}
        best = min(vals.values()); opens = sorted(r for r, v in vals.items() if v == best)
        P = sorted(set(range(K, 0, -2)))
        ok = opens == P and best == F(n, K)
        agree += ok; dis += not ok
        if not ok or n in (6, 10, 16): print(json.dumps(dict(n=n, K=K, openings=opens, P=P, value=str(best), F=str(F(n, K)), match=ok)))
print('TOTAL agree', agree, 'disagree', dis)
