"""Is any held-out key a disguised copy of one training key? Best agreement over 7 keys x 6 role assignments x 2 signs, 20,000 pairs."""
import sys, numpy as np
sys.path.insert(0, 'experiments/x9')
from repr_pilot import TRAIN, HELD, QS, draw
rng = np.random.default_rng(4); a, b = draw(rng, 20000), draw(rng, 20000)
for h, k in HELD.items():
    y = k(a) < k(b); r = sorted(((float(np.mean((s * t(a[:, q]) < s * t(b[:, q])) == y)), f, s, q) for f, t in TRAIN.items() for s in (1, -1) for q in QS), key=lambda z: z[0], reverse=True)
    print(h, 'best single training key', [(round(x[0], 3), x[1], x[3]) for x in r[:3]], '-> DISGUISED COPY' if r[0][0] >= .95 else '-> not a copy')
