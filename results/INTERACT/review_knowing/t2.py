"""How many cheap sums are needed before something outside F gets through?  leak = least t such that t of the vectors q+u_K (K smallest sets of F) give q with the help of a set outside F.
My claim: leak is <= 3 if F has a forbidden minor, else <= 4 or infinite (then F has a map), whatever the weights."""
import sys, collections; sys.dont_write_bytecode = True
from own import *
def leak(M, V, m, top=6):
    F = up(M, m); out = [K for K in range(1 << m) if K not in F]; out = [K for K in out if not any(L != K and L & K == K for L in out)]
    for t in range(1, min(top, len(V)) + 1):
        for S in itertools.combinations(V, t):
            if any(helps(list(S), K, m) for K in out): return t
    return 0 if not any(helps(V, K, m) for K in out) else 99
def mat_port(cols, p, m):
    """smallest sets K with cols[m] in span of cols[K] mod p, and the weights, lifted to -p/2..p/2"""
    d = len(cols[0]); M = []; V = []
    for K in sorted(range(1, 1 << m), key=lambda x: bin(x).count("1")):
        if any(s & K == s for s in M): continue
        idx = [i for i in range(m) if K >> i & 1]
        A = [[cols[i][r] % p for i in idx] + [cols[m][r] % p] for r in range(d)]; piv = 0; pc = []
        for c in range(len(idx) + 1):
            k = next((i for i in range(piv, d) if A[i][c]), None)
            if k is None: continue
            A[piv], A[k] = A[k], A[piv]; iv = pow(A[piv][c], -1, p); A[piv] = [x * iv % p for x in A[piv]]
            for i in range(d):
                if i != piv and A[i][c]: f = A[i][c]; A[i] = [(x - f * y) % p for x, y in zip(A[i], A[piv])]
            pc.append(c); piv += 1
        if len(idx) in pc: continue
        v = [0] * (m + 1); v[m] = 1
        for r, c in enumerate(pc): x = -A[r][-1] % p; v[idx[c]] = x - p if x > p // 2 else x
        M.append(K); V.append(v)
    return tuple(M), V
if __name__ == "__main__":
    import time; r = random.Random(7); t0 = time.time()
    for m in (4, 5):
        fb = forbidden(m); c = collections.Counter()
        A = antichains(m); A = A if m == 4 else r.sample(A, 700)
        for M in A:
            nm = bad_minor(M, m, fb) is not None
            for w in range(4):
                ch = [(1,), (1, -1), (1, 2), (1, 2, 3, -1, -2)][w]; V = [[r.choice(ch) if K >> i & 1 else 0 for i in range(m)] + [1] for K in M]; c[("no port" if nm else "port", leak(M, V, m))] += 1
        print(m, "facts, any pattern, weights by lot: (kind, leak) (0 = none, map):", dict(c), f"{time.time()-t0:.0f}s", flush=True)
    for p in (2, 3, 5):
        c = collections.Counter(); t1 = time.time()
        while time.time() - t1 < 25:
            m = r.choice((6, 7, 8) if p == 2 else (6, 7)); d = r.choice((3, 4)); cols = [[r.randrange(p) for _ in range(d)] for _ in range(m + 1)]
            if any(not any(x) for x in cols): continue
            M, V = mat_port(cols, p, m)
            if len(M) < 3 or len(M) > 40: continue
            c[(m, leak(M, V, m, 5))] += 1
        print("ports over GF(%d), weights lifted: (m, leak):" % p, dict(sorted(c.items())), flush=True)
