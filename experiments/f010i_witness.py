"""F010i: the witness world (0, v0 x (K-1), 1 x (n-K)) for K = 2, 3 at larger n. python -m experiments.f010i_witness OUT"""
import json, sys
from fractions import Fraction as Q
from experiments.f010i_oneworld import lb1
from experiments.f010_adaptive import B
out = open(sys.argv[1], 'x')
for K in (3,):
    for n in range(K + 1, 9):
        b, v0 = B(n, K); w = (Q(0),) + (v0,) * (K - 1) + (Q(1),) * (n - K)
        ts = [Q(h, 4 * v0.denominator) for h in range(4 * v0.denominator + 1)]
        v = lb1(w, K, ts, Q); print(json.dumps(dict(n=n, K=K, world=[str(x) for x in w], LB1=str(v), B=str(b), equal=v == b)), file=out, flush=True)
