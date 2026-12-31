"""AFTER THE RESULT, exploratory: python words.py N. Are the different best views really different, or the same splitting of the worlds in other words? After asking a, the questions b and a xor b split alike.
Two best views are joined if one best way (tree of splits) can be asked in both; joined chains and symmetries of the question count as one. W = number of groups left. Fixed before running: forecast W = 1 in
.45 of the kinds needing all 5 things (D = 1: .10), largest W about 25. At most CAP ways are listed for each look; where that bites, W is an upper bound."""
import sys, json, time, functools, numpy as np
from views import bases, tables, look_maps, ints, OUT
CAP = 4000; n = int(sys.argv[1]); N = 1 << n; ALL = (1 << N) - 1; par = lambda x: bin(x).count("1") & 1
B = bases(n); P = tables(B, n); M = look_maps(n); Bm = (1 << B).sum(1); H = {v: sum(1 << x for x in range(N) if par(x & v)) for v in range(1, N)}
def ways(F):  # all best ways in the plain view; a way = set of node masks, a mask = the xors that split alike at that node
    @functools.lru_cache(None)
    def c(S):
        if S & F in (0, S): return 0
        return bin(S).count("1") + min(c(S & H[1 << i]) + c(S & ~H[1 << i]) for i in range(n) if S & H[1 << i] and S & ~H[1 << i])
    def go(S, asked):
        if S & F in (0, S): return [frozenset()]
        out = set()
        for i in range(n):
            a, b = S & H[1 << i], S & ~H[1 << i]
            if a and b and c(a) + c(b) + bin(S).count("1") == c(S):
                m = 0
                for s in asked: m |= 1 << (s ^ (1 << i))
                nx = asked + tuple(s ^ (1 << i) for s in asked)
                L, R = go(a, nx), go(b, nx)
                for x in L:
                    for y in R:
                        out.add(x | y | {m})
                        if len(out) >= CAP: return list(out)
        return list(out)
    return go(ALL, (0,))
R = json.load(open(OUT / f"views_{n}.json")); t0 = time.time(); res = []; capped = 0
for r in R:
    G = [np.array([g >> x & 1 for x in range(N)], np.uint8) for g, _ in r["looks"]]; im = [np.unique(np.concatenate([ints(g[M]), ints(1 - g[M])])) for g in G]
    vals = np.concatenate(im); lab = np.concatenate([np.full(len(x), i) for i, x in enumerate(im)]); o = np.argsort(vals); vals, lab = vals[o], lab[o]; up = list(range(len(G)))
    def find(i):
        while up[i] != i: i = up[i]
        return i
    for i, (g, _) in enumerate(r["looks"]):
        T = ways(g); capped += len(T) >= CAP; done = set()
        for w in T:
            ok = np.ones(len(B), bool)
            for m in w: ok &= (Bm & m) != 0
            idx = tuple(np.flatnonzero(ok).tolist())
            if idx in done: continue
            done.add(idx); u = np.unique(ints(G[i][P[list(idx)]])); at = np.searchsorted(vals, u); assert (vals[at] == u).all()
            for j in np.unique(lab[at]): up[find(int(j))] = find(i)
    r["words"] = len({find(i) for i in range(len(G))}); res.append(r)
json.dump([{k: r[k] for k in ("f", "yes", "rank", "best", "floor", "N", "ideas", "words", "share")} for r in res], open(OUT / f"words_{n}.json", "w"))
F = [r for r in res if r["rank"] == n]; print(f"n {n}, {time.time() - t0:.0f} s, looks where the list of ways was cut at {CAP}: {capped}")
for name, S in (("all", res), ("needing all", F)): print(f"{name}: looks D = 1 in {sum(r['ideas'] == 1 for r in S)}, truly different W = 1 in {sum(r['words'] == 1 for r in S)} of {len(S)}; largest W {max(r['words'] for r in S)}; middle D {np.median([r['ideas'] for r in S])}, middle W {np.median([r['words'] for r in S])}")
s = sum(r["share"] for r in res); print(f"drawn by lot: W = 1 in {sum(r['share'] for r in res if r['words'] == 1) / s:.3f}")
