"""shared.py: checks for INTERACTING_QUESTIONS.md, exact modulo a large prime.
1 the shared-facts bound: k problems, each with private unknowns, all may use the d shared unknowns D, a reading touches D and at most ONE problem.
     f(all) >= min over parts L of D of  dim L + sum of f(i | L)      (f(i | L): price of question i when L is known for nothing)
2 the same on Astra's family (r = 2, 3): is the bound reached?
3 finishing one first: tables with f = n alone and n + k - 1 for every larger set
4 three save although no two do
5 two questions without anything in common, calculated together (Schoenhage 1981): k*n + (k-1)(n-1) products apart, k*n + 1 together, up to an error that can be made as small as wanted"""
import itertools, random, sys
from realize import P, rank_basis, world, table, rules, answered
inv = lambda x: pow(x, P - 2, P)
def inspan(B, q):
    q = list(q)
    for p, b in B.items():
        if q[p]: c = q[p]; q = [(x - c * y) % P for x, y in zip(q, b)]
    return not any(q)
def price(rows, qs, free=(), cap=99):
    """fewest rows that, with the rows in free, span all qs; and one such choice"""
    for n in range(0, min(cap, len(rows)) + 1):
        for S in itertools.combinations(rows, n):
            B = rank_basis(list(free) + list(S))
            if all(inspan(B, q) for q in qs): return n, S
    return None, None
def inside(S, D, w):
    """basis of span(S) intersected with the coordinate space D: reduce with the other coordinates first"""
    o = [c for c in range(w) if c not in D] + list(D); R = rank_basis([[r[c] for c in o] for r in S]); m = w - len(D); return [[(dict(zip(o, b)))[c] for c in range(w)] for p, b in R.items() if p >= m]
def bound(n, rnd):
    t = dict(worlds=0, saving=0, reached=0, broken=0, saving_without_shared=0)
    while t["worlds"] < n:
        d, v, k = rnd.choice([(0, 3, 2), (1, 3, 2), (2, 2, 2), (2, 3, 2), (1, 2, 3)]); w = d + k * v; rows = []; side = []
        for i in range(k):
            for _ in range(v + 2 if k == 2 else v + 1):
                r = [0] * w; [r.__setitem__(d + i * v + c, rnd.randrange(1, P)) for c in rnd.sample(range(v), rnd.choice((1, 2)))]
                if d: [r.__setitem__(c, rnd.randrange(1, P)) for c in rnd.sample(range(d), rnd.randint(0, d))]
                rows.append(r); side.append(i)
        Q = [[int(c == d + i * v) for c in range(w)] for i in range(k)]; one = [price([r for r, s in zip(rows, side) if s == i], [Q[i]])[0] for i in range(k)]
        if None in one: continue
        alone = [price(rows, [Q[i]])[0] for i in range(k)]; f, S = price(rows, Q); t["worlds"] += 1; L = inside(S, list(range(d)), w); given = [price(rows, [Q[i]], L)[0] for i in range(k)]; low = len(L) + sum(given); t["broken"] += f < low; t["reached"] += f == low; t["saving"] += f < sum(alone); t["saving_without_shared"] += d == 0 and f < sum(alone)
    return t
def astra(r):
    """x1 + b + ... : unknowns a, b | y's, z's of problem i, x_i = target.  sum y = x + b, sum z = x + a, A = a + sum j y_j, B = b + sum j z_j"""
    w = 2 + 2 * (2 * r); rows = []; Q = []
    for i in range(2):          # free private unknowns: y1..yr and z1..z(r-1), z_r follows; keep x = sum y - b, z_r = x + a - rest
        at = 2 + i * 2 * r; e = lambda c, v=1: [v if j == c else 0 for j in range(w)]; add = lambda *R: [sum(x) % P for x in zip(*R)]; mul = lambda c, R: [c * x % P for x in R]; a, b = e(0), e(1); y = [e(at + j) for j in range(r)]; x = add(*y, mul(-1, b)); z = [e(at + r + j) for j in range(r - 1)]; z.append(add(x, a, *[mul(-1, q) for q in z])); rows += y + z + [add(a, *[mul(j + 1, q) for j, q in enumerate(y)]), add(b, *[mul(j + 1, q) for j, q in enumerate(z)])]; Q.append(x)
    f1 = price(rows, [Q[0]])[0]; f, S = price(rows, Q, cap=2 * r + 2); L = inside(S, [0, 1], w); D = [[int(c == i) for c in range(w)] for i in (0, 1)]; g = [price(rows, [q], D)[0] for q in Q]; return f"r = {r}: alone {f1}, both {f}, shared facts learned on the way {len(L)}, each when a and b are known {g}: bound {2 + sum(g)}"
def order(n, k):
    f = [0] + [n if bin(a).count("1") == 1 else n + k - 1 for a in range(1, 1 << k)]; assert rules(f, k); R = world(f, k, random.Random(2)); w = len(R[0]); Q = [[int(c == i) for c in range(w)] for i in range(k)]; assert all(table(R, k, n + k - 1)[a] == f[a] for a in range(1 << k)); done = []; bill = 0
    for i in range(k): c, S = price(R, [Q[i]], done); done += list(S); bill += c
    return f"n = {n}, k = {k}: one after the other, each time the cheapest way, {bill}; planned together {f[-1]}"
def schoenhage(k, n, rnd):
    """checks the identity with polynomials in e: all products are e^2 * (both answers) + e^3 * rest"""
    I = [(i, j) for i in range(k) for j in range(n)]; g = lambda: rnd.randrange(P); x = [g() for _ in range(k)]; y = [g() for _ in range(n)]; z = {c: g() for c in I}; w = g(); u = {c: 0 for c in I}; v = {c: 0 for c in I}
    for i in range(k - 1):
        for j in range(n - 1): u[i, j], v[i, j] = g(), g()
    for j in range(n - 1): u[k - 1, j] = -sum(u[i, j] for i in range(k - 1))
    for i in range(k - 1): v[i, n - 1] = -sum(v[i, j] for j in range(n - 1))
    T = [0] * 5
    for i, j in I:
        for (a, p), (b, q), (c, s) in itertools.product(((x[i], 0), (u[i, j], 1)), ((y[j], 0), (v[i, j], 1)), ((w, 0), (z[i, j], 2))): T[p + q + s] += a * b * c
    T[0] -= sum(x) * sum(y) * w; want = sum(x[i] * y[j] * z[i, j] for i, j in I) + sum(u[i, j] * v[i, j] for i in range(k - 1) for j in range(n - 1)) * w; return T[0] % P == 0 and T[1] % P == 0 and (T[2] - want) % P == 0
if __name__ == "__main__":
    rnd = random.Random(3); print("1 shared-facts bound:", bound(int(sys.argv[1]), rnd)); [print("2 Astra's family,", astra(r), flush=True) for r in (2, 3)]; [print("3 order,", order(*a), flush=True) for a in ((3, 2), (4, 2), (3, 3))]
    f = [2 * min(bin(a).count("1"), 2) for a in range(16)]; assert rules(f, 4); t = table(world(f, 4, rnd), 4, 4); print("4 hidden triple: alone, two, three, four cost", [sorted({t[a] for a in range(16) if bin(a).count("1") == s}) for s in (1, 2, 3, 4)])
    print("5 nothing in common, calculated:", {(k, n): (k * n + (k - 1) * (n - 1), k * n + 1, all(schoenhage(k, n, rnd) for _ in range(50))) for k, n in ((2, 2), (3, 3), (4, 4), (6, 5))}, "(apart, together, identity holds)")
