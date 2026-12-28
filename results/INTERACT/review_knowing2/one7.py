"""Theorem 7 by own code. f(A|K) by all sets of readings; R_a; both arrows; sharper constant dim((R_a+K)/K); negative controls; how the tables differ."""
import random, itertools, time
P = 2147483647
def add(B, v):
    v = list(v)
    for p, b in B:
        if v[p]: f = v[p]; v = [(x - f * y) % P for x, y in zip(v, b)]
    p = next((i for i, x in enumerate(v) if x), None)
    if p is None: return False
    iv = pow(v[p], -1, P); B.append((p, [x * iv % P for x in v])); return True
def basis(rows):
    B = []; [add(B, x) for x in rows]; return B
def inside(B, v): return not add(list(B), v)
def low(S, n, N):
    """relations = combinations of S without private unknowns"""
    B = basis([x[n:] + x[:n] for x in S]); return [b[N - n:] for p, b in B if p >= N - n]
def world(n, r):
    N = n + r.randint(0, 3); out = []
    for _ in range(r.randint(2, 7)): x = [0] * N; [x.__setitem__(j, r.choice((1, 1, -1, 2)) % P) for j in r.sample(range(N), min(N, r.randint(1, 3)))]; out.append(x)
    return N, out
e = lambda i, n: [int(i == j) for j in range(n)]
def table(rows, n, N):
    f = {}; R = {0: []}; acc = []
    for a in range(len(rows) + 1):
        for S in itertools.combinations(rows, a):
            l = low(S, n, N); acc = acc + l
            for K in range(1 << n):
                B = basis(l + [e(i, n) for i in range(n) if K >> i & 1]); got = sum(1 << i for i in range(n) if not K >> i & 1 and inside(B, e(i, n)))
                A = got
                while A: f.setdefault((A, K), a); A = (A - 1) & got
        acc = [b for _, b in basis(acc)]; R[a] = acc
    return f, R
def test(rows, n, N, c):
    f, R = table(rows, n, N); dims = [len(R[a]) for a in sorted(R)]; c["steps"] = max(c["steps"], len(set(dims)) - 1); c["nested"] += all(all(inside(basis(R[a + 1]), v) for v in R[a]) for a in range(len(rows)))
    for a in range(1, len(rows) + 1):
        for K in range(1 << n):
            ks = [e(i, n) for i in range(n) if K >> i & 1]; B = basis(R[a] + ks); d = len(B) - len(ks); B0 = basis(R[a - 1] + ks)
            for A in range(1, 1 << n):
                if A & K: continue
                v = f.get((A, K), 999); al = [e(i, n) for i in range(n) if A >> i & 1]; ins = all(inside(B, x) for x in al); c["cases"] += 1
                c["first arrow broken"] += v <= a and not ins; c["second arrow broken"] += ins and v > len(R[a]) * a; c["sharper d broken"] += ins and v > d * a; c["control: R of a-1 breaks first"] += v <= a and not all(inside(B0, x) for x in al)
                if ins: c["ratio"][n - bin(K).count("1")] = max(c["ratio"].get(n - bin(K).count("1"), 0), v / a)
    return f
r = random.Random(11); t0 = time.time()
for n in (2, 3, 4):
    c = {"cases": 0, "first arrow broken": 0, "second arrow broken": 0, "sharper d broken": 0, "control: R of a-1 breaks first": 0, "steps": 0, "nested": 0, "ratio": {}}; g = {}; w = 0; t1 = time.time()
    while time.time() - t1 < 25 and w < 1500:
        N, rows = world(n, r); f = test(rows, n, N, c); w += 1
        g.setdefault(tuple(f.get((A, 0)) for A in range(1, 1 << n) if bin(A).count("1") <= 2), []).append((tuple(f.get((A, 0)) for A in range(1, 1 << n)), tuple(sorted(f.items()))))
    d1 = sum(len({y for _, y in v}) > 1 for v in g.values()); d2 = sum(any(len({y for x, y in v if x == z}) > 1 for z, _ in v) for v in g.values())
    print(f"n={n}, {w} worlds: {c} | groups with equal single and pair prices {len(g)}, tables differ {d1}, differ although ALL prices without knowledge agree {d2}", flush=True)
# chain: q+x1, x1+x2, ..., last thing alone: n readings, q alone needs all n
for n in (2, 3, 4, 5, 6):
    rows = [[int(j in (i, i + 1)) for j in range(n)] for i in range(n)]; f, R = table(rows, n, n); print(f"chain n={n}: dim R_1 = {len(R[1])}, price of the one question q with nothing known {f[1, 0]}; with the last thing known {f.get((1, 1 << (n - 1)))}")
# chain with prices n^j: how far apart can f be if only R_1, R_n, R_{n^2} are known?
rows = [[1, 1, 0, 0], [1, P - 1, 0, 0]]
n = 2
for a in (1, 2, 3, 4):      # relation q+x and q-x, each hidden behind a private unknowns' chain costing a readings
    N = 2 + 2 * (a - 1); X = []
    for s, sg in enumerate((1, P - 1)):
        for j in range(a): v = [0] * N; (v.__setitem__(0, 1), v.__setitem__(1, sg)) if j == 0 else None; o = 2 + s * (a - 1); (v.__setitem__(o + j, 1) if j < a - 1 else None); (v.__setitem__(o + j - 1, P - 1) if j else None); X.append(v)
    f, R = table(X, 2, N); print(f"n=2, two relations of price {a}: f(q) = {f[1, 0]}; dims of R_a {[len(R[x]) for x in sorted(R)]}")
print(f"{time.time() - t0:.0f} s")
