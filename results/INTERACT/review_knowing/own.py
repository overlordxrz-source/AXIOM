"""Reviewer's own exact code (written without importing the author's). Linear algebra modulo P = 2^61-1."""
import itertools, random
P = (1 << 61) - 1
def rref(rows):
    rows = [[x % P for x in r] for r in rows]; out = []; piv = []
    ncol = len(rows[0]) if rows else 0; r0 = 0
    for c in range(ncol):
        k = next((i for i in range(r0, len(rows)) if rows[i][c]), None)
        if k is None: continue
        rows[r0], rows[k] = rows[k], rows[r0]; inv = pow(rows[r0][c], -1, P); rows[r0] = [x * inv % P for x in rows[r0]]
        for i in range(len(rows)):
            if i != r0 and rows[i][c]:
                f = rows[i][c]; rows[i] = [(x - f * y) % P for x, y in zip(rows[i], rows[r0])]
        piv.append(c); r0 += 1
        if r0 == len(rows): break
    return rows[:r0], piv
def low(rows, m):
    """rows over [private..., x0..x_{m-1}, q]; returns basis of the part that speaks of facts and q alone (columns x0..,q)"""
    if not rows: return []
    R, piv = rref(rows); n = len(rows[0]) - m - 1
    return [r[n:] for r, p in zip(R, piv) if p >= n]
def helps(W, K, m):
    """q in W + facts of K?   W rows over x0..x_{m-1}, q.  facts of K are simply struck out"""
    keep = [i for i in range(m) if not K >> i & 1]
    if not W: return False
    R, piv = rref([[r[i] for i in keep] + [r[m]] for r in W]); return bool(piv) and piv[-1] == len(keep)
def price(rows, m):
    """h(K) for every K, by every set of readings"""
    h = [None] * (1 << m)
    for s in range(1, len(rows) + 1):
        for S in itertools.combinations(rows, s):
            W = low(list(S), m)
            if not any(r[m] for r in W): continue
            for K in range(1 << m):
                if h[K] is None and helps(W, K, m):
                    for L in range(1 << m):
                        if L & K == K and h[L] is None: h[L] = s
        if h[0] is not None: break
    return h
def minimal(F):
    F = set(F); return tuple(sorted(s for s in F if not any(t != s and t & s == t for t in F)))
def up(M, m): return frozenset(K for K in range(1 << m) if any(s & K == s for s in M))
def forbidden(m):
    """Seymour's list (from memory): path, its two relatives on 4 facts, and Psi_s: {1..s},{i,s+1}; as canonical forms on n facts"""
    b = lambda *a: sum(1 << i for i in a); L = {4: [(b(0,1), b(1,2), b(2,3)), (b(0,1), b(1,2), b(1,3), b(2,3)), (b(1,2), b(1,3), b(0,2,3))]}
    for s in range(3, m): L.setdefault(s + 1, []).append(tuple([b(*range(s))] + [b(i, s) for i in range(s)]))
    out = {}
    for n, l in L.items():
        out[n] = set()
        for M in l:
            for p in itertools.permutations(range(n)): out[n].add(tuple(sorted(sum(1 << p[i] for i in range(n) if x >> i & 1) for x in M)))
    return out
def bad_minor(M, m, forb):
    """a forbidden minor (known set X, struck-out set Y) or None"""
    F = up(M, m)
    for n in sorted(forb):
        if n > m: continue
        for Z in itertools.combinations(range(m), n):
            rest = [i for i in range(m) if i not in Z]
            for t in range(1 << len(rest)):
                X = sum(1 << rest[i] for i in range(len(rest)) if t >> i & 1)
                if X in F: continue
                G = [k for k in range(1 << n) if (sum(1 << Z[i] for i in range(n) if k >> i & 1) | X) in F]
                if minimal(G) in forb[n]: return Z, X, minimal(G)
    return None
def antichains(m):
    out = {frozenset()}
    for s in range(1, 1 << m): out |= {A | {s} for A in out if all(s & t != s and s & t != t for t in A)}
    return [tuple(sorted(A)) for A in out if A]
name = lambda K, m, n="123456789": "".join(n[i] for i in range(m) if K >> i & 1) or "-"
