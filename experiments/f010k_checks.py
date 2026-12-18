"""F010k-3 checks: D at n=15,16; lb1 (vertex evaluator, no run formula) on w*; finer-grid exact leaf regret of the F010j readers.
python -m experiments.f010k_checks OUT"""
import json, sys, time
from fractions import Fraction as Q
from itertools import combinations_with_replacement as cwr
from experiments.f010k_dc import D, runs
from experiments.f010k_family import F, wstar
from experiments.f010i_oneworld import lb1
from experiments.f010j_reader import run_reader


def new_reader(known, c=Q(1, 21)):     # F010j's reader with exact thresholds (its file compares Fractions with the float 1/5)
    if not known: return 1
    a2 = known[1]
    if a2 < c:
        for i in (2, 3, 4):
            if i not in known: return i
    if 0 not in known: return 0
    if 3 not in known: return 3
    rel = (known[3] - a2) / (1 - a2) if a2 < 1 else Q(1)
    return 2 if rel >= Q(1, 5) else 4


def reviewer(known, v0=Q(1, 5)):
    for i in (0, 1, 3):
        if i not in known: return i
    return 2 if known[3] >= v0 else 4
from experiments.f010_adaptive import U


def leaf(w, S):
    n = len(w); m = Q(0)
    for i, j in runs(n, S):
        lo = w[i - 1] if i > 0 else Q(0); hi = w[j] if j < n else Q(1); m = max(m, (hi - lo) * Q(1, 2 ** i) * U(j - i, 0))
    return m


if __name__ == '__main__':
    out = open(sys.argv[1], 'x'); say = lambda **r: print(json.dumps(r), file=out, flush=True)
    say(check='Q1 D = F at n=15,16', mismatches=[(n, K) for n in (15, 16) for K in range(2, n) if D(n, K)[0] != F(n, K)])
    for n, K in ((6, 4), (7, 4), (7, 5), (8, 6)):
        t0 = time.time(); w = wstar(n, K); pts = (Q(0),) + w + (Q(1),)
        ts = sorted({a + Q(k, 120) * (b - a) for a in pts for b in pts if b > a for k in range(121)})
        v = lb1(w, K, ts, Q); say(check='Q2 lb1 on w*', n=n, K=K, lb1=str(v), F=str(F(n, K)), equal=v == F(n, K), n_t=len(ts), sec=round(time.time() - t0))
    for name, ch, dens, target in (('new (read a2 first, c=1/21)', new_reader, (21, 42), Q(1, 168)), ('published', reviewer, (10, 20), Q(1, 160))):
        for den in dens:
            t0 = time.time(); best, arg, cnt = Q(-1), None, 0
            for w in cwr(range(den + 1), 5):
                w = tuple(Q(x, den) for x in w); v = leaf(w, run_reader(ch, w, 4)); cnt += 1
                if v > best: best, arg = v, w
            say(check='Q3 exact leaf regret over grid worlds', reader=name, den=den, worlds=cnt, max=str(best), target=str(target), above_target=best > target, equal=best == target, argmax=[str(x) for x in arg], sec=round(time.time() - t0))
