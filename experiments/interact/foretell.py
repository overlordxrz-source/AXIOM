"""foretell.py SEED: what appearance foretells, and what only coincidences hide (FORETELL.md). Exact, modulo P = 2^31 - 1, and exact fractions.
1 Theorem 19: in worlds with random weights, the rank of every set of vectors equals its matching number in the support graph;
  control: worlds with one planted coincidence (a vector made a combination of two others, or a proportional pair).
2 Theorem 19: prices f(A | K) for every group A of questions and set K of facts, computed from appearance alone (matching) and
  by linear algebra; random worlds and bundle worlds that hide savings from every pair (INTERACTING_QUESTIONS, Theorem 1).
3 Theorem 22: k bundles of cost n plus two readings t, t' on all questions and two private unknowns. Generic: no saving anywhere.
  Coincidence (the private parts of t and t' proportional): every proper subgroup unchanged, the whole group saves n - 2.
4 Theorem 21: a law that forces coincidences: broom places with r_i = (1, a_i), s_i = (a_i, a_i^2): appearance foretells live
  places, the law (one random member) foretells dead ones; checked on other members.
5 Astra's 3x3 pair example (relation.md): worth of one label and of both, for checking prices r, over cell distributions."""
import itertools, random, sys
from fractions import Fraction as Fr
from realize import P, rank_basis

def rank(vs): return len(rank_basis([list(v) for v in vs])) if vs else 0
def nu(sups):
    """maximum matching of the vectors (given by their supports) into distinct unknowns"""
    match = {}
    def aug(i, seen):
        for u in sups[i]:
            if u in seen: continue
            seen.add(u)
            if u not in match or aug(match[u], seen): match[u] = i; return True
        return False
    return sum(aug(i, set()) for i in range(len(sups)))
sup = lambda v: [i for i, x in enumerate(v) if x]
def vec(r, N, S):
    v = [0] * N
    for u in S: v[u] = r.randrange(1, P)
    return v

def part1(r, n):
    c = dict(worlds=0, sets=0, mismatch=0, planted=0, planted_with_mismatch=0)
    for t in range(2 * n):
        N = r.randint(4, 7); m = r.randint(5, 9)
        V = [vec(r, N, r.sample(range(N), r.randint(1, 3))) for _ in range(m)]
        plant = t >= n
        if plant:
            i, j, k = r.sample(range(m), 3)
            if r.random() < .5: a, b = r.randrange(1, P), r.randrange(1, P); V[k] = [(a * x + b * y) % P for x, y in zip(V[i], V[j])]
            else: a = r.randrange(1, P); V[k] = [a * x % P for x in V[i]]
        S = [sup(v) for v in V]; bad = 0
        for mask in range(1, 1 << m):
            X = [V[i] for i in range(m) if mask >> i & 1]; Y = [S[i] for i in range(m) if mask >> i & 1]
            bad += rank(X) != nu(Y)
            if not plant: c["sets"] += 1
        if plant: c["planted"] += 1; c["planted_with_mismatch"] += bad > 0
        else: c["worlds"] += 1; c["mismatch"] += bad
    print("1 ", c, flush=True)

def prices(R, Q, K, how):
    """f(A | K') for every nonempty A of questions and K' of facts; how = 'linear' or 'appearance'"""
    out = {}
    for a in range(1, 1 << len(Q)):
        for k in range(1 << len(K)):
            A = [Q[i] for i in range(len(Q)) if a >> i & 1]; KK = [K[i] for i in range(len(K)) if k >> i & 1]; best = None
            for size in range(len(R) + 1):
                for S in itertools.combinations(R, size):
                    base = list(S) + KK
                    if how == 'linear': ok = rank(base + A) == rank(base)
                    else: ok = nu([sup(v) for v in base + A]) == nu([sup(v) for v in base])
                    if ok: best = size; break
                if best is not None: break
            out[(a, k)] = best
    return out
def bundle_world(r, table, k):
    """INTERACTING_QUESTIONS, Theorem 1: for every group A a bundle of table[A] readings mixing A's questions with private unknowns"""
    groups = [a for a in range(1, 1 << k)]; N = k + sum(table[a] - bin(a).count("1") for a in groups); at = k; R = []
    for a in groups:
        priv = list(range(at, at + table[a] - bin(a).count("1"))); at += len(priv)
        for _ in range(table[a]): R.append(vec(r, N, [i for i in range(k) if a >> i & 1] + priv))
    Q = [[1 if j == i else 0 for j in range(N)] for i in range(k)]
    return R, Q
def part2(r, n):
    c = dict(random_worlds=0, prices=0, differ=0, bundle_worlds=0, bundle_prices=0, bundle_differ=0, pair_hidden_tables=0)
    for _ in range(n):
        N = r.randint(4, 6); R = [vec(r, N, r.sample(range(N), r.randint(1, 3))) for _ in range(r.randint(4, 7))]
        Q = [vec(r, N, r.sample(range(N), r.randint(1, 2))) for _ in range(2)]; K = [vec(r, N, r.sample(range(N), 1)) for _ in range(2)]
        a, b = prices(R, Q, K, 'linear'), prices(R, Q, K, 'appearance'); c["random_worlds"] += 1; c["prices"] += len(a); c["differ"] += sum(a[x] != b[x] for x in a)
    for table in ({1: 2, 2: 2, 4: 2, 3: 4, 5: 4, 6: 4, 7: 5}, {1: 2, 2: 2, 4: 2, 3: 3, 5: 4, 6: 4, 7: 4}):
        for _ in range(2):
            R, Q = bundle_world(r, table, 3); a, b = prices(R, Q, [], 'linear'), prices(R, Q, [], 'appearance')
            c["bundle_worlds"] += 1; c["bundle_prices"] += len(a); c["bundle_differ"] += sum(a[x] != b[x] for x in a)
            if all(a[(g, 0)] == table[g] for g in table): c["pair_hidden_tables"] += table == {1: 2, 2: 2, 4: 2, 3: 4, 5: 4, 6: 4, 7: 5}
    print("2 ", c, flush=True)

def collective(r, k, n, coincide):
    """questions e_0..e_k-1; bundle i: n readings on {e_i} and n-1 private unknowns; t, t' on all e's and two private unknowns u, v"""
    N = k + k * (n - 1) + 2; u, v = N - 2, N - 1; R = []
    for i in range(k):
        priv = list(range(k + i * (n - 1), k + (i + 1) * (n - 1)))
        for _ in range(n): R.append(vec(r, N, [i] + priv))
    t = vec(r, N, list(range(k)) + [u, v]); t2 = vec(r, N, list(range(k)) + [u, v])
    if coincide: lam = r.randrange(1, P); t2[u], t2[v] = t[u] * lam % P, t[v] * lam % P
    R += [t, t2]; Q = [[1 if j == i else 0 for j in range(N)] for i in range(k)]
    return R, Q
def group_price(R, Q, A, how):
    """cheapest plan for the group A, by trying sizes; bundles make this quick enough for small k, n"""
    tgt = [Q[i] for i in A]
    for size in range(len(R) + 1):
        for S in itertools.combinations(range(len(R)), size):
            base = [R[i] for i in S]
            ok = rank(base + tgt) == rank(base) if how == 'linear' else nu([sup(x) for x in base + tgt]) == nu([sup(x) for x in base])
            if ok: return size
def part3(r):
    for k, n in ((3, 3), (3, 4)):
        for coincide in (False, True):
            R, Q = collective(r, k, n, coincide); rows = []
            for size in range(1, k + 1):
                for A in itertools.combinations(range(k), size):
                    rows.append((A, group_price(R, Q, A, 'linear'), group_price(R, Q, A, 'appearance')))
            print("3  k =", k, "n =", n, "coincidence" if coincide else "generic", "| group: (true price, foretold from appearance):",
                  "; ".join(f"{''.join(map(str, A))}: ({a}, {b})" for A, a, b in rows), flush=True)

def part4(r, L, members):
    """broom places by a law: r_i = a_i x0 + a_i^2 y_i? no: r_i = x0 + a_i y_i, s_i = a_i x0 + a_i^2 y_i (dead by law); one place breaks the law"""
    def member(break_at):
        rows = []; N = 1 + L
        for i in range(L):
            a = r.randrange(2, P); x = [0] * N; x[0] = 1; x[1 + i] = a; y = [0] * N; y[0] = a; y[1 + i] = a * a % P
            if i == break_at: y[1 + i] = (y[1 + i] + 1) % P
            rows += [x, y]
        return rows
    q = [1] + [0] * L
    def pairs_answering(rows): return [i for i in range(L) if rank([rows[2 * i], rows[2 * i + 1], q]) == rank([rows[2 * i], rows[2 * i + 1]])]
    law = member(None); foretold_by_law = pairs_answering(law)
    foretold_by_appearance = [i for i in range(L) if nu([sup(law[2 * i]), sup(law[2 * i + 1]), sup(q)]) == nu([sup(law[2 * i]), sup(law[2 * i + 1])])]
    agree = sum(pairs_answering(member(None)) == foretold_by_law for _ in range(members))
    broken = member(3); print("4  law: places answering x0 foretold by appearance", foretold_by_appearance, "| by one member of the law", foretold_by_law,
                              "| other members agreeing with the law", agree, "of", members, "| a member breaking the law at place 3:", pairs_answering(broken), flush=True)

def part5():
    """cells (i, j), 1/9 each; type A (A cheaper by 6), B, or ? (gap d in [-12, 12], any distribution per cell). Excess over the cheaper method."""
    RULE = ((0, 1, 2), (2, 0, 1), (1, 2, 0)); opts = [Fr(-12), Fr(-6), Fr(0), Fr(6), Fr(12), None]  # None: +12 or -12, equally
    def exc(act, t, d, rr):
        if act == 2: return rr
        if t == 0: return Fr(0) if act == 0 else Fr(6)
        if t == 1: return Fr(6) if act == 0 else Fr(0)
        if d is None: return Fr(6)
        return max(d, 0) if act == 0 else max(-d, 0)
    print("5  r | largest worth of one label (row or column) over cell distributions | worst saving of both labels after paying 1 | Astra's G(r)")
    for rr in (Fr(1), Fr(3, 2), Fr(7, 4), Fr(2), Fr(9, 4), Fr(5, 2), Fr(3), Fr(4)):
        best_single = Fr(-1); worst_pair = None
        qcells = [(i, j) for i in range(3) for j in range(3) if RULE[i][j] == 2]
        for ds in itertools.product(opts, repeat=3):
            D = dict(zip(qcells, ds)); cell = lambda i, j, act: exc(act, RULE[i][j], D.get((i, j)), rr)
            none = min(sum(cell(i, j, a) for i in range(3) for j in range(3)) / 9 for a in range(3))
            for axis in (0, 1):
                one = sum(min(sum(cell(*((x, y) if axis == 0 else (y, x)), a) for y in range(3)) for a in range(3)) for x in range(3)) / 9
                best_single = max(best_single, none - one)
            # the buyer commits before seeing the distribution: check when unsure if r <= 6, else a fair coin
            buyer = 1 + sum((rr if rr <= 6 else (cell(i, j, 0) + cell(i, j, 1)) / 2) if RULE[i][j] == 2 else 0 for i in range(3) for j in range(3)) / 9
            s = none - buyer; worst_pair = s if worst_pair is None else min(worst_pair, s)
        G = min(Fr(2), rr) - min(Fr(6), rr) / 3 - 1
        print("  ", rr, best_single, worst_pair, G, flush=True)

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1; r = random.Random(seed)
    part1(r, 60); part2(r, 40); part3(r); part4(r, 8, 20)
    if seed == 1: part5()
