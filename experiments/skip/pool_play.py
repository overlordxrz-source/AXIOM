"""The policy for m unfinished problems of which some, nobody says which, share both offsets: read the y side of all, compare the a's, read one z side for each different a.  Exact whole numbers.  python3 pool_play.py"""
import random
r_ = random.Random(4); BIG = 10**12; num = lambda: r_.randrange(-BIG, BIG)
def game(m, r, groups):
    off = [(num(), num()) for _ in range(m)]
    for g in groups:
        for t in g[1:]: off[t] = off[g[0]]
    P = []
    for a, b in off: x = num(); y = [num() for _ in range(r - 1)]; z = [num() for _ in range(r - 1)]; y.append(x + b - sum(y)); z.append(x + a - sum(z)); P.append((x, y, a + sum((j + 1)*c for j, c in enumerate(y)), z, b + sum((j + 1)*c for j, c in enumerate(z))))
    paid = 0; known = {}; ans = []
    for x, y, A, z, B in P:
        paid += r + 1; a = A - sum((j + 1)*c for j, c in enumerate(y))
        if a not in known: paid += r; x1 = sum(z) - a; known[a] = sum(y) - x1       # b of this group
        ans.append(sum(y) - known[a])
    return paid, sum(u != p[0] for u, p in zip(ans, P))
for m, r, groups in ((3, 2, [(0, 1)]), (3, 2, [(0, 2)]), (3, 2, []), (10, 3, [(2, 7)]), (100, 3, [(5, 61)]), (100, 3, [(1, 2, 3), (50, 99)]), (100, 3, [tuple(range(i, 100, 10)) for i in range(10)])):
    q = [game(m, r, groups) for _ in range(300)]; g = m - sum(len(x) - 1 for x in groups); print(f"m {m:3d} r {r} different pairs of offsets {g:3d}: readings {set(x for x, _ in q)}, formula m(r+1) + r*different = {m*(r + 1) + r*g}, alone {m*(2*r + 1)}, wrong answers {sum(w for _, w in q)}")
