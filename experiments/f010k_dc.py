"""F010k: divide-and-conquer readers D(n,K) and one-world lower bounds OW(w,K), exact rationals. Forecast: results/F010k/FORECAST.md.
D(n,K) = min_r max_v min_k max(v D(r-1,k), (1-v) 2^-r D(n-r,K-1-k)); D(m,k>=m) = 0, D(m,0) = U(m,0).
OW(w,K) = min over K-sets S of max over unread runs of (hi-lo) 2^-i U(m,0) (i = coordinates before the run, m its length).
python -m experiments.f010k_dc OUT"""
import json, random, sys
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from experiments.f010_adaptive import B, U
from experiments.f010i_oneworld import lb1


@lru_cache(None)
def D(n, K):
    """returns (value, r, v, kp, kt): best first index r, adversary's v, and the largest prefix / tail read counts still binding at v"""
    if K >= n: return (Q(0), None, None, None, None)
    if K == 0: return (U(n, 0), None, None, None, None)
    best = None
    for r in range(1, n + 1):
        P = [D(r - 1, k)[0] for k in range(K)]                              # prefix value with k reads
        T = [Q(1, 2 ** r) * D(n - r, K - 1 - k)[0] for k in range(K)]       # tail value when the prefix has k reads
        g = lambda v: min(max(v * P[k], (1 - v) * T[k]) for k in range(K))
        cands = {Q(0), Q(1)} | {T[b] / (P[a] + T[b]) for a in range(K) for b in range(K) if P[a] + T[b] > 0}
        val, v = max((g(v), v) for v in cands if 0 <= v <= 1)
        if best is None or val < best[0]:
            kp = max([k for k in range(K) if v * P[k] >= val and P[k] > 0], default=-1)
            kt = max([K - 1 - k for k in range(K) if (1 - v) * T[k] >= val and T[k] > 0], default=-1)
            best = (val, r, v, kp, kt)
    return best


def runs(n, S):
    out, i = [], 0
    while i < n:
        if i in S: i += 1; continue
        j = i
        while j < n and j not in S: j += 1
        out.append((i, j)); i = j
    return out


def OW(w, K):
    n = len(w); best = None
    for S in combinations(range(n), K):
        S = set(S); m = Q(0)
        for i, j in runs(n, S):
            lo = w[i - 1] if i > 0 else Q(0); hi = w[j] if j < n else Q(1)
            m = max(m, (hi - lo) * Q(1, 2 ** i) * U(j - i, 0))
        best = m if best is None or m < best else best
    return best


def world(n, K):
    """adversary's world composed from D's own thresholds: w_r = v, prefix = v * world(r-1, kp), tail = v + (1-v) * world(n-r, kt)"""
    if n == 0: return ()
    val, r, v, kp, kt = D(n, K)
    if r is None or K == 0: return tuple(Q(0) for _ in range(n)) if K == 0 else tuple(Q(i + 1, n + 1) for i in range(n))
    pre = world(r - 1, max(kp, 0)) if r > 1 else (); tail = world(n - r, max(kt, 0)) if r < n else ()
    return tuple(v * x for x in pre) + (v,) + tuple(v + (1 - v) * x for x in tail)


def equaliser(n):
    c = [0, 0]
    for i in range(2, n + 2): c.append(c[i - 2] + 2 ** (i + 1))
    return tuple(Q(c[i], c[n + 1]) for i in range(1, n + 1)), Q(1, c[n + 1])


if __name__ == '__main__':
    out = open(sys.argv[1], 'x'); say = lambda **r: print(json.dumps(r), file=out, flush=True)
    # control 1: fast OW agrees with the vertex/t-grid evaluator of F010i on known witnesses and random worlds (grid gives <=)
    assert OW((Q(0), Q(1, 5), Q(1)), 2) == Q(1, 40) and OW((Q(0), Q(1, 5), Q(1, 5), Q(1)), 3) == Q(1, 80)
    assert OW(tuple(Q(x, 21) for x in (0, 1, 2, 5, 10)), 4) == Q(1, 168)
    rng = random.Random(0); worst_gap = 0; viol = 0
    for _ in range(60):
        n = rng.choice((3, 4, 5)); K = rng.randrange(1, n); w = tuple(sorted(Q(rng.randrange(13), 12) for _ in range(n)))
        f = OW(w, K); g = lb1(w, K, [Q(h, 1680) for h in range(1681)], Q); viol += g > f; worst_gap = max(worst_gap, f - g)
    say(control='fast OW vs F010i grid evaluator, 60 random worlds', grid_exceeds_fast=viol, max_fast_minus_grid=float(worst_gap))
    # control 2: reviewed theorems
    bad = [(n, K) for n in range(2, 15) for K in (1, 2, 3) if K < n and D(n, K)[0] != (U(n, 1) if K == 1 else B(n, K)[0])]
    say(control='D = U(n,1) at K=1 and D = B at K=2,3, n<=14', violations=bad)
    from experiments.f010j_recursion import rec, best as best_j
    badj = [(n, K) for n in range(4, 11) for K in range(4, n) if D(n, K)[0] > rec(n, K)]
    say(control='D <= F010j recursion, 4<=K<n<=10', violations=badj)
    for n in range(2, 15):
        for K in range(1, n):
            val, r, v, kp, kt = D(n, K); w = world(n, K)
            rec_ = {'n': n, 'K': K, 'D': str(val), 'r': r, 'v': str(v), 'kp': kp, 'kt': kt, 'B': str(B(n, K)[0]) if 2 <= K < n else None, 'D_over_B': float(val / B(n, K)[0]) if 2 <= K < n else None}
            if n <= 10 or K >= n - 2:
                ow = OW(w, K); rec_.update(OW_composed=str(ow), exact=ow == val, world=[str(x) for x in w])
            if K == n - 1:
                e, d = equaliser(n); rec_.update(equaliser_OW=str(OW(e, K)), equaliser_formula=str(d))
            say(**rec_)
