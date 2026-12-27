"""Model B: same world, bare names by lot, facts read FORWARD only, goal by lot among the places at distance exactly d - but the solver knows the goal's NAME
(it must, to recognise it) and may look up a known fact there, too.  Link known: operations 0..h-1 and h..2h-1 do not touch each other.
Way: from the start with group 1 only, from the goal with group 2 only, until a name appears on both sides; then walk from that place with group 2 to the goal. Every look-up counted; the solver sees names only."""
import random
from collections import deque
def bfs(T, s):
    D = {s: 0}; q = deque([s])
    while q:
        x = q.popleft()
        for t in T:
            y = t[x]
            if y not in D: D[y] = D[x] + 1; q.append(y)
    return D
def mem(T, s, goal):
    seen = {s}; q = deque([s]); n = 0
    while q:
        x = q.popleft()
        for t in T:
            n += 1; y = t[x]
            if y == goal: return n
            if y not in seen: seen.add(y); q.append(y)
def cut(T, h, s, goal):
    n = 0; S = ({s}, {goal}); Q = (deque([s]), deque([goal])); O = (T[:h], T[h:]); z = s if s == goal else None
    while z is None:
        for i in (0, 1):
            if z is None and Q[i]:
                x = Q[i].popleft()
                for t in O[i]:
                    n += 1; y = t[x]
                    if y not in S[i]: S[i].add(y); Q[i].append(y)
                    if y in S[1 - i]: z = y; break
    if z != goal: n += mem(T[h:], z, goal)      # arrives at the goal by a real way start -> z -> goal
    return n
r = random.Random(5)
print("symbols per part | b | d | g | G | proved least (g+1)/2 | cut + goal's name, mean | memory, mean | memory/cut | 2b")
for s, h in ((60, 3), (150, 3), (400, 3), (1000, 3)):
    f = [r.sample(range(s), s) for _ in range(2*h)]; a = r.sample(range(s*s), s*s)
    T = [[0]*(s*s) for _ in f]
    for o, p in enumerate(f):
        for x in range(s):
            for y in range(s): T[o][a[x*s + y]] = a[p[x]*s + y] if o < h else a[x*s + p[y]]
    st = a[0]; D = bfs(T, st); C = {}
    for x, k in D.items(): C.setdefault(k, []).append(x)
    ok = [d for d in C if d and len(C[d]) >= sum(len(C[k]) for k in range(d))]; d = max(ok); g = len(C[d]); G = sum(len(C[k]) for k in range(d))
    gs = r.sample(C[d], 60); c = sum(cut(T, h, st, x) for x in gs)/60; m = sum(mem(T, st, x) for x in gs[:15 if s > 300 else 60])/min(60, 15 if s > 300 else 60)
    print(f"{s} | {2*h} | {d} | {g} | {G} | {(g + 1)/2:.0f} | {c:.0f} | {m:.0f} | {m/c:.1f} | {4*h}", flush=True)
