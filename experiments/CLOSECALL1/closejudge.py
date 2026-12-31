"""CLOSECALL1, step 2. A question: on which of two ways do most pieces of this file go better? d = share of pieces for the first minus share for the second. A try shows the winner on one piece drawn by lot (price c),
stop at any time, then choose; the worse way costs |d|. Every bill is exact (backward calculation), nothing is drawn. A relation changes only what is believed before the first try.
closejudge.py made_up | practice | deciding"""
import sys, os, time, numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(HERE, '..', '..', 'results', 'CLOSECALL1')
D = np.linspace(-1, 1, 201); PW = np.clip((1 + D) / 2, .0025, .9975); CLOSE = .1; NEAR, CAPF, Q, LAM = 15, 5, 8, .3; MAIN = 1e-3
def costs(pi, c):
    """best plan for belief pi over D; returns its expected bill, in tries, at every true d"""
    from scipy.special import gammaln
    N = int(8 * c ** (-2 / 3)); h = np.arange(N + 1.); P = np.exp((gammaln(N + 1) - gammaln(h + 1) - gammaln(N - h + 1))[:, None] + h[:, None] * np.log(PW) + (N - h)[:, None] * np.log(1 - PW)) * pi
    A = np.stack([P @ np.maximum(D, 0), P @ np.maximum(-D, 0), P.sum(1)]); V = np.minimum(A[0], A[1]); plan = [None] * N; side = [None] * (N + 1); side[N] = A[0] >= A[1]
    for n in range(N - 1, -1, -1):
        v = np.arange(1., n + 2) / (n + 1); u = v[::-1]; A = A[:, :-1] * u + A[:, 1:] * v; go = c * A[2] + V[:-1] * u + V[1:] * v; st = np.minimum(A[0], A[1]); k = np.flatnonzero(go < st - 1e-15 * A[2]); side[n] = A[0] >= A[1]; plan[n] = (k[0], k[-1] + 1) if len(k) else (0, 0); V = np.minimum(st, go)
    lose = np.stack([np.maximum(D, 0), np.maximum(-D, 0)]) / c; lo, G = 0, np.zeros((0, 201))              # only states where one goes on are kept; side True = first way chosen, loses if d < 0
    for n in range(N - 1, -1, -1):
        a, b = plan[n]
        if b == a: lo, G = 0, np.zeros((0, 201)); continue
        E = np.where(side[n + 1][a:b + 1, None], lose[1], lose[0]); x, y = max(a, lo), min(b + 1, lo + len(G))
        if y > x: E[x - a:y - a] = G[x - lo:y - lo]
        G = 1 + PW * E[1:] + (1 - PW) * E[:-1]; lo = a
    return G[0] if len(G) else np.where(side[0][0], lose[1], lose[0])
def spread(i, w):                                          # weighted histogram over D, smoothed, 5% spread evenly
    x = np.arange(-300, 301); k = np.exp(-(x / 3) ** 2 / 2); g = np.convolve(np.bincount(i, w, 201), k)[300:501]; return .95 * g / g.sum() + .05 / 201
def size_only(cls, pool):                                  # what the class says about |d|; who leads at that |d| as in the pool
    f = lambda p: (p + p[::-1]) / 2
    return f(cls) * pool / f(pool)
def job(a): return costs(*a)
def predict(r, dist, y, fld, w, train, ask, own=False):
    """two learners, averaged: mean y of the nearest files (at most CAPF per field), and a ridge on ranked traits; every field weighs the same. Unless own, a file's own field never helps"""
    out = np.zeros(len(ask)); tr = np.flatnonzero(train); X = np.c_[np.ones(len(r)), r - .5, (r - .5) ** 2]
    for j, i in enumerate(ask):
        got, n = [], {}
        for k in dist[i]:
            if not train[k] or (not own and fld[k] == fld[i]) or k == i or n.get(fld[k], 0) >= CAPF: continue
            n[fld[k]] = n.get(fld[k], 0) + 1; got.append(y[k])
            if len(got) == NEAR: break
        out[j] = np.mean(got)
    lin = np.zeros(len(ask)); pen = np.diag([0.] + [LAM] * (X.shape[1] - 1)); fa = fld[ask]
    for f in ([None] if own else np.unique(fa)):
        k = tr if own else tr[fld[tr] != f]; W = w[k][:, None] * X[k]; q = np.ones(len(ask), bool) if own else fa == f; lin[q] = X[ask][q] @ np.linalg.solve(W.T @ X[k] + pen, W.T @ y[k])
    return (out + lin) / 2
def beliefs(d, t, fld, text, full=True):
    """for one race: the plans' beliefs and, for every file, which plan each relation hands it"""
    i = np.round(d * 100).astype(int) + 100; F = np.unique(fld); B, who = [], {r: np.zeros(len(d), int) for r in ('none', 'look', 'look+side', 'text or not', 'kind', 'kind+side', 'look, kind known', 'none, kind known')[:8 if full else 2]}
    r = np.argsort(np.argsort(t + 1e-9 * np.random.default_rng(0).random(t.shape), 0), 0) / len(t); dist = np.argsort(((r[:, None] - r[None]) ** 2).sum(2), 1)
    w = np.zeros(len(d)); half = np.zeros(len(d), bool)
    for f in F: w[fld == f] = 1 / (fld == f).sum(); half[np.flatnonzero(fld == f)[::2]] = True
    def add(p): B.append(p); return len(B) - 1
    for f in F:
        tr, te = fld != f, np.flatnonzero(fld == f); a = np.flatnonzero(tr); pool = spread(i[tr], w[tr]); who['none'][te] = add(pool)
        for r_, y in (('look', np.abs(d)), ('look+side', d))[:2 if full else 1]:
            m = predict(r, dist, y, fld, w, tr, a); cut = np.quantile(m, np.arange(1, Q) / Q); ca, ct = np.searchsorted(cut, m), np.searchsorted(cut, predict(r, dist, y, fld, w, tr, te))
            for q in range(Q): s = spread(i[a[ca == q]], w[a[ca == q]]) if (ca == q).any() else pool; who[r_][te[ct == q]] = add(size_only(s, pool) if r_ == 'look' else s)
        if full:
            for q in (False, True):
                k = tr & (text == q)
                if (text[te] == q).any(): who['text or not'][te[text[te] == q]] = add(size_only(spread(i[k], w[k]), pool) if k.any() else pool)
            s = spread(i[te], w[te]); who['kind'][te] = add(size_only(s, pool)); who['kind+side'][te] = add(s)
    if full:
        for q in (False, True):                            # own kind known: learned on one half of every kind, used on the other
            tr = half == q; te = np.flatnonzero(~tr); a = np.flatnonzero(tr); pool = spread(i[tr], w[tr]); y = np.abs(d); who['none, kind known'][te] = add(pool); m = predict(r, dist, y, fld, w, tr, a, True); cut = np.quantile(m, np.arange(1, Q) / Q); ca, ct = np.searchsorted(cut, m), np.searchsorted(cut, predict(r, dist, y, fld, w, tr, te, True))
            for z in range(Q): who['look, kind known'][te[ct == z]] = add(size_only(spread(i[a[ca == z]], w[a[ca == z]]), pool) if (ca == z).any() else pool)
    return np.array(B), who
def judge(P, d, t, fld, text, c=MAIN, full=True, seed=0, boot=1000):
    R = d.shape[1]; bw = [beliefs(d[:, j], t[:, j] if t.ndim == 3 else t, fld, text, full) for j in range(R)]; res = P.map(job, [(b, c) for B, _ in bw for b in B], 4); at = 0; bill = {}; idx = np.round(d * 100).astype(int) + 100
    for j, (B, who) in enumerate(bw):
        C = np.array(res[at:at + len(B)]); at += len(B)
        for r, k in who.items(): bill.setdefault(r, np.zeros(d.shape))[:, j] = C[k, idx[:, j]]
    if full:
        o = P.map(job, [(np.where(np.isclose(np.abs(D), x), 1., 0) / (1 if x == 0 else 2), c) for x in D[100:]], 4); o = np.array(o); bill['|d| exactly'] = o[np.abs(idx - 100), idx]
    F = np.unique(fld); rng = np.random.default_rng(seed); near = np.abs(d) <= CLOSE; where = [np.flatnonzero(fld == f) for f in F]
    base = lambda r: 'none, kind known' if r == 'look, kind known' else 'none'                                  # each look against a rival who learned from the same files
    def share(draw):
        a = {r: np.mean([bill[r][w].mean(0) for w in draw], 0) for r in bill}; cl = {r: np.mean([((bill[base(r)] - bill[r]) * near)[w].mean(0) for w in draw], 0) / a[base(r)] for r in bill}
        return {r: np.concatenate([1 - a[r] / a[base(r)], cl[r]]) for r in bill}
    point = share(where); bs = [share([rng.choice(where[g], len(where[g])) for g in rng.integers(0, len(F), len(F))]) for _ in range(boot)]; out = {}
    for r in bill:
        if r == 'none': continue
        b = np.array([x[r] for x in bs]); m = b[:, :R].mean(1); cl = b[:, R:].mean(1); pr = point[r]
        out[r] = dict(share=pr[:R].mean(), lo=np.quantile(m, .025), hi=np.quantile(m, .975), close=pr[R:].mean(), clo=np.quantile(cl, .025), chi=np.quantile(cl, .975), races=pr[:R], rlo=np.quantile(b[:, :R], .025, 0), rhi=np.quantile(b[:, :R], .975, 0))
    def verdict(x): return 'HELD' if x['lo'] > 0 and x['clo'] > 0 and x['share'] >= .01 else 'FAILED' if x['hi'] < .01 or x['chi'] < 0 else 'OPEN'
    def hopeless(x): return 'HELD' if x['clo'] > 0 and x['close'] >= .01 else 'FAILED' if x['chi'] < .01 else 'OPEN'
    v = '1 other kinds: ' + verdict(out['look']) + (', 2 own kind known: ' + verdict(out['look, kind known']) + ', 3 of it in close files: ' + hopeless(out['look, kind known']) if full else '')
    return dict(v=v, out=out, bill=np.mean([bill['none'][w].mean(0) for w in where], 0), near=np.mean([near[w].mean(0) for w in where], 0), fields={f: 1 - np.mean(bill['look'][w].mean(0) / bill['none'][w].mean(0)) for f, w in zip(F, where)})
def show(z, names):
    print(f"  {z['v']}   bill without, tries: {z['bill'].round(1)}  close files (|d| <= {CLOSE}): {z['near'].round(2)}")
    for r, x in z['out'].items(): print(f"  {r:<12} saves {100 * x['share']:+6.1f}% [{100 * x['lo']:+.1f},{100 * x['hi']:+.1f}], in close files {100 * x['close']:+5.1f} [{100 * x['clo']:+.1f},{100 * x['chi']:+.1f}] | " + ' '.join(f"{n} {100 * s:+.1f} [{100 * a:+.0f},{100 * b:+.0f}]" for n, s, a, b in zip(names, x['races'], x['rlo'], x['rhi'])))
    print('  by field (look):', ' '.join(f'{f} {100 * s:+.0f}' for f, s in z['fields'].items()), flush=True)
def made_up(case, rng, F=15, n=100, R=6, K=12):
    fld = np.repeat(np.arange(F), n); t = rng.normal(0, 1, (F, K))[fld] + rng.normal(0, 1, (F * n, K)); d = np.zeros((F * n, R))
    for j in range(R):
        w = rng.normal(0, 1, K); own = rng.normal(0, 1, (F, K)); z = {'shared': t @ w, 'weak': t @ w, 'local': (t * own[fld]).sum(1), 'none': rng.normal(0, 1, (F, K))[fld] @ w + rng.normal(0, 1, (F * n, K)) @ w, 'side only': rng.normal(0, 1, (F, K))[fld] @ w + rng.normal(0, 1, (F * n, K)) @ w}[case]
        z = z / z.std() + rng.normal(0, 2.5 if case == 'weak' else .6, len(z)); a = np.argsort(np.argsort(z)) / len(z); a = a ** 1.5; s = np.sign(t @ rng.normal(0, 1, K) + rng.normal(0, 1, len(z))) if case == 'side only' else np.sign(rng.normal(0, 1, F)[fld] + rng.normal(0, 1, len(z)))
        d[:, j] = np.round(s * a, 2)
    return d, t, fld
def load(which):
    from races import RACES
    z = np.load(os.path.join(RES, which + '.npz')); fld, x, t = z['field'], z['x'], z['t']; d = np.zeros(x.shape[::2])
    for j in range(x.shape[2]):
        F = np.unique(fld); v = np.concatenate([x[fld == f][:, :, j].ravel() for f in F]); w = np.concatenate([np.full(200 * (fld == f).sum(), 1 / (fld == f).sum()) for f in F]); o = np.argsort(v); m = v[o][np.searchsorted(np.cumsum(w[o]), w.sum() / 2)]
        s = np.sign(x[:, :, j] - m); s[s == 0] = np.where(np.arange(200) % 2, 1, -1)[None].repeat(len(s), 0)[s == 0]; d[:, j] = np.round(-s.mean(1), 2)
    return d, t, fld, (t[:, 0] < .05) & (t[:, 1] < .05), RACES
if __name__ == '__main__':
    t0 = time.time()
    with Pool(6) as P:
        if sys.argv[1] == 'made_up':
            for case in ('shared', 'weak', 'local', 'none', 'side only'):  # restored after the run: the log was made in two goes, the last with 'side only' alone
                Z = [judge(P, *made_up(case, np.random.default_rng(900 + k)), None, full=False, boot=400) for k in range(6)]; v = [z['v'] for z in Z]; print(f"made-up, {case}: {({x: v.count(x) for x in dict.fromkeys(v)})}; saves", *(f"{100 * z['out']['look']['share']:+.1f}% [{100 * z['out']['look']['lo']:+.1f},{100 * z['out']['look']['hi']:+.1f}]" for z in Z), '| in close files', *(f"{100 * z['out']['look']['close']:+.1f}" for z in Z), flush=True)
        elif sys.argv[1] == 'made_up_full':
            for case in ('local', 'none', 'side only', 'shared'):
                for k in range(3): d, t, fld = made_up(case, np.random.default_rng(950 + k)); z = judge(P, d, t, fld, t[:, 0] > 0, boot=400); x = z['out']['look, kind known']; print(f"made-up, {case}: {z['v']} | own kind known saves {100 * x['share']:+.1f}% [{100 * x['lo']:+.1f},{100 * x['hi']:+.1f}], in close files {100 * x['close']:+.1f} [{100 * x['clo']:+.1f},{100 * x['chi']:+.1f}]; other kinds {100 * z['out']['look']['share']:+.1f}", flush=True)
        else:
            d, t, fld, text, names = load(sys.argv[1])
            if sys.argv[1] == 'practice':
                for noise in (.05, .15, .4):               # planted: one more trait tells |d| with an error, in the real practice files
                    z = judge(P, d, np.stack([np.c_[t[:, :0], np.abs(d[:, j]) + np.random.default_rng(j).normal(0, noise, len(d)), t[:, :3]] for j in range(6)], 1), fld, None, full=False); x = z['out']['look']; print(f"planted in practice files, |d| told with error {noise}: {z['v']} saves {100 * x['share']:+.1f}% [{100 * x['lo']:+.1f},{100 * x['hi']:+.1f}], in close files {100 * x['close']:+.1f} [{100 * x['clo']:+.1f},{100 * x['chi']:+.1f}]", flush=True)
            for c in (1e-3, 1e-2, 1e-4): print(f'{sys.argv[1]}, price {c:.0e}' + (' (decides)' if c == MAIN else '')); show(judge(P, d, t, fld, text, c), names); print(f'  {time.time() - t0:.0f} s', flush=True)
