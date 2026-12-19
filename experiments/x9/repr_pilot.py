"""X9-R0 (exploratory; held-out keys chosen by the author, so NOT blind). See research/preregistrations/X9_DRAFT.md.
Forecasts, written before any run:
Copy check (copy_check.py, run first): Johnson is the primary held-out family; any held-out family that one training
key explains at >= 95% is a disguised copy and is reported in a separate row.
Aggregation: 8 seeds (0-7), means over seeds unless stated. "Labels needed for 95%" never reached within 256 = tie.
 G1 (.35) PRIMARY, Johnson: phi7 beats BOTH the kernel and the expert features in mean pair accuracy at 16 AND 64 labels
 G2 (.60) same, against the kernel only
 G3 (.60) mean held-out accuracy (the 3 non-copies, 16 labels) rises monotonically over k = 1, 2, 4, 7
 G4 (.75) scrambled experience is within 1 point of, or below, the random network (16 labels, mean of the 3 non-copies)
 G5 (.75) 7 families beat one family with 7x the data (16 labels, mean of the 3 non-copies)
 G6 (.70) retrieval (best of 7 stored keys, 64 labels) is below phi7 on Johnson
 G7 (.35) phi7 beats `compiled` (all 7 stored keys as features: explicit knowledge used as a representation) on Johnson at 64
 G8 (.10) phi7 orders >= 90% of 8-item Johnson instances optimally at 64 labels
 G9 (.97) with the 14,000 acquisition labels charged in full, phi7 does not pay back within the 4 held-out families (copy included, generous)
 G10 (.50) marginal accounting (training families had to be learned anyway): phi7 saves >= 32 labels per family, in the
     mean, over the better of kernel and expert for reaching 95% pair accuracy (ties count 0)
Stop: if phi7 beats neither the kernel nor the expert features on Johnson, this route shows no representation gain that a
practitioner would not already have. Scope: one instance format (three numbers per item, one ranking key) and the
exchange form supplied to every arm. This is multi-task representation learning already covered by theory; it calibrates
the search/representation accounting. It is NOT a test across genuinely different domains."""
import sys, json, time, numpy as np, torch
torch.set_num_threads(1)
D = 3; M = 32; CTX = (2, 4, 8, 16, 32, 64, 128, 256)
TRAIN = dict(spt=lambda x: x[:, 0], smith=lambda x: x[:, 0] / x[:, 1], stack=lambda x: x[:, 0] + x[:, 1], energy=lambda x: x[:, 0] - x[:, 1],
             series=lambda x: x[:, 0] / (1 - x[:, 1]), disc=lambda x: -x[:, 1] * np.exp(-2 * x[:, 0]) / (1 - np.exp(-2 * x[:, 0])),
             setup=lambda x: (x[:, 0] + x[:, 2]) / x[:, 1])
HELD = dict(johnson=lambda x: np.where(x[:, 0] < x[:, 1], -1 / x[:, 0], 1 / x[:, 1]), weitzman=lambda x: -(x[:, 1] - x[:, 0] / x[:, 2]),
            rework=lambda x: x[:, 0] / ((1 - x[:, 2]) * x[:, 1]), twocost=lambda x: x[:, 0] / (x[:, 1] + x[:, 2]))
def draw(rng, n, name=None, perm=None):
    x = rng.uniform(.05, .95, (n, D))
    if name == 'energy':     # spend <= need, as the verified problem requires
        u, v = (0, 1) if perm is None else (perm[0], perm[1]); lo, hi = np.minimum(x[:, u], x[:, v]), np.maximum(x[:, u], x[:, v]); x[:, u], x[:, v] = lo, hi
    return x
def cost(name, x):
    """Objective of an order (array of item indices) for item matrix x in role order u, v, w. Checked in check_keys.py."""
    u, v, w = x.T; wc = lambda p, q: (lambda o: float(np.sum(q[o] * np.cumsum(p[o]))))
    if name == 'rework': return wc(u / (1 - w), v)
    if name == 'twocost': return wc(u, v + w)
    if name == 'johnson':
        def f(o):
            a = b = 0.
            for j in o: a += u[j]; b = max(a, b) + v[j]
            return b
        return f
    return None              # weitzman is a stopping policy, not an order: no exactness score
def pairs(rng, key, n, perm, name=None):
    """perm: which physical column plays role u, v, w (fixed per family and seed; hidden from every arm)."""
    a, b = draw(rng, n, name, perm), draw(rng, n, name, perm); return a, b, (key(a[:, perm]) < key(b[:, perm])).astype(float)
class Net(torch.nn.Module):
    def __init__(s):
        super().__init__(); s.f = torch.nn.Sequential(torch.nn.Linear(D, 64), torch.nn.GELU(), torch.nn.Linear(64, 64), torch.nn.GELU(), torch.nn.Linear(64, M))
    def forward(s, x): return s.f((x - .5) / .26)
def train(seed, fams, perms, n_each, steps=3000, scramble=False):
    torch.manual_seed(seed); rng = np.random.default_rng([seed, 77]); net = Net()
    if not fams: return net, 0, 0.0
    t0 = time.time(); T = []
    for f in fams:
        a, b, y = pairs(rng, TRAIN[f], n_each, perms[f], f)
        if scramble: y = rng.permutation(y)
        T.append([torch.tensor(z, dtype=torch.float32) for z in (a, b, y)])
    W = torch.nn.Parameter(torch.randn(len(fams), M) * .1); opt = torch.optim.AdamW([*net.parameters(), W], lr=2e-3, weight_decay=1e-3)
    sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
    for _ in range(steps):
        loss = 0
        for k, (a, b, y) in enumerate(T):
            i = torch.randint(len(a), (256,)); loss = loss + torch.nn.functional.binary_cross_entropy_with_logits((net(a[i]) - net(b[i])) @ W[k], y[i])
        opt.zero_grad(); (loss / len(T)).backward(); opt.step(); sch.step()
    return net, n_each * len(fams), time.time() - t0
def fit(Fa, Fb, y, lam):
    """Fixed learner: ridge logistic regression (Newton), no intercept (antisymmetric)."""
    X = Fa - Fb; w = np.zeros(X.shape[1])
    for _ in range(30):
        p = 1 / (1 + np.exp(-np.clip(X @ w, -30, 30))); g = X.T @ (p - y) + lam * w; H = (X * (p * (1 - p))[:, None]).T @ X + lam * np.eye(len(w))
        s = np.linalg.solve(H, g); w -= s
        if np.abs(s).max() < 1e-8: break
    return w
def learner(phi, a, b, y, at, bt, yt, inst, opt, fs):
    """Same for every arm: features standardised on unlabelled items; penalty chosen by 4-fold cross-validation inside the evidence."""
    U = phi(draw(np.random.default_rng(0), 2000)); mu, sd = U.mean(0), U.std(0) + 1e-9; g = lambda x: (phi(x) - mu) / sd / np.sqrt(U.shape[1])
    A, B = g(a), g(b); L = (1e-3, 1e-2, 1e-1, 1.)
    if len(y) >= 8:
        fo = np.arange(len(y)) % 4; sc = []
        for l in L:
            c = 0.
            for k in range(4):
                w = fit(A[fo != k], B[fo != k], y[fo != k], l); z = np.clip((A[fo == k] - B[fo == k]) @ w, -30, 30); q = y[fo == k]; c += np.sum(np.log1p(np.exp(-z * (2 * q - 1))))
            sc.append(c)
        l = L[int(np.argmin(sc))]
    else: l = 1e-1
    w = fit(A, B, y, l); acc = np.mean(((g(at) - g(bt)) @ w > 0) == (yt > .5))
    if fs[0] is None: return float(acc), None
    s = np.argsort(-(g(inst.reshape(-1, D)) @ w).reshape(inst.shape[:2]), 1)
    return float(acc), float(np.mean([f(o) <= v + 1e-9 for f, o, v in zip(fs, s, opt)]))
raw = lambda x: x
logs = lambda x: np.log(x)
expert = lambda x: np.c_[x, np.log(x), np.log(1 - x), x[:, [0]] * x[:, [1]], x[:, [0]] * x[:, [2]], x[:, [1]] * x[:, [2]]]
_r = np.random.default_rng(3); _O = _r.normal(0, 1.5, (D, 256)); _ph = _r.uniform(0, 2 * np.pi, 256)
kernel = lambda x: np.cos(((x - .5) / .26) @ _O + _ph)       # random Fourier features: RBF-kernel learner on raw attributes
QS = ([0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0])
def compiled(x):   # explicit memory used as a representation: every stored key under every role assignment (told keys)
    return np.stack([np.clip(TRAIN[f](x[:, q]), -20, 20) for f in TRAIN for q in QS], 1)
def main(seed, out):
    rng = np.random.default_rng([seed, 1]); F = list(TRAIN); perms = {f: rng.permutation(D) for f in [*TRAIN, *HELD]}; order = [F[i] for i in rng.permutation(len(F))]
    nets = {'random': train(seed, [], perms, 0), 'scrambled7': train(seed, order, perms, 2000, scramble=True), 'one_family_x7': train(seed, order[:1], perms, 14000)}
    for k in (1, 2, 4, 7): nets[f'phi{k}'] = train(seed, order[:k], perms, 2000)
    def wrap(net): return lambda x: net(torch.tensor(x, dtype=torch.float32)).detach().numpy().astype(float)
    A = {'raw': raw, 'logs': logs, 'expert': expert, 'kernel': kernel, 'compiled': compiled, **{k: wrap(v[0]) for k, v in nets.items()}}
    out.write(json.dumps(dict(seed=seed, kind='acq', order=order, cost={k: dict(labels=v[1], s=round(v[2], 1)) for k, v in nets.items()})) + '\n')
    for h, key in HELD.items():
        P = perms[h]; kp = lambda x: key(x[:, P]); tr = np.random.default_rng([seed, 5, len(h)]); at, bt, yt = pairs(tr, key, 4000, P); inst = draw(tr, 8 * 200).reshape(200, 8, D); fs = [cost(h, I[:, P]) for I in inst]; opt = [f(np.argsort(kp(I))) if f else None for f, I in zip(fs, inst)]
        a, b, y = pairs(tr, key, max(CTX), P)
        for c in CTX:
            res = {n: learner(phi, a[:c], b[:c], y[:c], at, bt, yt, inst, opt, fs) for n, phi in A.items()}
            best = max(((np.mean((s * TRAIN[f](a[:c][:, q]) < s * TRAIN[f](b[:c][:, q])) == (y[:c] > .5)), f, s, q) for f in F for s in (1, -1) for q in QS), key=lambda z: z[0])
            _, f, s, q = best; res['retrieve'] = (float(np.mean((s * TRAIN[f](at[:, q]) < s * TRAIN[f](bt[:, q])) == (yt > .5))), None)
            out.write(json.dumps(dict(seed=seed, kind='held', fam=h, c=c, res=res, retrieved=f)) + '\n'); out.flush()
if __name__ == '__main__':
    with open(sys.argv[1], 'a') as o:
        for s in map(int, sys.argv[2:]): main(s, o); print('seed', s, 'done', flush=True)
