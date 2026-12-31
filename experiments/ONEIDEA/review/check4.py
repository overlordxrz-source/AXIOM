"""All 254 rules on 5 things in a ring that turning the ring does not change: D at equal prices and with weights equal only within kinds. Then rows, and sort 5."""
import random, time
from collections import Counter
from own import *
rnd = random.Random(12); n = 5; seen = {}; k = 0; t0 = time.time()
for x in range(32):
    if x in seen: continue
    y = x
    while y not in seen: seen[y] = k; y = ((y << 1) | (y >> 4)) & 31
    k += 1
E = Counter(); S = Counter(); split = 0; bad = []
for f in range(1, (1 << k) - 1):
    tab = sum(1 << x for x in range(32) if (f >> seen[x]) & 1); p = boolean(5, tab); d = p.D(); ow, _ = p.kinds(); top = 1
    for i in range(6):
        a = {o: rnd.randint(1, 10**6) if i % 2 else 10**6 + rnd.randint(0, 1000) for o in ow}; top = max(top, boolean(5, tab, [a[o] for o in ow]).D())
    E[d] += 1; S[top] += 1; split += d == 1 and top > 1
    if top > 1: bad.append((tab, d, top))
print("rules:", sum(E.values()), "| D equal prices", dict(E), "| largest D in six draws equal only within kinds", dict(S), "| one idea at equal prices but more without coincidences:", split, bad, f"({time.time()-t0:.0f} s)", flush=True)
r = [(n, row(n).N(tuple(range(n))), row(n).D()) for n in range(3, 33)]; print("rows 3..32: with N > 1:", sum(x[1] > 1 for x in r), "one idea in", sum(x[1] > 1 and x[2] == 1 for x in r), r, flush=True)
p = order(5, lambda p: p); t0 = time.time(); print("sort 5 D", p.D(), f"({time.time()-t0:.0f} s)")
