"""First counts for the map experiment proposed in the outside review of 24 December, section 3. No learner. python experiments/maps/first_counts.py bill | rules SEED
bill : does joining corridors pay, everything charged, and from how many questions per map on? One unit = one corridor end looked at, one cell taken from the queue, one join, one move written down.
rules: how often is a BLINDLY drawn rule sound (all distances between remaining cells unchanged) and useful (at least a fifth of the cells gone)? In two languages for the same rules, coarse and fine."""
import sys, random, heapq, statistics as st
from collections import deque
sys.path.insert(0, 'experiments/maps'); from rules import *
def flood(A, s, t):
    D, q, u = {s: 0}, deque([s]), 0
    while q:
        c = q.popleft(); u += 1
        if c == t: return D[t], u + D[t]
        for d in A[c]:
            u += 1
            if d not in D: D[d] = D[c] + 1; q.append(d)
def both(A, s, t):                                                                    # plain search from both ends, whole layers in turn
    if s == t: return 0, 1
    D, F, u = [{s: 0}, {t: 0}], [[s], [t]], 0
    while F[0] and F[1]:
        k = len(F[0]) > len(F[1]); N, best = [], None
        for c in F[k]:
            u += 1
            for d in A[c]:
                u += 1
                if d in D[1 - k]: x = D[k][c] + 1 + D[1 - k][d]; best = x if best is None else min(best, x)
                if d not in D[k]: D[k][d] = D[k][c] + 1; N.append(d)
        if best is not None: return best, u + best
        F[k] = N
def join(A):                                                                          # corridors become one long edge; returns the small map, where each inner cell sits, the bill
    u = sum(1 + len(A[c]) for c in A); K = {c for c in A if len(A[c]) != 2} or {next(iter(A))}; G = {c: {} for c in K}; at = {}
    for c in K:
        for d in A[c]:
            if d in at: continue
            p, x, l, way = c, d, 1, []
            while x not in K: way.append((x, l)); y = next(z for z in A[x] if z != p); p, x = x, y; l += 1; u += 1
            for z, m in way: at[z] = ((c, m), (x, l - m))
            if x != c and l < G[c].get(x, 1e9): G[c][x] = G[x][c] = l
            u += 1
    return G, at, u
def ask(G, at, s, t):
    S, T = dict([(s, 0)] if s in G else []), dict([(t, 0)] if t in G else []); best = 1e9; u = 2
    for v, M in ((s, S), (t, T)):
        if v not in G:
            for c, l in at[v]: M[c] = min(l, M.get(c, 1e9)); u += 1
    if s in at and t in at and {c for c, _ in at[s]} == {c for c, _ in at[t]}:
        (a, x), (b, y) = at[s]; (e, z), (f, w) = at[t]
        if x + y == z + w and a == e: best = abs(x - z)                               # possibly the same corridor; checked against plain search by the caller
    D, q = {}, [(l, c) for c, l in S.items()]; heapq.heapify(q)
    while q:
        l, c = heapq.heappop(q); u += 1
        if c in D: continue
        if l >= best: break
        D[c] = l
        if c in T: best = min(best, l + T[c])
        for d, w in G[c].items():
            u += 1
            if d not in D: heapq.heappush(q, (l + w, d))
    return best, u + best
def ask2(G, at, s, t):                                                                # the same map searched from both ends (reviewer's point: the rival was)
    M, best, u = [{}, {}], 1e9, 2
    for v, m in ((s, M[0]), (t, M[1])):
        if v in G: m[v] = 0
        else:
            for c, l in at[v]: m[c] = min(l, m.get(c, 1e9)); u += 1
    if s in at and t in at and {c for c, _ in at[s]} == {c for c, _ in at[t]}:
        (a, x), (b, y) = at[s]; (e, z), (f, w) = at[t]
        if x + y == z + w and a == e: best = abs(x - z)
    q = [[(l, c) for c, l in m.items()] for m in M]; D = [{}, {}]
    for c in M[0]:
        if c in M[1]: best = min(best, M[0][c] + M[1][c])
    for h in q: heapq.heapify(h)
    while q[0] and q[1] and q[0][0][0] + q[1][0][0] < best:
        k = q[1][0][0] < q[0][0][0]; l, c = heapq.heappop(q[k]); u += 1
        if c in D[k]: continue
        D[k][c] = l
        for d, w in G[c].items():
            u += 1; v = l + w
            if v < M[k].get(d, 1e9): M[k][d] = v; heapq.heappush(q[k], (v, d))
            if d in M[1 - k]: best = min(best, v + M[1 - k][d])
    return best, u + best
if sys.argv[1] == 'bill':
    print('share of cells that are corridor (exactly two exits) | bill per question: plain, both ends, joined map from one end, joined map from both ends | bill for joining | joining wins at ONE question | questions per map until it has paid back, against the better plain search (median map): joined map from one end / from both')
    for n in (20, 40):
        for loops in (0, .02, .1, .3):
            r = random.Random(f'{n}{loops}'); rows = []; wrong = asked = 0
            for _ in range(40):
                A = maze(n, loops, r); G, at, u = join(A); C = list(A); a = b = c = e = 0; one = 0
                for _ in range(25):
                    s, t = r.sample(C, 2); x, p = flood(A, s, t); y, q = both(A, s, t); z, w = ask(G, at, s, t); z2, w2 = ask2(G, at, s, t); asked += 1; assert x == y
                    wrong += (x != z) + (x != z2); e += w2
                    a += p; b += q; c += w; one += min(w, w2) + u < min(p, q)
                rows.append((len(at) / len(A), a / 25, b / 25, c / 25, u, one / 25, u / (min(a, b) / 25 - c / 25) if min(a, b) > c else float('inf'), e / 25, u / (min(a, b) / 25 - e / 25) if min(a, b) > e else float('inf')))
            m = [st.median(x) for x in zip(*rows)]; print(f'{n}x{n}, extra openings {loops:<4}: corridor {m[0]:.0%} | {m[1]:.0f}, {m[2]:.0f}, {m[3]:.0f}, {m[7]:.0f} | {m[4]:.0f} | {sum(x[5] for x in rows) / len(rows):.1%} | {m[6]:.1f} / {m[8]:.1f} (wrong answers: {wrong} of {2 * asked})')
else:
    seed(int(sys.argv[2]))
    ok, ck = [x for x in COARSE if good(x)], [x for x in COARSE if corridor(x)]; print(f'coarse language: {len(COARSE)} rules in all | sound and useful on ordinary maps {len(ok)} (most only remove dead ends) | on maps without dead ends {len(ck)}: {ck}')
    n = 100000; F = [fine() for _ in range(n)]; g1, g2 = sum(map(good, F[:8000])), [x for x in F if corridor(x)]
    print(f'fine language: {n} blind draws | sound and useful on ordinary maps {g1} of the first 8000 = 1 in {8000 / max(1, g1):.0f} | on maps without dead ends {len(g2)} = 1 in {n / max(1, len(g2)):.0f}, of these cells with two exits only {sum(x[0] == ("=", 2) for x in g2)}; examples {g2[:3]}'); print('maps without dead ends, cells:', [len(A) for A in Y], 'of these two exits:', [sum(len(v) == 2 for v in A.values()) for A in Y])
    bad = [good(x) for x in ((('=', 2), [('join', '1'), 'drop']), (('=', 2), ['drop']), (('=', 3), ['drop']))]; print('control, three rules known to be wrong accepted:', sum(bad), 'of 3; known right rule accepted on maps without dead ends:', bool(corridor((('=', 2), [('join', ('+', 'a', 'b')), 'drop']))))
