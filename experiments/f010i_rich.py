"""F010i stop-rule check: (n,K) with K >= 4 on a richer price set (grid k/den). python -m experiments.f010i_rich OUT n K den"""
import json, sys
from fractions import Fraction as Q
from experiments.f010i_oneworld import run
n, K, den = map(int, sys.argv[2:5])
vals = tuple(Q(k, den) for k in range(den + 1))
print(json.dumps(run(n, K, vals, 4 * den)), file=open(sys.argv[1], 'x'), flush=True)
