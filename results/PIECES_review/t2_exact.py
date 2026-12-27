"""Theorem 2 on tiny worlds by EXHAUSTIVE best play (subset DP), not the author's tree.
Model A: solver knows the whole rooted labelled graph (= every link), a step starts at a place already reached from the start, goal seen only when it is the result of a step.
Compares optimum with (g+1)/2, with author's tree(), and memory/optimum with 2bG/(g+1), 2b, b."""
import random, sys
from functools import lru_cache
src = open("/Users/overlord/Projects/AXIOM/experiments/pieces/pieces.py").read().rsplit("\n{", 1)[0]
A = {}; exec(src, A); shells, memory, tree = A["shells"], A["memory"], A["tree"]
def best(T, L, d):
    P = [x for l in L for x in l]; ix = {x: i for i, x in enumerate(P)}; n = len(P); goal = sum(1 << ix[x] for x in L[d])
    nxt = [sorted({ix[t[x]] for t in T}) for x in P]
    @lru_cache(None)
    def f(m):
        left = bin(goal & ~m).count("1")
        if not left: return 0
        ys = {y for i in range(n) if m >> i & 1 for y in nxt[i] if not m >> y & 1}
        return left + min(f(m | 1 << y) for y in ys)
    v = f(1)/len(L[d]); f.cache_clear(); return v
r = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 11); q = low = treelow = treeworse = over2b = overb = overf = 0; gap = 1; topb = 0; topf = 0; ex = None; grown = 0
for it in range(2500):
    n = r.randint(3, 11); b = r.randint(1, 4); kind = r.choice(("lot", "perm", "parts"))
    if kind == "lot": T = [[r.randrange(n) for _ in range(n)] for _ in range(b)]
    elif kind == "perm": T = [r.sample(range(n), n) for _ in range(b)]
    else:
        u, v = r.choice(((2, 3), (3, 3), (2, 4), (2, 5))); T = []
        for _ in range(r.randint(1, 2)): p = r.sample(range(u), u); T.append([p[x // v]*v + x % v for x in range(u*v)])
        for _ in range(r.randint(1, 2)): p = r.sample(range(v), v); T.append([x // v*v + p[x % v] for x in range(u*v)])
        b = len(T); n = u*v
    L = shells(T, 0)
    for d in range(1, len(L)):
        g = len(L[d]); G = sum(map(len, L[:d])); o = best(T, L, d); t = tree(T, L, d); m = sum(memory(T, 0, x) for x in L[d])/g; q += 1
        low += o < (g + 1)/2 - 1e-9; treelow += t < o - 1e-9; treeworse += t > o + 1e-9
        gap = max(gap, t/o); overf += m/o > 2*b*G/(g + 1) + 1e-9; topf = max(topf, m/o/(2*b*G/(g + 1)))
        if g >= G:
            grown += 1; over2b += m/o > 2*b + 1e-9
            if m/o > b + 1e-9: overb += 1
            topb = max(topb, m/o/b)
print(f"questions {q}; optimum below (g+1)/2: {low}; author's tree below the optimum (impossible): {treelow}; tree worse than the optimum: {treeworse}, by a factor of at most {gap:.2f}")
print(f"memory/optimum beyond 2bG/(g+1): {overf} (largest share {topf:.2f}); with g>=G ({grown} questions): beyond 2b {over2b}, beyond b {overb}, largest ratio/b {topb:.2f}")
