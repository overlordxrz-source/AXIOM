"""F4. My own check of the referee's three blocking points. Forecast: all three right (.9).
1) n=7, K=2, weights (2/3)^k: packing bound 520/2471, upper bound by recursion 2/9 (and lower bound 2/9 is the referee's hand proof: tested here by grid play).
2) n=2, K=1, random slot: a random reader reaches 1/36 < 1/32 = A*; no reader beats 1/40.
3) with a decoder that is best for what was read, random reads gain nothing at (2,1)."""
from fractions import Fraction as Q; import itertools, numpy as np
src = open('experiments/f010_short/f1_principle.py').read(); exec(src[src.index('from fractions'):src.index('part = sys.argv[1]')])
for q, n, K in ((Q(2, 3), 7, 2), (Q(1, 3), 7, 2), (Q(1, 2), 7, 2)): c = costs([q ** k for k in range(n)], False); a, b = packing(n, K, c)[0], recursion(n, K, c); say(f'1) q={q}, n={n}, K={K}: one list {a} = {float(a):.4f}, recursion (a real reader) {b} = {float(b):.4f}')
f2 = open('experiments/f010_short/f2_gap.py').read(); exec(f2[f2.index('def play'):f2.index('cases =')]); c = costs([Q(2, 3) ** k for k in range(7)], False); say(f'   price grid, adversary restricted, 9 levels: {play(7, 2, c, 9):.4f}')
lam = [Q(1, 4), Q(1, 8)]; cost = lambda a, t: [sum(l * max(x - t, 0) for l, x in zip(lam[:j], a)) + sum(l * max(t - x, 0) for l, x in zip(lam[j:], a[j:])) for j in range(3)]
G = [Q(i, 24) for i in range(25)]; worst = 0
def one(v, t):  # best random slot when only a1 = v is known: a2 in [v, 1]
    P = [cost((v, b), t) for b in (v, Q(1))] + [cost((v, min(max(t, v), Q(1))), t)]; best = None
    for i, j in itertools.product(range(3), repeat=2):
        for s in [Q(0), Q(1)] + [(p2[j] - p1[j]) / d for p1, p2 in itertools.combinations(P, 2) for d in [(p1[i] - p1[j]) - (p2[i] - p2[j])] if d]:
            if 0 <= s <= 1:
                m = max(s * p[i] + (1 - s) * p[j] for p in P)
                if best is None or m < best[0]: best = (m, i, j, s)
    return best
for t in G:
    B = {v: one(v, t) for v in G}
    for a in G:
        for b in G:
            if b >= a: C = cost((a, b), t); _, i, j, s = B[a]; e = Q(8, 9) * (s * C[i] + (1 - s) * C[j]) + Q(1, 9) * C[2 if b < t else 1]; worst = max(worst, e)
say(f'2) reader mixing 8/9 and 1/9, worst over all lists and thresholds in steps of 1/24: {worst} (claimed at most 1/36); A* = {recursion(2, 1, costs(lam, True))}')
h = Q(1, 2); L = [((Q(0), Q(0)), Q(2, 5)), ((Q(0), Q(1)), Q(2, 5)), ((Q(1), Q(1)), Q(1, 5))]; val = []
for pos in (0, 1): val.append(sum(min(sum(p * cost(a, h)[j] for a, p in L if a[pos] == v) for j in range(3)) for v in (Q(0), Q(1))))
say(f'   three lists with weights 2/5, 2/5, 1/5 at t = 1/2: best expected cost when reading a1 {val[0]}, a2 {val[1]} (claimed at least 1/40)')
say(f'3) forced guarantee after reading a1 = 0: {one(Q(0), h)[0]}; after reading a2 = 1 the run a1 has weight 1/4, so W/4 = 1/16: whichever is read, a decoder that minimises its guarantee pays at least 1/32 on some list')
open('results/F010_SHORT/f4.txt', 'w').write('\n'.join(out) + '\n')
