"""onemap.py WORLDS SEED: one map for all questions at once (KNOWING.md, Theorem 7).
n things (questions or facts, one number each), readings by lot. f(A|K) = fewest readings that give all of A when K is known. R_a = span of all relations (weighted sums of the n things alone) that some a readings give.
Claim, for every A and K: f(A|K) <= a  =>  A lies in R_a + K  =>  f(A|K) <= dim(R_a) * a.      Counted: breaks, and how far apart the two sides get.
Also: how often do worlds with the SAME single prices f(q) and the same pair prices differ in some f(A|K)?   Path control: q+x1+x2, q+x2+x3, ... needs m-1 readings for x1, xm known."""
import itertools, random, sys, time
from knowing import *
def world(n, r):
    N = n + r.randint(0, 3); rows = []
    for _ in range(r.randint(3, 7)): x = [0] * N; [x.__setitem__(j, r.choice((1, 1, 2, P - 1))) for j in r.sample(range(N), r.randint(2, 3))]; rows.append(x)
    return N, rows
def relations(S, n, N):
    """basis of span(S) inside the first n unknowns"""
    o = list(range(n, N)) + list(range(n)); B = rank_basis([[x[j] for j in o] for x in S]); return [b[N - n:] for p, b in B.items() if p >= N - n]
def follows(low, A, K, n):
    B = rank_basis(low + [[int(j == i) for j in range(n)] for i in range(n) if K >> i & 1]); return all(inspan(B, [int(j == i) for j in range(n)]) for i in range(n) if A >> i & 1)
def tables(rows, n, N):
    R = {}; f = {}; lows = []
    for a in range(len(rows) + 1):
        for S in itertools.combinations(rows, a):
            low = relations(S, n, N)
            if low:
                lows += low
                for K in range(1 << n):
                    for i in range(n):
                        if not K >> i & 1 and (1 << i, K) not in f and follows(low, 1 << i, K, n): f[1 << i, K] = a
                    for A in range(1, 1 << n):
                        if n1(A) > 1 and not A & K and (A, K) not in f and follows(low, A, K, n): f[A, K] = a
        lows = list(rank_basis(lows).values()); R[a] = list(lows)
    return f, R
if __name__ == "__main__":
    T, seed = map(int, sys.argv[1:3]); r = random.Random(seed); n = 4; t0 = time.time(); c = dict(worlds=0, triples=0, broken_down=0, broken_up=0); worst = 0; seen = {}
    while c["worlds"] < T and time.time() - t0 < 50:
        N, rows = world(n, r); f, R = tables(rows, n, N); c["worlds"] += 1
        for a in R:
            if a == 0: continue
            for K in range(1 << n):
                for A in range(1, 1 << n):
                    if A & K: continue
                    v = f.get((A, K), 999); inside = follows(R[a], A, K, n); c["triples"] += 1; c["broken_down"] += v <= a and not inside; c["broken_up"] += inside and v > len(R[a]) * a
                    if inside: worst = max(worst, v / a)
        k1 = tuple(f.get((A, 0)) for A in range(1, 1 << n) if n1(A) <= 2); seen.setdefault(k1, set()).add(tuple(sorted(f.items())))
    print(c, f"largest f/a inside R_a: {worst}", f"| groups with the same prices of all single questions and pairs: {len(seen)}, of these with more than one table of prices given knowledge: {sum(len(s) > 1 for s in seen.values())}", f"{time.time() - t0:.0f} s")
    for m in (4, 6):
        rows = [[0] * (m + 1) for _ in range(m - 1)]
        for i, x in enumerate(rows): x[m] = x[i] = x[i + 1] = 1
        print(f"path with {m} facts, ends known: price", prices(rows, m, m + 1)[1 | 1 << (m - 1)])
