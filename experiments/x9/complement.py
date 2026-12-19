"""X9-R2c (POST HOC, exploratory; asked by the owner after R2 was read): does the compiled network know things the stronger
baselines do not? Retrains R2's largest network with the same seed and code, then records every single answer.
Fresh evidence and questions on R2's 120 unfamiliar keys, plus 20 draws each of Johnson, Weitzman, rework.
Two measures. (1) Rescue: of the questions a baseline gets wrong, the share another arm gets right. (2) Fusion, the decisive
one: logistic weights on each arm's margin (scaled by its root mean square over the questions, no labels used). Base =
logs + expert + pool vote. Compare base with base + net, so noise added by a useless arm earns nothing. Weights per label
count are cross-fitted over keys (two halves); for the three named families they come from the 120 keys.
Forecasts (before running; 16 labels, 3 seeds):
 C1 (.70) unfamiliar keys: the net is right on >= 35% of the questions the pool vote gets wrong
 C2 (.35) unfamiliar keys: base + net beats base by >= 0.5 points, positive in all 3 seeds
 C3 (.15) same on Johnson
 C4 (.80) of the questions `expert` gets wrong, the pool vote rescues more than the net does
Smoke test (seed 99, 60 training steps) read before the run: an untrained net rescues ~50% by guessing, so rescue alone is
not evidence; only fusion is. Forecasts unchanged.
Positive control: base + full vote (knows the universe) must beat base. Negative control: base + untrained net must not."""
import sys, json, numpy as np, torch
sys.path.insert(0, 'experiments/x9')
import amortise as A, repr_pilot as P
C = (4, 16, 64); NQ = 400; ARMS = ('logs', 'expert', 'pool', 'net', 'untrained', 'full')
def margin(phi, a, b, y, at, bt):
    """diversity.learner, returning margins instead of accuracy"""
    U = phi(P.draw(np.random.default_rng(0), 2000)); mu = U.mean(0); sc = np.sqrt(((U - mu) ** 2).sum(1).mean()); g = lambda x: (phi(x) - mu) / sc
    X, Z = g(a), g(b); L = (1e-3, 1e-2, 1e-1, 1.); l = 1e-1
    if len(y) >= 8:
        fo = np.arange(len(y)) % 4; s = []
        for q in L:
            c = 0.
            for k in range(4): w = P.fit(X[fo != k], Z[fo != k], y[fo != k], q); z = np.clip((X[fo == k] - Z[fo == k]) @ w, -30, 30); c += np.sum(np.log1p(np.exp(-z * (2 * y[fo == k] - 1))))
            s.append(c)
        l = L[int(np.argmin(s))]
    return (g(at) - g(bt)) @ P.fit(X, Z, y, l)
def main(seed, out, steps):
    test, tr, ok = A.universe(seed); okk = torch.cat([ok, ok]); net, lab, sec = A.train(seed, tr[:16384], steps); torch.manual_seed(seed); unt = A.Net().eval(); rng = np.random.default_rng([seed, 31]); std = {}
    ix = torch.cat([tr[:16384], tr[:16384] + len(A.FT)])
    for k in ('logs', 'expert'):
        f = getattr(P, k); U = f(P.draw(np.random.default_rng(0), 2000)); mu, sd = U.mean(0), U.std(0) + 1e-9; std[k] = (lambda f, mu, sd: lambda x: (f(x) - mu) / sd)(f, mu, sd)
    M, Y, K = [], [], []
    for kind, i in [('grammar', int(i)) for i in test] + [(h, r) for h in ('johnson', 'weitzman', 'rework') for r in range(20)]:
        if kind == 'grammar': kv = lambda x: A.keyval(torch.tensor([i]), x[None])[0]
        else: q = rng.permutation(3); kv = lambda x: torch.tensor(P.HELD[kind](x.numpy()[:, q].astype(float)))
        a, b, qa, qb = A.items(rng, 64), A.items(rng, 64), A.items(rng, NQ), A.items(rng, NQ); y, yq = kv(a) < kv(b), kv(qa) < kv(qb)
        w, l = torch.where(y[:, None], a, b), torch.where(y[:, None], b, a); Sq = A.allsign(qa, qb); sg = torch.cat([Sq, ~Sq]).float(); Se = A.allsign(a, b) == y; m = []
        for c in C:
            with torch.no_grad(): n = [(lambda s: (s[:NQ] - s[NQ:]).numpy())(v(w[None, :c], l[None, :c], torch.cat([qa, qb])[None])[0]) for v in (net, unt)]
            fit = Se[:, :c].float().sum(1); fit = torch.cat([fit, c - fit]); fit[~okk] = -1; f = fit[ix]
            d = [margin(std[k], a[:c].numpy().astype(float), b[:c].numpy().astype(float), y[:c].numpy().astype(float), qa.numpy().astype(float), qb.numpy().astype(float)) for k in ('logs', 'expert')]
            m.append(np.stack([*d, sg[ix[f == f.max()]].mean(0).numpy() - .5, *n, sg[fit == fit.max()].mean(0).numpy() - .5]))
        M.append(np.stack(m)); Y.append(yq.numpy()); K.append(kind)
    np.savez_compressed(out, M=np.stack(M).astype(np.float32), Y=np.stack(Y), K=np.array(K), arms=ARMS, C=C, seed=seed, sec=sec); print('seed', seed, 'done', round(sec), 's', flush=True)
def score(files):
    R = [np.load(f) for f in files]; Z = {}
    def acc(m, y): return np.where(m == 0, .5, (m > 0) == y)
    def feats(M, use): return np.stack([M[:, ARMS.index(u)] / (np.sqrt((M[:, ARMS.index(u)] ** 2).mean(1, keepdims=True)) + 1e-9) for u in use], -1)
    def lr(X, y): n = X.shape[-1]; X = X.reshape(-1, n); return P.fit(X, np.zeros_like(X), y.reshape(-1).astype(float), 1.)
    for ci, c in enumerate(C):
        for kind in ('grammar', 'johnson', 'weitzman', 'rework'):
            rows = {}
            for r in R:
                g = r['K'] == 'grammar'; s = r['K'] == kind; M = r['M'][:, ci].astype(float); Y = r['Y']; a = {u: acc(M[s][:, i], Y[s]) for i, u in enumerate(ARMS)}; d = {u: 100 * v.mean() for u, v in a.items()}
                for b in ('expert', 'pool'):
                    for o in ('net', 'pool', 'expert', 'logs', 'untrained'):
                        if o != b: d[f'{o} right | {b} wrong'] = 100 * a[o][a[b] < .5].mean()
                base = ['logs', 'expert', 'pool']
                for n, use in (('base', base), ('base+net', base + ['net']), ('base+untrained', base + ['untrained']), ('base+full', base + ['full'])):
                    if kind == 'grammar':
                        h = np.arange(g.sum()) % 2; Mg, Yg = feats(M[g], use), Y[g]; d['F ' + n] = 100 * np.mean([acc(Mg[h == k] @ lr(Mg[h != k], Yg[h != k]), Yg[h == k]).mean() for k in (0, 1)])
                    else: d['F ' + n] = 100 * acc(feats(M[s], use) @ lr(feats(M[g], use), Y[g]), Y[s]).mean()
                for k, v in d.items(): rows.setdefault(k, []).append(v)
            print(f'== {kind}, {c} labels'); Z[kind, c] = rows
            for k, v in rows.items(): print(f'  {k:32s}{np.mean(v):7.2f}   per seed {np.round(v, 2)}')
            for e in ('net', 'untrained', 'full'): v = np.subtract(rows[f'F base+{e}'], rows['F base']); print(f'  GAIN from adding {e:16s}{v.mean():+7.2f}   per seed {np.round(v, 2)}')
    g, j = Z['grammar', 16], Z['johnson', 16]; gain = lambda z: np.subtract(z['F base+net'], z['F base']); E = dict(C1=(np.mean(g['net right | pool wrong']) >= 35, .7), C2=(gain(g).mean() >= .5 and (gain(g) > 0).all(), .35), C3=(gain(j).mean() >= .5 and (gain(j) > 0).all(), .15), C4=(np.mean(g['pool right | expert wrong']) > np.mean(g['net right | expert wrong']), .8))
    for k, (x, p) in E.items(): print(k, bool(x), f'(p={p})')
    print('Brier', round(float(np.mean([(p - x) ** 2 for x, p in E.values()])), 3))
if __name__ == '__main__':
    if sys.argv[1] == 'score': score(sys.argv[2:])
    else: main(int(sys.argv[2]), sys.argv[1], int(sys.argv[3]))
