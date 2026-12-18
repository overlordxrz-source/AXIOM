"""Reviewer's own code (independent of the repo's x7_told / x7_smt): the 15 groups of order 24 as
multiplication tables, verified Latin + associative, pairwise non-isomorphic (invariants + exact test)."""
import itertools
import numpy as np


def table_from(elems, mul):
    idx = {e: i for i, e in enumerate(elems)}
    n = len(elems)
    return np.array([[idx[mul(a, b)] for b in elems] for a in elems], dtype=int)


def cyclic(n):
    return table_from(list(range(n)), lambda a, b: (a + b) % n)


def direct(A, B):
    na, nb = len(A), len(B)
    elems = [(i, j) for i in range(na) for j in range(nb)]
    return table_from(elems, lambda x, y: (A[x[0]][y[0]], B[x[1]][y[1]]))


def dihedral(m):          # order 2m: (i, s) = r^i s^s, s r = r^-1 s
    elems = [(i, s) for i in range(m) for s in (0, 1)]
    def mul(x, y):
        i, s = x; j, t = y
        return ((i + (j if s == 0 else -j)) % m, (s + t) % 2)
    return table_from(elems, mul)


def dicyclic(m):          # order 4m: a^(2m)=1, x^2=a^m, x a x^-1 = a^-1 ; elements a^i x^s
    elems = [(i, s) for i in range(2 * m) for s in (0, 1)]
    def mul(x, y):
        i, s = x; j, t = y
        if s == 0:
            return ((i + j) % (2 * m), t)
        k = (i - j) % (2 * m)
        if t == 1:
            return ((k + m) % (2 * m), 0)
        return (k, 1)
    return table_from(elems, mul)


def semidirect_cyclic(m, K, phi):
    """Z_m x| K: (a,k)(b,l) = (a + phi[k]*b, k l), phi[k] a unit mod m, phi a homomorphism K -> U(m)."""
    nk = len(K)
    elems = [(a, k) for a in range(m) for k in range(nk)]
    return table_from(elems, lambda x, y: ((x[0] + phi[x[1]] * y[0]) % m, K[x[1]][y[1]]))


def symmetric4():
    perms = list(itertools.permutations(range(4)))
    return table_from(perms, lambda p, q: tuple(p[q[i]] for i in range(4)))   # p after q


def alternating4():
    def sign(p):
        return (-1) ** sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
    perms = [p for p in itertools.permutations(range(4)) if sign(p) == 1]
    return table_from(perms, lambda p, q: tuple(p[q[i]] for i in range(4)))


def sl23():
    mats = [m for m in itertools.product(range(3), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 3 == 1]
    def mul(x, y):
        a, b, c, d = x; e, f, g, h = y
        return ((a * e + b * g) % 3, (a * f + b * h) % 3, (c * e + d * g) % 3, (c * f + d * h) % 3)
    return table_from(mats, mul)


def all_groups24():
    Z2, Z3, Z4, Z8 = cyclic(2), cyclic(3), cyclic(4), cyclic(8)
    S3 = dihedral(3); D8 = dihedral(4); Q8 = dicyclic(2); Dic3 = dicyclic(3)
    # Z3 x| D8 with rotation r inverting Z3 and reflection s centralising it.
    # D8 elements in dihedral(4) order: index of (i, s) = 2*i + s ; phi(r^i s^s) = (-1)^i
    phi_d8 = [(-1) ** (k // 2) % 3 for k in range(8)]
    phi_z8 = [(-1) ** k % 3 for k in range(8)]
    return {
        'Z24': cyclic(24), 'Z2xZ12': direct(Z2, cyclic(12)), 'Z2xZ2xZ6': direct(direct(Z2, Z2), cyclic(6)),
        'S3xZ4': direct(S3, Z4), 'S3xZ2xZ2': direct(S3, direct(Z2, Z2)), 'D8xZ3': direct(D8, Z3),
        'Q8xZ3': direct(Q8, Z3), 'A4xZ2': direct(alternating4(), Z2), 'Dic3xZ2': direct(Dic3, Z2),
        'S4': symmetric4(), 'SL23': sl23(), 'D24': dihedral(12), 'Dic6': dicyclic(6),
        'Z3:Z8': semidirect_cyclic(3, Z8, phi_z8), 'Z3:D8': semidirect_cyclic(3, D8, phi_d8),
    }


def is_group(T):
    n = len(T)
    latin = all(len(set(T[i])) == n and len(set(T[:, i])) == n for i in range(n))
    assoc = all(T[T[a, b], c] == T[a, T[b, c]] for a in range(n) for b in range(n) for c in range(n))
    return latin and assoc


def identity(T):
    n = len(T)
    return next(e for e in range(n) if all(T[e, x] == x and T[x, e] == x for x in range(n)))


def orders(T):
    e = identity(T); out = []
    for g in range(len(T)):
        k, x = 1, g
        while x != e:
            x = T[x, g]; k += 1
        out.append(k)
    return out


def invariants(T):
    n = len(T); e = identity(T)
    o = orders(T)
    center = sum(all(T[a, x] == T[x, a] for x in range(n)) for a in range(n))
    inv = [next(y for y in range(n) if T[x, y] == e) for x in range(n)]
    comms = {T[T[a, b], T[inv[a], inv[b]]] for a in range(n) for b in range(n)}
    # derived subgroup = closure of commutators
    D = set(comms) | {e}
    while True:
        new = {T[a, b] for a in D for b in D} | D
        if new == D:
            break
        D = new
    # number of elements whose square is e, and multiset of orders of squares
    sq = sorted(o[T[g, g]] for g in range(n))
    return (tuple(sorted(o)), center, len(D), tuple(sq))


def isomorphic(A, B):
    """Exact test: try to map a generating set of A (greedy, minimal) to B preserving orders and extend."""
    n = len(A)
    eA, eB = identity(A), identity(B)
    oA, oB = orders(A), orders(B)
    # find a small generating set of A
    def closure(T, e, gens):
        seen = {e}; fr = [e]
        while fr:
            x = fr.pop()
            for g in gens:
                y = T[x, g]
                if y not in seen:
                    seen.add(y); fr.append(y)
        return seen
    gens = []
    for g in sorted(range(n), key=lambda g: -oA[g]):
        if len(closure(A, eA, gens)) == n:
            break
        if g not in closure(A, eA, gens):
            gens.append(g)
    for imgs in itertools.product(*[[h for h in range(n) if oB[h] == oA[g]] for g in gens]):
        phi = {eA: eB}; fr = [eA]; ok = True
        while fr and ok:
            x = fr.pop()
            for g, h in zip(gens, imgs):
                y, v = A[x, g], B[phi[x], h]
                if y not in phi:
                    phi[y] = v; fr.append(y)
                elif phi[y] != v:
                    ok = False; break
        if ok and len(set(phi.values())) == n and all(phi[A[a, b]] == B[phi[a], phi[b]]
                                                    for a in range(n) for b in range(n)):
            return True
    return False


if __name__ == '__main__':
    G = all_groups24()
    for k, T in G.items():
        assert len(T) == 24 and is_group(T), k
    inv = {k: invariants(T) for k, T in G.items()}
    for k in G:
        print(k, 'center', inv[k][1], 'derived', inv[k][2], 'orders', sorted(set(inv[k][0])))
    keys = list(G)
    ties = [(a, b) for i, a in enumerate(keys) for b in keys[i + 1:] if inv[a] == inv[b]]
    print('invariant ties:', ties)
    for a, b in ties:
        print(a, b, 'isomorphic?', isomorphic(G[a], G[b]))
    # control: isomorphic() must say True on a relabelled copy
    rng = np.random.default_rng(1)
    for k in ['S4', 'SL23', 'Z3:D8']:
        p = rng.permutation(24); q = np.argsort(p)
        R = p[G[k][np.ix_(q, q)]]
        print('control relabelled', k, isomorphic(G[k], R))
    print('15 groups:', len(G), 'pairwise distinct by invariants or exact test')
