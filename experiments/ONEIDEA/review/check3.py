"""A. the one class of 208 with two ideas inside one table; can that table ever win alone? B. the rule on 5 things in a ring, listed way by way, and against the author's program."""
import random, sys, itertools
from fractions import Fraction
from collections import Counter, defaultdict
from own import *
sys.path.insert(0, ".."); import ideas          # only for the comparison at the end
rnd = random.Random(4)
for t in classes(4):
    p = boolean(4, t); ow, ot = p.kinds(); a = {o: rnd.randint(1, 10**9) for o in ow}; b = {o: rnd.randint(1, 10**9) for o in ot}
    g = boolean(4, t, [a[o] for o in ow], [b[o] for o in ot]); d = defaultdict(list)
    for T in p.ways(p.top): d[tuple(sorted(Counter((ow[w], ot[x]) for w, s in enumerate(p.Q(T)) for x in s).items()))].append(T)
    k = [len(g.groups(X, True)) for X in d.values()]
    if max(k) > 1:
        print("class", t, format(t, "016b"), "worlds kinds", ow, "question kinds", ot, "| N, D equal prices", p.N(p.top), p.D())
        keys = sorted({x for c in d for x, _ in c}); V = [[dict(c).get(x, 0) for x in keys] for c in d]; print("  (world kind, question kind)", keys)
        for v, X, n in zip(V, d.values(), k): print("  table", v, "ways", len(X), "ideas", n)
        i = max(range(len(k)), key=lambda i: k[i])
        for x, y in itertools.combinations(range(len(V)), 2):
            if i not in (x, y) and all(2*m == u + w for m, u, w in zip(V[i], V[x], V[y])): print("  table", V[i], "is the middle of", V[x], "and", V[y], ": best alone never")
        hits = Counter()
        for _ in range(20000):
            m = [10 ** rnd.uniform(-3, 3) for _ in range(len(set(ow)))]; c = [10 ** rnd.uniform(-3, 3) for _ in range(len(set(ot)))]
            mo, co = dict(zip(sorted(set(ow)), m)), dict(zip(sorted(set(ot)), c)); s = [sum(n * mo[w] * co[q] for n, (w, q) in zip(v, keys)) for v in V]; hits[s.index(min(s))] += 1
        print("  cheapest table among these in 20,000 draws:", hits)
tab = 2057094817
p = boolean(5, tab); ow, ot = p.kinds(); print("5 things, table", tab, "true at", [format(x, "05b")[::-1] for x in range(32) if tab >> x & 1], "\n kinds of worlds", len(set(ow)), "of questions", len(set(ot)))
print(" equal prices N, D", p.N(p.top), p.D())
hist = Counter()
for _ in range(200):
    a = {o: rnd.randint(1, 10**6) for o in ow}; q = boolean(5, tab, [a[o] for o in ow]); hist[q.D()] += 1
print(" 200 draws, weights equal only within kinds: D", hist)
hist = Counter()
for _ in range(200):
    a = {o: 10**6 + rnd.randint(0, 1000) for o in ow}; q = boolean(5, tab, [a[o] for o in ow]); hist[q.D(), q.N(q.top)] += 1
print(" 200 draws near equality: (D, N)", hist)
a = {o: 10**6 + rnd.randint(0, 1000) for o in ow}; mu = [a[o] for o in ow]; 
for mu in (mu, [43622, 483289, 483289, 927677, 483289, 602506, 927677, 927677, 483289, 602506, 602506, 602506, 927677, 602506, 927677, 483289, 483289, 927677, 602506, 927677, 602506, 602506, 602506, 483289, 927677, 927677, 602506, 483289, 927677, 483289, 483289, 43622]):
    q = boolean(5, tab, mu); W = q.ways(q.top); G = q.groups(W, True)
    print(" listed:", len(W), "ways,", len({q.Q(T) for T in W}), "Q,", len(q.groups(W, False)), "swap classes,", len(G), "ideas of sizes", sorted(map(len, G)), "| author's program D", ideas.Problem(*ideas.logic(5, tab, mu)).count())
    # tables all equal?
    print("  different tables among them:", len({tuple(sorted(Counter(ow[w] for w, s in enumerate(q.Q(T)) for x in s).items())) for T in W}))
def show(T, S=None): return "." if T is None else "x%d(%s,%s)" % (T[0]+1, show(T[1][0]), show(T[1][1]))
for X in G: print("  e.g.", show(X[0]))
