import sys; sys.path.insert(0, 'experiments/astra_review')
from poset_game import solve, forced_first, astra_W
from fractions import Fraction as Q
from itertools import combinations
# 1. four-price chain, unit weights, K=3
n = 4; rel = [(0, 1), (1, 2), (2, 3)]; lam = [1] * 4
for g in (4, 8):
    print('chain4 g', g, 'value', solve(n, rel, lam, g), 'Astra 1/W', 1 / astra_W(n, rel, lam))
    print('  forced openings', [str(forced_first(n, rel, lam, g, p)) for p in range(4)])
    for Y in [(0, 2), (0, 1), (1, 2), (1, 3), (0, 3), (2, 3)]:
        print('  batch', tuple(y + 1 for y in Y), 'game', solve(n, rel, lam, g, Y), 'Astra 1/W_Y', 1 / astra_W(n, rel, lam, Y))
