"""Reviewer, own code. 1: all tables n <= 4, many prices: number of best ideas and whether the best set is the SAME. 2: worst case n = 5 (and least worst for n <= 10)."""
import itertools, math, random, numpy as np
from collections import defaultdict
def cubes(n):                                                # states: tuple of 0/1/None ; children before parents
    S = sorted(itertools.product((None, 0, 1), repeat=n), key=lambda s: -sum(x is not None for x in s)); return S
def turns(n): return [[sum(((w >> o[i] & 1) ^ (f >> i & 1)) << i for i in range(n)) for w in range(1 << n)] for o in itertools.permutations(range(n)) for f in range(1 << n)]
def solve(tables, n, phi, worst=False):                      # least price for each table (array of ints as bit masks), price phi per world
    val = {}
    for s in cubes(n):
        d = sum(x is not None for x in s); c = sum(1 << w for w in range(1 << n) if all(x is None or w >> i & 1 == x for i, x in enumerate(s)))
        x = tables & c; const = (x == 0) | (x == c); leaf = (d if worst else phi(d) * 2 ** (n - d)); best = None
        for i in range(n):
            if s[i] is None:
                a, b = (val[s[:i] + (k,) + s[i + 1:]] for k in (0, 1)); r = np.maximum(a, b) if worst else a + b; best = r if best is None else np.minimum(best, r)
        val[s] = np.full(len(tables), leaf, dtype=np.float64) if best is None else np.where(const, leaf, best)
    return val[(None,) * n]
rng = random.Random(5); inc = [[rng.choice([1, 2, 50, 3000]) for _ in range(6)] for _ in range(6)]; cum = lambda a: lambda d: sum(a[:d])
STRICT = {"d": lambda d: d, "d^2": lambda d: d * d, "100^d": lambda d: 100 ** d, "sqrt": math.sqrt, "log(1+d)": math.log1p, "1-10^-d": lambda d: 1 - 10.0 ** -d, "d^0.05": lambda d: d ** .05 if d else 0., **{f"random{a[:4]}": cum(a) for a in inc}}
LOOSE = {"zero": lambda d: 0, "min(d,1)": lambda d: min(d, 1), "min(d,2)": lambda d: min(d, 2), "max(d-1,0)": lambda d: max(d - 1, 0), "[d>2]": lambda d: int(d > 2)}
if __name__ == "__main__":
    for n in (1, 2, 3, 4):
        N = 1 << n; T = np.arange(1 << N, dtype=np.int64); canon = T.copy()
        for p in turns(n): canon = np.minimum(canon, sum((T >> p[w] & 1) << w for w in range(N)))
        m = sum(T >> w & 1 for w in range(N)); base = None
        for name, phi in {**STRICT, **LOOSE, "worst": None}.items():
            c = solve(T, n, phi, phi is None); low = np.array([c[m == k].min() for k in range(N + 1)]); best = c <= low[m] + 1e-9 * (1 + abs(low[m]))
            if base is None: base = best
            print(n, f"{name:26}", "same set as average" if (best == base).all() else "contains the average ones" if (best | ~base).all() else "NOT CONTAINED", [len(set(canon[best & (m == k)])) for k in range(N + 1)], flush=True)
    A = {(0, D): {0, 1} for D in range(12)}                  # possible numbers of yes worlds with at most D questions in the worst world
    for n in range(1, 11):
        for D in range(12): A[n, D] = {0, 1 << n} | ({a + b for a in A[n - 1, D - 1] for b in A[n - 1, D - 1]} if D else set())
        assert all(min(D for D in range(12) if m in A[n, D]) == n - min(n, (m & -m).bit_length() - 1 if m else n) for m in range((1 << n) + 1))
    print("least worst case = n - v for every m, n <= 10")
    n, N = 5, 32; G = turns(5); by = lambda t, p: sum((t >> p[w] & 1) << w for w in range(N))
    total = [0] * (N + 1)                                    # Burnside: ideas among ALL tables; for odd m all of them are best in the worst case
    for p in G:
        seen, poly = set(), [1]
        for w in range(N):
            if w in seen: continue
            l = 0
            while w not in seen: seen.add(w); w = p[w]; l += 1
            new = poly + [0] * l
            for i, x in enumerate(poly): new[i + l] += x
            poly = new
        for i, x in enumerate(poly): total[i] += x
    total = [x // len(G) for x in total]
    F = {}
    def tab(n, D):                                           # every table with at most D questions in the worst world
        if (n, D) not in F:
            s = {0, (1 << (1 << n)) - 1}
            if D and n:
                for i in range(n):
                    put = {t: [sum(1 << ((w & ((1 << i) - 1)) | (w >> i << i + 1) | k << i) for w in range(1 << n - 1) if t >> w & 1) for k in (0, 1)] for t in tab(n - 1, D - 1)}
                    s |= {a[0] | b[1] for a in put.values() for b in put.values()}
            F[n, D] = s
        return F[n, D]
    pairs = lambda t: sum(t >> w & 1 and t >> (w ^ 1 << i) & 1 for w in range(N) for i in range(5) if w < w ^ 1 << i)
    for k in range(N + 1):
        v = min(5, (k & -k).bit_length() - 1 if k else 5)
        if v == 0: r = total[k]; how = "all tables, Burnside"
        elif v >= 2 or k in (2, 30):
            if v >= 2: L = {t for t in tab(5, 5 - v) if t.bit_count() == k}
            else:
                L = np.array([sum(1 << w for w in c) for c in itertools.combinations(range(N), 2)], dtype=np.int64); L = L if k == 2 else (1 << N) - 1 - L; L = set(L[solve(L, 5, None, True) <= 4].tolist())
            r = 0; todo = set(L)
            while todo: t = next(iter(todo)); todo -= {by(t, p) for p in G}; r += 1
            how = "exact"
        else:                                                # m = 2k', k' odd: random k'-tables on 4 things with one idle thing, told apart by neighbouring yes pairs
            L = [sum(3 << 2 * w for w in rng.sample(range(16), k // 2)) for _ in range(300)]; L = [t for t, d in zip(L, solve(np.array(L, dtype=np.int64), 5, None, True)) if d == 4]
            r = len({pairs(t) for t in L}); how = "at least"
        good = r == 1 if any(x == 0 or x & x - 1 == 0 for x in (k, N - k)) else r >= 2; print("n=5 yes", k, "worst", 5 - v, "best ideas", r, how, "| agrees with the paper:", good)
