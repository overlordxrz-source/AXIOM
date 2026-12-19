"""X10 engine: structure (ranking rule) crossed with surface representation (format). See the protocol in research/preregistrations.
phi(r | unlabelled items of the same format) is the learned representation: it never sees an answer at test time, so all learning
from answers is done by ONE fixed learner (ridge logistic regression, penalty by cross-validation) shared by every arm."""
import sys, os, json, time, importlib.util, numpy as np, torch
sys.path.insert(0, 'experiments/x9'); sys.path.insert(0, 'experiments/x10')
import amortise as A, repr_pilot as P
from formats import KINDS, L
torch.set_num_threads(1); NU, NS, M, C, NQ = 128, 48, 32, (4, 16, 64), 200; NR, NI = 256, 16
def X(rng, *s): return rng.uniform(.05, .95, (*s, 3))
def blind():
    s = importlib.util.spec_from_file_location('blind', 'experiments/x10/blind/blind.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def gkey(i): return lambda x: A.keyval(torch.tensor([i]), torch.tensor(x, dtype=torch.float32)[None])[0].numpy()
def kmany(ids, x):
    """all rules ids on items x [n,3] -> [n,K]"""
    v = A.subs(torch.tensor(x, dtype=torch.float32)); f = A.FT[ids]; return A.op(v[:, f[:, 0]], v[:, f[:, 2]], f[:, 1]).numpy()
def rules(seed, held):
    """grammar rules split into training (familiar) and new (middle); near copies (>= 95% agreement, either sign) of every new or blind rule removed"""
    rng = np.random.default_rng([seed, 41]); a, b = X(rng, 1500), X(rng, 1500); ta, tb = (torch.tensor(z, dtype=torch.float32) for z in (a, b)); S = A.allsign(ta, tb).float() * 2 - 1
    idx = torch.nonzero(S.mean(1).abs() < .2)[:, 0]; idx = idx[torch.tensor(rng.permutation(len(idx)))]; H = torch.tensor(np.stack([k(a) < k(b) for k in held.values()])).float() * 2 - 1
    ag = (S[idx] @ H.T / 1500).abs(); new = idx[ag.max(1).values < .9][:10]; c = (S[idx] @ torch.cat([S[new], H]).T / 1500).abs().max(1).values
    ids = idx[c < .9][:NR]; return ids, [gkey(int(i)) for i in ids], [gkey(int(i)) for i in new], ag.max(0).values.numpy() / 2 + .5
class Inst:
    """one format instance with channel statistics from its own unlabelled pool"""
    def __init__(s, f, rng): s.f = f; U = f(X(rng, NU)); s.mu, s.sd = U.mean(0), U.std(0) + 1e-6; s.U = s(None, U)
    def __call__(s, x, r=None): return np.clip(((s.f(x) if r is None else r) - s.mu) / s.sd, -5, 5).astype(np.float32)
class Phi(torch.nn.Module):
    def __init__(s, d=96):
        super().__init__(); n = torch.nn; s.i = n.Sequential(n.Linear(L, d), n.GELU(), n.Linear(d, d)); s.enc = n.ModuleList([n.TransformerEncoderLayer(d, 4, 2 * d, 0., 'gelu', batch_first=True, norm_first=True) for _ in range(2)])
        s.x = n.ModuleList([n.MultiheadAttention(d, 4, batch_first=True) for _ in range(2)]); s.n = n.ModuleList([n.LayerNorm(d) for _ in range(4)]); s.ff = n.ModuleList([n.Sequential(n.Linear(d, 2 * d), n.GELU(), n.Linear(2 * d, d)) for _ in range(2)])
        s.o = n.Linear(d, M); s.lam = n.Parameter(torch.tensor(0.)); s.sc = n.Parameter(torch.tensor(1.))
    def forward(s, r, U):
        h, u = s.i(r), s.i(U)
        for e in s.enc: u = e(u)
        for k in range(2): h = h + s.x[k](s.n[k](h), u, u, need_weights=False)[0]; h = h + s.ff[k](s.n[2 + k](h))
        return s.o(h) / M ** .5
def train(seed, insts, keys, steps, B=24, Q=32):
    """meta-trained so that a closed-form ridge learner on phi answers new questions after c answers"""
    torch.manual_seed(seed); net = Phi(); rng = np.random.default_rng([seed, 42]); opt = torch.optim.AdamW(net.parameters(), lr=1e-3, weight_decay=1e-4); sch = torch.optim.lr_scheduler.OneCycleLR(opt, 1e-3, steps); t = time.time(); lab = 0; log = []
    for k in range(steps):
        c = int(round(2 ** rng.uniform(1.5, 6))); n = c + Q; R, Us = [], []
        for _ in range(B):
            I = insts[rng.integers(len(insts))]; key = keys[rng.integers(len(keys))]; a, b = X(rng, n), X(rng, n); y = (key(a) < key(b))[:, None]; R.append(I(np.concatenate([np.where(y, a, b), np.where(y, b, a)]))); Us.append(I(X(rng, NS)))
        f = net(torch.tensor(np.stack(R)), torch.tensor(np.stack(Us))); d = f[:, :n] - f[:, n:]; E, q = d[:, :c], d[:, c:]
        w = E.transpose(1, 2) @ torch.linalg.solve(E @ E.transpose(1, 2) + (net.lam.exp() + 1e-3) * torch.eye(c), torch.ones(B, c, 1)); z = (q @ w)[..., 0] * net.sc.exp()
        loss = torch.nn.functional.softplus(-z).mean(); opt.zero_grad(); loss.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(), 1.); opt.step(); sch.step(); lab += B * n; log.append(float((z > 0).float().mean()))
    return net.eval(), lab, time.time() - t, float(np.mean(log[-200:]))
LAM = (1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1., 10.)
def fixed(E, Q, y):
    """THE fixed learner. E [c,p], Q [q,p]: feature differences; y in {0,1}. Exact reduction to the row space, then P.fit."""
    V = np.linalg.svd(E, full_matrices=False)[2].T; E, Q = E @ V, Q @ V; c = len(y); l = .1
    if c >= 8:
        fo = np.arange(c) % 4; s = []
        for q in LAM:
            t = 0.
            for k in range(4): m = fo != k; z = np.clip(E[~m] @ P.fit(E[m], 0 * E[m], y[m], q), -30, 30); t += np.log1p(np.exp(-z * (2 * y[~m] - 1))).sum()
            s.append(t)
        l = LAM[int(np.argmin(s))]
    return Q @ P.fit(E, 0 * E, y, l)
_r = np.random.default_rng(7); NF = 512; OM, PH = _r.normal(size=(L, NF)), _r.uniform(0, 2 * np.pi, NF)
def rff(z, bw): return np.cos(z @ OM / (bw * L ** .5) + PH) * 2 ** .5
class Memory:
    """equal experience: one scorer per (training rule, training format) pair, fitted on 3,000 answered comparisons, all kept (512 features).
    told: the true rules and 4,000 known (x, reading) examples of every training format"""
    def __init__(s, insts, ids, seed):
        rng = np.random.default_rng([seed, 43]); s.ids, s.insts, W, acc = ids, insts, [], []; s.tx = X(rng, 4000); s.tab = [I(s.tx) for I in insts]
        a, b = X(rng, 3500), X(rng, 3500); Y = np.where(kmany(ids, a) < kmany(ids, b), 1., -1.)
        for I in insts:
            D = rff(I(a), 1.) - rff(I(b), 1.); G = D[:3000].T @ D[:3000] + np.eye(NF); w = np.linalg.solve(G, D[:3000].T @ Y[:3000]); W.append(w); acc.append(np.mean((D[3000:] @ w > 0) == (Y[3000:] > 0)))
        s.W = np.concatenate(W, 1).astype(np.float32); s.acc = float(np.mean(acc))
    @staticmethod
    def vote(right, pred, eps=.1):
        """right [c,K] bool, pred [q,K] +-1; both signs are in the pool; posterior-weighted vote"""
        n = right.sum(0); c = len(right); f = np.concatenate([n, c - n]).astype(float); g = np.exp((f - f.max()) * np.log((1 - eps) / eps)); K = len(n); return pred @ (g[:K] - g[K:]) / g.sum()
    def near(s, U): return np.argsort([np.mean(np.min(s.dist(U[:32], t[:1500]), 1)) for t in s.tab])[:4]
    @staticmethod
    def dist(a, t): return np.maximum((a ** 2).sum(1)[:, None] + (t ** 2).sum(1)[None] - 2 * a @ t.T, 0)
    def prep(s, top, za, zb, y):
        """predictions of every stored item for every pair of this task: equal experience, and told"""
        e = (rff(za, 1.) - rff(zb, 1.)).astype(np.float32) @ s.W; T = []
        for i in top:
            def dec(z): d = s.dist(z, s.tab[i]); j = np.argpartition(d, 4, 1)[:, :4]; w = 1 / (np.take_along_axis(d, j, 1) + 1e-4); return (s.tx[j] * w[..., None]).sum(1) / w.sum(1, keepdims=True)
            T.append(kmany(s.ids, dec(za)) < kmany(s.ids, dec(zb)))
        return e > 0, np.concatenate(T, 1), y[:, None] > .5
    def answer(s, pr, c): return [s.vote(q[:c] == pr[2][:c], np.where(q[64:], 1., -1.)) for q in pr[:2]]
def blocks(*F):
    """each block centred on unlabelled items, one global scale per block"""
    out = []
    for f, U in F: m = U.mean(0); out.append((f - m) / np.sqrt(((U - m) ** 2).sum(1).mean() + 1e-12))
    return np.concatenate(out, 1)
def arms(I, nets, other, x):
    """features of all items x for every representation arm: name -> array. Standardisation uses the unlabelled pool only."""
    z = I(x); U = I.U; F = {'raw': blocks((z, U))}
    for n, bw in (('kernel', 1.), ('kernel_wide', 2.5)): F[n] = blocks((rff(z, bw), rff(U, bw)))
    V = np.linalg.svd(U - U.mean(0), full_matrices=False)[2][:3].T; s = np.sort(U @ V, 0); rk = lambda q: np.stack([np.searchsorted(s[:, j], q[:, j]) for j in range(3)], 1) / (NU + 1) * .9 + .05; e = lambda q: (lambda g: (P.expert(g)))(rk(q)); eu = e(U @ V); F['pca_expert'] = blocks(((e(z @ V) - eu.mean(0)) / eu.std(0), (eu - eu.mean(0)) / eu.std(0)))
    with torch.no_grad():
        for n, net in nets.items():
            g = lambda r, c=I.U: net(torch.tensor(r)[None], torch.tensor(c[:NS])[None])[0].numpy().astype(float); p, u = g(z), g(U); F[n] = blocks((p, u)); F[n + '+raw'] = blocks((p, u), (z, U))
            if n == 'many4': p, u = g(z, other.U), g(U, other.U); F['many4_wrongctx'] = blocks((p, u))
    ex = P.expert(x); F['told_x'] = blocks(((ex - ex.mean(0)) / ex.std(0), (ex - ex.mean(0)) / ex.std(0))); return F
def run(seed, N, out, ntask=(8, 10), smoke=False):
    b = blind(); rng = np.random.default_rng([seed, 40]); ids, fam, mid, ag = rules(seed, b.RULES); kinds = list(KINDS); few = [kinds[i] for i in rng.permutation(8)[:2]]
    mk = lambda k, F=KINDS: Inst(F[k](rng), rng); pool = {k: [mk(k) for _ in range(NI)] for k in kinds}; I2 = [i for k in few for i in pool[k]]; I8 = [i for k in kinds for i in pool[k]]
    torch.manual_seed(1000 + seed); nets = {'untrained': Phi().eval()}; cost = {}
    import multiprocessing as mp
    for n, ins, st in (('few1', I2, N), ('many1', I8, N), ('few4', I2, 4 * N), ('many4', I8, 4 * N)): nets[n], lab, sec, tr = train(seed, ins, fam, st); cost[n] = dict(labels=lab, s=round(sec), train_acc=round(tr, 4), steps=st); print('seed', seed, n, cost[n], flush=True)
    t = time.time(); mem = {'mem_few': Memory(I2, ids, seed), 'mem_many': Memory(I8, ids, seed)}; cost['memory'] = dict(s=round(time.time() - t), labels=3000 * len(I8) * len(fam), scorer_acc={k: round(m.acc, 4) for k, m in mem.items()}); print(cost['memory'], flush=True)
    fs = {'familiar': [pool[k][i] for k in few for i in range(4)], 'middle': [mk(k) for k in few for _ in range(4)], 'unfamiliar': [mk(k, b.FORMATS) for k in b.FORMATS]}; rs = {'familiar': fam[:10], 'middle': mid, 'unfamiliar': list(b.RULES.values())}
    rec, names = [], None; tr = np.random.default_rng([seed, 44])
    for sn, R in rs.items():
        for fn, Fm in fs.items():
            for j, I in enumerate(Fm[:ntask[0]]):
                top = {k: m.near(I.U) for k, m in mem.items()}; other = I8[tr.integers(len(I8))]
                for i, key in enumerate(R[:ntask[1]]):
                    n = 64 + NQ; a, c_ = X(tr, n), X(tr, n); y = (key(a) < key(c_)).astype(float); F = arms(I, nets, other, np.concatenate([a, c_])); za, zb = I(a), I(c_); pr = {k: m.prep(top[k], za, zb, y) for k, m in mem.items()}
                    for c in C:
                        S = {k: fixed(f[:c] - f[n:n + c], f[64:n] - f[n + 64:], y[:c]) for k, f in F.items()}
                        sw = F['many4']; S['many4_wrongans'] = fixed(sw[:c] - sw[n:n + c], sw[64:n] - sw[n + 64:], np.random.default_rng([c, i, j]).permutation(y[:c]))
                        for k, m in mem.items(): S[k], S[k + '_told'] = m.answer(pr[k], c)
                        names = names or list(S); rec.append((sn, fn, j, i, c, np.stack([S[k] for k in names]).astype(np.float32), y[64:] > .5))
            print('seed', seed, sn, fn, flush=True)
    np.savez_compressed(out, names=names, S=[r[0] for r in rec], F=[r[1] for r in rec], j=[r[2] for r in rec], i=[r[3] for r in rec], c=[r[4] for r in rec], M=np.stack([r[5] for r in rec]), Y=np.stack([r[6] for r in rec]), meta=json.dumps(dict(seed=seed, N=N, few=few, cost=cost, rule_agreement=[round(float(v), 4) for v in ag], rules=list(b.RULES), formats=list(b.FORMATS)))); print('seed', seed, 'done', flush=True)
if __name__ == '__main__': run(int(sys.argv[2]), int(sys.argv[3]), sys.argv[1], *([(int(sys.argv[4]), int(sys.argv[5]))] if len(sys.argv) > 4 else []))
