"""F010j: continuous regret estimate of explicit adaptive readers at (5,4). Regret of a deterministic reader = sup over worlds w
of reg(F(w, R(w))) (the leaf of w is its fibre). Fibres at vertices (f010i_oneworld.reg). Sup over w searched on a grid
plus the adversarial candidates; t on a fine grid. Searches give LOWER estimates of a reader's regret.
python -m experiments.f010j_reader OUT den tden"""
import json, sys
from fractions import Fraction as Q
from itertools import combinations_with_replacement as cwr
from experiments.f010i_oneworld import reg

C = 1 / 21


def run_reader(choose, w, K):
    known = {}
    for _ in range(K):
        i = choose(known); known[i] = w[i]
    return set(known)


def new_reader(known, c=C):          # 0-based indices: a2 first; if a2 < c skip a1, else read a1; then tail as the (3,2) reader
    if not known: return 1
    a2 = known[1]
    if a2 < c:
        for i in (2, 3, 4):
            if i not in known: return i
    if 0 not in known: return 0
    if 3 not in known: return 3      # tail a3..a5 in [a2,1], 2 reads: read a4, then a3 if rel(a4) >= 1/5 else a5
    rel = (known[3] - a2) / (1 - a2) if a2 < 1 else 1
    return 2 if rel >= 1 / 5 else 4


def reviewer(known, v0=1 / 5):       # published reader at K = 4: a1, a2, a4, then a3 if a4 >= v0 else a5
    for i in (0, 1, 3):
        if i not in known: return i
    return 2 if known[3] >= v0 else 4


def estimate(choose, den, tden, extra=()):
    ts = [h / tden for h in range(tden + 1)]; best, arg = -1.0, None
    worlds = [tuple(x / den for x in w) for w in cwr(range(den + 1), 5)] + list(extra)
    for w in worlds:
        v = reg(w, run_reader(choose, w, 4), ts, float)
        if v > best: best, arg = v, w
    return best, arg


if __name__ == '__main__':
    den, tden = int(sys.argv[2]), int(sys.argv[3])
    adv = [tuple(x / 21 for x in (0, 1, 2, 5, 10)), (0, 1 / 5, 1 / 5, 1 / 5, 1), (0, C, C, C, 1), (0, 0, 1 / 5, 1 / 5, 1)]
    out = open(sys.argv[1], 'x')
    for name, ch in ((('reviewer', reviewer), ('new_c=1/21', new_reader)) if len(sys.argv) < 5 else (('new_c=1/21', new_reader),)):
        b, w = estimate(ch, den, tden, adv)
        print(json.dumps(dict(reader=name, den=den, tden=tden, est=b, world=w, vs_1_160=b / (1 / 160), vs_1_168=b / (1 / 168))), file=out, flush=True)
