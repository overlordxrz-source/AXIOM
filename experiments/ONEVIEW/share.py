"""ONEVIEW: can two questions about the same n yes/no things share one best view?  python share.py small | four | five      Views, prices, best: as in BESTVIEWS.
Extra price of sharing = least (price f + price g) over one view for both, minus the two least prices. Twin of f: f after an affine map of the worlds drawn by lot."""
import sys, json, time, pathlib, collections, numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "BESTVIEWS")); from views import bases, tables, price, classes, ints
OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "ONEVIEW"
def exact(n):  # every kind of f against every question g
    N = 1 << n; P = tables(bases(n), n); V = len(P); ALL = ((np.arange(1 << N)[:, None] >> np.arange(N)) & 1).astype(np.uint8); T = price(ALL, n); W = 1 << np.arange(N)
    pr = np.stack([T[ALL[:, p] @ W] for p in P], 1)  # price of every question in every view
    best = pr.min(1); B = pr == best[:, None]; num = B.sum(1); K = [int(ints(f[None])[0]) for f in classes(n)[0] if 0 < f.sum() < N]
    sig = {}; kind = np.full(1 << N, -1)  # kind of every question: spread by one-to-one affine maps
    gens = []; X = np.arange(N)
    for i in range(n): gens.append(X ^ (1 << i))
    for i in range(n):
        for j in range(n):
            if i != j: gens.append(X ^ (((X >> i) & 1) << j))
    for a, k in enumerate(K):
        todo = [k, (1 << N) - 1 - k]; kind[todo] = a
        while todo:
            g = np.unique(np.concatenate([ALL[todo][:, s] @ W for s in gens] + [(1 << N) - 1 - np.array(todo)])); g = g[kind[g] < 0]; kind[g] = a; todo = g.tolist()
    ok = kind >= 0; R = []
    for a, k in enumerate(K):
        com = (B & B[k]).sum(1); ex = (pr + pr[k]).min(1) - best - best[k]; use = ok.copy(); use[[k, (1 << N) - 1 - k]] = False
        for b in range(len(K)):
            full = kind == b; m = full & use
            if not m.any(): continue
            assert abs(com[full].mean() - num[k] * num[K[b]] / V) < 1e-9  # Lemma 1
            R.append(dict(f=k, g=K[b], twin=a == b, size=int(m.sum()), nf=int(num[k]), ng=int(num[K[b]]), share=float((com[m] > 0).mean()), extra=float((ex[m] / (best[m] + best[k])).mean()), size_f=int((kind == a).sum())))
    return R, V
def five(pairs=300, pool=1500, seed=7):
    n, N = 5, 32; P = tables(bases(n), n); rng = np.random.default_rng(seed); t0 = time.time(); S = {f.tobytes(): i for i, f in enumerate(())}
    def draw():
        while True:
            f = rng.integers(0, 2, N).astype(np.uint8)
            if 0 < f.sum() < N: return f
    def twin(f):
        while True:
            A = rng.integers(0, 2, (n, n))
            if round(np.linalg.det(A)) % 2: break
        x = (np.arange(N)[:, None] >> np.arange(n)) & 1; return f[((x @ A.T + rng.integers(0, 2, n)) % 2) @ (1 << np.arange(n))]
    F = [draw() for _ in range(pool)]; pr = np.stack([price(f[P], n) for f in F]); num = (pr == pr.min(1)[:, None]).sum(1); w = np.array([min(f.sum(), N - f.sum()) for f in F]); print(f"pool priced, {time.time() - t0:.0f} s", flush=True)
    key = [(int(p.min()), int(c), tuple(np.unique(p, return_counts=True)[1].tolist())) for p, c in zip(pr, num)]  # equal for questions of one kind
    def pair(p, q): c = ((p == p.min()) & (q == q.min())).sum(); return int(c), float(((p + q).min() - p.min() - q.min()) / (p.min() + q.min()))
    R = []
    for i in range(pairs):
        q = price(twin(F[i])[P], n); assert np.array_equal(np.sort(q), np.sort(pr[i])); other = [j for j in range(pairs, pool) if key[j] != key[i]]; near = min(other, key=lambda j: (abs(np.log(num[j] / num[i])), j)); lot = pairs + i
        R.append(dict(nf=int(num[i]), near=int(num[near]), twin=pair(pr[i], q), control=pair(pr[i], pr[near]), lot=pair(pr[i], pr[lot])))
    return R
def mean(x, seed=1): x = np.array(x, float); b = np.random.default_rng(seed).choice(x, (4000, len(x))).mean(1); return f"{x.mean():.3f} [{np.quantile(b, .025):.3f}, {np.quantile(b, .975):.3f}]"
if __name__ == "__main__":
    if sys.argv[1] in ("small", "four"):
        n = 3 if sys.argv[1] == "small" else 4; R, V = exact(n); json.dump(R, open(OUT / f"pairs_{n}.json", "w")); w = np.array([r["size_f"] * r["size"] for r in R], float)
        print(f"n {n}, {V} views, all pairs of questions, Lemma 1 holds in all {len(R)} pairs of kinds"); print(f"both have a best view in common: {sum(w * [r['share'] for r in R]) / w.sum():.3f} of all pairs; extra price of sharing {sum(w * [r['extra'] for r in R]) / w.sum():.4f}")
        for r in R:
            if r["twin"]: o = [x for x in R if x["f"] == r["f"] and not x["twin"]]; c = min(o, key=lambda x: abs(np.log(x["ng"] / r["ng"]))) if o else None; print(f"kind {r['f']:6} N {r['nf']:4} twins share {r['share']:.3f} | nearest other kind N {c['ng'] if c else 0:4} share {c['share'] if c else 0:.3f}")
    else:
        R = five(); json.dump(R, open(OUT / "pairs_5.json", "w"))
        for a in ("lot", "twin", "control"): print(f"{a:8} common best view {mean([r[a][0] > 0 for r in R])}  extra price of sharing {mean([r[a][1] for r in R])}  common best views, mean {np.mean([r[a][0] for r in R]):.2f}")
        print("twin minus control, common best view:", mean([(r["twin"][0] > 0) - (r["control"][0] > 0) for r in R]), "| N of control / N of f, middle", np.median([r["near"] / r["nf"] for r in R]))
