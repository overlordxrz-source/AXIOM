"""minimal_view.py SEED: which views show every dependency, and what one optimum needs against all (MINIMAL_VIEW.md). Exact, mod P = 2^31 - 1.
1 Theorem 23(a), second route: in random small worlds and random bases, 'rank = matching number for every set' holds exactly when
  every circuit uses exactly rank-many coordinates.
2 Astra's six readings: random bases (her claim: some dependent triple always looks independent); the prefix-sum view (readings become
  differences s_j - s_i, edges of a graph on four points): rank = points touched - pieces, for all 63 sets.
3 Theorem 23(b): no pattern of supports, in 3, 4 or 5 coordinates, has Astra's dependencies (backtracking over all patterns);
  control: a matroid of the same size with two lines through one point is found.
4 Theorem 23(c): three lines of three points: the same dependencies drawn with the lines meeting in pairs, and with all three through one
  point. Both drawings: rank of all 511 sets; the first has a basis that shows every dependency, the second none (random bases, controls).
5 Theorem 24(d): readings e1, e2, e3 and r_k = (2, b_k, 0), b_k in {0, 1}, question (1, 1, 1): price, the plan {e1, e2, e3}, the set and
  the number of cheapest plans in all 2^m cases."""
import itertools, random, sys
from realize import P, rank_basis
from foretell import nu, sup

def rank(vs): return len(rank_basis([list(v) for v in vs])) if vs else 0
def recoord(V, B):
    """coordinates of the readings in the basis of functionals B (rows): entry j of v is B_j . v"""
    return [[sum(b * x for b, x in zip(Bj, v)) % P for Bj in B] for v in V]
def transparent(V):
    """True if rank = matching number for every nonempty set of the vectors V"""
    S = [sup(v) for v in V]
    return all(rank([V[i] for i in X]) == nu([S[i] for i in X]) for k in range(1, len(V) + 1) for X in itertools.combinations(range(len(V)), k))
def circuits(V):
    out = []
    for k in range(1, len(V) + 1):
        for X in itertools.combinations(range(len(V)), k):
            if rank([V[i] for i in X]) == k - 1 and all(rank([V[i] for i in X if i != j]) == k - 1 for j in X): out.append(X)
    return out
def circuit_rule(V):
    S = [set(sup(v)) for v in V]
    return all(len(set().union(*(S[i] for i in C))) == len(C) - 1 for C in circuits(V))
def rand_basis(r, n):
    while True:
        B = [[r.randrange(P) for _ in range(n)] for _ in range(n)]
        if rank(B) == n: return B

def part1(r, worlds):
    c = dict(worlds=0, bases=0, transparent=0, rule_true=0, disagree=0)
    for _ in range(worlds):
        n = 3; base = [[r.randrange(P) for _ in range(n)] for _ in range(2)]
        V = [[r.randrange(P) for _ in range(n)] for _ in range(3)]
        V += [[(a * x + b * y) % P for x, y in zip(*r.sample(base + V[:3], 2))] for a, b in [(r.randrange(1, P), r.randrange(1, P)) for _ in range(2)]]
        c["worlds"] += 1
        for B in [rand_basis(r, n) for _ in range(3)] + [inverse_t(V[:3])]:
            W = recoord(V, B)
            t, u = transparent(W), circuit_rule(W); c["bases"] += 1; c["transparent"] += t; c["rule_true"] += u; c["disagree"] += t != u
    print("1 ", c, flush=True)
def inverse_t(F):
    """functionals dual to the rows F (so that F become unit vectors): rows of (F^T)^-1"""
    n = len(F); M = [list(F[j][i] for j in range(n)) + [int(i == k) for k in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(i for i in range(col, n) if M[i][col] % P); M[col], M[piv] = M[piv], M[col]
        v = pow(M[col][col], P - 2, P); M[col] = [x * v % P for x in M[col]]
        for i in range(n):
            if i != col and M[i][col]: cc = M[i][col]; M[i] = [(x - cc * y) % P for x, y in zip(M[i], M[col])]
    return [row[n:] for row in M]  # (F^T)^-1: functional j is 1 on F_j and 0 on the other rows

R6 = dict(A=(1, 0, 0), B=(0, 1, 0), C=(0, 0, 1), D=(1, 1, 0), E=(0, 1, 1), F=(1, 1, 1))
LINES = [("A", "B", "D"), ("B", "C", "E"), ("C", "D", "F"), ("A", "E", "F")]
def part2(r, nb):
    V = list(R6.values()); names = list(R6); hidden_min = 9; transp = 0
    for _ in range(nb):
        W = recoord(V, rand_basis(r, 3)); S = {k: sup(w) for k, w in zip(names, W)}
        h = sum(nu([S[x] for x in L]) == 3 for L in LINES); hidden_min = min(hidden_min, h); transp += transparent(W)
    normals = [(0, 0, 1), (1, 0, 0), (1, P - 1, 0), (0, 1, P - 1)]  # functionals vanishing on the planes of ABD, BCE, CDF, AEF
    best = []
    for B in itertools.combinations(normals, 3):
        W = recoord(V, [list(b) for b in B]); S = {k: sup(w) for k, w in zip(names, W)}; best.append(sum(nu([S[x] for x in L]) == 3 for L in LINES))
    print("2  bases made of three of the four plane normals: dependent triples that look independent:", best, flush=True)
    # prefix sums: s1 = x, s2 = x + y, s3 = x + y + z; a reading = s_j - s_i, an edge {i, j} of a graph on {0, 1, 2, 3}
    edges = dict(A=(0, 1), B=(1, 2), C=(2, 3), D=(0, 2), E=(1, 3), F=(0, 3)); bad = 0
    for k in range(1, 7):
        for X in itertools.combinations(names, k):
            pts = set(v for e in X for v in edges[e]); parent = {p: p for p in pts}
            def root(p):
                while parent[p] != p: p = parent[p]
                return p
            for e in X: a, b = map(root, edges[e]); parent[a] = b
            graph_rank = len(pts) - len({root(p) for p in pts}); bad += graph_rank != rank([R6[e] for e in X])
    print("2  random bases:", nb, "| fewest dependent triples that look independent:", hidden_min, "| bases showing every dependency:", transp,
          "| prefix-sum view: sets whose rank differs from the graph rule:", bad, "of 63", flush=True)

def patterns(V, m):
    """all ways to give each vector a support in m coordinates such that rank = matching number for every set; backtracking"""
    n = len(V); found = []; subs = [frozenset(s) for k in range(1, m + 1) for s in itertools.combinations(range(m), k)]
    sets_by_last = {i: [X for k in range(1, n + 1) for X in itertools.combinations(range(n), k) if X[-1] == i] for i in range(n)}
    rk = {X: rank([V[i] for i in X]) for i in range(n) for X in sets_by_last[i]}
    def go(i, S):
        if i == n: found.append(tuple(S)); return len(found) < 3
        for s in subs:
            if i == 0 and s != frozenset(range(len(s))): continue  # coordinates may be renamed: the first support is {0, ..., k-1}
            S.append(sorted(s)); ok = all(nu([S[j] for j in X]) == rk[X] for X in sets_by_last[i])
            if ok and not go(i + 1, S): S.pop(); return False
            S.pop()
        return True
    go(0, []); return found
def part3():
    V = list(R6.values())
    two_lines = [(0, 0, 1), (0, 1, 2), (0, 1, 3), (1, 0, 5), (1, 0, 7), (2, 3, 11)]
    for m in (3, 4, 5):
        print("3  m =", m, "| support patterns with Astra's dependencies:", len(patterns(V, m)), "| control (two lines through a point):",
              "found" if patterns(two_lines, m) else "none", "| control's dependencies:", len(circuits(two_lines)), "circuits", flush=True)

def nine(r, concurrent):
    if not concurrent:
        lines = [lambda t: (0, 1, t), lambda t: (1, 0, t), lambda t: (1, t, 0)]  # x = 0, y = 0, z = 0: pairwise meeting off the points
    else:
        O = (1, 2, 3); D = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        lines = [lambda t, d=d: tuple((o + t * x) % P for o, x in zip(O, d)) for d in D]
    return [list(L(r.randrange(2, P))) for L in lines for _ in range(3)]
def part4(r, nb):
    while True:
        V1, V2 = nine(r, False), nine(r, True); allsets = [X for k in range(1, 10) for X in itertools.combinations(range(9), k)]
        m1 = {X: rank([V1[i] for i in X]) for X in allsets}; m2 = {X: rank([V2[i] for i in X]) for X in allsets}
        circ = [X for X in allsets if len(X) == 3 and m1[X] == 2]
        if m1 == m2 and sorted(circ) == [(0, 1, 2), (3, 4, 5), (6, 7, 8)]: break
    normals = []
    for j in range(3):
        a, b = V2[3 * j], V2[3 * j + 1]; normals.append([(a[1] * b[2] - a[2] * b[1]) % P, (a[2] * b[0] - a[0] * b[2]) % P, (a[0] * b[1] - a[1] * b[0]) % P])
    t1 = transparent(V1); t2_planes = rank(normals)
    t2 = sum(transparent(recoord(V2, rand_basis(r, 3))) for _ in range(nb)); t1r = sum(transparent(recoord(V1, rand_basis(r, 3))) for _ in range(nb))
    n1 = []
    for j in range(3):
        a, b = V1[3 * j], V1[3 * j + 1]; n1.append([(a[1] * b[2] - a[2] * b[1]) % P, (a[2] * b[0] - a[0] * b[2]) % P, (a[0] * b[1] - a[1] * b[0]) % P])
    print("4  same rank for all 511 sets in both drawings:", m1 == m2, "| lines meeting in pairs: shows every dependency in its own basis:", t1,
          "in the basis of its line planes:", transparent(recoord(V1, n1)), "in random bases:", t1r, "of", nb,
          "| all three through one point: rank of the three line normals:", t2_planes, "(3 would be needed), random bases showing every dependency:", t2, "of", nb, flush=True)

def part5(mmax):
    e = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]; q = (1, 1, 1)
    for m in range(1, mmax + 1):
        seen = {}; prices = set(); base_ok = True; counts = {}
        for bs in itertools.product((0, 1), repeat=m):
            Rd = e + [(2, b, 0) for b in bs]; price = None; opt = []
            for k in range(1, 4):
                for S in itertools.combinations(range(len(Rd)), k):
                    if rank([Rd[i] for i in S] + [q]) == rank([Rd[i] for i in S]): opt.append(S)
                if opt: price = k; break
            prices.add(price); base_ok &= (0, 1, 2) in opt; seen[bs] = frozenset(opt); counts.setdefault(sum(bs), set()).add(len(opt))
        print("5  m =", m, "| prices:", prices, "| {e1, e2, e3} cheapest in every case:", base_ok, "| distinct sets of cheapest plans:",
              len(set(seen.values())), "of", 2 ** m, "| number of cheapest plans by how many b_k = 1:", {k: sorted(v) for k, v in sorted(counts.items())}, flush=True)

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1; r = random.Random(seed)
    part1(r, 100); part2(r, 2000); part4(r, 300)
    if seed == 1: part3(); part5(4)
