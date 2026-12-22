"""Domains for the loop: finite sets with two binary operations, from different fields. Nothing here is shown to a learner except through opaque names. tables(name) -> (A, B) integer arrays N x N."""
import itertools, numpy as np
from math import gcd
def close(el, f, g): ix = {e: i for i, e in enumerate(el)}; return np.array([[ix[f(a, b)] for b in el] for a in el]), np.array([[ix[g(a, b)] for b in el] for a in el])
D = {}
def dom(field, name):
    def w(fn): D[name] = (field, fn); return fn
    return w
R = range
div = lambda n: [d for d in R(1, n + 1) if n % d == 0]
dom('sets', 'subsets of 5, union/intersection')(lambda: close(list(R(32)), lambda a, b: a | b, lambda a, b: a & b))
dom('number theory', 'divisors of 720, lcm/gcd')(lambda: close(div(720), lambda a, b: a * b // gcd(a, b), gcd))
dom('number theory', 'divisors of 2310, lcm/gcd (copy of subsets)')(lambda: close(div(2310), lambda a, b: a * b // gcd(a, b), gcd))
dom('order', 'numbers 0..27, max/min')(lambda: close(list(R(28)), max, min))
dom('order', 'pairs in a 6x5 grid, coordinatewise max/min')(lambda: close(list(itertools.product(R(6), R(5))), lambda a, b: (max(a[0], b[0]), max(a[1], b[1])), lambda a, b: (min(a[0], b[0]), min(a[1], b[1]))))
def spaces():
    S = {frozenset([0])}
    for k in (1, 2, 3):
        for g in itertools.combinations(R(1, 8), k):
            s = {0}
            for v in g: s |= {x ^ v for x in s}
            S.add(frozenset(s))
    S = sorted(S, key=lambda s: (len(s), sorted(s)))
    return close(S, lambda a, b: frozenset(x ^ y for x in a for y in b), lambda a, b: a & b)
dom('linear algebra', 'subspaces of GF(2)^3, sum/intersection')(spaces)
def parts():
    P = sorted({tuple(p) for p in itertools.product(R(4), repeat=4) if all(p[i] <= max(p[:i], default=-1) + 1 for i in R(4))}); can = lambda p: tuple({v: i for i, v in enumerate(dict.fromkeys(p))}[v] for v in p)
    def join(a, b):
        l = list(R(4))
        for _ in R(4):
            for i, j in itertools.product(R(4), R(4)):
                if a[i] == a[j] or b[i] == b[j]: l[i] = l[j] = min(l[i], l[j])
        return can(l)
    return close(P, join, lambda a, b: can(tuple(zip(a, b))))
dom('combinatorics', 'partitions of 4 things, join/meet')(parts)
def inter():
    E = [None] + [(a, b) for a in R(6) for b in R(a, 6)]; hull = lambda p, q: q if p is None else p if q is None else (min(p[0], q[0]), max(p[1], q[1]))
    def cut(p, q):
        if p is None or q is None: return None
        c = (max(p[0], q[0]), min(p[1], q[1])); return c if c[0] <= c[1] else None
    return close(E, hull, cut)
dom('time', 'intervals, hull/overlap')(inter)
for n in (24, 25): dom('arithmetic', f'numbers mod {n}, plus/times')(lambda n=n: close(list(R(n)), lambda a, b: (a + b) % n, lambda a, b: a * b % n))
dom('arithmetic', 'field with 29 elements, plus/times')(lambda: close(list(R(29)), lambda a, b: (a + b) % 29, lambda a, b: a * b % 29))
dom('sets', 'subsets of 5, difference-union/intersection')(lambda: close(list(R(32)), lambda a, b: a ^ b, lambda a, b: a & b))
def gf(m, poly):
    def mul(a, b):
        r = 0
        while b: r ^= a * (b & 1); b >>= 1; a <<= 1; a ^= poly * (a >> m & 1)
        return r
    return mul
dom('codes', 'field with 16 elements')(lambda: close(list(R(16)), lambda a, b: a ^ b, gf(4, 0b10011)))
dom('codes', 'field with 32 elements')(lambda: close(list(R(32)), lambda a, b: a ^ b, gf(5, 0b100101)))
mat = lambda: list(itertools.product(R(2), repeat=4)); mm = lambda a, b: ((a[0] * b[0] + a[1] * b[2]) % 2, (a[0] * b[1] + a[1] * b[3]) % 2, (a[2] * b[0] + a[3] * b[2]) % 2, (a[2] * b[1] + a[3] * b[3]) % 2); bm = lambda a, b: tuple(min(1, v) for v in (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3]))
dom('linear algebra', '2x2 matrices mod 2, plus/times')(lambda: close(mat(), lambda a, b: tuple(x ^ y for x, y in zip(a, b)), mm))
dom('networks', 'relations on 2 things, union/composition')(lambda: close(mat(), lambda a, b: tuple(x | y for x, y in zip(a, b)), bm))
dom('scheduling', 'latest/after (max, capped plus), 0..23')(lambda: close(list(R(24)), max, lambda a, b: min(23, a + b)))
dom('routing', 'best/then (min, capped plus), 0..23')(lambda: close(list(R(24)), min, lambda a, b: min(23, a + b)))
dom('logic', 'graded truth, max/strong and, 0..20')(lambda: close(list(R(21)), max, lambda a, b: max(0, a + b - 20)))
dom('games', 'Nim sum/max, 0..31')(lambda: close(list(R(32)), lambda a, b: a ^ b, max))
def perms(gens, k):
    S = {tuple(R(k))}; F = list(S)
    while F: F = [q for q in {tuple(g[p[i]] for i in R(k)) for p in F for g in gens} if q not in S]; S |= set(F)
    return sorted(S)
def grp(gens, k): mu = lambda a, b: tuple(a[b[i]] for i in R(k)); iv = lambda a: tuple(sorted(R(k), key=lambda i: a[i])); return close(perms(gens, k), mu, lambda a, b: mu(mu(b, a), iv(b)))
dom('symmetry', 'turns of a cube, product/conjugate')(lambda: grp([(1, 2, 3, 0), (1, 0, 2, 3)], 4))
dom('symmetry', '12-gon moves, product/conjugate')(lambda: grp([tuple((i + 1) % 12 for i in R(12)), tuple(-i % 12 for i in R(12))], 12))
dom('clock', 'hours mod 24, plus/minus')(lambda: close(list(R(24)), lambda a, b: (a + b) % 24, lambda a, b: (a - b) % 24))
dom('geometry', 'midpoint/reflection mod 25')(lambda: close(list(R(25)), lambda a, b: (a + b) * 13 % 25, lambda a, b: (2 * a - b) % 25))
def recs(): E = list(itertools.product(R(5), repeat=2)); return close(E, lambda a, b: tuple(y or x for x, y in zip(a, b)), lambda a, b: tuple(x if x == y else 0 for x, y in zip(a, b)))
dom('records', 'two-field records, overwrite/agree')(recs)
dom('text', 'words up to 3 letters over 2, longest common start/first of longer')(lambda: close([w for k in R(5) for w in itertools.product('ab', repeat=k)], lambda a, b: a[:next((i for i in R(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))], lambda a, b: b if len(b) > len(a) else a))
tables = lambda name: D[name][1]()
