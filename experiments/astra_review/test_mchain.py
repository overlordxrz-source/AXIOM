import sys, time; sys.path.insert(0, 'experiments/astra_review')
from poset_game import solve, astra_W
from fractions import Fraction as Q
from itertools import combinations
def chains(m, swap_first=False):
    rel = []
    for c in range(m):
        x, y, z = 3 * c, 3 * c + 1, 3 * c + 2
        if c == 0 and swap_first: rel += [(y, x), (x, z)]   # B: item 3c is now the MIDDLE of chain 0
        else: rel += [(x, y), (y, z)]
    return rel
g = 4
for m in (2, 3):
    n = 3 * m; lam = [1] * n; Y = tuple(3 * c for c in range(m)); t = time.perf_counter()
    for name, sw in (('A', False), ('B', True)):
        rel = chains(m, sw)
        print(f'm={m} {name}: value {solve(n, rel, lam, g)}  batch Y={Y}: game {solve(n, rel, lam, g, Y)} Astra {1/astra_W(n, rel, lam, Y)}', flush=True)
    # all smaller batches: identical game value in A and B?
    diff = same = 0; vals = set()
    for r in range(1, m):
        for S in combinations(range(n), r):
            a = solve(n, chains(m), lam, g, S); b = solve(n, chains(m, True), lam, g, S)
            vals.add((str(a), str(b))); same += a == b; diff += a != b
    print(f'm={m}: smaller batches equal in A and B: {same}, differ: {diff}; distinct (A,B) values: {sorted(vals)}  [{time.perf_counter()-t:.0f}s]', flush=True)
