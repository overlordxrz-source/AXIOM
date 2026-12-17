"""X2b symbolic side. Exact completion and refutation of partial n x n tables from observed entries only.

GROUP: every token is an unknown element of some abelian group killed by n. Each observed x*y=z gives e_x+e_y-e_z=0.
ISOTOPE: rows, columns and symbols get separate unknowns, a_x+b_y-c_z=0 (any relabelling of an abelian group's rows,
columns, symbols). Work in (Z/n)^variables modulo the relations, split into prime powers, where elimination with a pivot
of least valuation gives a canonical normal form. A prediction is made only when it is FORCED by the relations.
REFUTED means two different tokens (or two symbols / rows / columns) are forced equal: no table of the class fits.
"""
import numpy as np


def prime_powers(n):
    out, p = [], 2
    while n > 1:
        k = 0
        while n % p == 0:
            n //= p; k += 1
        if k: out.append((p, k))
        p += 1
    return out


def reducer(rel, p, k):
    q, A = p**k, rel % p**k
    val = np.full(q, k); val[1:] = [next(v for v in range(k) if x % p**(v+1)) for x in range(1, q)]
    piv = []
    while len(A):
        A = np.unique(A[A.any(1)], axis=0)
        if not len(A): break
        v = val[A]; i, c = np.unravel_index(v.argmin(), v.shape); e = int(v[i, c])
        row = A[i]*pow(int(A[i, c]) // p**e, -1, q) % q                   # pivot entry becomes p^e
        piv.append((c, p**e, row))
        A = (A-(A[:, c] // p**e)[:, None]*row) % q
    def nf(X):
        X = X % q
        for c, e, row in piv:
            X = (X-(X[:, c] // e)[:, None]*row) % q
        return X
    return nf


def solve(T, idx, kind):
    """Returns dict(refuted, pred) with pred = -1 where nothing is forced. Uses T only at idx."""
    n = len(T); x, y = idx // n, idx % n; z = T.reshape(-1)[idx]; m = 3*n if kind == 'ISOTOPE' else n
    ox, oy, oz = (0, n, 2*n) if kind == 'ISOTOPE' else (0, 0, 0)
    I = np.eye(m, dtype=np.int64)
    rel = I[ox+x]+I[oy+y]-I[oz+z]
    gx, gy = np.divmod(np.arange(n*n), n)
    Q, Z, parts = [], [], []
    for p, k in prime_powers(n):
        nf = reducer(rel, p, k)
        Q.append(nf(I[ox+gx]+I[oy+gy])); Z.append(nf(I[oz:oz+n]))
        parts.append(nf(I))
    Q, Z, P = np.hstack(Q), np.hstack(Z), np.hstack(parts)
    blocks = [P[i:i+n] for i in range(0, m, n)]
    refuted = any(len(np.unique(b, axis=0)) < n for b in blocks)
    look = {r.tobytes(): i for i, r in enumerate(Z)}
    pred = np.array([look.get(r.tobytes(), -1) for r in Q])
    if refuted: pred[:] = -1
    return dict(refuted=bool(refuted), pred=pred)


def commutes(T, idx):
    """False if an observed mirrored pair disagrees."""
    n, v = len(T), T.reshape(-1); S = set(idx.tolist())
    return all(v[i] == v[(i % n)*n+i//n] for i in idx if (i % n)*n+i//n in S)


def associates(T, idx):
    """(number of fully observed triples, number violating associativity)."""
    n = len(T); U = np.full((n, n), -1); U[idx//n, idx % n] = T.reshape(-1)[idx]
    a, b, c = np.meshgrid(*[np.arange(n)]*3, indexing='ij'); ab, bc = U[a, b], U[b, c]
    l = np.where(ab >= 0, U[ab, c], -1); r = np.where(bc >= 0, U[a, bc], -1); ok = (l >= 0) & (r >= 0)
    return int(ok.sum()), int((l[ok] != r[ok]).sum())


def selftest():
    from experiments import x2_groups as G
    rng = np.random.default_rng(1); n = 12
    for T in (G.cyclic(12), G.product(2, 6)):
        B = G.relabel(T, rng.permutation(n)); iso = rng.permutation(n)[B[rng.permutation(n)][:, rng.permutation(n)]]
        for f in (.2, .4, .7, 1.):
            idx = rng.permutation(n*n)[:int(f*n*n)]
            for t, kind in ((B, 'GROUP'), (B, 'ISOTOPE'), (iso, 'ISOTOPE')):
                r = solve(t, idx, kind); hit = r['pred'] >= 0
                assert not r['refuted'] and (r['pred'][hit] == t.reshape(-1)[hit]).all() and hit[idx].all()      # sound
                if f == 1.: assert hit.all()
            if f >= .7: assert solve(iso, idx, 'GROUP')['refuted']
    none = solve(G.cyclic(12), np.arange(0), 'GROUP'); assert (none['pred'] == -1).all() and not none['refuted']
    return 'symbolic self-test passed'


if __name__ == '__main__':
    print(selftest())
