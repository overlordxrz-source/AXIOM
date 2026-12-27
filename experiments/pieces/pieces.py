"""Every operation is known; what is a RELATION between them worth in work?  One step = one look at a known fact (operation o at place x gives y).
python3 -B pieces.py growth | bound | split"""
import sys, itertools as I, random, math
from collections import deque
def traces(b, com, d):
    """different words of length 0..d when the pairs in com may be exchanged (Cartier-Foata: 1 / clique polynomial), and by plain counting for small d"""
    c = [0]*(b + 1); c[0] = 1
    def cl(s, k):
        for v in range(s[-1] + 1 if s else 0, b):
            if all((u, v) in com for u in s): c[k + 1] += 1; cl(s + [v], k + 1)
    cl([], 0); t = [1]
    for n in range(1, d + 1): t.append(sum((-1)**(k + 1)*c[k]*t[n - k] for k in range(1, min(n, b) + 1)))
    return t
def normal(b, com, d):
    """the same number by brute force: words that are the smallest of their class"""
    def least(w):
        w = list(w); o = []
        while w:
            f = [i for i in range(len(w)) if all((min(w[j], w[i]), max(w[j], w[i])) in com for j in range(i))]; i = min(f, key=lambda i: w[i]); o.append(w.pop(i))
        return tuple(o)
    return len({least(w) for w in I.product(range(b), repeat=d)})
def growth():
    r = random.Random(1); bad = 0; n = 0
    for _ in range(60):
        b = r.randint(2, 4); com = {p for p in I.combinations(range(b), 2) if r.random() < r.choice((.2, .5, .9))}
        for d in range(1, 6): n += 1; bad += traces(b, com, d)[d] != normal(b, com, d)
    print(f"formula against counting: {n} cases, {bad} wrong")
    b = 10; print("ten operations; share of the blind words that is left, by number of pairs known to be exchangeable (pairs by lot, mean of 20; 45 = all):"); print("  pairs", *(f"d={d:>2}" for d in (3, 4, 6, 8, 12, 20)), sep="\t")
    for k in (1, 5, 15, 30, 40, 44, 45):
        z = [0]*21
        for _ in range(20): t = traces(b, set(r.sample(list(I.combinations(range(b), 2)), k)), 20); z = [x + y/b**i/20 for i, (x, y) in enumerate(zip(z, t))]
        print(f"  {k}", *(f"{z[d]:.2g}" for d in (3, 4, 6, 8, 12, 20)), sep="\t")
def world(r, kind):
    """a list of tables; places are bare names given by lot"""
    if kind == "lot": n = r.randint(6, 400); b = r.randint(2, 6); T = [[r.randrange(n) for _ in range(n)] for _ in range(b)]
    elif kind == "perm": n = r.randint(6, 400); b = r.randint(2, 5); T = [r.sample(range(n), n) for _ in range(b)]
    else:
        g = r.randint(2, 3); h = r.randint(1, 3); s = [r.randint(3, 9) for _ in range(g)]; P = list(I.product(*map(range, s))); at = {p: i for i, p in enumerate(P)}; T = []
        for q in range(g):
            for _ in range(h): f = r.sample(range(s[q]), s[q]); T.append([at[p[:q] + (f[p[q]],) + p[q + 1:]] for p in P])
        if kind == "grid": m = r.randint(5, 9); T = [[at2 for at2 in range(m*m)], ] and [[((x + 1) % m)*m + y for x in range(m) for y in range(m)], [x*m + (y + 1) % m for x in range(m) for y in range(m)]]
    n = len(T[0]); a = r.sample(range(n), n); U = [[0]*n for _ in T]
    for o, t in enumerate(T):
        for x in range(n): U[o][a[x]] = a[t[x]]
    return U
def shells(T, s):
    d = {s: 0}; q = deque([s]); L = [[s]]
    while q:
        x = q.popleft()
        for t in T:
            y = t[x]
            if y not in d: d[y] = d[x] + 1; q.append(y); (L.append([y]) if len(L) <= d[y] else L[d[y]].append(y))
    return L
def memory(T, s, goal):
    """remembers every place; steps until the goal is seen"""
    if s == goal: return 0
    seen = {s}; q = deque([s]); n = 0
    while q:
        x = q.popleft()
        for t in T:
            n += 1; y = t[x]
            if y == goal: return n
            if y not in seen: seen.add(y); q.append(y)
def bound():
    """goal by lot among the places at distance d, recognised on arrival.  best(d): the cheapest possible solver that knows every relation, that is, which words end in the same (nameless) place: it walks a tree of shortest words and never sees a place twice; places at distance d in an order by lot"""
    r = random.Random(2); n = viol = low = 0; worst = {}; top = 0; grow = {}
    for kind in ("lot", "perm", "parts", "grid"):
        for _ in range(300):
            T = world(r, kind); b = len(T); L = shells(T, r.randrange(len(T[0]))); G = [sum(map(len, L[:k + 1])) for k in range(len(L))]
            for d in range(1, len(L)):
                m = sum(memory(T, L[0][0], g) for g in L[d])/len(L[d]); lower = (len(L[d]) + 1)/2; f = 2*b*G[d - 1]/(len(L[d]) + 1); told = tree(T, L, d); n += 1; low += told < lower - 1e-9; viol += m/told > f + 1e-9 or m > b*G[d - 1]; worst[kind] = max(worst.get(kind, 0), m/told); top = max(top, m/told/f)
                if len(L[d]) >= G[d - 1]: grow[kind] = max(grow.get(kind, 0), m/told/b)
    print(f"{n} questions (world, distance): solver told every relation below the proved least work in {low}; memory search beyond the proved factor in {viol}; largest share of the allowed factor used {top:.2f}"); print("  largest ratio memory / told every relation, by sort of world:", {k: round(v, 2) for k, v in worst.items()}); print("  the same ratio divided by the number of operations, only where at least half of all places within the distance lie at the distance itself (proved: at most 2):", {k: round(v, 2) for k, v in grow.items()})
def tree(T, L, d):
    """mean steps of a solver that knows all relations: goes to the places at distance d one after the other along a tree of shortest words, keeping what it has passed (each place costs one step)"""
    pre = {}
    for k in range(d):
        for x in L[k]:
            for t in T:
                if t[x] not in pre and t[x] in set(L[k + 1]): pre[t[x]] = x
    ch = {}; [ch.setdefault(pre[y], []).append(y) for k in range(1, d + 1) for y in L[k] if y in pre]; have = {L[0][0]}; n = 0; tot = 0
    for g in sorted(L[d], key=lambda g: (pre[g], g)):
        x = g; way = []
        while x not in have: way.append(x); x = pre[x]
        n += len(way); have |= set(way); tot += n
    return tot/len(L[d])
def split():
    """g independent parts, h operations each, a goal e steps away in each part.  shown: the place is seen as a list of parts (order of symbols and operations by lot); hidden: only a name"""
    r = random.Random(3); print("parts x operations, depth of the whole | blind words (mean, counted by formula) | memory, bare names | shown parts: finding who touches what + solving part by part | wrong or missed")
    for g, h, e, s in ((2, 3, 1, 40), (2, 3, 2, 40), (2, 3, 4, 200), (3, 4, 1, 60), (3, 4, 2, 60), (3, 4, 3, 150), (4, 3, 3, 60), (6, 3, 4, 200)):
        M = K = F = miss = 0; W = 12
        for _ in range(W):
            f = [(q, r.sample(range(s), s)) for q in range(g) for _ in range(h)]; r.shuffle(f); b = len(f); go = lambda o, p: p[:f[o][0]] + (f[o][1][p[f[o][0]]],) + p[f[o][0] + 1:]; st = tuple(r.randrange(s) for _ in range(g)); goal = []
            for q in range(g): goal.append(r.choice(shells([t for z, t in f if z == q], st[q])[e]))
            goal = tuple(goal)
            n = 0; touch = {}                                       # finding: every operation at three places by lot; which symbols move
            for o in range(b):
                for _ in range(3):
                    p = tuple(r.randrange(s) for _ in range(g)); y = go(o, p); n += 1; touch.setdefault(o, set()).update(i for i in range(g) if y[i] != p[i])
            find = n; ok = True
            for q in range(g):                                      # one part after the other, with memory, all else untouched
                O = [o for o in range(b) if touch[o] == {q}]; seen = {st[q]}; Q = deque([st]); hit = st[q] == goal[q]
                while Q and not hit:
                    p = Q.popleft()
                    for o in O:
                        y = go(o, p); n += 1
                        if y[q] == goal[q]: hit = True; break
                        if y[q] not in seen: seen.add(y[q]); Q.append(y)
                ok &= hit
            miss += not ok; F += find/W; K += n/W
            if s**g <= 4e6 and (g, e) != (4, 3):
                seen = {st}; Q = deque([st]); m = 0; done = False
                while not done:
                    p = Q.popleft()
                    for o in range(b):
                        y = go(o, p); m += 1
                        if y == goal: done = True; break
                        if y not in seen: seen.add(y); Q.append(y)
                M += m/W
        d = g*e; print(f"  {g} x {h}, {d:>2} | {sum((g*h)**k for k in range(1, d)) + (g*h)**d/2:.2g} | {round(M) if M else 'not run'} | {F:.0f} + {K - F:.0f} | {miss} of {W}")
def look():
    """is it worth looking for independence if it is there only with chance p?  coupled worlds: at a share of the places an operation moves a second symbol too.  A solver that looks, tries part by part, sees on arrival whether it worked, and else searches with memory"""
    r = random.Random(4); g, h, s = 3, 3, 14
    for e in (1, 2, 3):
        C = {}
        for sort in (0, .3, .6, .8, .9, 1):
            A = Z = won = 0; W = 40
            for _ in range(W):
                f = [(q, r.sample(range(s), s), random.Random(r.random())) for q in range(g) for _ in range(h)]; b = len(f); side = {}
                def go(o, p):
                    q, t, z = f[o]; y = p[:q] + (t[p[q]],) + p[q + 1:]
                    if sort:
                        if (o, p) not in side: side[o, p] = (r.random() < sort, r.randrange(s), (q + r.randrange(1, g)) % g)
                        a, v, w = side[o, p]; y = y[:w] + (v,) + y[w + 1:] if a else y
                    return y
                st = tuple(r.randrange(s) for _ in range(g)); p = st; L = {st: 0}; q = deque([st]); far = [st]
                goal = tuple(r.choice(shells([t for z, t, _ in f if z == k], st[k])[e]) for k in range(g)) if not sort else None
                if goal is None:
                    for _ in range(g*e): p = go(r.randrange(b), p)
                    goal = p
                n = 0; now = st; ok = True
                for o in range(b):
                    for _ in range(3): go(o, tuple(r.randrange(s) for _ in range(g))); n += 1
                for k in range(g):
                    seen = {now[k]}; Q = deque([now]); hit = now if now[k] == goal[k] else None
                    while Q and not hit:
                        x = Q.popleft()
                        for o in range(k*h, k*h + h):
                            y = go(o, x); n += 1
                            if any(y[i] != x[i] for i in range(g) if i != k): continue
                            if y[k] == goal[k]: hit = y; break
                            if y[k] not in seen: seen.add(y[k]); Q.append(y)
                    if not hit: ok = False; break
                    now = hit
                ok = ok and now == goal; won += ok; A += n/W; seen = {st}; Q = deque([st]); m = 0; done = st == goal
                while not done and Q:
                    x = Q.popleft()
                    for o in range(b):
                        y = go(o, x); m += 1
                        if y == goal: done = True; break
                        if y not in seen: seen.add(y); Q.append(y)
                Z += m/W
            C[sort] = (A, won/W, Z)
        a, c = C[0], C[1]; pay = lambda p: p*(a[0] + (1 - a[1])*a[2] - a[2]) + (1 - p)*(c[0] - c[1]*c[2]); t = next((p for p in (i/20000 for i in range(20001)) if pay(p) < 0), None)
        print(f"  depth {g*e}; share of places at which an operation also moves a second part: cost of looking and trying part by part | works | memory search | both in a row, if trying fails"); [print(f"     {k:<4} {x[0]:6.0f} | {x[1]:.2f} | {x[2]:6.0f} | {x[0] + (1 - x[1])*x[2]:6.0f}") for k, x in C.items()]; print(f"     parts independent with chance p, otherwise always entangled: looking pays from p = {t}; rule (looking and trying)/(memory search) = {c[0]/a[2]:.4f}")
{"growth": growth, "bound": bound, "split": split, "look": look}[sys.argv[1]]()
