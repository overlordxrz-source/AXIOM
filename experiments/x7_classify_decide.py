"""Reviewer's own decision procedure for 'is the group-table completion of the givens unique?'
(independent of the repo's x7_told.count_sigma and of z3).

Every group table on labels 0..23 consistent with the givens is sigma^-1(sigma(x) *_H sigma(y)) for some group H
of order 24 (one of the 15) and some bijection sigma: labels -> H with sigma(x) sigma(y) = sigma(z) on every
given cell. We enumerate, for every H, the consistent sigma (queue propagation, dynamic most-constrained label),
build each table, and collect the DISTINCT tables, stopping at `limit`. Unique  <=>  exactly one table overall.
Every table returned is independently checked: Latin, associative, agrees with the givens."""
import sys, json, time
import numpy as np
sys.path.insert(0, 'scratch/review_x7_g2g3')
from own_groups24 import all_groups24, identity, is_group


def tables_for(H, cells, n, limit, found, stats, max_nodes=None):
    e = identity(H)
    inv = [int(np.where(H[x] == e)[0][0]) for x in range(n)]
    Hl = H.tolist()
    by = [[] for _ in range(n)]
    for c in cells:
        for l in set(c):
            by[l].append(c)
    sig = [-1] * n
    used = [False] * n
    trail = []

    def assign(l, v):
        if used[v]:
            return False
        sig[l] = v; used[v] = True; trail.append(l)
        return True

    def prop(start):
        q = [start]
        while q:
            l = q.pop()
            for (x, y, z) in by[l]:
                a, b, c = sig[x], sig[y], sig[z]
                if a >= 0 and b >= 0:
                    p = Hl[a][b]
                    if c >= 0:
                        if c != p:
                            return False
                    else:
                        if not assign(z, p):
                            return False
                        q.append(z)
                elif a >= 0 and c >= 0:          # b = a^-1 c
                    v = Hl[inv[a]][c]
                    if not assign(y, v):
                        return False
                    q.append(y)
                elif b >= 0 and c >= 0:          # a = c b^-1
                    v = Hl[c][inv[b]]
                    if not assign(x, v):
                        return False
                    q.append(x)
        return True

    def undo(mark):
        while len(trail) > mark:
            l = trail.pop(); used[sig[l]] = False; sig[l] = -1

    def pick():
        best, bs = None, -1
        for l in range(n):
            if sig[l] < 0:
                s = sum(1 for (x, y, z) in by[l] if (sig[x] >= 0) + (sig[y] >= 0) + (sig[z] >= 0) >= 1) * 100 + len(by[l])
                if s > bs:
                    best, bs = l, s
        return best

    def rec():
        if len(found) >= limit:
            return
        stats['nodes'] += 1
        l = pick()
        if l is None:
            # full sigma: verify every given cell directly, then build the table
            assert all(Hl[sig[x]][sig[y]] == sig[z] for x, y, z in cells)
            si = [0] * n
            for k, v in enumerate(sig):
                si[v] = k
            Tn = np.array([[si[Hl[sig[x]][sig[y]]] for y in range(n)] for x in range(n)], dtype=np.int8)
            key = Tn.tobytes()
            if key not in found:
                found[key] = Tn
            stats['sigmas'] += 1
            return
        for v in range(n):
            if used[v]:
                continue
            mark = len(trail)
            if assign(l, v) and prop(l):
                rec()
            undo(mark)
            if len(found) >= limit:
                return

    rec()


def decide(G, limit=2, groups=None, order=None):
    n = len(G)
    cells = [(int(x), int(y), int(G[x, y])) for x, y in np.argwhere(G >= 0)]
    groups = groups or all_groups24()
    found = {}
    log = []
    for name in (order or list(groups)):
        H = groups[name]
        stats = dict(nodes=0, sigmas=0)
        before = len(found)
        t0 = time.time()
        tables_for(H, cells, n, limit, found, stats)
        log.append((name, len(found) - before, stats['sigmas'], stats['nodes'], round(time.time() - t0, 2)))
        if len(found) >= limit:
            break
    for Tn in found.values():
        T = Tn.astype(int)
        assert is_group(T) and (T[G >= 0] == G[G >= 0]).all()
    return found, log
