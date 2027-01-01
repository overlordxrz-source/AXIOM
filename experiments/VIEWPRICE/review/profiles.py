"""Reviewer, independent of count.py: for every view the FULL set of non-dominated profiles (u1..u4) = undecided worlds after 1..4 questions, no prices used.
Then champion, clash (17 prices, and exact for all strict prices), loss from keeping an average-best view, exact size of each kind. Output: kinds.jsonl"""
import json, sys, time, itertools, pathlib, numpy as np
from collections import Counter
from scipy.optimize import linprog
R = pathlib.Path(__file__).resolve().parents[3]; HERE = pathlib.Path(__file__).parent; t0 = time.time()
# --- sets of profiles, by number
SETS, NUM = [], {}
def num(s):
    s = set(s); s = frozenset(p for p in s if not any(q != p and all(a <= b for a, b in zip(q, p)) for q in s))
    if s not in NUM: NUM[s] = len(SETS); SETS.append(s)
    return NUM[s]
ADD, UNI = {}, {}
def add(a, b):
    k = (a, b) if a <= b else (b, a)
    if k not in ADD: ADD[k] = num({tuple(x + y for x, y in zip(p, q)) for p in SETS[a] for q in SETS[b]})
    return ADD[k]
def halves(k, i):  # the worlds (positions) of a k-cube with thing i = 0 and = 1, in order
    w = [x for x in range(1 << k)]; return [x for x in w if not x >> i & 1], [x for x in w if x >> i & 1]
def part(t, pos): t = np.asarray(t, np.int64); return sum((t >> p & 1) << j for j, p in enumerate(pos))
ZERO = [num({(0,) * k}) for k in range(6)]; level = np.array([ZERO[0]] * 2)   # k = 0: nothing open
def up(level, k, T):  # T: truth tables of k things -> number of the set of profiles (length k, first entry = size of the cube)
    cols = np.stack([level[part(T, h)] for i in range(k) for h in halves(k, i)], 1); u, inv = np.unique(cols, axis=0, return_inverse=True); ids = []
    for r in u:
        key = (k, tuple(sorted({(min(r[2*i], r[2*i+1]), max(r[2*i], r[2*i+1])) for i in range(k)})))
        if key not in UNI: UNI[key] = num({((1 << k),) + p for a, b in key[1] for p in SETS[add(int(a), int(b))]})
        ids.append(UNI[key])
    out = np.array(ids)[inv.ravel()]; out[(T == 0) | (T == (1 << (1 << k)) - 1)] = ZERO[k]; return out
for k in range(1, 5): level = up(level, k, np.arange(1 << (1 << k), dtype=np.int64))
print(f"4 things: {len(set(level.tolist()))} different sets, {time.time()-t0:.0f} s", flush=True)
# --- all views: unordered bases, own code
B = []
def grow(b, sp, st):
    if len(b) == 5: B.append(b); return
    for x in range(st, 32):
        if x not in sp: grow(b + [x], sp | {y ^ x for y in sp}, x + 1)
grow([], {0}, 1); B = np.array(B); W = np.zeros((len(B), 32), np.int64)
for y in range(32):
    for i in range(5):
        if y >> i & 1: W[:, y] ^= B[:, i]
LOOK = np.array([[sum((y >> i & 1) << p[i] for i in range(5)) ^ s for y in range(32)] for p in itertools.permutations(range(5)) for s in range(32)])
tab = lambda f, w: (f[w].astype(np.int64) << np.arange(32)).sum(1)
# --- prices
rng = np.random.default_rng(20270101); e = np.eye(5, dtype=np.int64)
P17 = [np.ones(5, np.int64)] + [1 + 1000 * e[d] for d in range(1, 5)] + [1 + 1000 * (e[a] + e[b]) for a, b in itertools.combinations(range(1, 5), 2)] + [rng.integers(1, 100, 5) for _ in range(6)]
POW = [.25, .5, .75, 1, 1.5, 2, 3, 4]; NAT = [np.array([(d + 1) ** p - d ** p for d in range(5)]) for p in POW] + [np.array([2. ** d for d in range(5)])]
def lp(c, A, b, Ae=None, be=None, bounds=None):
    r = linprog(c, A_ub=A, b_ub=b, A_eq=Ae, b_eq=be, bounds=bounds, method="highs")
    if r.status == 3: r.fun, r.x = -np.inf, np.full(len(c), np.nan); return r   # unbounded
    assert r.status == 0, r; return r
def corner(g, G):  # largest lead of g over all other profiles for some w >= 0, sum 1, on u1..u4
    D = np.array([[a - b for a, b in zip(h, g)] for h in G if h != g], float)[:, 1:]
    r = lp([0] * 4 + [-1], np.c_[-D, np.ones(len(D))], np.zeros(len(D)), [[1] * 4 + [0]], [1], [(0, 1)] * 4 + [(None, 1e3)]); return -r.fun, r.x[:4]
def loss(S, G):  # sup over strict prices of price(S)/price(G) - 1; u0 = 32 for all: its weight goes to 0
    S = np.array(sorted(S), float)[:, 1:]; best = (0, None)
    for g in G:
        gg = np.array(g, float)[1:]
        r = lp([0] * 4 + [-1], np.c_[-S, np.ones(len(S))], np.zeros(len(S)), [list(gg) + [0]], [1], [(0, None)] * 4 + [(None, None)]) if gg.any() else None
        if r is not None and -r.fun - 1 > best[0] + 1e-12: best = (-r.fun - 1, r.x[:4].round(5).tolist())
    return best
def mild(S, G, K):  # the same, but each further question costs at most K times as much, and at least 1/K, as the one before
    S = np.array(sorted(S), float); best = 0; M = []
    for d in range(4):
        for a, b in ((d, d + 1), (d + 1, d)): v = [0.] * 6; v[a] = 1; v[b] = -K; M.append(v)
    for g in G: best = max(best, -lp([0] * 5 + [-1], np.r_[np.c_[-S, np.ones(len(S))], M], np.zeros(len(S) + 8), [list(g) + [0]], [1], [(0, None)] * 5 + [(None, None)]).fun - 1)
    return best
def main():
    L = json.load(open(R / "results/BESTVIEWS/views_5.json")); rec = {}
    for p in (0, 1):
        for x in open(R / f"results/VIEWPRICE/n5_{p}.jsonl"): d = json.loads(x); rec[d["f"]] = d
    print("prices of the 17 equal up to scale:", sum(np.array_equal(a * b[0], b * a[0]) for a, b in itertools.combinations(P17, 2)), "| same after dropping the weight of question 1:", sum(np.array_equal(a[1:] * b[1], b[1:] * a[1]) for a, b in itertools.combinations(P17, 2)), "| smallest weight", min(int(p.min()) for p in P17))
    out = open(HERE / "kinds.jsonl", "w"); total = 2; bad = Counter()
    for r in L:
        f = np.array([r["f"] >> x & 1 for x in range(32)], np.int64); T = tab(f, W); ids = up(level, 5, T); kinds = np.unique(ids); V = {int(i): SETS[i] for i in kinds}; cnt = {int(i): int((ids == i).sum()) for i in kinds}
        im = Counter(tab(f, LOOK).tolist()); stab = sum(im.get(t, 0) for t in T.tolist()); co = sum(im.get((1 << 32) - 1 - t, 0) for t in T.tolist()); size = len(W) * 3840 // stab * (1 if co else 2); total += size
        G = SETS[num(set().union(*V.values()))]; least = [min(g[d] for g in G) for d in range(5)]; champ = tuple(least) in G; way_view = champ
        def best(w): m = {i: min(sum(float(a) * b for a, b in zip(w, p)) for p in s) for i, s in V.items()}; lo = min(m.values()); return {i for i, v in m.items() if v <= lo * (1 + 1e-12)}, m, lo
        b17 = [best(w)[0] for w in P17]; clash = not set.intersection(*b17); bn = [best(w) for w in NAT]; natclash = not set.intersection(*[b[0] for b in bn]); convex = not set.intersection(*[bn[j][0] for j in (3, 4, 5, 6, 7, 8)])
        C, lead, wit = [], [], []
        if len(G) > 1:
            for g in G:
                q, w = corner(g, G)
                if q > 1e-7:
                    C.append(g); lead.append(q); wi = np.maximum(1, np.rint(w * 10000)).astype(np.int64); val = {h: int((wi * np.array(h[1:])).sum()) for h in G}
                    assert all(val[h] > val[g] for h in G if h != g), "integer witness fails"; wit.append([1] + wi.tolist())
        else: C = list(G)
        one = [i for i, s in V.items() if set(C) <= s]; exact = not one   # no view holds all corners: proved by whole-number strict prices wit
        if one and len(G) > 1:  # check the other side: the view matches the best for every price
            assert max(0, min(loss(V[i], G)[0] for i in one)) < 1e-9
        a = best(NAT[3])[0]; lo = sorted((loss(V[i], G) + (i,) for i in a), key=lambda z: z[0]); ml = {K: [q(mild(V[i], G, K) for i in a) for q in (min, max)] for K in (2, 10)}
        allv = min(loss(s, G)[0] for s in V.values()) if exact else 0.
        natloss = [min(max(b[1][i] / b[2] for b in bn) for i in a) - 1, max(max(b[1][i] / b[2] for b in bn) for i in a) - 1]
        l17 = min(max(m[i] / l for _, m, l in (best(w) for w in P17)) for i in a) - 1
        o = rec[r["f"]]; bad["champion"] += champ != o["champion"]; bad["clash17"] += clash != o["clash"]; bad["least"] += least != o["least"]; bad["avg"] += min(sum(g) for g in G) != o["best"]; bad["same"] += all(b == b17[0] for b in b17) != o["same"]
        out.write(json.dumps(dict(f=r["f"], rank=r["rank"], yes=r["yes"], best=r["best"], comb=r["chain"], share=r["share"], size=size, champion=champ, clash17=clash, clash=exact, natclash=natclash, convexclash=convex, G=sorted(G), corners=sorted(C), witness=wit, lead=min(lead, default=0), loss_kind=lo[0][0], loss_unlucky=lo[-1][0], price=lo[0][1], loss_bestchoice=allv, natloss=natloss, loss17=l17, mild=ml, nviewsets=len(V))) + "\n"); out.flush()
    print("disagreements with the recorded count, 205 kinds:", dict(bad)); print("sizes add up to all 2^32 questions:", total == 1 << 32, total); print(f"{time.time()-t0:.0f} s")
if __name__ == "__main__": main()
