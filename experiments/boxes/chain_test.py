import collections, random, sys, time
from chain import *
import layer
n = int(sys.argv[1]); r = random.Random(3); C = own_chains(); SH = {}; t0 = time.time()
def shelf(sh):
    if sh not in SH: SH[sh] = Shelf({b: C[b] for b in sh}); print("shelf", sh, [len(l) for l in SH[sh].level], f"{time.time()-t0:.1f}s", flush=True)
    return SH[sh]
for form, state, lack in [(f, "whole", False) for f in ("one", "two", "in-out", "stacked")] + [("in-out", "whole", True), ("stacked", "whole", True), ("in-out", "broken", False), ("stacked", "broken", False), ("one", "lawless", False)]:
    c = collections.Counter(); v0 = collections.Counter(); why = collections.Counter(); t = time.time()
    for _ in range(n):
        while True:
            m = make(form, r, state); sh = shelf_for(m, r, lack)
            if sh: break
        a, q, d, w = solve(lambda x: m["tab"][x], m["starts"], shelf(sh), r); k = "UNKNOWN" if a is None else "right" if list(a) == m["far"] else "WRONG"; c[k] += 1; why[(d, w)] += 1
        a, _, _ = layer.solve(lambda x: m["tab"][x], m["starts"], {b: LOOK[BUILDS[b][0]] for b in sh}, {b: layer.MOVERS[BUILDS[b][1]] for b in sh}, r); v0["UNKNOWN" if a is None else "right" if list(a) == m["far"] else "WRONG"] += 1
    print(f"{form:8s} {state:8s} {'a piece is lacking' if lack else '':18s} v1 {dict(c)}  v0 {dict(v0)}  {dict(why)} {(time.time()-t)/n:.2f}s each", flush=True)
