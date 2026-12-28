import sys, collections, time; sys.dont_write_bytecode = True
from own import *
INF = 10 ** 9
def world(r, m):
    """unknowns: private z.., facts x0.., q. Some facts in no reading, chains that make even the smallest sets dear, repeated readings, readings of facts only"""
    z = r.randint(0, 4); w = z + m + 1; dead = set(r.sample(range(m), r.choice((0, 0, 1, 2)))); rows = []
    live = [c for c in range(w) if not (z <= c < z + m and c - z in dead)]
    for _ in range(r.randint(2, 7)):
        x = [0] * w
        for c in r.sample(live, min(len(live), r.choice((1, 2, 2, 3, 3, 4)))): x[c] = r.choice((1, 1, 1, -1, 2))
        rows.append(x)
    if r.random() < .3: rows.append(list(r.choice(rows)))
    return rows
def plans(rows, m, h):
    """for every K with finite price one cheapest plan's sum q+u_K as vector over facts, q"""
    out = {}
    for K in range(1 << m):
        if h[K] is None: continue
        for S in itertools.combinations(rows, h[K]):
            W = low(list(S), m)
            if W and helps(W, K, m):
                o = [i for i in range(m) if not K >> i & 1] + [m] + [i for i in range(m) if K >> i & 1]
                R, piv = rref([[x[c] for c in o] for x in W]); k = piv.index(o.index(m)); v = [0] * (m + 1)
                for a, c in zip(R[k], o): v[c] = a
                assert v[m] == 1 and all(v[i] == 0 for i in range(m) if not K >> i & 1); out[K] = v; break
    return out
def follows(rows, m, known, j, s):
    n = len(rows[0]) - m - 1; keep = [c for c in range(len(rows[0])) if not (n <= c < n + m and known >> (c - n) & 1)]; t = [int(c == n + j) for c in keep]
    for S in itertools.combinations(rows, min(s, len(rows))):
        A = [[x[c] for c in keep] for x in S]
        if len(rref(A)[1]) == len(rref(A + [t])[1]): return True
    return False
if __name__ == "__main__":
    r = random.Random(11); t0 = time.time(); c = collections.Counter(); worst = 0
    while time.time() - t0 < 80:
        m = r.choice((3, 4, 4, 4, 5)); rows = world(r, m); h = price(rows, m); v = [INF if x is None else x for x in h]
        if min(v) == INF: continue
        c["worlds"] += 1; levels = sorted({x for x in v if x < INF}); c["smallest price > 1"] += levels[0] > 1; pl = plans(rows, m, h); fb = forbidden(m) if m > 3 else {}
        maps = set(); est = [INF] * (1 << m)
        for a in levels:
            F = [K for K in range(1 << m) if v[K] <= a]; 
            W = [pl[K] for K in F]; B, pv = rref(W); G = frozenset(K for K in range(1 << m) if helps(B, K, m)); maps.add(G)
            c["cost of G above dim*a"] += any(v[K] > len(B) * a for K in G)
            for K in G: est[K] = min(est[K], (m + 1) * a)
            if 0 in F: continue
            M = minimal(F); c["levels"] += 1; rest = [v[K] for K in range(1 << m) if K not in F]; nx = min(rest)
            c["gap above m+1, outside finite"] += (m + 1) * a < nx < INF; c["gap above m+1, outside infinite"] += nx == INF
            if m > 3 and bad_minor(M, m, fb):
                c["levels without map"] += 1; c["Th4b broken"] += nx > min(len(M), m + 1) * a; c["above 3a"] += nx > 3 * a; worst = max(worst, nx / a)
            for A, Bb in itertools.combinations(M, 2):
                if A & Bb:
                    c["Th6 pairs"] += 1; ok = any(v[(A | Bb) & ~(1 << i)] <= 2 * a for i in range(m) if (A & Bb) >> i & 1)
                    if not ok: D = A ^ Bb; ok = all(follows(rows, m, D & ~(1 << j), j, 2 * a) for j in range(m) if D >> j & 1); c["Th6 by (2)"] += ok
                    c["Th6 broken"] += not ok
        c["my Th5 broken"] += any(not (v[K] == est[K] == INF or v[K] <= est[K] <= (m + 1) * v[K]) for K in range(1 << m)); c["more than m+1 maps"] += len(maps) > m + 1
    print("worlds by lot:", dict(c), "largest next/a without map:", worst, f"{time.time()-t0:.0f}s")
    # path worlds: spread forced on every chain of maps
    for m in (4, 6, 8):
        rows = [[int(j in (i, i + 1)) for j in range(m)] + [1] for i in range(m - 1)]; h = price(rows, m)
        print("path", m, "facts: {1,m} costs", h[1 | 1 << (m - 1)], "each link", {h[3 << i] for i in range(m - 1)})
    # facts that carry two numbers: 12, 23, 34 each cheap, nothing else ever.  columns 1, 2a,2b, 3a,3b, 4, q
    rows = [[1,1,0,0,0,0,1], [0,0,1,1,0,0,1], [0,0,0,0,1,1,1]]; h = price(rows, 6); bl = [0b000001, 0b000110, 0b011000, 0b100000]
    print("two-number facts:", {name(K, 4): h[sum(bl[i] for i in range(4) if K >> i & 1)] for K in range(16)})
    # the 40 patterns without a map on 4 facts, facts as blocks: one fresh number per smallest set
    bad = 0; n = 0
    for M in antichains(4):
        if len(M) > 5: continue
        s = len(M); rows = [[int(j == k and M[k] >> i & 1) for i in range(4) for j in range(s)] + [1] for k in range(s)]; F = up(M, 4); n += 1
        for K in range(16):
            W = [r_ for r_ in rows]; X = sum(1 << (i * s + j) for i in range(4) if K >> i & 1 for j in range(s)); one = any(helps([x], X, 4 * s) for x in W); every = helps(W, X, 4 * s); bad += (one, every) != ((True, True) if K in F else (False, False))
    print("block facts: patterns", n, "wrong sets", bad)
