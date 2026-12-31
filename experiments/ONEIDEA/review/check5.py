"""How easily do ten draws miss a forced second idea? The ring rule 74788663 and its complement (the same rule with the results renamed)."""
import random
from collections import Counter
from own import *
rnd = random.Random(3)
for tab in (74788663, (1 << 32) - 1 - 74788663):
    ow, _ = boolean(5, tab).kinds(); r = {}
    for kind, lo, hi in (("near", 10**6, 10**6 + 1000), ("wide", 1, 10**6)):
        h = Counter()
        for _ in range(200):
            a = {o: rnd.randint(lo, hi) for o in ow}; h[boolean(5, tab, [a[o] for o in ow]).D()] += 1
        r[kind] = dict(h)
    print(tab, r, flush=True)
