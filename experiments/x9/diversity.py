"""X9-R1 (exploratory, after R0 was read; Johnson, Weitzman and rework are therefore DEVELOPMENT families).
Does the representation keep improving as experience gets more diverse, up to 256 families, and does diversity beat volume
at a fixed number of labels? Curriculum: random keys from a generic expression grammar over u, v, w (leaves u, v, w, 1-u,
1-v, 1-w; ops + - * /; depth <= 2; no min, max, if or log). A curriculum key is dropped if it agrees with a held-out key on
>= 95% of pairs under any role assignment or sign. Johnson's split cannot be written in this grammar.
Second change: the learner no longer rescales each feature (that erased what training says about which directions matter).
It centres phi and divides by one global scale. Hand-made features are standardised inside their own phi. `w`-arms also
multiply phi by the square root of the readout covariance learned over the curriculum (what past problems needed).
Forecasts (before running), mean of the 3 families, 16 labels unless stated; k families, 2000 labels each:
 D1 (.65) phi256w beats phi7w by >= 2 points          D2 (.50) phi256w beats logs by >= 2 points, >= 7/8 seeds
 D3 (.55) phi256w beats expert at 64 labels           D4 (.60) at 14,000 labels in total, 64 families beat 7
 D5 (.50) phi256w beats logs on Johnson               D6 (.60) the w-arm beats the plain arm at k = 256
 D7 (.35) phi256w reaches 95% with at most half the labels of the best hand-made arm on Weitzman and rework (median)
 D8 (.70) curve over k = 1, 4, 16, 64, 256 is monotone (w-arms)
Stop: if D1 and D2 both miss, more diversity of this kind does not buy better seeing here."""
import sys, json, time, numpy as np, torch
sys.path.insert(0, 'experiments/x9')
import repr_pilot as P
torch.set_num_threads(1); D, M, CTX = P.D, P.M, (2, 4, 8, 16, 32, 64, 128, 256); HELD = {k: P.HELD[k] for k in ('johnson', 'weitzman', 'rework')}
LV = [lambda x, j=j: x[:, j] for j in range(3)] + [lambda x, j=j: 1 - x[:, j] for j in range(3)]
def expr(rng, d):
    if d == 0 or (d < 2 and rng.random() < .35): i = int(rng.integers(6)); return LV[i], 'uvwUVW'[i]
    (f, a), (g, b) = expr(rng, d - 1), expr(rng, d - 1); op = '+-*/'[int(rng.integers(4))]
    h = {'+': lambda x: f(x) + g(x), '-': lambda x: f(x) - g(x), '*': lambda x: f(x) * g(x), '/': lambda x: f(x) / np.where(np.abs(g(x)) < 1e-3, 1e-3, g(x))}[op]; return h, f'({a}{op}{b})'
def curriculum(seed, n):
    rng = np.random.default_rng([seed, 11]); a, b = P.draw(rng, 3000), P.draw(rng, 3000); HL = [k(a) < k(b) for k in HELD.values()]; out = []; seen = set(); dropped = 0
    while len(out) < n:
        f, s = expr(rng, 2)
        if s in seen: continue
        seen.add(s); ya = f(a); yb = f(b)
        if np.mean(np.abs(ya - yb) < 1e-9) > .01: continue           # constant or degenerate
        if any(abs(np.mean((f(a[:, q]) < f(b[:, q])) == h) - .5) >= .45 for q in P.QS for h in HL): dropped += 1; continue
        out.append((f, s))
    return out, dropped
def train(seed, keys, n_each, steps=4000, F=16, B=128):
    torch.manual_seed(seed); rng = np.random.default_rng([seed, 78]); net = P.Net(); K = len(keys)
    if not K: return net, None, 0, 0.
    t = time.time(); a = P.draw(rng, K * n_each).reshape(K, n_each, D); b = P.draw(rng, K * n_each).reshape(K, n_each, D); y = np.stack([k(a[i]) < k(b[i]) for i, (k, _) in enumerate(keys)])
    a, b, y = (torch.tensor(z, dtype=torch.float32) for z in (a, b, y)); W = torch.nn.Parameter(torch.randn(K, M) * .1); opt = torch.optim.AdamW([*net.parameters(), W], lr=2e-3, weight_decay=1e-3); sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
    for _ in range(steps):
        f = torch.randint(K, (F,)); i = torch.randint(n_each, (F, B)); g = f[:, None]
        z = ((net(a[g, i]) - net(b[g, i])) * W[f][:, None]).sum(-1); l = torch.nn.functional.binary_cross_entropy_with_logits(z, y[g, i]); opt.zero_grad(); l.backward(); opt.step(); sch.step()
    return net, W.detach().numpy().astype(float), K * n_each, time.time() - t
def learner(phi, a, b, y, at, bt, yt):
    """Fixed learner: global centring and one global scale; ridge logistic regression; penalty by 4-fold CV in the evidence."""
    U = phi(P.draw(np.random.default_rng(0), 2000)); mu = U.mean(0); sc = np.sqrt(((U - mu) ** 2).sum(1).mean()); g = lambda x: (phi(x) - mu) / sc
    A, B = g(a), g(b); L = (1e-3, 1e-2, 1e-1, 1.)
    if len(y) >= 8:
        fo = np.arange(len(y)) % 4; s = []
        for l in L:
            c = 0.
            for k in range(4): w = P.fit(A[fo != k], B[fo != k], y[fo != k], l); z = np.clip((A[fo == k] - B[fo == k]) @ w, -30, 30); c += np.sum(np.log1p(np.exp(-z * (2 * y[fo == k] - 1))))
            s.append(c)
        l = L[int(np.argmin(s))]
    else: l = 1e-1
    w = P.fit(A, B, y, l); return float(np.mean(((g(at) - g(bt)) @ w > 0) == (yt > .5)))
def main(seed, out):
    rng = np.random.default_rng([seed, 2]); cur, dropped = curriculum(seed, 256); nets = {'random': train(seed, [], 0)}
    for k in (1, 4, 7, 16, 64, 256): nets[f'phi{k}'] = train(seed, cur[:k], 2000)
    for k in (64, 256): nets[f'phi{k}_14k'] = train(seed, cur[:k], 14000 // k)
    def std(f): U = f(P.draw(np.random.default_rng(0), 2000)); mu, sd = U.mean(0), U.std(0) + 1e-9; return lambda x: (f(x) - mu) / sd
    def wrap(n): return lambda x: n(torch.tensor(x, dtype=torch.float32)).detach().numpy().astype(float)
    A = {k: std(getattr(P, k)) for k in ('raw', 'logs', 'expert', 'kernel')}; A['random'] = std(wrap(nets['random'][0]))
    for k, (n, W, *_) in nets.items():
        if W is None: continue
        A[k] = std(wrap(n)); e, V = np.linalg.eigh(W.T @ W / len(W)); R = V * np.sqrt(np.maximum(e, 0)); A[k + 'w'] = (lambda f, R: lambda x: f(x) @ R)(wrap(n), R)
    out.write(json.dumps(dict(seed=seed, kind='acq', dropped=dropped, first=[s for _, s in cur[:8]], cost={k: dict(labels=v[2], s=round(v[3], 1)) for k, v in nets.items()})) + '\n')
    for j, (h, key) in enumerate(HELD.items()):
        perm = rng.permutation(D); tr = np.random.default_rng([seed, 6, j]); at, bt, yt = P.pairs(tr, key, 4000, perm); a, b, y = P.pairs(tr, key, max(CTX), perm)
        for c in CTX: out.write(json.dumps(dict(seed=seed, kind='held', fam=h, c=c, res={n: (learner(f, a[:c], b[:c], y[:c], at, bt, yt),) for n, f in A.items()})) + '\n')
        out.flush()
if __name__ == '__main__':
    with open(sys.argv[1], 'a') as o:
        for s in map(int, sys.argv[2:]): main(s, o); print('seed', s, 'done', flush=True)
