"""X1c post hoc (not registered): lower envelope of total = queries + lam * wrong answers over all routes."""
import json
import sys
from collections import defaultdict

rows = [json.loads(x) for x in open(sys.argv[1])]
q, e = defaultdict(int), defaultdict(int)
for r in rows:
    q[r['route']] += r['queries']
    e[r['route']] += not r['correct']
lam, out = 0.0, []
while True:                                   # walk the envelope: at each lam the best route, then the next switch
    best = min(q, key=lambda ro: (q[ro]+lam*e[ro], e[ro]))
    out.append(dict(from_lam=lam, from_lam_over_L=lam/4096, route=best, queries=q[best], wrong=e[best]))
    nxt = [((q[ro]-q[best])/(e[best]-e[ro]), ro) for ro in q if e[ro] < e[best]]
    if not nxt:
        break
    lam = min(nxt)[0]
print(json.dumps(dict(totals={ro: dict(queries=q[ro], wrong=e[ro]) for ro in q}, envelope=out), indent=1))
