"""Reviewer, EXPLORATORY: what in the question tells champions from the others? Rules fixed in build_plan.txt"""
import json, pathlib, itertools, numpy as np
L = [json.loads(x) for x in open(pathlib.Path(__file__).parent / "kinds.jsonl")]; F = sorted([d for d in L if d["rank"] == 5], key=lambda d: d["f"])
W = np.arange(32); par = np.array([bin(i).count("1") & 1 for i in range(32)]); H = 1 - 2 * par[W[:, None] & W]
sub = {2: set(), 3: set(), 4: set()}
for k in sub:
    for b in itertools.combinations(range(1, 32), k):
        s = {0}
        for v in b: s |= {x ^ v for x in s}
        if len(s) == 1 << k: sub[k].add(frozenset(s))
flats = {k: np.array(sorted({tuple(sorted(x ^ t for x in s)) for s in v for t in range(32)})) for k, v in sub.items()}; print("pieces of 4, 8, 16 worlds:", {k: len(v) for k, v in flats.items()})
def feat(d):
    f = np.array([d["f"] >> x & 1 for x in range(32)]); s = 1 - 2 * f; w = np.abs(H @ s)[1:]; ac = [abs(int((s * s[W ^ a]).sum())) for a in range(1, 32)]; a = f.copy()
    for i in range(5): a = np.array([a[x] ^ (a[x ^ 1 << i] if x >> i & 1 else 0) for x in range(32)])
    c = {k: int(np.isin(f[v].sum(1), (0, 1 << k)).sum()) for k, v in flats.items()}
    return dict(yes=d["yes"], symmetry=319979520 * 2 // d["size"], degree=max(bin(x).count("1") for x in range(32) if a[x]), top=int(w.max()), nonzero=int((w > 0).sum()), levels=len(set(w.tolist())), flat2=c[2], flat3=c[3], flat4=c[4], bigflat=4 if c[4] else 3 if c[3] else 2 if c[2] else 1, shift=max(ac), gap=d["best"] - d["comb"])
X = [feat(d) for d in F]; names = list(X[0]); X = np.array([[x[k] for k in names] for x in X], float); y = np.array([d["champion"] for d in F]); z = np.array([d["size"] for d in F], float); p = np.random.default_rng(7).permutation(188); a, b = p[:94], p[94:]
def cuts(v): u = np.unique(v); return (u[1:] + u[:-1]) / 2
def stump(ix, j):
    best = (max(y[ix].mean(), 1 - y[ix].mean()), np.inf, bool(y[ix].mean() < .5))
    for c in cuts(X[ix, j]):
        for up in (True, False): best = max(best, (float((((X[ix, j] > c) == up) == y[ix]).mean()), c, up))
    return best
say = lambda j, c, up, ix: (X[ix, j] > c) == up
def auc(j, ix): P, N = X[ix[y[ix]], j], X[ix[~y[ix]], j]; return float(np.mean((P[:, None] > N) + .5 * (P[:, None] == N)))
def show(name, g, ix=b): print(f"{name:60s} first half {(g(a)==y[a]).mean():.3f} | HELD BACK {(g(b)==y[b]).mean():.3f} | held back by lot {np.average(g(b)==y[b], weights=z[b]):.3f}")
maj = y[a].mean() > .5; show(f"always '{maj}'", lambda ix: np.full(len(ix), maj)); print("always 'no' by lot, held back: %.3f" % np.average(~y[b], weights=z[b]))
S = {k: stump(a, j) for j, k in enumerate(names)}; mine = [k for k in names if k != "gap"]
for nm, k in (("A symmetry", "symmetry"), ("B best single", max(mine, key=lambda k: S[k][0])), ("G gap (needs the search)", "gap")): j = names.index(k); _, c, up = S[k]; show(f"{nm}: {k} {'>' if up else '<='} {c}", lambda ix: say(j, c, up, ix))
best = (0,)
for k in mine:
    j = names.index(k)
    for c in cuts(X[a, j]):
        s0, s1 = a[X[a, j] <= c], a[X[a, j] > c]; r = [max(((stump(s, names.index(q)), q) for q in mine), key=lambda t: t[0][0]) for s in (s0, s1)]; sc = (r[0][0][0] * len(s0) + r[1][0][0] * len(s1)) / 94
        if sc > best[0] + 1e-9: best = (sc, j, c, r)
_, j0, c0, r = best
def tree(ix): o = np.zeros(len(ix), bool); hi = X[ix, j0] > c0; o[~hi] = say(names.index(r[0][1]), *r[0][0][1:], ix[~hi]); o[hi] = say(names.index(r[1][1]), *r[1][0][1:], ix[hi]); return o
show(f"C two steps", tree); print("   C:", names[j0], ">", c0, "| below:", r[0], "| above:", r[1])
print("area under the curve (first half, held back):", {k: (round(auc(j, a), 2), round(auc(j, b), 2)) for j, k in enumerate(names)})
