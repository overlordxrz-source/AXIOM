"""Reviewer's own check of Theorem 22(b): k questions e_i; bundle i = n readings on {e_i} + (n-1) private unknowns;
t, t2 on {e_1..e_k, u, v}. Generic, and with the (u, v) parts of t2 proportional to t's.
True price of every group A of questions by trying ALL subsets of readings (DFS, incremental reduced echelon form over GF(Q));
look price by matching (nu) over all subsets. Usage: t22b.py k n seed"""
import random, sys
from rankmatch import nu, Q
def build(rnd, k, n, coincide):
    N = k + k * (n - 1) + 2; u, v = N - 2, N - 1; R = []
    for i in range(k):
        priv = list(range(k + i * (n - 1), k + (i + 1) * (n - 1)))
        for _ in range(n):
            r = [0] * N
            for c in [i] + priv: r[c] = rnd.randrange(1, Q)
            R.append(r)
    t = [0] * N; t2 = [0] * N
    for c in list(range(k)) + [u, v]: t[c] = rnd.randrange(1, Q); t2[c] = rnd.randrange(1, Q)
    if coincide:
        lam = rnd.randrange(1, Q); t2[u] = t[u] * lam % Q; t2[v] = t[v] * lam % Q
    return N, R + [t, t2]
def add(basis, vec):
    """basis: dict pivot -> row (fully reduced). returns new dict or None if vec dependent"""
    r = list(vec)
    for p, b in basis.items():
        if r[p]: c = r[p]; r = [(x - c * y) % Q for x, y in zip(r, b)]
    p = next((i for i, x in enumerate(r) if x), None)
    if p is None: return None
    inv = pow(r[p], Q - 2, Q); r = [x * inv % Q for x in r]; nb = {}
    for q, b in basis.items():
        if b[p]: c = b[p]; b = [(x - c * y) % Q for x, y in zip(b, r)]
        nb[q] = b
    nb[p] = r; return nb
def answered(basis, k, N):
    return sum(1 << i for i in range(k) if i in basis and all(basis[i][j] == 0 for j in range(N) if j != i))
def true_prices(R, k, N):
    best = {}
    def dfs(start, basis, size):
        a = answered(basis, k, N); s = a
        while s:
            if best.get(s, 99) > size: best[s] = size
            s = (s - 1) & a
        for j in range(start, len(R)):
            nb = add(basis, R[j])
            if nb is not None: dfs(j + 1, nb, size + 1)   # a dependent reading never lowers a minimum: skip it
    dfs(0, {}, 0); return best
def look_prices(R, k, N):
    S = [[c for c in range(N) if r[c]] for r in R]; best = {}
    for mask in range(1 << len(R)):
        idx = [i for i in range(len(R)) if mask >> i & 1]; base = nu([S[i] for i in idx]); a = 0
        for i in range(k):
            if nu([S[j] for j in idx] + [[i]]) == base: a |= 1 << i
        s = a; size = len(idx)
        while s:
            if best.get(s, 99) > size: best[s] = size
            s = (s - 1) & a
    return best
if __name__ == "__main__":
    k, n, seed = map(int, sys.argv[1:4]); look = len(sys.argv) > 4
    rnd = random.Random(seed)
    for coincide in (False, True):
        N, R = build(rnd, k, n, coincide); tp = true_prices(R, k, N)
        groups = sorted(range(1, 1 << k), key=lambda a: (bin(a).count("1"), a))
        smaller_ok = all(tp.get(a) == n * bin(a).count("1") for a in groups if a != (1 << k) - 1)
        line = f"k={k} n={n} {'coincidence' if coincide else 'generic    '}: whole group {tp.get((1 << k) - 1)} (claimed {(k - 1) * n + 2 if coincide else k * n}); every smaller group = n|A|: {smaller_ok}"
        if look:
            lp = look_prices(R, k, N); line += f"; look prices = true prices for all groups: {all(lp.get(a) == tp.get(a) for a in groups)}; look's whole-group price {lp.get((1 << k) - 1)}"
        print(line, flush=True)
