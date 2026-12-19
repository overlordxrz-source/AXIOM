"""Are the ratio-1/3 extra ties (opening 2 at K=3; 2, 4 at K=5) real or a coarse-grid artifact? Refine the grid.
A discrete adversary is weaker than the continuous one, so ties can only appear, never vanish, from coarseness at
non-P openings... the test: does forced(p) - A become strictly positive at a finer grid?"""
import sys, json
sys.path.insert(0, 'experiments/astra_review'); sys.path.insert(0, 'experiments')
from openings_weights import openings
for n, K, g in [(4, 3, 16), (4, 3, 24), (5, 3, 16), (4, 3, 27)]:
    w = [3 ** (n - i) for i in range(1, n + 1)]
    A, vals, op = openings(n, K, g, w)
    print(json.dumps(dict(weights='ratio1/3', n=n, K=K, g=g, A=A, forced=vals, openings=op, P=sorted(set(range(K, 0, -2))))), flush=True)
