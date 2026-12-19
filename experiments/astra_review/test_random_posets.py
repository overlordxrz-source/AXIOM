"""Random posets, weights lam in {1,2} (b in {2,1}), grid g = W so the hard profile lies on the grid.
Checks with MY game solver: (1) value == 1/W; (2) optimal openings == complement of the intersection of all
maximum-weight <2-chains; (3) every batch Y of size 2 (and 3 when n=5): value == 1/W_Y."""
import sys, random, time; sys.path.insert(0, 'experiments/astra_review')
from poset_game import solve, closure, astra_W
from fractions import Fraction as Q
from itertools import combinations
def max_chains(n, rel, lam):
    lt = closure(n, rel); b = [Q(2) / l for l in lam]
    p2 = [[any(lt[i][z] and lt[z][j] for z in range(n)) for j in range(n)] for i in range(n)]
    chains = [S for r in range(1, n + 1) for S in combinations(range(n), r) if all(p2[a][c] or p2[c][a] for a, c in combinations(S, 2))]
    W = max(sum(b[v] for v in S) for S in chains)
    return W, [set(S) for S in chains if sum(b[v] for v in S) == W]
rng = random.Random(20261219); stats = dict(posets=0, value_ok=0, open_ok=0, batches=0, batch_ok=0); fails = []
t0 = time.perf_counter()
for trial in range(40):
    n = 4 if trial < 28 else 5
    rel = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < .45]
    lam = [rng.choice([1, 2]) for _ in range(n)]
    W, mc = max_chains(n, rel, lam)
    g = int(W) if W == int(W) else int(2 * W)
    g = max(g, 2)
    if (W * g) % 1 or g > 12: continue
    stats['posets'] += 1
    v = solve(n, rel, lam, g); okv = v == 1 / W; stats['value_ok'] += okv
    opens = {p for p in range(n) if solve(n, rel, lam, g, (p,)) == v}
    pred = set(range(n)) - set.intersection(*mc); oko = opens == pred; stats['open_ok'] += oko
    for r in ([2] if n == 4 else [2, 3]):
        for Y in combinations(range(n), r):
            stats['batches'] += 1; gv = solve(n, rel, lam, g, Y); av = 1 / astra_W(n, rel, lam, Y)
            ok = gv == av; stats['batch_ok'] += ok
            if not ok: fails.append(dict(n=n, rel=rel, lam=lam, Y=Y, game=str(gv), astra=str(av)))
    if not (okv and oko): fails.append(dict(n=n, rel=rel, lam=lam, value=str(v), W=str(W), opens=sorted(opens), pred=sorted(pred)))
print(stats, f'{time.perf_counter()-t0:.0f}s'); print('FAILS', fails[:8])
