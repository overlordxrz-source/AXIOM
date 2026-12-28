"""detour.py: the price of insisting on an individually optimal first answer (DETOUR.md). Exact, tiny cases; computing is free.
A = D(F), B = D(G), C = D(F, G); E_F = fewest inspections for both when F must be settled within A inspections on every branch.
1 Linear worlds (entries are numbers, the promise is linear equations): there determinacy depends only on WHICH entries were read,
  so a decision tree is no better than a set: costs are smallest sets (proved in the note). Astra's two sums, r <= 3, all J; her
  sums with unequal list lengths; random linear worlds: is E_F - C <= min(A, B) - 1 ever broken?
2 Finite worlds by full minimax: Astra's switch and AND-OR examples; blocks of AND-OR (A = a, B = 2a); all 65,536 ordered pairs on
  3 free bits: E_F - C against the bounds A (if A < B) and B - 1 (if A >= B).
3 The gadget f = a, g = a AND phi on free bits: saving 1 exactly when phi is not identically 0; D(a AND phi) = 1 + D(phi).
4 Linear worlds, many questions: greedy (answer the questions one by one, each in a cheapest way given what is read), over every
  order and every choice among cheapest ways, against the bound greedy <= C + sum over all but the last of (a_i) - rank of their
  answers; the world of INTERACTING_QUESTIONS point 4 rebuilt with Vandermonde weights (k = 3, r = 2) and random worlds."""
import itertools, random, sys
from fractions import Fraction
from functools import lru_cache
INF = 10 ** 9

def rank(rows):
    m = [[Fraction(x) for x in r] for r in rows]; rk = 0; cols = len(m[0]) if m else 0
    for c in range(cols):
        piv = next((i for i in range(rk, len(m)) if m[i][c] != 0), None)
        if piv is None: continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][c] != 0:
                f = m[i][c] / m[rk][c]; m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk

def linear(L, F, G, n):
    """L: promise rows (sum_j L[i][j] x_j = 0); F, G: questions. Returns A, B, C, E_F, E_G by smallest sets."""
    unit = lambda j: [1 if t == j else 0 for t in range(n)]
    det = {}
    for S in itertools.chain.from_iterable(itertools.combinations(range(n), k) for k in range(n + 1)):
        base = L + [unit(j) for j in S]; r0 = rank(base) if base else 0
        det[S] = (rank(base + [F]) == r0, rank(base + [G]) == r0)
    A = min(len(S) for S in det if det[S][0]); B = min(len(S) for S in det if det[S][1])
    C = min(len(S) for S in det if det[S][0] and det[S][1])
    def E(which, own):
        best = INF
        for S in det:
            if len(S) == own and det[S][which]:
                for T in det:
                    if set(S) <= set(T) and det[T][1 - which]: best = min(best, len(T))
        return best
    return A, B, C, E(0, A), E(1, B)

def sums(a, b, J):
    """p (a entries), q (b entries), z (J entries); sum p = sum z, sum q = sum i z_i; F = sum p, G = sum q."""
    n = a + b + J; L = [[1] * a + [0] * b + [-1] * J, [0] * a + [1] * b + [-(i + 1) for i in range(J)]]
    return linear(L, [1] * a + [0] * (b + J), [0] * a + [1] * b + [0] * J, n)

def part1(rng):
    print("== 1 linear worlds")
    for r in (2, 3):
        for J in range(r, 2 * r + 1):
            A, B, C, EF, EG = sums(r, r, J)
            want = (r, r, J, 2 * r if J > r else r, 2 * r if J > r else r)
            print("Astra sums r", r, "J", J, "A B C E_F E_G", (A, B, C, EF, EG), "her table", want, "same" if (A, B, C, EF, EG) == want else "DIFFERENT")
    for a, b, J in [(1, 2, 2), (1, 3, 3), (2, 3, 3), (2, 4, 4), (3, 2, 4), (3, 1, 4), (2, 3, 4)]:
        A, B, C, EF, EG = sums(a, b, J)
        print("unequal sums a b J", (a, b, J), "A B C", (A, B, C), "penalty F-first", EF - C, "G-first", EG - C, "bound min(A,B)-1", min(A, B) - 1)
    bad = tried = mx = 0; hit = {}
    for _ in range(300):
        n = rng.choice([5, 6]); L = [[rng.randint(-2, 2) for _ in range(n)] for _ in range(rng.choice([1, 2]))]
        F = [rng.randint(-2, 2) for _ in range(n)]; G = [rng.randint(-2, 2) for _ in range(n)]
        A, B, C, EF, EG = linear(L, F, G, n)
        if A == 0 or B == 0: continue
        tried += 1
        for P_, own in ((EF - C, A), (EG - C, B)):
            mx = max(mx, P_); hit[P_] = hit.get(P_, 0) + 1
            if P_ > min(A, B) - 1: bad += 1
    print("random linear worlds", tried, "penalties seen", dict(sorted(hit.items())), "above min(A,B)-1:", bad)

def solver(insts):
    n = len(insts[0])
    def splits(S):
        for e in range(n):
            vals = {}
            for i in S: vals.setdefault(insts[i][e], []).append(i)
            if len(vals) > 1: yield [frozenset(v) for v in vals.values()]
    @lru_cache(maxsize=None)
    def D(S, key):
        if all(len({t[i] for i in S}) == 1 for t in key): return 0
        return min(1 + max(D(P_, key) for P_ in parts) for parts in splits(S))
    def costs(f, g):
        full = frozenset(range(len(insts))); A, B = D(full, (f,)), D(full, (g,)); memo = {}; mj = {}
        def DJ(S):
            if S not in mj:
                mj[S] = 0 if len({f[i] for i in S}) == 1 and len({g[i] for i in S}) == 1 else min(1 + max(DJ(P_) for P_ in parts) for parts in splits(S))
            return mj[S]
        C = DJ(full)
        def E(S, t, x, y):
            k = (S, t, x)
            if k in memo: return memo[k]
            if len({x[i] for i in S}) == 1: v = D(S, (y,))
            elif t == 0: v = INF
            else: v = min((1 + max(E(P_, t - 1, x, y) for P_ in parts) for parts in splits(S)), default=INF)
            memo[k] = v; return v
        return A, B, C, E(full, A, f, g), E(full, B, g, f)
    return costs, D

def part2():
    print("== 2 finite worlds")
    cube3 = list(itertools.product((0, 1), repeat=3)); costs, _ = solver(cube3)
    sw = tuple(a if c else b for a, b, c in cube3); ga = tuple(a for a, b, c in cube3)
    print("Astra switch F=(c?a:b), G=a: A B C E_F E_G", costs(sw, ga), "(she: 2 1 3 3 3)")
    tied = [(b, c, b & c) for b, c in itertools.product((0, 1), repeat=2)]; costs_t, _ = solver(tied)
    print("Astra AND-OR F=d, G=b or c, d=b and c:", costs_t(tuple(d for b, c, d in tied), tuple(b | c for b, c, d in tied)), "(she: 1 2 2 3 2)")
    for a in (1, 2):
        insts = [sum(((b, c, b & c) for b, c in blk), ()) for blk in itertools.product(list(itertools.product((0, 1), repeat=2)), repeat=a)]
        cb, _ = solver(insts)
        F = tuple(tuple(x[3 * k + 2] for k in range(a)) for x in insts); G = tuple(tuple(x[3 * k] | x[3 * k + 1] for k in range(a)) for x in insts)
        A, B, C, EF, EG = cb(F, G); print("AND-OR blocks a", a, "A B C E_F", (A, B, C, EF), "penalty", EF - C, "= A" if EF - C == A else "")
    tabs = [tuple((t >> i) & 1 for i in range(8)) for t in range(256)]
    cnt = {}; viol = 0; eqA = []; nonconst = 0
    for f in tabs:
        for g in tabs:
            A, B, C, EF, EG = costs(f, g)
            if A == 0 or B == 0: continue
            nonconst += 1; P_ = EF - C; key = ("A<B" if A < B else "A>=B", P_); cnt[key] = cnt.get(key, 0) + 1
            if P_ > (A if A < B else B - 1): viol += 1
            if A < B and P_ == A and len(eqA) < 3: eqA.append((tabs.index(f), tabs.index(g), A, B, C, EF))
    cube4 = list(itertools.product((0, 1), repeat=4)); c4, _ = solver(cube4)
    f4 = (1, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0); g4 = (1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0)
    print("4 free bits, f", f4, "g", g4, "A B C E_F E_G", c4(f4, g4), "(found by a sampler of random shallow trees; penalty for g first)")
    print("3 free bits, ordered pairs of non-constant tasks", nonconst, "counts by (case, penalty)", dict(sorted(cnt.items())))
    print("  above the bound:", viol, "; pairs with A<B and penalty = A (first):", eqA)

def part3():
    print("== 3 the gadget f = a, g = a AND phi")
    for m in (2, 3):
        cube = list(itertools.product((0, 1), repeat=m + 1)); costs, D = solver(cube)
        sub = list(itertools.product((0, 1), repeat=m)); cs, Dm = solver(sub); full = frozenset(range(len(sub)))
        bad = 0; seen = {}
        for t in range(2 ** (2 ** m)):
            phi = [(t >> i) & 1 for i in range(2 ** m)]; ph = {x: phi[i] for i, x in enumerate(sub)}
            f = tuple(x[0] for x in cube); g = tuple(x[0] & ph[x[1:]] for x in cube)
            A, B, C, _, _ = costs(f, g); saving = A + B - C; dphi = Dm(full, (tuple(phi),))
            ok = (saving == (1 if any(phi) else 0)) and (B == (1 + dphi if any(phi) else 0))
            bad += not ok; seen[saving] = seen.get(saving, 0) + 1
        print("m", m, "phi tried", 2 ** (2 ** m), "savings seen", seen, "mismatches with 'saving 1 iff phi not 0, D(g) = 1 + D(phi)':", bad)

def greedy_linear(L, Qs, n):
    """all (order, choice) runs of greedy; returns list of (paid per question, total, C, ranks)"""
    unit = lambda j: [1 if t == j else 0 for t in range(n)]
    @lru_cache(maxsize=None)
    def det(S, qi):
        base = L + [unit(j) for j in S]; r0 = rank(base) if base else 0
        return rank(base + [Qs[qi]]) == r0
    subsets = [S for k in range(n + 1) for S in itertools.combinations(range(n), k)]
    C = min(len(S) for S in subsets if all(det(S, i) for i in range(len(Qs))))
    runs = []
    def go(R, left, paid):
        if not left: runs.append(tuple(paid)); return
        for qi in left:
            rest = [j for j in range(n) if j not in R]
            for k in range(len(rest) + 1):
                ext = [T for T in itertools.combinations(rest, k) if det(tuple(sorted(R + T)), qi)]
                if ext: break
            for T in ext: go(tuple(sorted(R + T)), [x for x in left if x != qi], paid + [(qi, k)])
    go((), list(range(len(Qs))), [])
    return runs, C, det

def part4(rng):
    print("== 4 linear worlds, greedy over many questions")
    r, k = 2, 3; J = r + k - 1; n = k * r + J
    L = [[1 if j // r == i else 0 for j in range(k * r)] + [-(t + 1) ** i for t in range(J)] for i in range(k)]
    Qs = [[1 if j // r == i else 0 for j in range(k * r)] + [0] * J for i in range(k)]
    runs, C, _ = greedy_linear(L, Qs, n); tot = sorted({sum(c for _, c in run) for run in runs})
    print("point-4 world k", k, "r", r, ": joint C", C, "(want r+k-1 =", r + k - 1, ") greedy totals over", len(runs), "runs", tot, "(want k*r =", k * r, ")")
    bad = worlds = pos = 0
    for _ in range(60):
        n = 6; L = [[rng.randint(-1, 1) for _ in range(n)] for _ in range(rng.choice([1, 2]))]
        Qs = [[rng.randint(-1, 1) for _ in range(n)] for _ in range(3)]
        if any(rank(L + [q]) == rank(L) for q in Qs): continue
        runs, C, _ = greedy_linear(L, Qs, n); worlds += 1
        for run in runs:
            total = sum(c for _, c in run); first = [Qs[qi] for qi, _ in run[:-1]]
            rk = rank(L + first) - rank(L); bound = C + sum(c for _, c in run[:-1]) - rk
            bad += total > bound; pos += total > C
    print("random linear worlds with 3 questions", worlds, "; greedy runs above C:", pos, "; above the bound:", bad)

def part5():
    print("== 5 the reviewer's gadget: a description w of N bits decides whether d = b AND c holds; F = d, G = b OR c")
    tied = [(b, c, b & c) for b, c in itertools.product((0, 1), repeat=2)]; free = list(itertools.product((0, 1), repeat=3))
    for name, insts in (("w not 0 (tied)", tied), ("w = 0 (free)", free)):
        costs, _ = solver(insts); A, B, C, EF, EG = costs(tuple(x[2] for x in insts), tuple(x[0] | x[1] for x in insts))
        print(name, "A B C E_F E_G", (A, B, C, EF, EG))
    # a solver that has not settled whether w is 0 must be right on the union of both families
    costs, _ = solver(free); print("not knowing w (must be right on both):", costs(tuple(x[2] for x in free), tuple(x[0] | x[1] for x in free))[2])

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    if len(sys.argv) > 2 and sys.argv[2] == "5": part5()
    else: part1(rng); part2(); part3(); part4(rng)
