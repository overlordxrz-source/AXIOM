"""Own code. (1) thresholds of Theorem 3 with separate costs for a true and a false link, and where M is capped by the size of the world. (2) worlds in which an operation moves a second part at a share z of the places: does solving by parts work, by sort of goal, operations per part, symbols."""
import random, sys, statistics as S
from collections import deque
class W3:
    def __init__(s, r, g, h, n, z): s.r, s.g, s.h, s.n, s.z = r, g, h, n, z; s.t = [r.sample(range(n), n) for _ in range(g*h)]; s.side = {}; s.c = 0
    def go(s, o, p):
        s.c += 1; q = o//s.h; y = list(p); y[q] = s.t[o][p[q]]
        if s.z:
            k = (o, p)
            if k not in s.side: s.side[k] = ((q + s.r.randrange(1, s.g)) % s.g, s.r.randrange(s.n)) if s.r.random() < s.z else None
            if s.side[k]: y[s.side[k][0]] = s.side[k][1]
        return tuple(y)
def memory(w, a, goal):
    w.c = 0
    if a == goal: return 0
    seen = {a}; Q = deque([a])
    while Q:
        x = Q.popleft()
        for o in range(w.g*w.h):
            y = w.go(o, x)
            if y == goal: return w.c
            if y not in seen: seen.add(y); Q.append(y)
    return w.c
def parts(w, a, goal):
    w.c = 0
    for o in range(w.g*w.h):
        for _ in range(3): w.go(o, tuple(w.r.randrange(w.n) for _ in range(w.g)))
    now = a
    for k in range(w.g):
        seen = {now[k]}; Q = deque([now]); hit = now if now[k] == goal[k] else None
        while Q and hit is None:
            x = Q.popleft()
            for o in range(k*w.h, k*w.h + w.h):
                y = w.go(o, x)
                if any(y[i] != x[i] for i in range(w.g) if i != k): continue
                if y[k] == goal[k]: hit = y; break
                if y[k] not in seen: seen.add(y[k]); Q.append(y)
        if hit is None: return w.c, False
        now = hit
    return w.c, now == goal
def shell(t, a, e):
    lay = {a}; seen = {a}
    for _ in range(e): lay = {u[x] for u in t for x in lay} - seen; seen |= lay
    return sorted(lay)
def true_world(r, n, e):
    while 1:
        w = W3(r, 3, 3, n, 0); a = tuple(r.randrange(n) for _ in range(3)); L = [shell(w.t[3*k:3*k + 3], a[k], e) for k in range(3)]
        if all(L): return w, a, tuple(map(r.choice, L))
def false_world(r, n, e):
    w = W3(r, 3, 3, n, 1); a = tuple(r.randrange(n) for _ in range(3)); p = a
    for _ in range(3*e): p = w.go(r.randrange(9), p)
    return w, a, p
r = random.Random(77); print("(1) depth, symbols | c true | c false | M where the link holds | M where it does not | exact threshold cF/(MT - cT + cF) | cF/MT | cT/MT | cF/M of the false world | most memory can cost (places x 9)")
for e, n, N in ((1, 14, 400), (2, 14, 200), (3, 14, 100), (3, 60, 8)):
    x = [true_world(r, n, e) for _ in range(N)]; y = [false_world(r, n, e) for _ in range(N)] if n == 14 else []
    cT = S.mean(parts(*q)[0] for q in x); MT = S.mean(memory(*q) for q in x); cF = S.mean(parts(*q)[0] for q in y) if y else 31; MF = S.mean(memory(*q) for q in y) if y else None
    print(f"  {3*e}, {n} | {cT:.0f} | {cF:.0f} | {MT:.0f} | {MF and round(MF)} | {cF/(MT - cT + cF):.5f} | {cF/MT:.5f} | {cT/MT:.5f} | {cF/MF if MF else 0:.5f} | {9*n**3}", flush=True)
print("  depth 3, worlds drawn one by one, link holds with chance p: mean cost of 'look, else memory' minus memory (6000 worlds, +- standard error)")
for p in (.09, .175, .35):
    z = []
    for _ in range(6000):
        q = true_world(r, 14, 1) if r.random() < p else false_world(r, 14, 1); c, ok = parts(*q); z.append(c if ok else c + memory(*q)); z[-1] -= memory(*q)
    print(f"    p={p}: {S.mean(z):+.1f} +- {S.stdev(z)/6000**.5:.1f}")
print("(2) three parts; share z | operations per part | symbols | works: goal by random walk of 3 / 6 / 9 steps | goal any place by lot | branching estimate (1-q)^6, q=(z+(1-z)q)^h")
for z in (.3, .6):
    for h in (2, 3, 4, 6):
        for n in (14, 100):
            res = []
            for kind in (3, 6, 9, "lot"):
                k = 0
                for _ in range(400):
                    w = W3(r, 3, h, n, z); a = tuple(r.randrange(n) for _ in range(3)); p = a
                    if kind == "lot": p = tuple(r.randrange(n) for _ in range(3))
                    else:
                        for _ in range(kind): p = w.go(r.randrange(3*h), p)
                    k += parts(w, a, p)[1]
                res.append(k/400)
            q = 0
            for _ in range(5000): q = (z + (1 - z)*q)**h
            print(f"  {z} | {h} | {n} | {res[0]:.2f} / {res[1]:.2f} / {res[2]:.2f} | {res[3]:.2f} | {(1 - q)**6:.2f}", flush=True)
print("(3) z, more parts (h=3, 14 symbols, goal by lot): works"); 
for z in (.3,):
    for g in (2, 3, 6, 10):
        k = 0
        for _ in range(400): w = W3(r, g, 3, 14, z); k += parts(w, tuple(r.randrange(14) for _ in range(g)), tuple(r.randrange(14) for _ in range(g)))[1]
        print(f"  {z}, {g} parts: {k/400:.2f}")
print("(4) real total 'look, then memory if it fails' per world against memory (the note multiplies the two means): z | walk | looking | works | note's way | paired total | memory | paired gain +- se")
for z in (.3, .6, .8):
    for d, N in ((3, 1500), (6, 400), (9, 400)):
        A = []; 
        for _ in range(N):
            w = W3(r, 3, 3, 14, z); a = tuple(r.randrange(14) for _ in range(3)); p = a
            for _ in range(d): p = w.go(r.randrange(9), p)
            c, ok = parts(w, a, p); m = memory(w, a, p); A.append((c, ok, m, c + (not ok)*m))
        c, o, m, t = (S.mean(x[i] for x in A) for i in range(4)); D = [x[2] - x[3] for x in A]; print(f"  {z} | {d} | {c:.0f} | {o:.2f} | {c + (1 - o)*m:.0f} | {t:.0f} | {m:.0f} | {S.mean(D):+.0f} +- {S.stdev(D)/N**.5:.0f}", flush=True)
