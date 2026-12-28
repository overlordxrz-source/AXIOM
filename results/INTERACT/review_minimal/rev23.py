"""Reviewer's own checks (not the author's code): Lemma over small fields, 23(b) by pattern search in 4 and 6 unknowns and by the
Mason-Ingleton criterion, 23(c) by enumerating ALL support patterns in 3 and 4 unknowns and testing which are realisable from the drawing.
Ranks: exact Fractions (rationals) or mod a small prime p. Matching: brute force over injective assignments (not augmenting paths)."""
import itertools, random, sys
from fractions import Fraction as Fr

def rank_q(vs):
    rows = [[Fr(x) for x in v] for v in vs]; r = 0; n = len(rows[0]) if rows else 0
    for c in range(n):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c] / rows[r][c]; rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r
def rank_p(vs, p):
    rows = [[x % p for x in v] for v in vs]; r = 0; n = len(rows[0]) if rows else 0
    for c in range(n):
        piv = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]; inv = pow(rows[r][c], p - 2, p)
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c] * inv % p; rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
        r += 1
    return r
def nu_bf(sups):
    """largest k such that some k of the sets get distinct representatives: brute force"""
    best = 0
    def go(i, used, k):
        nonlocal best
        if k + (len(sups) - i) <= best: return
        if i == len(sups): best = max(best, k); return
        for u in sups[i]:
            if u not in used: used.add(u); go(i + 1, used, k + 1); used.discard(u)
        go(i + 1, used, k)
    go(0, set(), 0); return best

# ---------- Lemma over small fields ----------
def lemma(seed, p, worlds):
    r = random.Random(seed); agree = tot = shows = 0
    for _ in range(worlds):
        n = r.choice([3, 4]); k = r.choice([4, 5, 6])
        V = []
        while len(V) < k:
            v = [r.randrange(p) if r.random() < 0.6 else 0 for _ in range(n)]
            if any(v): V.append(v)
        S = [frozenset(i for i, x in enumerate(v) if x) for v in V]
        allX = [X for t in range(1, k + 1) for X in itertools.combinations(range(k), t)]
        rk = {X: rank_p([V[i] for i in X], p) for X in allX}
        A = all(rk[X] == nu_bf([S[i] for i in X]) for X in allX)
        circ = [X for X in allX if rk[X] == len(X) - 1 and all(rk[tuple(i for i in X if i != j)] == len(X) - 1 for j in X if len(X) > 1)]
        circ += [X for X in allX if len(X) == 1 and rk[X] == 0 and X not in circ]
        B = all(len(frozenset().union(*(S[i] for i in C))) == len(C) - 1 for C in circ)
        tot += 1; agree += A == B; shows += A
    return tot, agree, shows

# ---------- matroids on readings ----------
def matroid(V, rk=rank_q):
    k = len(V); return {X: rk([V[i] for i in X]) for t in range(0, k + 1) for X in itertools.combinations(range(k), t)} | {(): 0}

def patterns(M, k, m, order, limit=10**9):
    """all support patterns (subsets of m coordinates) with nu = rank for every set; readings assigned in 'order';
    symmetry: the first assigned support is {0..s-1}; returns count (stops at limit)"""
    subs = [frozenset(s) for t in range(1, m + 1) for s in itertools.combinations(range(m), t)]
    pos = {v: i for i, v in enumerate(order)}
    later = {v: [X for X in M if X and v in X and max(pos[u] for u in X) == pos[v]] for v in order}
    S = {}; count = 0
    def go(i):
        nonlocal count
        if count >= limit: return
        if i == len(order): count += 1; return
        v = order[i]
        for s in subs:
            if i == 0 and s != frozenset(range(len(s))): continue
            S[v] = s
            if all(nu_bf([S[u] for u in X]) == M[X] for X in later[v]): go(i + 1)
            del S[v]
    go(0); return count

def mason_ingleton(M, k):
    """transversal iff for every nonempty family F of cyclic flats r(meet F) <= sum_{0 != F' in F} (-1)^{|F'|+1} r(union F')"""
    E = tuple(range(k)); r = lambda X: M[tuple(sorted(set(X)))]
    def cl(X): return frozenset(e for e in E if r(set(X) | {e}) == r(X))
    def cyclic(X): return all(r(set(X) - {e}) == r(X) for e in X)
    flats = {cl(X) for X in M}; cf = [F for F in flats if cyclic(F)]
    worst = None
    for t in range(1, len(cf) + 1):
        for fam in itertools.combinations(cf, t):
            lhs = r(frozenset.intersection(*fam))
            rhs = sum((-1) ** (len(sub) + 1) * r(frozenset.union(*sub)) for u in range(1, t + 1) for sub in itertools.combinations(fam, u))
            if lhs > rhs: worst = (len(fam), lhs, rhs); return False, len(cf), worst
    return True, len(cf), worst

A, B, C, D, E, F = (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1), (1, 1, 1)
R6 = [A, B, C, D, E, F]   # indices 0..5 = A..F; triangles ABD=(0,1,3), BCE=(1,2,4), CDF=(2,3,5), AEF=(0,4,5)

# ---------- 23(c): nine points, three lines; realisability of patterns ----------
def nine(r, concurrent):
    if concurrent:
        O = [r.randrange(-9, 10) for _ in range(3)]
        while rank_q([O]) == 0: O = [r.randrange(-9, 10) for _ in range(3)]
        dirs = []
        while len(dirs) < 3 or rank_q(dirs) < 3 or rank_q(dirs + [O]) < 3 or any(rank_q([d, O]) < 2 for d in dirs):
            dirs = [[r.randrange(-9, 10) for _ in range(3)] for _ in range(3)]
        return [[o + t * d for o, d in zip(O, dd)] for dd in dirs for t in r.sample([x for x in range(-30, 31) if x], 3)]
    else:
        N = []
        while len(N) < 3 or rank_q(N) < 3: N = [[r.randrange(-9, 10) for _ in range(3)] for _ in range(3)]
        pts = []
        for j in range(3):   # random points on the plane n_j . v = 0: combos of two basis vectors of the plane
            a, b, c = N[j]; basis = [v for v in ([b, -a, 0], [c, 0, -a], [0, c, -b]) if any(v)]
            u, w = basis[0], next(v for v in basis[1:] if rank_q([basis[0], v]) == 2)
            for _ in range(3):
                s, t = r.randrange(1, 40), r.randrange(1, 40); pts.append([s * x + t * y for x, y in zip(u, w)])
        return pts
def lines_ok(M):
    return sorted(X for X in M if len(X) == 3 and M[X] == 2) == [(0, 1, 2), (3, 4, 5), (6, 7, 8)] and M[tuple(range(9))] == 3 and all(M[X] == min(len(X), 3) for X in M if len(X) <= 2 or (len(X) >= 3 and not any(set(L) <= set(X) for L in [(0,1,2),(3,4,5),(6,7,8)])))
def all_patterns(M, k, m, order):
    subs = [frozenset(s) for t in range(1, m + 1) for s in itertools.combinations(range(m), t)]
    pos = {v: i for i, v in enumerate(order)}
    later = {v: [X for X in M if X and v in X and max(pos[u] for u in X) == pos[v]] for v in order}
    S = {}; out = []
    def go(i):
        if i == len(order): out.append(dict(S)); return
        v = order[i]
        for s in subs:
            S[v] = s
            if all(nu_bf([S[u] for u in X]) == M[X] for X in later[v]): go(i + 1)
            del S[v]
    go(0); return out
def realisable(V, pat, m, p=1000003, tries=3, r=random.Random(5)):
    """is there A (3 x m, rank 3) with supp(v A) = pat[v] for all v?  column j must kill the readings not using j and none of
    the others: exists iff no reading using j lies in the span of those not using j; then a random column in the allowed
    space works with high probability; rank 3 tested on random choices (a 'yes' is certain, a 'no' is probabilistic)"""
    k = len(V)
    for j in range(m):
        Z = [V[i] for i in range(k) if j not in pat[i]]
        for i in range(k):
            if j in pat[i] and rank_q(Z + [V[i]]) == rank_q(Z): return False
    for _ in range(tries):
        cols = []
        for j in range(m):
            Z = [V[i] for i in range(k) if j not in pat[i]]
            while True:   # random vector orthogonal to Z (mod p), nonzero on the others
                perp = perp_basis(Z); cf = [r.randrange(1, p) for _ in perp]   # one random coefficient per basis vector
                a = [sum(c * b[t] for c, b in zip(cf, perp)) % p for t in range(3)] if perp else [0, 0, 0]
                if all((sum(x * y for x, y in zip(V[i], a)) % p != 0) == (j in pat[i]) for i in range(k)): break
            cols.append(a)
        if rank_p([[cols[j][t] for j in range(m)] for t in range(3)], p) == 3: return True
    return False
def perp_basis(Z):
    """integer basis of {a : z . a = 0 for z in Z} in Q^3"""
    rz = rank_q(Z) if Z else 0
    if rz == 0: return [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    if rz == 3: return []
    if rz == 2:
        u = Z[0]; w = next(z for z in Z[1:] if rank_q([u, z]) == 2)
        return [[u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]]
    u = next(z for z in Z if any(z)); a, b, c = u
    cand = [v for v in ([b, -a, 0], [c, 0, -a], [0, c, -b]) if any(v)]
    return [cand[0], next(v for v in cand[1:] if rank_q([cand[0], v]) == 2)]

if __name__ == "__main__":
    part = sys.argv[1]
    if part == "lemma":
        for p in (2, 3, 5, 7):
            print("Lemma over F_%d:" % p, "worlds, agree, show-everything =", lemma(p, p, 300), flush=True)
    if part == "23b":
        M = matroid(R6)
        print("Astra: triangles", sorted(X for X in M if len(X) == 3 and M[X] == 2), "| rank of all six:", M[tuple(range(6))], flush=True)
        two_lines = [(0, 0, 1), (0, 1, 2), (0, 1, 3), (1, 0, 5), (1, 0, 7), (2, 3, 11)]
        U24 = [(1, 0), (0, 1), (1, 1), (1, 2)]
        for m in (4, 6):
            print("23b m=%d" % m, "| Astra patterns:", patterns(M, 6, m, [0, 1, 3, 2, 4, 5]), "| other order:", patterns(M, 6, m, [5, 4, 3, 2, 1, 0]),
                  "| control two-lines found:", patterns(matroid(two_lines), 6, m, list(range(6)), limit=1) > 0,
                  "| control U24 found:", patterns(matroid(U24), 4, m, list(range(4)), limit=1) > 0, flush=True)
        print("Mason-Ingleton: Astra (transversal?, #cyclic flats, violation):", mason_ingleton(M, 6),
              "| two-lines:", mason_ingleton(matroid(two_lines), 6), "| U24:", mason_ingleton(matroid(U24), 4), flush=True)
    if part == "23c":
        r = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 7); draws = int(sys.argv[3]) if len(sys.argv) > 3 else 3
        order = list(range(9)); pats = None
        for d in range(draws):
            V1, V2 = nine(r, False), nine(r, True); M1, M2 = matroid(V1), matroid(V2)
            print("23c draw", d, "| paired: three lines only:", lines_ok(M1), "| concurrent: three lines only:", lines_ok(M2), "| same 512 ranks:", M1 == M2, flush=True)
            if pats is None:
                pats = {m: all_patterns(M1, 9, m, order) for m in (3, 4)}
                print("   support patterns with these dependencies: m=3:", len(pats[3]), "m=4:", len(pats[4]), flush=True)
            for m in (3, 4):
                print("   m=%d realisable from paired drawing:" % m, sum(realisable(V1, pt, m) for pt in pats[m]), "| from concurrent drawing:",
                      sum(realisable(V2, pt, m) for pt in pats[m]), "of", len(pats[m]), flush=True)
