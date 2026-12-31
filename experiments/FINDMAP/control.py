"""Control for Reads.java, written separately, three things only: python control.py. Plain recursion over sets of candidate questions; builds and best views from their definitions."""
import itertools, functools
n, N = 3, 8; par = lambda x: bin(x).count("1") & 1; ok = lambda b: all(functools.reduce(lambda a, c: a ^ c, s) for r in range(1, n + 1) for s in itertools.combinations(b, r))
V = [b for b in itertools.combinations(range(1, N), n) if ok(b)]; GL = [b for b in itertools.permutations(range(1, N), n) if ok(b)]
@functools.lru_cache(None)
def price(f, v, S=(1 << N) - 1):
    if f & S in (0, S): return 0
    return bin(S).count("1") + min(price(f, v, S & h) + price(f, v, S & ~h) for h in (sum(1 << x for x in range(N) if par(x & q)) for q in v) if S & h and S & ~h)
def best(f): p = [price(f, v) for v in V]; return frozenset(i for i, x in enumerate(p) if x == min(p))
def lin(A, x): return functools.reduce(lambda a, c: a ^ c, [A[i] for i in range(n) if x >> i & 1], 0)
maps = [[lin(A, x) ^ s for x in range(N)] for A in GL for s in range(N)]; orbit = lambda f: frozenset(sum((f >> m[x] & 1) << x for x in range(N)) for m in maps); Bst = {f: best(f) for f in range(1, 255)}
def reads(C, goal):
    @functools.lru_cache(None)
    def c(S):
        if len(S) == 1 or (goal == "V" and frozenset.intersection(*(Bst[f] for f in S))): return 0
        return len(S) + min(c(a) + c(b) for a, b in ((frozenset(f for f in S if f >> i & 1), frozenset(f for f in S if not f >> i & 1)) for i in range(N)) if a and b)
    return c(C) / len(C)
print(f"nothing {reads(frozenset(range(1, 255)), 'V'):.4f} {reads(frozenset(range(1, 255)), 'G'):.4f}")
for m in range(1, 5): C = frozenset(f for f in range(1, 255) if bin(f).count("1") == m); print(f"count {m} {reads(C, 'V'):.4f} {reads(C, 'G'):.4f}")
seen = set()
for f in range(1, 255):
    if f not in seen and bin(f).count("1") <= 4: o = orbit(f); seen |= o; print(f"twin size {len(o)} {reads(o, 'V'):.4f} {reads(o, 'G'):.4f}")
