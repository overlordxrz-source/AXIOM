"""The parts are there but MIXED in what is shown.  What is the link worth that gives a view in which progress can be seen?  Steps = looks at a known fact; sums = one candidate view tried on one observed change.
python3 -B view.py PRIME DEPTH_PER_PART WORLDS"""
import sys, random, heapq, itertools as I
from collections import deque
p, e, W = map(int, sys.argv[1:4]); SEED = sys.argv[4]; g, h = 3, 4; r = random.Random(f"review2 {SEED} {p} {e}")
dot = lambda w, x: sum(a*b for a, b in zip(w, x)) % p
def inv(M):
    A = [list(M[i]) + [int(i == j) for j in range(g)] for i in range(g)]
    for c in range(g):
        k = next((i for i in range(c, g) if A[i][c] % p), None)
        if k is None: return None
        A[c], A[k] = A[k], A[c]; q = pow(A[c][c], -1, p); A[c] = [x*q % p for x in A[c]]
        for i in range(g):
            if i != c: q = A[i][c]; A[i] = [(x - q*y) % p for x, y in zip(A[i], A[c])]
    return [row[g:] for row in A]
def lot():
    while True:
        M = [[r.randrange(p) for _ in range(g)] for _ in range(g)]; N = inv(M)
        if N and all(sum(x != 0 for x in row) >= 2 for row in M + N): return M, N
def search(go, st, goal, b, view):
    """view None: first come, first served, with memory; else the place with the most symbols of the view right goes first"""
    n = c = 0; seen = {st}; t = None if view is None else [dot(w, goal) for w in view]; Q = [(0, 0, st)] if t else deque([st])
    while Q:
        x = heapq.heappop(Q)[2] if t else Q.popleft()
        for o in range(b):
            y = go(o, x); n += 1
            if y == goal: return n
            if y not in seen:
                seen.add(y)
                if t: c += 1; heapq.heappush(Q, (-sum(dot(w, y) == z for w, z in zip(view, t)), c, y))
                else: Q.append(y)
R = {}
for _ in range(W):
    M, N = lot(); f = [(q, r.sample(range(p), p)) for q in range(g) for _ in range(h)]; r.shuffle(f); b = len(f); show = lambda u: tuple(dot(m, u) for m in M)
    def go(o, x):
        q, t = f[o]; u = dot(N[q], x); k = (t[u] - u) % p; return tuple((a + k*M[i][q]) % p for i, a in enumerate(x))
    u = [r.randrange(p) for _ in range(g)]; v = list(u)
    for q in range(g):
        L = {u[q]: 0}; Q = deque([u[q]])
        while Q:
            x = Q.popleft()
            for z, t in f:
                if z == q and t[x] not in L: L[t[x]] = L[x] + 1; Q.append(t[x])
        v[q] = r.choice([x for x, d in L.items() if d == e])
    st, goal = show(u), show(v); D = []
    for o in range(b):                                  # finding: every operation at three places by lot, the change it makes
        for _ in range(3): x = tuple(r.randrange(p) for _ in range(g)); y = go(o, x); D.append((o, tuple((a - c) % p for a, c in zip(y, x))))
    sums = 0; S = []                                    # (a) by trying the whole list of views: a good one stands still under as many operations as possible, but not under all
    for w in I.chain(((1, a, c) for a in range(p) for c in range(p)), ((0, 1, a) for a in range(p)), [(0, 0, 1)]):
        still = set(range(b))
        for o, d in D: sums += 1; (dot(w, d) and still.discard(o))
        S.append((-len(still), w))
    S.sort(); found = [w for _, w in S[:g]]; good = all(any(all((w[i]*n[j] - w[j]*n[i]) % p == 0 for i in range(g) for j in range(g)) for n in N) for w in found)
    A = dict(memory=search(go, st, goal, b, None), shown=search(go, st, goal, b, [tuple(int(i == j) for j in range(g)) for i in range(g)]), wrong=search(go, st, goal, b, lot()[0]), view=search(go, st, goal, b, found), probes=len(D), sums=sums, good=int(good))
    for k, x in A.items(): R.setdefault(k, []).append(x)
m = {k: sum(x)/W for k, x in R.items()}
print(f"3 parts x 4 operations, {p} symbols, depth {3*e}, {W} worlds | steps: memory {m['memory']:.0f} | most shown symbols right first {m['shown']:.0f} | a wrong view by lot {m['wrong']:.0f} | the found view {m['view']:.0f} + {m['probes']:.0f} probes | the list of {p*p + p + 1} views tried by {m['sums']:.0f} sums, right view found in {sum(R['good'])} of {W}")

import json; print("ROWS", json.dumps(R))
