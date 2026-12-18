"""Check of the nonadaptive corollary N(n,K) = 2^-K U(n-K) (fixed read sets), against a direct evaluator of
Definition 2.2 that does not use the run formula (experiments/f010_direct_eval.py, written by the independent
reviewer of the manuscript). For each read set S: the worst regret over a grid of sorted inputs (direct
evaluation) must equal max over unread runs of 2^-i U(m), and no grid input may exceed it; the minimum over S
must equal 2^-K U(n-K) and be attained only by the prefix {1..K}. Negative control: a wrong formula."""
import sys
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement
sys.path.insert(0, 'experiments')
from f010_direct_eval import leaf

def U(m): return Fr(2**m - 1, 2 * (3 * 2**m - 2))

def runs_value(n, S):
    best, i = Fr(0), 0
    k = 1
    while k <= n:
        if k in S: k += 1; continue
        i = k - 1; m = 0
        while k <= n and k not in S: m += 1; k += 1
        best = max(best, Fr(1, 2**i) * U(m))
    return best

checks = fails = 0
def check(c, msg):
    global checks, fails
    checks += 1
    if not c: fails += 1; print('FAIL', msg)

for n, grid in [(2, 3), (3, 3), (4, 3), (5, 2), (6, 1)]:
    vals = [Fr(g, grid) for g in range(grid + 1)]
    inputs = list(combinations_with_replacement(vals, n))
    for K in range(1, n):
        per = {}
        for S in combinations(range(1, n + 1), K):
            pred = runs_value(n, set(S))
            worst = max(leaf(n, S, list(a)) for a in inputs)
            check(worst == pred, (n, K, S, worst, pred))
            per[S] = pred
        N = min(per.values())
        check(N == Fr(1, 2**K) * U(n - K), (n, K, N))
        check([S for S, v in per.items() if v == N] == [tuple(range(1, K + 1))], (n, K, 'prefix unique'))
        check(all(v >= Fr(1, 2**(K - 1)) / 8 for S, v in per.items() if S != tuple(range(1, K + 1))), (n, K, 'bound'))
        # negative control: the wrong formula 2^-K U(n-K+1) must not match
        check(N != Fr(1, 2**K) * U(n - K + 1), (n, K, 'negative control matched'))
    print(f'n={n} done, checks so far {checks}, fails {fails}', flush=True)

# asymptotic ratio F/N: strictly above 9/13 for all 2<=K<n<=60, approaching it
def F(n, K):
    M, x = 2**K, Fr(1, 2**(n - K)); e = 8 if K % 2 == 0 else 16
    return 3 * (1 - x) / (26 * M - e - (20 * M - e) * x)
worst = min(F(n, K) / (Fr(1, 2**K) * U(n - K)) for n in range(3, 61) for K in range(2, n))
check(worst > Fr(9, 13), 'ratio > 9/13'); check(worst - Fr(9, 13) < Fr(1, 10**6), 'ratio approaches 9/13')
print('min F/N over 2<=K<n<=60:', float(worst), '; 9/13 =', float(Fr(9, 13)))
print(f'checks run: {checks}; failures: {fails}')
