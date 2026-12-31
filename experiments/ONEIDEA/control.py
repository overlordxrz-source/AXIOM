"""Program against listing every best way one by one: equal prices, prices forced equal only by symmetry, few-valued prices (many ties)."""
import random
from ideas import *
from count import orbits
rnd = random.Random(7); bad = n_ = 0
for n in (3, 4):
    for t in logic_classes(n):
        w, c = logic(n, t); ow, ot = orbits(w, c); cases = [(None, None)]
        for hi in (10**6, 2, 2, 3): cases.append(([rnd.randint(1, hi) for _ in ow], [rnd.randint(1, hi) for _ in ot]))
        for hi in (10**6, 2):
            a = {o: rnd.randint(1, hi) for o in ow}; b = {o: rnd.randint(1, hi) for o in ot}; cases.append(([a[o] for o in ow], [b[o] for o in ot]))
        for a, b in cases:
            w, c = logic(n, t, a, b); P = Problem(w, c); N = P.N(tuple(range(len(w))))
            if N > (600 if n == 3 else 40): continue
            r = brute(Problem(w, c)); n_ += 1
            if (r[0], r[1], r[3]) != (N, Problem(w, c, False).count(), P.count()) or r[1] != r[2]: bad += 1; print("DIFFERS", n, t, a, b, r)
print("cases listed one by one:", n_, "| program differs in:", bad)
