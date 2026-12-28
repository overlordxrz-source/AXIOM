"""Theorem 8 by own code: (a) for all patterns on 3 and 4 facts; Theorem 6 for bundles; the factor 4 for bundles (Petersen graph, two numbers per fact)"""
import random
from lib import *
from one7b import basis, inside
from forms_ac import antichains
r = random.Random(3)
def price(rows, cols, K):
    """fewest rows giving q (last column) when the facts in K are known; cols[j] = fact of number j"""
    keep = [j for j, f in enumerate(cols) if not K >> f & 1]
    for t in range(1, len(rows) + 1):
        for S in itertools.combinations(rows, t):
            if inside(basis([[x[j] for j in keep] + [x[-1]] for x in S]), [0] * len(keep) + [1]): return t
    return None
for m in (3, 4):
    ok = 0; A = antichains(m)
    for F in A:
        cols = [i for s in F for i in range(m) if s >> i & 1]; rows = []; j = 0
        for s in F: x = [0] * (len(cols) + 1); x[-1] = 1; n = n1(s); [x.__setitem__(k, r.choice((1, 2, 5))) for k in range(j, j + n)]; j += n; rows.append(x)
        ok += all(price(rows, cols, K) == (1 if any(s & K == s for s in F) else None) for K in range(1 << m))
    print(f"8(a), {m} facts: {ok} of {len(A)}")
rows = [[1, 1, 0, 0, 1], [0, 0, 1, 1, 1]]; cols = [0, 1, 1, 2]      # q+x1+x2, q+x2'+x3
print("Theorem 6, fact 2 = two numbers: prices of 12, 23, 13:", price(rows, cols, 3), price(rows, cols, 6), price(rows, cols, 5), "| tie of 1 and 3 (x1 known from x3)?", inside(basis([[1, 1, 0, 0, 1], [0, 0, 1, 1, 1], [0, 0, 0, 1, 0]]), [1, 0, 0, 0, 0]))
E = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]; F = [1 << a | 1 << b for a, b in E]; Ls = outside(F, 10)
for b in (1, 2, 3):
    h = {}
    if b * max(10 - n1(L) for L in Ls) > 15: LL = [L for L in Ls if b * (10 - n1(L)) <= 15]
    else: LL = Ls
    if b == 3:      # more columns than the C program takes: 8(a) gives no leak at all with 3 numbers, checked by rank
        W = []; seen = {}
        for a, c in E:
            x = [0] * 31; x[30] = 1
            for v in (a, c): x[3 * v + seen.setdefault(v, 0)] = 1; seen[v] += 1
            W.append(x)
        print("b=3: q reachable from any largest outside set?", any(inside(basis([[x[j] for j in range(30) if not L >> j // 3 & 1] + [1] for x in W]), [0] * (3 * (10 - n1(L))) + [1]) for L in Ls)); continue
    for _ in range(300):
        W = []; line = {v: [r.randint(-9, 9) or 1 for _ in range(b)] for v in range(10)}; d = {v: [r.randint(-9, 9) for _ in range(b)] for v in range(10)}
        for a, c in E:
            x = [0] * (10 * b)
            for v in (a, c):
                y = r.randint(-50, 50) if b > 1 else 0
                for j in range(b): x[b * v + j] = line[v][j] + y * d[v][j]
            W.append(x)
        t, n = leak(W, 10 * b, [sum(((1 << b) - 1) << (b * v) for v in range(10) if L >> v & 1) for L in LL], 9); h[t] = h.get(t, 0) + 1
    print(f"Petersen graph, {b} number(s) per fact, 15 pairs of price 1: cheapest leak -> how many of 300 weightings {dict(sorted(h.items()))}; outside sets used {len(LL)} of {len(Ls)}")
