"""EXPLORATORY (reviewer). Where does "one best representation for every strict price" stop? For each dropped assumption: do the best sets under different strict prices still share a member?
'same' = identical best sets; 'overlap' = differ but share a representation good for all; 'CLASH' = no representation is best for all prices."""
import itertools, math, random, sys, numpy as np
from collections import Counter
from brute import cubes, turns, solve
rng = random.Random(11)
P = {"d": lambda d: d, "d^2": lambda d: d * d, "3^d": lambda d: 3 ** d, "50^d": lambda d: 50.0 ** d, "sqrt": math.sqrt, "1-10^-d": lambda d: 1 - 10.0 ** -d, "late": lambda d: d + 1000 * (d > 2)}
def general(ans, wt, n, phi, cost):                          # ans, wt: arrays (cases, 2^n); cost(state) = what the asked things cost
    val = {}
    for s in cubes(n):
        c = [w for w in range(1 << n) if all(x is None or w >> i & 1 == x for i, x in enumerate(s))]; a = ans[:, c]; const = (a == a[:, :1]).all(1); leaf = phi(cost(s)) * wt[:, c].sum(1); best = None
        for i in range(n):
            if s[i] is None: r = val[s[:i] + (0,) + s[i + 1:]] + val[s[:i] + (1,) + s[i + 1:]]; best = r if best is None else np.minimum(best, r)
        val[s] = leaf.astype(float) if best is None else np.where(const, leaf, best)
    return val[(None,) * n]
def verdict(sets):
    both = np.logical_and.reduce(sets); return "same" if all((x == sets[0]).all() for x in sets) else "overlap" if both.any() else "CLASH"
near = lambda c: c <= c.min() + 1e-9 * (1 + abs(c.min()))
depth = lambda s: sum(x is not None for x in s)
if __name__ == "__main__":
    perms = np.array(list(itertools.permutations(range(8))))
    for label, ws in (("positive weights", lambda: [rng.choice([1, 2, 3, 7, 20, 100]) for _ in range(8)]), ("some weights 0", lambda: [rng.choice([0, 0, 1, 5, 30]) for _ in range(8)])):
        C = Counter()
        for _ in range(24):
            w = np.array(ws()); f = np.array([int(i < rng.randint(1, 7)) for i in range(8)]); C[verdict([near(general(f[perms], w[perms], 3, p, depth)) for p in P.values()])] += 1
        print("unequal worlds, every renaming, n=3,", label, dict(C), flush=True)
    C = Counter()
    for _ in range(12):
        w = np.array([rng.choice([1, 2, 3, 7, 20]) for _ in range(8)]); f = np.array([int(i < rng.randint(1, 7)) for i in range(8)]); c = [rng.choice([1, 2, 3, 5]) for _ in range(3)]
        C[verdict([near(general(f[perms], w[perms], 3, p, lambda s: sum(c[i] for i in range(3) if s[i] is not None))) for p in P.values()])] += 1
    print("unequal worlds AND unequal things, every renaming, n=3", dict(C), flush=True)
    for n in (3, 4):
        N = 1 << n; A = (np.arange(1 << N)[:, None] >> np.arange(N) & 1).astype(np.int8); m = A.sum(1); one = np.ones_like(A, dtype=np.int64)
        for kind in ("things unequal", "yes and no unequal"):
            C = Counter(); show = []
            for _ in range(8 if n == 3 else 2):
                c = [(rng.choice([1, 2, 3, 5]),) * 2 if kind == "things unequal" else (rng.choice([1, 2, 5]), rng.choice([1, 2, 5])) for _ in range(n)]
                R = [general(A, one, n, p, lambda s: sum(c[i][x] for i, x in enumerate(s) if x is not None)) for p in P.values()]
                for k in range(1, N):
                    v = verdict([near(r[m == k]) for r in R]); C[v] += 1
                    if v == "CLASH" and not show: show = [c, k]
            print(f"{kind}, equal worlds, every renaming, n={n}", dict(C), "first clash (prices, yes worlds):", show, flush=True)
    A3 = np.array(list(itertools.product(range(3), repeat=8)), dtype=np.int8); R = [general(A3, np.ones_like(A3, dtype=np.int64), 3, p, depth) for p in P.values()]; C, ideas = Counter(), {}
    tt = turns(3)
    for cnt in {tuple(np.bincount(a, minlength=3)) for a in A3}:
        if min(cnt) and cnt[0] >= cnt[1] >= cnt[2]:
            M = np.all([(A3 == k).sum(1) == cnt[k] for k in range(3)], 0); s = [near(r[M]) for r in R]; C[verdict(s)] += 1; B = A3[M][s[0]]; ideas[tuple(map(int, cnt))] = len({min(tuple(int(b[p[w]]) for w in range(8)) for p in tt) for b in B})
    print("THREE answers, every renaming, n=3", dict(C), "best ideas by counts:", ideas, flush=True)
    # xor views only
    for n in (2, 3, 4):
        N = 1 << n; T = np.arange(1 << N, dtype=np.int64); act = lambda t, g: sum((t >> g[w] & 1) << w for w in range(N)); lab = T.copy()
        gens = [[w ^ ((w >> i & 1) << j) for w in range(N)] for i in range(n) for j in range(n) if i != j] + [[w ^ 1 << i for w in range(N)] for i in range(n)]
        while True:
            new = lab
            for g in gens: new = np.minimum(new, new[act(T, g)])
            if (new == lab).all(): break
            lab = new
        canon = T.copy()
        for p in turns(n): canon = np.minimum(canon, act(T, p))
        R = {k: solve(T, n, p) for k, p in P.items()}; R["worst"] = solve(T, n, None, True); C = Counter(); lines = []
        for o in sorted(set(lab.tolist())):
            M = lab == o; s = {k: near(r[M]) for k, r in R.items()}; v = verdict([s[k] for k in P]); C[v] += 1; lines.append((o.bit_count(), v, {k: len(set(canon[M][x].tolist())) for k, x in s.items()}, verdict(list(s.values()))))
        print(f"XOR VIEWS only, n={n}: kinds of question", len(lines), dict(C)); [print("   yes", *l) for l in lines if n > 2]
