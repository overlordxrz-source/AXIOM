"""second way for the costs of cheapest.py: plain recursion on sets of settings, n = 5, 300 cases by lot; and the proof that rules of sums need no more than a fixed list, tried on all of them"""
import random, itertools as I, functools, numpy as np; from cheapest import *
def slow(X, n):
    X = frozenset(X)
    @functools.lru_cache(None)
    def A(Y): return 0 if len(Y) < 2 else len(Y) + min(A(a) + A(Y - a) for i in range(n) for a in [frozenset(x for x in Y if x[i])] if 0 < len(a) < len(Y))
    def S(o):
        tot = 0; G = [X]
        for i in o: G = [g for g in G if len(g) > 1]; tot += sum(map(len, G)); G = [h for g in G for h in (frozenset(x for x in g if x[i]), frozenset(x for x in g if not x[i])) if h]
        return tot
    D = min(k for k in range(n + 1) if any(len({tuple(x[i] for i in c) for x in X}) == len(X) for c in I.combinations(range(n), k))); return len(X), A(X), min(S(o) for o in I.permutations(range(n))), D*len(X)
if __name__ == "__main__":
    n = 5; r = random.Random(7); rules = [R for R in W if 2 <= len(R) <= 7]; nets = networks(n, 40, r); C = costs(n, nets, rules); bad = m = 0
    for _ in range(300):
        a, j = r.randrange(40), r.randrange(len(rules)); X = [x for x in I.product((0, 1), repeat=n) if all(tuple(x[i] for i in t) in rules[j] for t in nets[a])]
        if len(X) < 2: continue
        q = slow(X, n); m += 1; bad += any(abs(u - v) > 1e-9 for u, v in zip(q, C[:, a, j]))
    print("cases reckoned a second way", m, "differing", bad); L = sort(*C); s = np.array(["sum of three" in W[R] for R in rules]); u = (C[0] >= 3)[:, s]; print("rules of sums: cases", u.sum(), "where a fixed list is not the cheapest", (L[:, s][u] != 1).sum())
