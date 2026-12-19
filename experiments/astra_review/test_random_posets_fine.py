"""DOUBLED GRID (n = 4 only, first 40 posets of the same seed): falsification pass on the continuous upper bound. Corrected test: each forced opening / batch Y is played on a grid g that is a multiple of BOTH W and W_Y, so the
note's hard profile is playable. Skip cases where that grid would exceed 12."""
import sys, random, time, math; sys.path.insert(0, 'experiments/astra_review')
from poset_game import solve, astra_W
from fractions import Fraction as Q
from itertools import combinations
def grid_for(*Ws):
    g = 1
    for W in Ws:
        d = (Q(W)).numerator  # W integer here (b in {1,2})
        g = g * d // math.gcd(g, d)
    return 2 * (g if g >= 2 else 2)
rng = random.Random(20261219); st = dict(posets=0, value_ok=0, open_cases=0, open_ok=0, batches=0, batch_ok=0, skipped=0); fails = []
for trial in range(40):
    n = 4
    rel = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < .45]
    lam = [rng.choice([1, 2]) for _ in range(n)]
    W = astra_W(n, rel, lam); st['posets'] += 1
    g = grid_for(W)
    if g <= 24: st['value_ok'] += solve(n, rel, lam, g) == 1 / W
    for r in ([1, 2]):
        for Y in combinations(range(n), r):
            WY = astra_W(n, rel, lam, Y); g = grid_for(W, WY)
            if g > 24: st['skipped'] += 1; continue
            gv = solve(n, rel, lam, g, Y); ok = gv == 1 / WY
            key = 'open' if r == 1 else 'batch'
            st[key + ('_cases' if r == 1 else 'es')] += 1; st[key + '_ok'] += ok
            if not ok: fails.append(dict(n=n, rel=rel, lam=lam, Y=Y, g=g, game=str(gv), astra=str(1 / WY)))
print(st); print('FAILS', fails[:6])
