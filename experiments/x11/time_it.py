import sys, time; sys.path.insert(0, 'experiments/x11'); import x11 as X, numpy as np
from kinds import *
r = np.random.default_rng(0)
for k, f in list(KINDS.items()) + [('endless', endless)]:
    t = time.time()
    for _ in range(100): I = E.Inst(f(r), r); I(E.X(r, 96)); z = I(E.X(r, 48))
    print(k, round((time.time() - t) * 10, 2), 'ms per draw', 'clipped', round(float((abs(I(E.X(r, 4000))) >= 5).mean()), 4))
ids, fam, mid, _ = E.rules(0, E.blind().RULES)
for names, h in ((list(KINDS), False), (['decay'], True)): _, l, s, a = X.train(0, 9, names, fam, 150, h); print(names[:2], h, 's per 1000 steps', round(s / .15), 'acc', round(a, 3))
