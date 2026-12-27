"""Own recomputation of Astra's note on exact recovery with shared unknowns (research/external/astra_2026-12-27/AXIOM-batch.pdf), written from the text of the paper; Astra's programs were not opened.
Linear family: a set of readings is enough if every goal lies in the span of the bought rows (rank modulo a large prime).  General theorem: made-up finite systems, every plan tried on every possible world."""
import itertools as I, math, random, sys
P = (1 << 61) - 1
def reduce(B, v):
    v = v[:]
    for p, b in B:
        if v[p]: f = v[p]; v = [(x - f*y) % P for x, y in zip(v, b)]
    return v
def basis(rows, B=()):
    B = list(B)
    for r in rows:
        v = reduce(B, r); p = next((i for i, x in enumerate(v) if x), None)
        if p is not None: k = pow(v[p], P - 2, P); B.append((p, [x*k % P for x in v]))
    return B
def family(r, n, common=True, known=False, spoil=False):
    """variables: a, b (one pair, or one pair a problem), then for each problem x, y1..y(r-1), z1..z(r-1); returns tests[problem][test], goals"""
    q = 2 if common else 2*n; w = 2*r - 1; N = q + n*w; T, G = [], []
    for i in range(n):
        A = 0 if common else 2*i; e = lambda k: [int(j == k) for j in range(N)]; add = lambda *t: [sum(c*v[j] for c, v in t) % P for j in range(N)]; a, b, x = e(A), e(A + 1), e(q + i*w); y = [e(q + i*w + 1 + j) for j in range(r - 1)]; z = [e(q + i*w + r + j) for j in range(r - 1)]
        y.append(add((1, x), (1, b), *[(-1, v) for v in y])); z.append(add((1, x), (1, a), *[(-1, v) for v in z])); ps = add((1, a), *[(j + 1, v) for j, v in enumerate(y)]); qs = add((1, b), *[((j + 1) if not spoil else 1, v) for j, v in enumerate(z)]); T.append(y + [ps] + z + [qs]); G.append(x)
    return T, G, [[int(j == k) for j in range(N)] for k in range(q)] if known else []
def solve(r, n, **k):
    """smallest number of readings and how many smallest sets; only sets are left out that fail for one problem even if both offsets are given (they can never be enough)"""
    T, G, K = family(r, n, **k); m = 2*r + 2; free = basis(family(r, n, k.get("common", True), True)[2]); L = []
    for i in range(n): L.append([S for s in range(m + 1) for S in I.combinations(range(m), s) if not any(reduce(basis([T[i][j] for j in S], free), G[i]))])
    c = [min(map(len, l)) for l in L]
    for cost in range(sum(c), n*m + 1):
        hit = 0
        for sz in I.product(*[range(x, m + 1) for x in c]):
            if sum(sz) != cost: continue
            for S in I.product(*[[s for s in L[i] if len(s) == sz[i]] for i in range(n)]): B = basis([T[i][j] for i in range(n) for j in S[i]], basis(K)); hit += not any(any(reduce(B, g)) for g in G)
        if hit: return cost, hit, S if False else None
def sequential(r, n):
    """first problem solved with its own readings, then the cheapest sets for each further one (its own readings and the first problem's)"""
    T, G, _ = family(r, 2); m = 2*r + 2; best = None
    for s in range(1, m + 1):
        for S in I.combinations(range(m), s):
            B = basis([T[0][j] for j in S])
            if any(reduce(B, G[0])): continue
            t = next(t for t in range(m + 1) if any(not any(reduce(basis([T[1][j] for j in Q], B), G[1])) for Q in I.combinations(range(m), t))); best = min(best or 99, s + t*(n - 1))
    return best
def linear():
    for r, ns in ((2, (1, 2, 3)), (3, (1, 2, 3)), (4, (1, 2))):
        for n in ns: got = solve(r, n)[:2]; say = (2*r + 1, 2*r) if n == 1 else (r*n + 2, n*(n - 1)*(2*(r + 1))**(n - 2)); print(f"r={r}, {n} problems: together {got}, paper {say} {'ok' if got == say else 'DIFFERENT'}" + ("" if n == 1 else f"; first one finished first {sequential(r, n)}, paper {r*n + r + 1}") + f"; offsets known {solve(r, n, known=True)[0]}, paper {r*n}" + (f"; own offsets {solve(r, n, common=False)[0]}, paper {n*(2*r + 1)}" if n == 1 or r == 2 and n == 2 else ""), flush=True)
    print("control, last reading spoilt (r=3):", [solve(3, n, spoil=True)[:2] if n == 1 else None for n in (1,)], "must differ from (7, 6)")
    T, G, _ = family(3, 2); F = lambda S0, S1: [not any(reduce(basis([T[0][j] for j in S0] + [T[1][j] for j in S1]), g)) for g in G]; p, q = range(4), range(4, 8); print("r=3, the best pair: P group on the first and Q group on the second: both solved", F(p, q), "| P alone", F(p, ()), "| Q alone", F((), q), "| all 7 readings of a solved first problem and any one reading of the second", max(sum(F(S, (j,))) for S in I.combinations(range(8), 7) for j in range(8)), "of 2 solved")
def system(g, m, nh, nx, na, nf): return [[[g.randrange(na) for _ in range(nx)] for _ in range(nh)] for _ in range(m)], [[g.randrange(nf) for _ in range(nx)] for _ in range(nh)]
def works(o, f, plan, nh, nx):
    """every possible world: same readings must mean same answers"""
    seen = {}
    for h in range(nh):
        for x in I.product(range(nx), repeat=len(plan)):
            k = tuple(o[j][h][x[i]] for i, S in enumerate(plan) for j in S); a = tuple(f[h][v] for v in x)
            if seen.setdefault(k, a) != a: return False
    return True
def predict(o, f, m, nh, nx):
    U = range(m); subs = [S for s in range(m + 1) for S in I.combinations(U, s)]; R, B = {}, {}
    for S in subs:
        R[S] = {(h, g) for h in range(nh) for g in range(nh) for x in range(nx) for y in range(nx) if all(o[j][h][x] == o[j][g][y] for j in S)}; B[S] = {(h, g) for h in range(nh) for g in range(nh) for x in range(nx) for y in range(nx) if f[h][x] != f[g][y] and all(o[j][h][x] == o[j][g][y] for j in S)}
    el = [S for S in subs if not B[S] & R[tuple(U)]]; c = min(map(len, el)); good = {}
    for k in range(1, len(el) + 1):
        for Z in I.combinations(el, k):
            if any(len(S) == c for S in Z) and not set.intersection(*[R[S] for S in Z]) & set.union(*[B[S] for S in Z]): good[Z] = sum(len(S) - c for S in Z)
    b = min(good.values()); return c, b, [(sum(len(S) > c for S in Z), sum(len(S) == c for S in Z)) for Z, e in good.items() if e == b]
def onto(q, d): return sum((-1)**j*math.comb(d, j)*(d - j)**q for j in range(d + 1)) if q >= 0 else 0
def general(number=40, m=3):
    g = random.Random(2027); done = bad = 0; seen = {}; spoilt = 0
    while done < number:
        nh, nx = g.choice(((2, 2), (3, 2), (4, 2), (2, 3), (3, 3))); o, f = system(g, m, nh, nx, g.choice((2, 2, 3)), g.choice((2, 3)))
        if not any(len(set(f[h])) > 1 for h in range(nh)) or not works(o, f, [tuple(range(m))], nh, nx): continue
        c, b, F = predict(o, f, m, nh, nx); L = math.comb(m, c)
        if (c, b) in seen and seen[c, b] >= 8: continue
        seen[c, b] = seen.get((c, b), 0) + 1; done += 1; subs = [S for s in range(m + 1) for S in I.combinations(range(m), s)]
        for n in (L, L + 1):
            best = {}
            for cost in range(n*c - 1, n*m + 1):
                k = sum(works(o, f, p, nh, nx) for p in I.product([S for S in subs if len(S) >= c - 1], repeat=n) if sum(map(len, p)) == cost)
                if k: break
            say = (n*c + b, sum(math.perm(n, k2)*onto(n - k2, d) for k2, d in F)); bad += (cost, k) != say; spoilt += (cost, k) != (n*c + b + 1, say[1])
    print(f"general theorem: {done} made-up systems with {m} tests, at the threshold and one above, cost and number of best plans by trying every plan on every world: different {bad} of {2*done}; (cheap size, extra) seen {seen}; control with a wrong extra: different {spoilt} of {2*done}")
def lamps(m, c, top):
    subs = [S for s in range(c, m + 1) for S in I.combinations(range(m), s)]; J = list(I.combinations(range(m), c)); mask = [(len(S), sum(1 << i for i, j in enumerate(J) if set(j) <= set(S))) for S in subs]; full = (1 << len(J)) - 1; st = {(0, 0): 1}; out = []
    for n in range(1, top + 1):
        new = {}
        for (cost, cov), k in st.items():
            for s, x in mask: q = (cost + s, cov | x); new[q] = new.get(q, 0) + k
        st = new; best = min(q[0] for q in st if q[1] == full); out.append((best, st[best, full]))
    return out
def lampworlds(m, c, n, common=True):
    """the lamp model itself, all worlds, against the covering rule (common J) or 'one full block' (own J)"""
    subs = [S for s in range(m + 1) for S in I.combinations(range(m), s)]; J = list(I.combinations(range(m), c)); K = list(I.combinations(range(m), c - 1)); bad = 0; best = {}
    for plan in I.product(subs, repeat=n):
        seen, ok = {}, True
        for b in (0, 1):
            for js in ([(j,)*n for j in J] if common else I.product(J, repeat=n)):
                one = [{(tuple((None if t in k else v, b*(t == js[i][r])) for t in plan[i]), v + b) for k in K for v in (0, 1) for r in range(c)} for i in range(n)]
                for w in I.product(*one):
                    a = tuple(x[1] for x in w)
                    if seen.setdefault(tuple(x[0] for x in w), a) != a: ok = False; break
                if not ok: break
            if not ok: break
        rule = all(len(S) >= c for S in plan) and (all(any(set(j) <= set(S) for S in plan) for j in J) if common else any(len(S) == m for S in plan)); bad += ok != rule
        if ok: s = sum(map(len, plan)); best[s] = best.get(s, 0) + 1
    return bad, (min(best), best[min(best)])
if __name__ == "__main__":
    linear(); general()
    print("lamps, 3 tests, pairs:", lamps(3, 2, 4), "paper (3,1) (5,6) (6,6) (8,36)"); print("lamps, 4 tests, pairs:", lamps(4, 2, 6), "paper costs 4 6 8 9 11 12, counts 1 12 144 96 2160 720")
    print("lamp model world by world, common J:", [lampworlds(3, 2, n) for n in (1, 2)], "| own J:", [lampworlds(3, 2, n, False) for n in (1, 2)], "(rule broken, (cost, plans)); paper common (3,1) (5,6), own (3,1) (5,6)")
