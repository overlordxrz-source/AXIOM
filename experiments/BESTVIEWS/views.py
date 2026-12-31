"""BESTVIEWS: how many best ways are there to REPRESENT a yes/no question on n yes/no things?   python views.py N
A view = n independent 'even sums' (xors) of the things; in it each of the n sums is one question of price 1. Price of a view = least average number of questions
(all 2^n worlds alike), times 2^n so that all numbers are whole. Best = least price over all views. Two views are the same idea if a symmetry of the question
(an affine map that leaves f, or turns f into not-f) carries one into the other; equal to: f looks the same in both up to order and swapping yes/no (Lemma 1 in the registration)."""
import sys, itertools, json, time, numpy as np
OUT = __import__("pathlib").Path(__file__).resolve().parents[2] / "results" / "BESTVIEWS"

def bases(n):  # all unordered sets of n independent xors, as masks
    out = []
    def go(b, span, last):
        if len(b) == n: out.append(b); return
        for v in range(last + 1, 1 << n):
            if v not in span: go(b + [v], span | {s ^ v for s in span}, v)
    go([], {0}, 0); return np.array(out)

def tables(B, n):  # P[b, y] = the world x whose view-values are y
    W = np.arange(1 << n); par = np.array([bin(i).count("1") & 1 for i in W]); Y = sum(par[B[:, i, None] & W] << i for i in range(n))
    P = np.empty_like(Y); np.put_along_axis(P, Y, np.broadcast_to(W, Y.shape).copy(), 1); return P.astype(np.uint8)

def price(G, n):  # G: rows of truth tables; least total number of questions over all worlds, by exact recursion over all 3^n subcubes
    C = {}
    for cube in sorted(itertools.product((0, 1, 2), repeat=n), key=lambda c: c.count(2)):  # cube[i] = value of thing i, 2 = open
        k = cube.count(2)
        if k == 0: C[cube] = (np.zeros(len(G), np.int16), G[:, sum(v << i for i, v in enumerate(cube))].astype(np.int8)); continue
        best = None
        for i in range(n):
            if cube[i] == 2:
                a, b = C[cube[:i] + (0,) + cube[i+1:]], C[cube[:i] + (1,) + cube[i+1:]]; s = a[0] + b[0]; best = s if best is None else np.minimum(best, s); con = np.where(a[1] == b[1], a[1], -1)
        C[cube] = (np.where(con >= 0, 0, best + (1 << k)).astype(np.int16), con.astype(np.int8))
    return C[(2,) * n][0]

def floor_price(F, n):  # any xor may be asked at any moment: recursion over all affine subspaces (as bit sets of worlds)
    N = 1 << n; par = [bin(i).count("1") & 1 for i in range(N)]; H = [sum(1 << x for x in range(N) if par[x & v]) for v in range(1, N)]; memo = {}
    def c(S):
        if S & F == 0 or S & F == S: return 0
        if S not in memo: memo[S] = bin(S).count("1") + min(c(S & h) + c(S & ~h) for h in H if S & h and S & ~h)
        return memo[S]
    return c((1 << N) - 1)

def look_maps(n):  # orders and yes/no swaps of the n things, as rearrangements of the truth table
    W = np.arange(1 << n); return np.array([sum(((W >> p[i]) & 1) << i for i in range(n)) ^ s for p in itertools.permutations(range(n)) for s in range(1 << n)])

def ints(G): return (G.astype(np.uint64) << np.arange(G.shape[1], dtype=np.uint64)).sum(1)

def looks(G, M):  # number of different looks among the rows of G (up to order, yes/no swaps, answer swapped), with one row for each and how often it occurs
    u, first, cnt = np.unique(ints(G), return_index=True, return_counts=True); left = np.ones(len(u), bool); out = []
    while left.any():
        i = int(np.argmax(left)); g = G[first[i]]; im = np.unique(np.concatenate([ints(g[M]), ints(1 - g[M])])); m = np.isin(u, im) & left; out.append((int(u[i]), int(cnt[m].sum()))); left &= ~m
    return out

def classes(n, draws=0, seed=1):  # one question for each affine kind (f and not-f together), all kinds: found by lot and by closing under single changes, told apart by the price distribution over views and by spectra
    N = 1 << n; W = np.arange(N); par = np.array([bin(i).count("1") & 1 for i in W]); H = 1 - 2 * par[W[:, None] & W]
    def key(f):
        s = 1 - 2 * f.astype(np.int64); a = np.abs(H @ s); ac = (H @ (a * a)) // N; t = np.array([np.sort(np.abs(H @ (s * s[W ^ d]))) for d in range(N)])
        rows = sorted(zip(ac.tolist(), map(bytes, t.astype(np.uint8)))); w = int(f.sum())
        def sub(g): return tuple(np.unique([sorted((int(g[H[v] > 0].sum()), int(g[H[v] < 0].sum()))) for v in range(1, N)], axis=0, return_counts=True)[1].tolist())
        def trips(g):  # for each world: in how many ways it is a sum of three yes worlds
            A = np.flatnonzero(g); quad = np.bincount((A[:, None] ^ A).ravel(), minlength=N); return tuple(sorted(zip(sum(quad[W ^ x] for x in A).tolist() if len(A) else [0] * N, g.tolist())))
        t3 = trips(f if w <= N // 2 else 1 - f); other = trips(1 - f) if 2 * w == N else t3  # with half yes, f and not-f must get one key (fault of the first run)
        return (min(w, N - w), tuple(np.sort(a).tolist()), tuple(rows), sub(f), min(t3, other)), 2 if 2 * w != N or t3 != other else 1
    seen = {}; todo = [np.zeros(N, np.uint8)]; known = 0; k, z = key(todo[0]); seen[k] = todo[0]; known += z
    while todo:
        f = todo.pop()
        for x in range(N):
            g = f.copy(); g[x] ^= 1; k, z = key(g)
            if k not in seen: seen[k] = g; todo.append(g); known += z
    ks = {k: i for i, k in enumerate(seen)}; rng = np.random.default_rng(seed); hit = np.zeros(len(ks), int)  # how common each kind is among questions drawn by lot
    for _ in range(draws): hit[ks[key(rng.integers(0, 2, N).astype(np.uint8))[0]]] += 1
    print(f"kinds without merging f and not-f, at least: {known} (known: 32 for 4 things, 382 for 5)", flush=True); return list(seen.values()), hit / max(draws, 1)

if __name__ == "__main__":
    n = int(sys.argv[1]); t0 = time.time(); N = 1 << n; B = bases(n); P = tables(B, n); M = look_maps(n); K, share = classes(n, 4000); R = []
    print(f"n {n}: {len(B)} views, {len(K)} kinds of question (f and not-f together, constant included), {time.time() - t0:.0f} s", flush=True)
    for f, sh in zip(K, share):
        w = int(f.sum())
        if w in (0, N): continue
        G = f[P]; c = price(G, n); m = int(c.min()); L = looks(G[c == m], M); full = (np.abs([(1 - 2 * f.astype(int))[np.arange(N)] @ (1 - 2 * np.array([bin(x & v).count("1") & 1 for x in range(N)])) for v in range(N)]) != 0)
        sp = {0}
        for v in np.flatnonzero(full):
            if v not in sp: sp |= {s ^ int(v) for s in sp}
        val = (w & -w); R.append(dict(share=float(sh), f=int(ints(f[None])[0]), yes=min(w, N - w), rank=int(np.log2(len(sp))), best=m, mean=float(c.mean()), worst=int(c.max()), N=int((c == m).sum()), ideas=len(L), looks=L, floor=floor_price(int(ints(f[None])[0]), n), chain=2 * N - 2 * val, lookcount=len(looks(G, M)) if n < 5 else None))
    json.dump(R, open(OUT / f"views_{n}.json", "w")); print(f"done, {time.time() - t0:.0f} s")
    F = [r for r in R if r["rank"] == n]; print(f"questions that need all {n} things in every view: {len(F)} of {len(R)}")
    for name, S in (("all", R), ("needing all", F)):
        print(f"{name}: one idea {sum(r['ideas'] == 1 for r in S)} of {len(S)}, most ideas {max(r['ideas'] for r in S)}; best view reaches the floor (any sum at any moment) {sum(r['best'] == r['floor'] for r in S)}; share of views that are best, middle {np.median([r['N'] / len(B) for r in S]):.4f}; best/mean price, middle {np.median([r['best'] / r['mean'] for r in S]):.3f}; best equals the chain bound {sum(r['best'] == r['chain'] for r in S)}")
    s = np.array([r['share'] for r in R]); d = np.array([r['ideas'] for r in R]); print(f"questions drawn by lot (4,000): one idea {s[d == 1].sum() / s.sum():.3f}, floor reached {s[[r['best'] == r['floor'] for r in R]].sum() / s.sum():.3f}, mean best/mean price {sum(r['share'] * r['best'] / r['mean'] for r in R) / s.sum():.3f}")
    print('ideas: number of kinds', dict(sorted(__import__('collections').Counter(d.tolist()).items())), '| kinds by number of yes worlds', dict(sorted(__import__('collections').Counter(r['yes'] for r in R).items())))
    if n < 4: [print({k: v for k, v in r.items() if k != "looks"}) for r in R]
