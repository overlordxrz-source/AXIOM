"""Own code for the table of parts, plus rivals that SEE the parts and the goal's parts but never find out who touches what.
memory: breadth-first on whole places. parts: 3 looks per operation at places by lot, then part by part.
R1 best-first: memory search ordered by number of symbols still wrong (oldest first among equals).
R2 novelty: breadth-first from the present place, a place is kept only if it shows a symbol not yet seen at that position; as soon as more symbols are right, start afresh from there."""
import random, heapq, sys, time
from collections import deque
from itertools import count
def run(g, h, e, s, W, seed, domem):
    r = random.Random(seed); out = dict(mem=[], find=[], parts=[], R1=[], R2=[]); fail = dict(parts=0, R2=0)
    for _ in range(W):
        own = [q for q in range(g) for _ in range(h)]; r.shuffle(own); tab = [r.sample(range(s), s) for _ in own]; b = len(own); cnt = [0]
        def step(o, p):
            cnt[0] += 1; q = own[o]; return p[:q] + (tab[o][p[q]],) + p[q + 1:]
        start = tuple(r.randrange(s) for _ in range(g)); goal = []
        for q in range(g):
            lay = {start[q]}; seen = set(lay)
            for _ in range(e): lay = {tab[o][x] for x in lay for o in range(b) if own[o] == q} - seen; seen |= lay
            goal.append(r.choice(sorted(lay)))
        goal = tuple(goal); wrong = lambda p: sum(x != y for x, y in zip(p, goal))
        if domem:
            cnt[0] = 0; seen = {start}; Q = deque([start]); done = False
            while not done:
                p = Q.popleft()
                for o in range(b):
                    y = step(o, p)
                    if y == goal: done = True; break
                    if y not in seen: seen.add(y); Q.append(y)
            out["mem"].append(cnt[0])
        cnt[0] = 0; moves = [set() for _ in range(b)]
        for o in range(b):
            for _ in range(3):
                p = tuple(r.randrange(s) for _ in range(g)); y = step(o, p); moves[o] |= {i for i in range(g) if y[i] != p[i]}
        out["find"].append(cnt[0]); cnt[0] = 0; now = start
        for q in range(g):
            O = [o for o in range(b) if moves[o] == {q}]; seen = {now[q]}; Q = deque([now]); hit = now if now[q] == goal[q] else None
            while Q and hit is None:
                p = Q.popleft()
                for o in O:
                    y = step(o, p)
                    if y[q] == goal[q]: hit = y; break
                    if y[q] not in seen: seen.add(y[q]); Q.append(y)
            if hit is None: break
            now = hit
        fail["parts"] += now != goal; out["parts"].append(cnt[0])
        cnt[0] = 0; c = count(); seen = {start}; H = [(wrong(start), next(c), start)]; done = False
        while not done:
            _, _, p = heapq.heappop(H)
            for o in range(b):
                y = step(o, p)
                if y == goal: done = True; break
                if y not in seen: seen.add(y); heapq.heappush(H, (wrong(y), next(c), y))
        out["R1"].append(cnt[0])
        cnt[0] = 0; now = start
        while now != goal:
            w = wrong(now); nov = {(i, x) for i, x in enumerate(now)}; Q = deque([now]); hit = None
            while Q and hit is None:
                p = Q.popleft()
                for o in range(b):
                    y = step(o, p)
                    if wrong(y) < w: hit = y; break
                    new = {(i, x) for i, x in enumerate(y)} - nov
                    if new: nov |= new; Q.append(y)
            if hit is None: fail["R2"] += 1; break
            now = hit
        out["R2"].append(cnt[0])
    return {k: (sum(v)/len(v) if v else None) for k, v in out.items()}, fail
print("parts x ops, depth | symbols | memory, bare names | finding + parts | R1 best-first by parts right | R2 novelty | failures (parts, R2)")
for g, h, e, s, W, m in ((2, 3, 1, 40, 12, 1), (2, 3, 4, 200, 12, 1), (3, 4, 1, 60, 12, 1), (3, 4, 2, 60, 12, 1), (3, 4, 3, 150, 12, 1), (4, 3, 3, 60, 12, 0), (6, 3, 4, 200, 6, 0)):
    t = time.time(); a, f = run(g, h, e, s, W, 101, m); print(f"{g} x {h}, {g*e} | {s} | {'-' if a['mem'] is None else round(a['mem'])} | {a['find']:.0f} + {a['parts']:.0f} | {a['R1']:.0f} | {a['R2']:.0f} | {f['parts']}, {f['R2']} of {W} | {time.time() - t:.0f}s", flush=True)
