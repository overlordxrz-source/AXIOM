"""FILEWAYS, step 2. Does structure help in close calls between two ways of packing a file, when it is learned on other kinds of files only?
python judge.py OUT.json FILE.npz[,FILE.npz] JUDGED_FIELDS(comma, or all) [learner krr|knn] [lam]
A question = one file, d = mean size difference (bits per byte) of the two ways over its 64 chunks. A try = both ways on one random chunk."""
import sys, json, itertools, warnings, numpy as np; warnings.filterwarnings('ignore')
A, B = 0, 2                                              # references against bits_text
LOOKN = 10
GRID = np.array([1, 2, 3, 4, 6, 8, 12, 16, 24, 32]); KS = np.array([0, .25, .5, 1, 2, 4, 8, 16, 32]); N = 8; BINS = 4; PER = 200; R = 200
rng = np.random.default_rng(20261230)


class KRR:
    def __init__(s, X, Y, lam):
        s.m, s.s = X.mean(0), X.std(0) + 1e-6; s.X = (X - s.m) / s.s; q = s.sq(s.X); s.g = 1 / np.median(q[q > 0]); s.mu = Y.mean(0)
        s.a = np.linalg.solve(np.exp(-s.g * q) + lam * np.eye(len(X)), Y - s.mu)

    def sq(s, Z): return np.maximum((Z ** 2).sum(1)[:, None] + (s.X ** 2).sum(1)[None] - 2 * Z @ s.X.T, 0)
    def __call__(s, Z): return np.exp(-s.g * s.sq((Z - s.m) / s.s)) @ s.a + s.mu


class KNN(KRR):
    def __init__(s, X, Y, lam): s.m, s.s = X.mean(0), X.std(0) + 1e-6; s.X = (X - s.m) / s.s; s.Y = Y
    def __call__(s, Z): return s.Y[np.argpartition(s.sq((Z - s.m) / s.s), 25, 1)[:, :25]].mean(1)


def fit(P, fields, cols, L, lam):
    """same number of chunks from every field, files drawn first; two targets: who leads (clipped d) and how close (log of |d|)"""
    X, Y = [], []
    for f in fields:
        i = rng.choice(np.flatnonzero(P['f'] == f), PER); c = rng.integers(0, 64, PER)
        X.append(P['x'][i, c][:, cols]); Y.append(np.c_[np.clip(P['d'][i] / .1, -1, 1), np.log(np.abs(P['d'][i]) + .002)])
    return L(np.concatenate(X), np.concatenate(Y), lam)


def predict(M, P, idx, cols): return M(P['x'][idx][:, :, cols].reshape(len(idx) * 64, -1)).reshape(len(idx), 64, 2)


def play(P, idx, pred, base, ks, ns, seed):
    """expected loss per file for every number of tries in ns and every k in ks: decide by n*mean + k*.1*lead. pred None: the usual winner's lead"""
    r = np.random.default_rng(seed); D = P['D'][idx]; d = P['d'][idx]; I = np.arange(len(idx))[:, None]; mx = int(max(ns))
    look = r.integers(0, 64, (len(idx), R)); lead = np.full((len(idx), R), base) if pred is None else pred[I, look, 0]
    t = np.cumsum(D[I[:, :, None], r.integers(0, 64, (len(idx), R, max(mx, 1)))], 2); out = np.empty((len(ns), len(ks), len(idx)))
    for a, n in enumerate(ns):
        s = 0 if n == 0 else t[:, :, n - 1]
        for b, k in enumerate(ks): out[a, b] = np.abs(d) * (((s + k * .1 * lead) > 0) != (d > 0)[:, None]).mean(1)
    return out, look


def self_allot(P, tr, idx, G, base, ks, ns):
    """the strongest rival: no relation, two tries first, the rest allotted by how close those two look (same bins, grid and budget)"""
    def sim(ix, seed):
        r = np.random.default_rng(seed); D = P['D'][ix]; d = P['d'][ix]; I = np.arange(len(ix))[:, None, None]
        t = np.cumsum(D[I, r.integers(0, 64, (len(ix), R, int(GRID[-1])))], 2); n = [int(v) for v in GRID if v >= 2]
        return np.abs(t[:, :, 1] / 2), np.stack([np.abs(d)[:, None] * (((t[:, :, v - 1] + ks[list(ns).index(v)] * .1 * base) > 0) != (d > 0)[:, None]) for v in n]), np.array(n)
    c, w, n = sim(tr, 3); f = P['f'][tr]; eq = lambda v: np.mean([v[f == h].mean() for h in G])
    cut = np.quantile(np.concatenate([rng.choice(c[f == h].ravel(), 4000) for h in G]), np.arange(1, BINS) / BINS); b = np.digitize(c, cut)
    share = [eq((b == j).mean(1)) for j in range(BINS)]; curve = [[eq(((b == j) * w[a]).mean(1)) for a in range(len(n))] for j in range(BINS)]
    opt = min((sum(curve[j][q[j]] for j in range(BINS)), q) for q in itertools.product(range(len(n)), repeat=BINS) if sum(share[j] * n[q[j]] for j in range(BINS)) <= N + 1e-9)[1]
    c, w, n = sim(idx, 4); b = np.digitize(c, cut)
    return sum((b == j) * w[opt[j]] for j in range(BINS)).mean(1).tolist(), sum((b == j) * n[opt[j]] for j in range(BINS)).mean(1).tolist(), n[list(opt)].tolist()


def run(P, judged, L, lam, shuffle=False):
    nf = P['x'].shape[2]; look_c, build_c = np.arange(LOOKN), np.arange(LOOKN, nf); allf = sorted(set(P['f'])); res = []
    if shuffle:
        P = dict(P); P['x'] = P['x'][rng.permutation(len(P['x']))]
    for g in judged:
        G = [h for h in allf if h != g]; idx = np.flatnonzero(P['f'] == g); row = dict(field=g, d=P['d'][idx].tolist())
        eq = lambda v: np.mean([v[P['f'][tr] == h].mean() for h in G])                    # fields count equally
        tr = np.flatnonzero(P['f'] != g); base = np.mean([np.clip(P['d'][P['f'] == h] / .1, -1, 1).mean() for h in G]); ns = np.r_[0, GRID]
        Ltr, _ = play(P, tr, None, base, KS, ns, 1); wT = np.array([[eq(Ltr[a, b]) for b in range(len(KS))] for a in range(len(ns))]); kT = wT.argmin(1)
        Lte, _ = play(P, idx, None, base, KS, ns, 2); row['T'] = [Lte[a, kT[a]].tolist() for a in range(len(ns))]
        row['usual_hit'] = ((base > 0) == (P['d'][idx] > 0)).astype(float).tolist()
        row['self_allot'], row['self_tries'], row['self_plan'] = self_allot(P, tr, idx, G, base, KS[kT], ns)
        for name, cols in (('look', look_c), ('build', build_c)):
            M = fit(P, G, cols, L, lam); pr = predict(M, P, idx, cols); oof = np.empty((len(tr), 64, 2))
            for h in G: j = np.flatnonzero(P['f'][tr] == h); oof[j] = predict(fit(P, [q for q in G if q != h], cols, L, lam), P, tr[j], cols)
            row[name + '_hit'] = ((pr[:, :, 0] > 0) == (P['d'][idx] > 0)[:, None]).mean(1).tolist()
            a1, _ = play(P, tr, oof, base, KS, ns, 1); k = np.array([[eq(a1[a, b]) for b in range(len(KS))] for a in range(len(ns))]).argmin(1)
            a2, _ = play(P, idx, pr, base, KS, ns, 2); row[name + '_plus'] = [a2[a, k[a]].tolist() for a in range(len(ns))]
            # effort follows closeness only; the decision uses the usual winner's lead, never this relation's
            cut = np.quantile(np.concatenate([oof[P['f'][tr] == h][:, :, 1][rng.integers(0, (P['f'][tr] == h).sum(), 400), rng.integers(0, 64, 400)] for h in G]), np.arange(1, BINS) / BINS)
            bt = np.digitize(oof[:, :, 1], cut); best = np.array([[Ltr[a, kT[a]] for a in range(1, len(ns))]])[0]                 # tries x files
            share = np.array([eq((bt == b).mean(1)) for b in range(BINS)]); curve = np.array([[eq((bt == b).mean(1) * best[a]) for a in range(len(GRID))] for b in range(BINS)])
            opt = min((sum(curve[b, c[b]] for b in range(BINS)), c) for c in itertools.product(range(len(GRID)), repeat=BINS) if sum(share[b] * GRID[c[b]] for b in range(BINS)) <= N + 1e-9)[1]
            be = np.digitize(pr[:, :, 1], cut); W = np.array([(be == b).mean(1) for b in range(BINS)])                              # bins x files
            row[name + '_allot'] = sum(W[b] * np.array(row['T'][1 + opt[b]]) for b in range(BINS)).tolist(); row[name + '_tries'] = sum(W[b] * GRID[opt[b]] for b in range(BINS)).tolist(); row[name + '_plan'] = GRID[list(opt)].tolist()
        res.append(row)
    return res


def summary(res, seed=0, B_=2000):
    r = np.random.default_rng(seed); d = [np.abs(np.array(x['d'])) for x in res]; F = len(res); ns = np.r_[0, GRID]
    pool = np.concatenate(d); cut = {q: np.quantile(pool, q) for q in (.1, .2)}

    def stats(ix):
        o = {}; fm = lambda get: np.mean([np.mean(get(x)[i]) for x, i in zip(res, ix)])
        for q, c in cut.items():
            m = [i[d[a][i] <= c] for a, i in enumerate(ix)]; cat = lambda key: np.concatenate([np.array(x[key])[i] for x, i in zip(res, m)]).mean()
            for key in ('usual_hit', 'look_hit', 'build_hit'): o[f'{key}@{q}'] = cat(key)
            o[f'build-usual@{q}'] = o[f'build_hit@{q}'] - o[f'usual_hit@{q}']; o[f'build-look@{q}'] = o[f'build_hit@{q}'] - o[f'look_hit@{q}']
        for key in ('usual_hit', 'look_hit', 'build_hit'): o[key + '@all'] = fm(lambda x: np.array(x[key]))
        T = np.array([fm(lambda x: np.array(x['T'][a])) for a in range(len(ns))])
        for name in ('self', 'look', 'build'):
            tr = fm(lambda x: np.array(x[name + '_tries'])); al = fm(lambda x: np.array(x[name + '_allot'])); o[name + '_tries'] = tr
            o[name + '_allot_saves'] = 1 - al / np.interp(tr, ns, T)                                   # against equal tries at the same average number
            if name == 'self': continue
            for n in (1, 2, 4, 8, 16, 32): o[f'{name}_free@{n}'] = 1 - fm(lambda x: np.array(x[name + '_plus'][list(ns).index(n)])) / T[list(ns).index(n)]
            for n in (2, 3, 4, 8, 16): o[f'{name}_paid@{n}'] = 1 - np.interp(n - 1, ns, [fm(lambda x: np.array(x[name + '_plus'][a])) for a in range(len(ns))]) / T[list(ns).index(n)]
        return o
    p = stats([np.arange(len(x)) for x in d]); bs = [stats([r.integers(0, len(x), len(x)) for x in d]) for _ in range(B_)]
    fs = []
    for _ in range(B_ // 2):                                                                     # fields drawn too
        j = r.integers(0, F, F); keep = res, d
        res2 = [res[a] for a in j]; d2 = [d[a] for a in j]; res, d = res2, d2; fs.append(stats([r.integers(0, len(x), len(x)) for x in d])); res, d = keep
    q = lambda Z, k: [float(v) for v in np.nanquantile([z[k] for z in Z], [.025, .975])]
    return {k: [float(p[k]), q(bs, k), q(fs, k)] for k in p}


if __name__ == '__main__':
    out, files, judged = sys.argv[1:4]; L = dict(krr=KRR, knn=KNN)[sys.argv[4] if len(sys.argv) > 4 else 'knn']; lam = float(sys.argv[5]) if len(sys.argv) > 5 else 1.
    Z = [np.load(f) for f in files.split(',')]; S = np.concatenate([z['size'] for z in Z]).astype(float) * 8 / 4096
    P = dict(f=np.concatenate([z['field'] for z in Z]), x=np.concatenate([z['desc'] for z in Z]).astype(float), D=S[:, :, A] - S[:, :, B]); P['d'] = P['D'].mean(1)
    keep = P['d'] != 0; P = {k: v[keep] for k, v in P.items()}; judged = sorted(set(P['f'])) if judged == 'all' else judged.split(',')
    print('files', {f: int((P['f'] == f).sum()) for f in sorted(set(P['f']))}, 'exact ties dropped', int((~keep).sum()))
    J = {}
    for tag, sh in (('real', False), ('wrong files', True)):
        res = run(P, judged, L, lam, sh); s = summary(res); J[tag] = dict(rows=res, summary=s); print(f'== {tag}')
        for x in res:
            dd = np.abs(np.array(x['d'])); c = np.quantile(np.concatenate([np.abs(np.array(y['d'])) for y in res]), .1); m = dd <= c
            print(f"  {x['field']:14s} n {len(dd):4d} close {m.sum():3d} first way better {np.mean(np.array(x['d']) < 0):.2f} hit all: usual {np.mean(x['usual_hit']):.2f} look {np.mean(x['look_hit']):.2f} build {np.mean(x['build_hit']):.2f} close: build {np.array(x['build_hit'])[m].mean() if m.any() else np.nan:.2f} plan {x['build_plan']} tries {np.mean(x['build_tries']):.1f} loss at 8 {np.mean(x['T'][6]):.5f} allot {np.mean(x['build_allot']):.5f} by itself {np.mean(x['self_allot']):.5f} at {np.mean(x['self_tries']):.1f}")
        for k, (v, a, b) in s.items(): print(f'  {k:22s} {v:7.3f}  [{a[0]:.3f}, {a[1]:.3f}]  fields too [{b[0]:.3f}, {b[1]:.3f}]')
    json.dump(J, open(out, 'w'))
