"""The two rule languages, the test maps and the test for 'sound and useful', used by first_counts.py and builder.py. r is the source of chance; set it with seed(n)."""
import random, heapq
r = random.Random(0); L = 'ab01'
def seed(n): r.seed(n)
def maze(n, loops, r):
    A = {(x, y): {} for x in range(n) for y in range(n)}; E = []
    nb = lambda c: [(c[0] + a, c[1] + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (c[0] + a, c[1] + b) in A]
    s = [(0, 0)]; seen = {(0, 0)}
    while s:
        c = s[-1]; o = [d for d in nb(c) if d not in seen]
        if not o: s.pop(); continue
        d = r.choice(o); A[c][d] = A[d][c] = 1; seen.add(d); s.append(d)
    for c in A:
        for d in nb(c):
            if d not in A[c] and r.random() < loops: A[c][d] = A[d][c] = 1
    return A
def expr(k): return r.choice(L) if k == 0 or r.random() < .4 else (r.choice(('+', '-', '*', 'max', 'min')), expr(k - 1), expr(k - 1))
def val(e, a, b):
    if isinstance(e, str): return {'a': a, 'b': b, '0': 0, '1': 1}[e]
    x, y = val(e[1], a, b), val(e[2], a, b); return {'+': x + y, '-': x - y, '*': x * y, 'max': max(x, y), 'min': min(x, y)}[e[0]]
COARSE = [(('=', d), [('join', w)] * j + ['drop']) for d in (0, 1, 2, 3, 4) for j in (0, 1) for w in (('+', 'a', 'b'), ('max', 'a', 'b'), ('min', 'a', 'b'), 'a', '1')[:5 if j else 1]]
def fine(): return (r.choice('=<>'), r.randrange(5)), [r.choice((('join', expr(2)), ('link', r.randrange(4), r.randrange(4), expr(2)), ('cut', r.randrange(4)), 'drop')) for _ in range(r.randrange(1, 4))]
def run(rule, A):
    (o, d), acts = rule; G = {c: dict(v) for c, v in A.items()}
    for c in list(G):
        k = len(G[c])
        if not {'=': k == d, '<': k < d, '>': k > d}[o]: continue
        for a in acts:
            if c not in G: break
            N = sorted(G[c])
            if a == 'drop':
                for x in N: del G[x][c]
                del G[c]
            elif a[0] == 'cut':
                if a[1] < len(N): del G[c][N[a[1]]], G[N[a[1]]][c]
            else:
                for i, j in ([(i, j) for i in range(len(N)) for j in range(i)] if a[0] == 'join' else [(a[1], a[2])]):
                    if max(i, j) >= len(N) or i == j: continue
                    x, y = N[i], N[j]; w = val(a[-1], G[c][x], G[c][y])
                    if w < 0: return None
                    G[x][y] = G[y][x] = min(w, G[x].get(y, 1e9))
    return G
def dist(G, s):
    D, q = {}, [(0, s)]
    while q:
        l, c = heapq.heappop(q)
        if c not in D:
            D[c] = l
            for d, w in G[c].items(): heapq.heappush(q, (l + w, d))
    return D
Z = [maze(n, l, random.Random(i)) for i, (n, l) in enumerate(((4, .1), (5, .2), (6, .05), (7, .1)))]; ZD = [{c: dist(A, c) for c in A} for A in Z]
def core(A):                                                                      # the same map without dead ends: here only joining corridors can help
    A = {c: dict(v) for c, v in A.items()}
    while 1:
        x = [c for c in A if len(A[c]) < 2]
        if not x: return A
        for c in x:
            for d in A[c]: del A[d][c]
            del A[c]
Y = [core(maze(n, l, random.Random(i))) for i, (n, l) in enumerate(((5, .2), (6, .2), (7, .15)), 9)]; YD = [{c: dist(A, c) for c in A} for A in Y]
def good(rule, Z=Z, ZD=ZD):
    gone = 0
    for A, D in zip(Z, ZD):
        G = run(rule, A)
        if not G or len(G) < max(4, len(A) / 4) or G == A: return 0                # without a real map left, a rule that eats nearly everything passes by accident (first version: 152 of 155 'finds')
        gone += 1 - len(G) / len(A)
        for c in G:
            E = dist(G, c)
            if any(E.get(d) != D[c][d] for d in G): return 0
    return gone / len(Z) >= .2
corridor = lambda x: good(x, Y, YD)
