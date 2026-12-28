"""shared_work.py SEED: how much inspection work two or more questions share (SHARED_WORK.md). Exact; decision trees by full minimax.
D(task) = fewest inspections, worst case, of a solver that is always right; an inspection reveals one hidden entry; computing is free.
1 Astra's shared family: readings R_i = i x + y + d_i z, d_i in {1, i + 1}, question x: the pairs that answer x (exact, mod P), then
  choose / count / both / list for every promise K (allowed numbers of good readings), L = 3 .. 7, against her formulas.
2 Astra's separate family, abstractly (h in 1..m, c in {0,1}^n): choose, count, both, list for m <= 5, n <= 4.
3 Boolean tasks on 3 free bits: all 65,536 pairs: D(f, g) against D(f), D(g); which variables each reads; triples (sample) for
  D(f,g,h) + D(g) <= D(f,g) + D(g,h). 4 bits: random pairs.
4 Groups: k blocks of n bits with all blocks adding up to zero (bitwise): every k - 1 of the tasks 'read block i' cost the sum, all k
  save a whole block; control: blocks free. The promise x <= y: two one-bit tasks that do not share, though the promise ties them."""
import itertools, random, sys
from functools import lru_cache
from realize import P, rank_basis

def depth(insts, resolved):
    """insts: list of tuples of entry values; resolved(S) True if the task's answer is settled on the set S of instance indices"""
    n = len(insts[0])
    @lru_cache(maxsize=None)
    def D(S):
        if resolved(S): return 0
        best = None
        for e in range(n):
            vals = {}
            for i in S: vals.setdefault(insts[i][e], []).append(i)
            if len(vals) < 2: continue
            worst = max(D(frozenset(v)) for v in vals.values())
            if best is None or 1 + worst < best: best = 1 + worst
            if best == 1: break
        return best
    return D(frozenset(range(len(insts))))
def same(fn):
    return lambda S: len({fn(i) for i in S}) == 1
def common(sets):
    return lambda S: bool(frozenset.intersection(*[sets[i] for i in S]))

def part1():
    rank = lambda vs: len(rank_basis([list(v) for v in vs]))
    bad_alg = 0
    for L in range(3, 7):
        for ds in itertools.product((0, 1), repeat=L):
            R = [(i + 1, 1, 1 if g else i + 2) for i, g in enumerate(ds)]; x = (1, 0, 0)
            for i, j in itertools.combinations(range(L), 2):
                ans = rank([R[i], R[j], x]) == rank([R[i], R[j]]); bad_alg += ans != (ds[i] == 1 and ds[j] == 1)
            bad_alg += sum(rank([R[i], x]) == rank([R[i]]) for i in range(L))
    print("1  pairs answer x exactly when both readings are good, L = 3..6, all patterns: exceptions", bad_alg, flush=True)
    mism = 0; total = 0
    for L in range(3, 8):
        for r_ in range(1, L):
            for K in itertools.combinations(range(2, L + 1), r_):
                insts = [g for g in itertools.product((0, 1), repeat=L) if sum(g) in K]
                good = [frozenset(i for i in range(L) if g[i]) for g in insts]
                pairs = [frozenset(frozenset(p) for p in itertools.combinations(sorted(G), 2)) for G in good]
                ch = depth(insts, common(pairs)); co = depth(insts, same(lambda i: len(pairs[i])))
                bo = depth(insts, lambda S: common(pairs)(S) and same(lambda i: len(pairs[i]))(S)); li = depth(insts, same(lambda i: pairs[i]))
                a = min(K); g = min((b - c for b, c in zip(K[1:], K)), default=None)
                if a == L: f = (0, 0, 0, 0)
                else:
                    fc = L - a + 1; fn = 0 if len(K) == 1 else L - g + 1
                    fl = L if any(b - c == 1 for b, c in zip(K[1:], K)) else L - 1
                    f = (fc, fn, max(fc, fn), fl)
                got = (ch, co, bo, li); total += 1
                mism += got != f
                if got != f and mism <= 5: print("   mismatch L =", L, "K =", K, "brute", got, "formula", f)
    print("1  promises tested:", total, "| brute force differs from Astra's formulas in", mism, flush=True)

def part2():
    rows = []
    for m in range(2, 6):
        for n in range(1, 5):
            insts = [(h,) + c for h in range(m) for c in itertools.product((0, 1), repeat=n)]
            # entries: a_i = [h == i] for i < m (one entry per P row), then the n bits; recode instances as entry tuples
            E = [tuple(int(t[0] == i) for i in range(m)) + t[1:] for t in insts]
            ch = depth(E, same(lambda i: insts[i][0])); co = depth(E, same(lambda i: insts[i][1:].count(0)))
            bo = depth(E, lambda S: same(lambda i: insts[i][0])(S) and same(lambda i: insts[i][1:].count(0))(S)); li = depth(E, same(lambda i: insts[i]))
            rows.append((m, n, ch, co, bo, li, (m - 1, n, m - 1 + n, m - 1 + n)))
    bad = sum((ch, co, bo, li) != f for m, n, ch, co, bo, li, f in rows)
    print("2  separate family, m = 2..5, n = 1..4:", len(rows), "cases | differ from (m-1, n, m-1+n, m-1+n):", bad, flush=True)

def part3(r):
    pts = list(itertools.product((0, 1), repeat=3)); fs = list(range(256)); val = lambda f, i: f >> i & 1
    Dm = {}
    def Dof(fns):
        key = tuple(fns)
        if key not in Dm: Dm[key] = depth(pts, same(lambda i: tuple(val(f, i) for f in fns)))
        return Dm[key]
    rel = {f: frozenset(v for v in range(3) if any(val(f, i) != val(f, i ^ (1 << (2 - v))) for i in range(8))) for f in fs}
    c = dict(pairs=0, disjoint=0, disjoint_not_sum=0, shared=0, shared_sum=0)
    groups = {}; example = None
    for f in fs:
        for g in fs:
            j = Dof([f, g]); s = Dof([f]) + Dof([g]); c["pairs"] += 1
            if not (rel[f] & rel[g]): c["disjoint"] += 1; c["disjoint_not_sum"] += j != s
            else:
                c["shared"] += 1
                if j == s: c["shared_sum"] += 1; example = example or (f, g, Dof([f]), Dof([g]), j)
            groups.setdefault((Dof([f]), Dof([g]), rel[f], rel[g]), set()).add(j)
    varied = sum(len(v) > 1 for v in groups.values())
    print("3  3 bits:", c, "| first shared pair with no saving (truth tables, D(f), D(g), D(f,g)):", example,
          "| classes with the same costs and the same variables read whose joint cost still varies:", varied, "of", len(groups), flush=True)
    viol = 0; first = None
    for _ in range(40000):
        f, g, h = r.choice(fs), r.choice(fs), r.choice(fs)
        if Dof([f, g, h]) + Dof([g]) > Dof([f, g]) + Dof([g, h]):
            viol += 1; first = first or (f, g, h, Dof([f, g, h]), Dof([g]), Dof([f, g]), Dof([g, h]))
    print("3  triples sampled 40000: D(f,g,h) + D(g) > D(f,g) + D(g,h) in", viol, "| first:", first, flush=True)
    nonconst = [f for f in fs if Dof([f]) > 0]
    add = {f: set() for f in nonconst}
    for f in nonconst:
        for g in nonconst:
            if f < g and Dof([f, g]) == Dof([f]) + Dof([g]): add[f].add(g); add[g].add(f)
    tri = hidden = 0; hid_ex = None
    for f in nonconst:
        for g in add[f]:
            if g <= f: continue
            for h in add[f] & add[g]:
                if h <= g: continue
                tri += 1
                if Dof([f, g, h]) < Dof([f]) + Dof([g]) + Dof([h]): hidden += 1; hid_ex = hid_ex or (f, g, h)
    print("3  3 free bits, non-constant triples whose every pair costs the sum:", tri, "| of them the three together save:", hidden, "| first:", hid_ex, flush=True)
    pts4 = list(itertools.product((0, 1), repeat=4)); shared4 = nosave4 = 0
    for _ in range(3000):
        f, g = r.randrange(1 << 16), r.randrange(1 << 16)
        rf = {v for v in range(4) if any((f >> i & 1) != (f >> (i ^ (1 << (3 - v))) & 1) for i in range(16))}
        rg = {v for v in range(4) if any((g >> i & 1) != (g >> (i ^ (1 << (3 - v))) & 1) for i in range(16))}
        if rf & rg:
            shared4 += 1; d = lambda fns: depth(pts4, same(lambda i: tuple(fn >> i & 1 for fn in fns)))
            nosave4 += d([f, g]) == d([f]) + d([g])
    print("3  4 bits, random pairs sharing a variable:", shared4, "| with no saving:", nosave4, flush=True)

def part4():
    for k, n in ((3, 1), (3, 2), (4, 1), (3, 3)):
        for tied in (True, False):
            insts = [t for t in itertools.product((0, 1), repeat=k * n)
                     if not tied or all(sum(t[b * n + j] for b in range(k)) % 2 == 0 for j in range(n))]
            res = {}
            for size in range(1, k + 1):
                for G in itertools.combinations(range(k), size):
                    res[G] = depth(insts, same(lambda i, G=G: tuple(insts[i][b * n:(b + 1) * n] for b in G)))
            sums_ok = all(res[G] == sum(res[(b,)] for b in G) for G in res if len(G) < k)
            print("4  k =", k, "n =", n, "tied" if tied else "free", "| single:", res[(0,)], "| every smaller group costs the sum:", sums_ok,
                  "| all k:", res[tuple(range(k))], "against the sum", k * res[(0,)], flush=True)
    insts = [(0, 0), (0, 1), (1, 1)]
    print("4  promise x <= y: D(x) =", depth(insts, same(lambda i: insts[i][0])), "D(y) =", depth(insts, same(lambda i: insts[i][1])),
          "D(x, y) =", depth(insts, same(lambda i: insts[i])), flush=True)

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1; r = random.Random(seed)
    if seed == 1: part1(); part2(); part4()
    part3(r)
