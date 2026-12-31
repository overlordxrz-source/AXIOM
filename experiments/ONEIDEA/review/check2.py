import random, time
from collections import Counter, defaultdict
from own import *
rnd = random.Random(99)
# 1. Theorem 1 on random problems: 2 to 4 answers, dependent questions, few-valued prices and weights (many ties)
t0 = time.time(); n = bad = multi = 0
while n < 3000:
    W = rnd.randint(3, 7); k = rnd.randint(2, 5); A = [[rnd.randrange(rnd.choice((2, 3, 4))) for _ in range(k)] for _ in range(W)]
    if len({tuple(a) for a in A}) < W: continue
    lab = [rnd.randrange(3) for _ in range(W)]; p = P(A, lab, [rnd.randint(1, 2) for _ in range(W)], [rnd.choice((1, 1, 2, 3)) for _ in range(k)])
    if p.done(p.top) or not 2 <= p.N(p.top) <= 300: continue
    Ws = p.ways(p.top); q = len({p.Q(T) for T in Ws}); a = len(p.groups(Ws, False)); d = len(p.groups(Ws, True)); n += 1
    multi += q > a or a > 1; bad += (q != a) or d != p.D() or len(Ws) != p.N(p.top)
print(f"random problems with 2 to 4 answers: {n}, Theorem 1 or the quotient fails in {bad} ({time.time()-t0:.0f} s)", flush=True)
# 2. forced ties: best ways at equal prices, put together by their table of counts; ideas inside one table when prices are equal only within kinds
def tables(p, make):
    ow, ot = p.kinds(); a = {o: rnd.randint(1, 10**9) for o in ow}; b = {o: rnd.randint(1, 10**9) for o in ot}
    g = make([a[o] for o in ow], [b[o] for o in ot]); d = defaultdict(list)
    for T in p.ways(p.top):
        c = Counter((ow[w], ot[t]) for w, s in enumerate(p.Q(T)) for t in s); d[tuple(sorted(c.items()))].append(T)
    return [len(g.groups(X, True)) for X in d.values()]
t0 = time.time(); C = classes(4); r = {t: tables(boolean(4, t), lambda m, c, t=t: boolean(4, t, m, c)) for t in C}
print("208 classes: most ideas inside one table, over ALL tables of best ways at equal prices:", Counter(max(v) for v in r.values()), "; classes with more than one table:", sum(len(v) > 1 for v in r.values()), f"({time.time()-t0:.0f} s)", flush=True)
print("largest of 4:", tables(order(4, lambda p: p.index(3)), lambda m, c: order(4, lambda p: p.index(3), mu=m, c=c)))
# 3. 208 classes, more wide draws equal only within kinds, uneven scales
t0 = time.time(); D = Counter()
for t in C:
    ow, ot = boolean(4, t).kinds()
    for k in range(40):
        a = {o: int(10 ** rnd.uniform(0, 9)) for o in ow}; b = {o: int(10 ** rnd.uniform(0, 9)) for o in ot}
        D[boolean(4, t, [a[o] for o in ow], [b[o] for o in ot]).D()] += 1
print("208 classes, 40 draws each on uneven scales: D", D, f"({time.time()-t0:.0f} s)", flush=True)
# 4. rules on 5 and 6 things with a symmetry that carries every thing to every other
import itertools
def closure(gens, n):
    G = {tuple(range(n))}; st = list(G)
    while st:
        g = st.pop()
        for h in gens:
            x = tuple(h[g[i]] for i in range(n))
            if x not in G: G.add(x); st.append(x)
    return G
for name, n, gens, m in (("5 in a ring, turns", 5, [(1,2,3,4,0)], None), ("6 in a ring, turns", 6, [(1,2,3,4,5,0)], 400), ("6 as 3 pairs", 6, [(1,0,2,3,4,5),(2,3,4,5,0,1),(2,3,0,1,4,5)], None), ("6 as 2 threes", 6, [(1,2,0,3,4,5),(1,0,2,3,4,5),(3,4,5,0,1,2)], None), ("6 lines of a network on 4 points", 6, None, None)):
    if gens is None:
        L = list(itertools.combinations(range(4), 2)); gens = [tuple(L.index(tuple(sorted((g[a], g[b])))) for a, b in L) for g in ((1,0,2,3), (1,2,3,0))]
    G = closure(gens, n); seen = {}; orb = []
    for x in range(1 << n):
        if x in seen: continue
        o = {sum(((x >> i) & 1) << g[i] for i in range(n)) for g in G}
        for y in o: seen[y] = len(orb)
        orb.append(o)
    k = len(orb); fs = range(1, (1 << k) - 1) if m is None and k <= 12 else [rnd.randrange(1, (1 << k) - 1) for _ in range(m or 400)]
    E = Counter(); S = Counter(); ex = None; t0 = time.time()
    for f in fs:
        tab = sum(1 << x for x in range(1 << n) if (f >> seen[x]) & 1)
        E[boolean(n, tab).D() > 1] += 1; q = boolean(n, tab); ow, ot = q.kinds(); hit = 0
        for _ in range(3):
            a = {o: rnd.randint(1, 10**6) for o in ow}; b = {o: rnd.randint(1, 10**6) for o in ot}; z = boolean(n, tab, [a[o] for o in ow], [b[o] for o in ot]); hit = max(hit, z.D())
            if z.D() > 1 and ex is None: ex = (tab, [a[o] for o in ow], [b[o] for o in ot], z.N(z.top), z.D())
        S[hit > 1] += 1
        if time.time() - t0 > 90: break
    print(name, "| rules", sum(S.values()), "of", len(fs), "| more than one idea: equal prices", E[True], ", equal only within kinds", S[True], "| example", ex, f"({time.time()-t0:.0f} s)", flush=True)
