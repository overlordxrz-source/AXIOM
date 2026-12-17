"""X6 count: where does a borrowed law hold? No training. python -m experiments.x6_count OUT"""
import json, sys, time
import numpy as np
from experiments import x2_groups as G, x2_run as X, x2b_sym as Y
N = 48; I = np.arange(N); LAW = dict(add=(1, 1), sub=(1, -1), neg=(-1, -1)); gx, gy = np.divmod(np.arange(N*N), N)


def make(name, s):
    """table, observed values (differ from the table only for typos), given indices. First third of the given entries is validation."""
    r = np.random.default_rng(s); raw = np.add.outer(I, I) % N; k, _, a = name.partition(':')
    if k == 'swap':
        for c in r.permutation(576)[:int(a)]: i = np.ix_([c//24, c//24+24], [c % 24, c % 24+24]); raw[i] = raw[i][:, ::-1]
    if k == 'Z2xZ24': raw = G.product(2, 24)
    if k == 'D24': raw = X.dihedral(24)
    if k == 'region': i = np.ix_(r.permutation(N)[:24], r.permutation(N)[:24]); raw[i] = X.isotope(raw.copy(), r, False)[i]
    if k == 'scattered': raw = typo(raw.ravel(), .25, r).reshape(N, N)
    if k == 'isotope': raw = X.isotope(raw, r, False)
    if k == 'random': raw = r.integers(N, size=(N, N))
    p = r.permutation(N); T = np.empty((N, N), int); T[np.ix_(p, p)] = p[raw]; g = r.permutation(N*N)[:921]; o = T.ravel()[g].copy()
    return T, typo(o, float(a), r) if k == 'typo' else o, g


def typo(v, e, r): v = v.copy(); i = r.permutation(len(v))[:round(e*len(v))]; v[i] = (v[i]+r.integers(1, N, len(i))) % N; return v


def ascend(x, y, z, a, b, f, sweeps=30, c=0):
    """c: a known shift per entry, law a*f(x)+b*f(y)+c = f(z)."""
    c = np.broadcast_to(c, x.shape); hit = lambda: int(((a*f[x]+b*f[y]+c-f[z]) % N == 0).sum()); best = hit()
    for _ in range(sweeps):
        for w in range(N):
            v = np.zeros(N)
            for m, t in ((x == w, (f[z]-c-b*f[y])*a), (y == w, (f[z]-c-a*f[x])*b), (z == w, a*f[x]+b*f[y]+c)):
                n = m & ((x == w).astype(int)+(y == w)+(z == w) == 1); v += np.bincount(t[n] % N, minlength=N)
            if v.max() > v[f[w]]: f[w] = v.argmax()
        h = hit()
        if h <= best: break
        best = h
    return hit(), f


def grow(x, y, z, a, b, s0, s1, v1):
    """seed two symbols, then repeatedly place the symbol with the clearest vote."""
    f = np.zeros(N, int); k = np.zeros(N, bool); V = np.zeros((N, N)); f[s0], f[s1] = 1, v1; todo = [s0, s1]; done = np.zeros(len(x), bool)
    while True:
        for w in todo:
            k[w] = True
            for e in np.flatnonzero(~done & ((x == w) | (y == w) | (z == w))):
                X_, Y_, Z_ = x[e], y[e], z[e]; u = {X_, Y_, Z_}; m = [q for q in u if not k[q]]
                if len(m) == 1:
                    q = m[0]; done[e] = True
                    if (X_ == q)+(Y_ == q)+(Z_ == q) == 1: V[q, (a*f[X_]+b*f[Y_] if q == Z_ else (f[Z_]-b*f[Y_])*a if q == X_ else (f[Z_]-a*f[X_])*b) % N] += 1
        if k.all(): return f
        s = np.sort(V, 1); m = np.where(k, -1, s[:, -1]-.5*s[:, -2]); q = int(m.argmax())
        if m[q] <= 0: q = int(np.flatnonzero(~k)[0])
        f[q] = V[q].argmax(); todo = [q]


def unseam(x, y, z, a, b, f, rng, rounds=6, restarts=40):
    """read the commonest nonzero leftover shift d from the map's own misses, then re-choose for every symbol among f, f+d, f-d (random restarts, votes), and polish freely. Keep if better; repeat with the new leftover."""
    best = (credit(x, y, z, a, b, f), f.copy()); used = []; pool = [best]
    E = [[np.flatnonzero((x == w) & (y != w) & (z != w)), np.flatnonzero((y == w) & (x != w) & (z != w)), np.flatnonzero((z == w) & (x != w) & (y != w))] for w in range(N)]
    for _ in range(rounds):
        f0 = best[1]; c = np.bincount((f0[z]-a*f0[x]-b*f0[y]) % N, minlength=N); c[0] = 0; d = int(c.argmax()); start = best[0]; used.append(d); opt = (f0[:, None]+np.array([0, d, -d])) % N
        for _ in range(restarts):
            f = opt[I, rng.integers(3, size=N)]
            for _ in range(15):
                old = f.copy()
                for w in rng.permutation(N):
                    p, q, r = E[w]; v = np.bincount(np.concatenate([(f[z[p]]-b*f[y[p]])*a, (f[z[q]]-a*f[x[q]])*b, a*f[x[r]]+b*f[y[r]]]) % N, minlength=N); k = v[opt[w]]
                    if k.max() > v[f[w]]: f[w] = opt[w, k.argmax()]
                if (f == old).all(): break
            f = ascend(x, y, z, a, b, f)[1]; h = credit(x, y, z, a, b, f)
            pool.append((h, f.copy()))
            if h > best[0]: best = (h, f.copy())
        if best[0] <= start+1e-9: break
    return best[0], best[1], used, pool


def credit(x, y, z, a, b, f):
    """agreement, sharing credit when several symbols sit on one position (all on one position would satisfy everything)."""
    return float((((a*f[x]+b*f[y]-f[z]) % N == 0)/np.bincount(f, minlength=N)[f[z]]).sum())


def deduce(x, y, z, rng, seeds=40, want=.97):
    best = (-1, None, None)
    for _ in range(seeds):
        e = rng.integers(len(x)); s0, s1 = int(x[e]), int(y[e])
        if s0 == s1: continue
        for law, (a, b) in LAW.items():
            for v in range(N):
                f = grow(x, y, z, a, b, s0, s1, v); h = credit(x, y, z, a, b, f)
                if h > .08*len(x): f = ascend(x, y, z, a, b, f)[1]; h = credit(x, y, z, a, b, f)
                if h > best[0]: best = (h, law, f.copy())
        if best[0] >= want*len(x) or best[0] >= .6*len(x) and _ >= 11: break
    a, b = LAW[best[1]]; c, f, used, pool = unseam(x, y, z, a, b, best[2], rng); return (c, best[1], f, dict(before=best[0]/len(x), after=c/len(x), moves=used), pool)


def scope(x, y, hit, rng, tries=20):
    """two row groups, two column groups, one hit rate per block; EM on hard groups, best likelihood. Returns P(hit) for every cell and block labels."""
    H = np.zeros((N, N)); M = np.zeros((N, N)); np.add.at(H, (x, y), hit); np.add.at(M, (x, y), ~hit); best = (-np.inf,)
    for _ in range(tries):
        r, c = rng.integers(2, size=N), rng.integers(2, size=N); old = -np.inf
        for _ in range(50):
            R, C = np.eye(2)[r], np.eye(2)[c]; h, m = R.T@H@C, R.T@M@C; p = (h+1)/(h+m+2); L = np.log(p), np.log(1-p)
            r = (H@C@L[0].T+M@C@L[1].T).argmax(1); R = np.eye(2)[r]; c = (H.T@R@L[0]+M.T@R@L[1]).argmax(1); C = np.eye(2)[c]; l = float(((R.T@H@C)*L[0]+(R.T@M@C)*L[1]).sum())
            if l <= old+1e-9: break
            old = l
        if l > best[0]: best = (l, p[r][:, c], r*2, c, r[:, None]*2+c)
    return best[1], best[4]


def shifts(x, y, z, a, b, f, B):
    res = (f[z]-a*f[x]-b*f[y]) % N; return np.array([np.bincount(res[B[x, y] == k], minlength=N).argmax() if (B[x, y] == k).any() else 0 for k in range(4)])


def peel(x, y, z, a, b, f, rng, rounds=25):
    """the map plus its leftover: each symbol has a position, a row group and a column group; each block one shift. Every symbol re-chooses all three together by votes, then shifts are re-read. Keeps the state explaining most fit entries."""
    f = f.copy(); hit = (f[z]-a*f[x]-b*f[y]) % N == 0; _, B = scope(x, y, hit, rng); r, c = (B//2)[:, 0].copy(), (B % 2)[0].copy(); best = (-1,)
    sole = [(x == w) & (y != w) & (z != w) for w in range(N)], [(y == w) & (x != w) & (z != w) for w in range(N)], [(z == w) & (x != w) & (y != w) for w in range(N)]; bc = lambda v: np.bincount(v % N, minlength=N)
    for _ in range(rounds):
        sh = shifts(x, y, z, a, b, f, r[:, None]*2+c).reshape(2, 2)
        ok = ((f[z]-a*f[x]-b*f[y]-sh[r[x], c[y]]) % N == 0)/np.bincount(f, minlength=N)[f[z]]
        if ok.sum() <= best[0]+1e-9: break
        best = (float(ok.sum()), f.copy(), r[:, None]*2+c, sh.ravel().copy())
        for w in rng.permutation(N):
            p, q, t = (m[w] for m in sole); d = x[(x == w) & (y == w)]
            Vx = [bc((f[z[p]]-b*f[y[p]]-sh[i, c[y[p]]])*a) for i in (0, 1)]; Vy = [bc((f[z[q]]-a*f[x[q]]-sh[r[x[q]], j])*b) for j in (0, 1)]; Vz = bc(a*f[x[t]]+b*f[y[t]]+sh[r[x[t]], c[y[t]]])
            V = np.array([[Vx[i]+Vy[j]+Vz for j in (0, 1)] for i in (0, 1)]); i, j, k = np.unravel_index(V.argmax(), V.shape)
            if V[i, j, k] > V[r[w], c[w], f[w]]: r[w], c[w], f[w] = i, j, k
    return best


def simplest(x, y, z, a, b, pool, rng, restarts=80):
    """among maps that explain nearly as much as the best, take the one whose misses are simplest: most entries explained by the law plus one shift per block."""
    top = max(p[0] for p in pool); seen = {}
    for h, f in pool:
        if h >= .8*top: seen.setdefault(tuple(f), f)
    best = max((peel(x, y, z, a, b, f, rng) for f in seen.values()), key=lambda t: t[0]); n = len(seen)
    for _ in range(restarts):                              # disturb the best explanation along its own leftover shifts, then let it settle again
        if best[0] >= .995*len(x): break
        D = {int(q) for q in best[3] if q} or {int(rng.integers(1, N))}; d = int(rng.choice(sorted(D))); w = rng.random(N) < rng.choice([.15, .3, .6, 1.]); f = (best[1]+w*rng.integers(-1, 2, N)*d) % N
        e = peel(x, y, z, a, b, f, rng); n += 1
        if e[0] > best[0]: best = e
    return best+(n,)


def one(name, s):
    T, o, g = make(name, s); t0 = time.process_time(); rng = np.random.default_rng(s+50000); fit, val = np.arange(307, 921), np.arange(307); x, y, z = gx[g[fit]], gy[g[fit]], o[fit]
    h, law, f, seam, pool = deduce(x, y, z, rng); a, b = LAW[law]; W = (a*f[:, None]+b*f[None]) % N; D = (f[T]-W) % N; un = np.ones(N*N, bool); un[g] = False; U = un.reshape(N, N); one_name = np.bincount(f, minlength=N)[f] == 1
    hit = ((f[z]-W[x, y]) % N == 0) & one_name[z]; P, B = scope(x, y, hit, rng); say = P >= .5; right = (D == 0) & one_name[T]
    sh = np.zeros(4, int); res = (f[z]-W[x, y]) % N
    for k in range(4):
        q = res[B[x, y] == k]
        if len(q): sh[k] = np.bincount(q, minlength=N).argmax()
    v = (((f[o[val]]-W[gx[g[val]], gy[g[val]]]) % N == 0) & one_name[o[val]]).mean(); inv = len(set(f)) == N
    Yv = T.copy().ravel(); Yv[g] = o; r = Y.solve(Yv.reshape(N, N), g, 'GROUP'); pr = r['pred'].reshape(N, N)
    e2, f2, B2, s2, nc = simplest(x, y, z, a, b, pool, rng); D2 = (f2[T]-a*f2[:, None]-b*f2[None]) % N; u2 = np.bincount(f2, minlength=N)[f2] == 1; h2 = (D2 == 0) & u2[T]; P2, _ = scope(x, y, ((f2[z]-a*f2[x]-b*f2[y]) % N == 0) & u2[z], rng); X2, Y2 = gx[g[val]], gy[g[val]]
    peeled = dict(candidates=nc, fit_law=credit(x, y, z, a, b, f2)/len(x), fit_law_plus_shift=e2/len(x), val=float((((f2[o[val]]-a*f2[X2]-b*f2[Y2]-s2[B2[X2, Y2]]) % N == 0) & u2[o[val]]).mean()), law_alone=float(h2[U].mean()), law_plus_shift=float(((D2 == s2[B2]) & u2[T])[U].mean()), scope_acc=float(((P2 >= .5) == h2)[U].mean()), shifts=s2.tolist(), block_share=[float((B2 == k).mean()) for k in range(4)])
    truth = {}
    if name == 'Z2xZ24':                                   # control: the map a person would write down, pair (i, j) at 2j+i, scored by both choice rules
        q = np.random.default_rng(s).permutation(N); m = np.empty(N, int); m[q] = 2*(I % 24)+I//24; e = peel(x, y, z, 1, 1, m, rng); truth = dict(law=credit(x, y, z, 1, 1, m)/len(x), law_plus_shift=e[0]/len(x), best_found_law=h/len(x), best_found_law_plus_shift=e2/len(x))
    return dict(truth=truth, peeled=peeled, seam=seam, table=name, seed=s, law=law, one_to_one=inv, fit=h/len(x), val=float(v), unseen=float(right[U].mean()), scope_acc=float((say == right)[U].mean()), always_hit=float(right[U].mean()), coverage=float(say[U].mean()),
                precision=float(right[U & say].mean()) if (U & say).any() else None, with_shift=float(((D == sh[B]) & one_name[T])[U].mean()), shifts=sh.tolist(), block_rates=[float(right[U & (B == k)].mean()) if (U & (B == k)).any() else None for k in range(4)], leftover_one_shift=float(np.bincount(D[U & ~right], minlength=N).max()/max(1, (U & ~right).sum())), rival_refuses=r['refuted'], rival_right=float((pr == T)[U].mean()), sec=time.process_time()-t0)


TABLES = ('clean', 'typo:.01', 'typo:.05', 'typo:.1', 'typo:.2', 'swap:2', 'swap:18', 'swap:48', 'Z2xZ24', 'D24', 'region', 'scattered', 'isotope', 'random')
if __name__ == '__main__':
    seeds = range(6600+int(sys.argv[2]), 6610, 2)
    with open(sys.argv[1], 'x') as out:
        for t in TABLES:
            for s in seeds: print(json.dumps(one(t, s)), file=out, flush=True)
