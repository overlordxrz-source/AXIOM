"""Control for views.py, written separately and slowly: python control.py N HOWMANY. Prices by plain recursion over sets of worlds, views as invertible matrices, 'same idea' by the DEFINITION
(an affine symmetry of the question carries one view into the other), not by looks. For N = 3 every kind; for larger N the first HOWMANY."""
import sys, json, itertools, functools, pathlib
n, many = int(sys.argv[1]), int(sys.argv[2]); N = 1 << n; ALL = range(N); par = lambda x: bin(x).count("1") & 1
R = json.load(open(pathlib.Path(__file__).resolve().parents[2] / "results" / "BESTVIEWS" / f"views_{n}.json"))[:many]
def spans(b):
    s = {0}
    for v in b:
        if v in s: return False
        s |= {x ^ v for x in s}
    return True
V = [b for b in itertools.combinations(range(1, N), n) if spans(b)]; GL = [b for b in itertools.permutations(range(1, N), n) if spans(b)]  # images of the unit vectors
bad = 0
for r in R:
    f = [r["f"] >> x & 1 for x in ALL]
    def price(view):
        @functools.lru_cache(None)
        def c(S):
            if len({f[x] for x in S}) == 1: return 0
            return len(S) + min(c(a) + c(b) for a, b in ((frozenset(x for x in S if par(x & v)), frozenset(x for x in S if not par(x & v))) for v in view) if a and b)
        return c(frozenset(ALL))
    p = {v: price(v) for v in V}; m = min(p.values()); best = {frozenset(v) for v in V if p[v] == m}; sym = []
    for A in GL:
        im = [0] * N
        for x in ALL:
            for i in range(n):
                if x >> i & 1: im[x] ^= A[i]
        for s in ALL:
            if len({f[im[x] ^ s] ^ f[x] for x in ALL}) == 1: sym.append(im); break
    left = set(best); ideas = 0
    while left:
        v = next(iter(left)); ideas += 1  # xor v read after the map x -> Ax is the xor with mask A^T v
        for im in sym: left.discard(frozenset(sum(par(im[1 << i] & q) << i for i in range(n)) for q in v))
    ok = (m, len(best), ideas) == (r["best"], r["N"], r["ideas"]); bad += not ok; print(r["f"], (m, len(best), ideas), "agrees" if ok else ("DIFFERS", r["best"], r["N"], r["ideas"]), flush=True)
print("cases that differ:", bad, "of", len(R), "| one price also with every xor allowed (floor):", sum(price(tuple(range(1, N))) == r["floor"] for r in R[-1:]), "of the last 1")
