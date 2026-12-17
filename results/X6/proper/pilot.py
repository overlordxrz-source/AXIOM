"""X6 proper pilot (practice seed 6690 only). python results/X6/proper/pilot.py OUT.jsonl"""
import json, sys, time, numpy as np, torch
from torch.nn import functional as F
from experiments import x2_groups as G, x2_run as X, x4_src as S, x4a_run as A, x5_pilot as P
N = 48; I = np.arange(N); torch.set_num_threads(1)


class Routed:
    """frozen body; undo may act at x, y or answer, with an entry-wise weight. gate=None: router learned from codes; gate=array: told weights per entry slot"""
    def __init__(self, m, R, told=None, fixed=None): self.m, self.R, self.told, self.fixed = m, R, told, fixed; self.W = torch.nn.Parameter(torch.zeros(256, 3)); self.b = torch.nn.Parameter(torch.full((3,), -2.))
    def gate(self, x, y, E):
        if self.fixed is not None: return self.fixed.expand(len(x), 3)
        if self.told is not None: return self.told[x]                                    # per row symbol, 3 slots
        return torch.sigmoid(torch.cat([E[x], E[y]], 1)@self.W+self.b)
    def __call__(self, x, y, E):
        m = self.m; g = self.gate(x, y, E); RE = self.R(E); a = E[x]+g[:, :1]*(RE[x]-E[x]); b = E[y]+g[:, 1:2]*(RE[y]-E[y])
        h = torch.stack([a, b, m.eq.expand(len(x), -1)], 1)+m.pos; h = h+m.attn(h, h, h, need_weights=False)[0]; h = (h+m.mlp(h))[:, 2]
        return (1-g[:, 2:3])*(h@E.T)+g[:, 2:3]*(h@RE.T)


def fit(M, T, s, j, cap=3000, extra=()):
    f, val, te, un = A.parts(s); torch.manual_seed(s+5+1000*j); E = torch.nn.Parameter(torch.randn(N, 128)/128**.5); ps = [E]+([M.W, M.b] if M.told is None and M.fixed is None else [])
    opt = torch.optim.AdamW(ps, lr=1e-3, weight_decay=0., betas=(.9, .98)); x, y, z = torch.tensor(f//N), torch.tensor(f % N), torch.tensor(T.reshape(-1)[f]); best = None
    for k in range(1, cap+1):
        loss = F.cross_entropy(M(x, y, E), z); opt.zero_grad(); loss.backward(); opt.step()
        if k % 250 == 0:
            v = X.acc(M, T, val, E)
            if best is None or v > best['val']: best = dict(val=v, fit=X.acc(M, T, f, E), held=X.acc(M, T, te, E), step=k); keep = (E.detach().clone(), M.W.detach().clone(), M.b.detach().clone())
            if v >= .95: break
    E, M.W.data, M.b.data = keep; return best, E


def body(seed):
    q = S.Source(S.ROTOR, seed); q.load_state_dict(torch.load(f'results/X5/main/source_{seed}.pt')); m = G.Net(N)
    with torch.no_grad():
        for a, b in zip(m.body_parameters(), q.net.body_parameters(), strict=True): a.copy_(b)
    for p in [*m.parameters(), *q.parameters()]: p.requires_grad_(False)
    R, err = P.relation(q, 'back', 'mlp', seed); return q, m, R, err


if __name__ == '__main__':
    out = open(sys.argv[1], 'x'); t0 = time.time(); say = lambda **r: print(json.dumps(dict(r, t=round(time.time()-t0))), file=out, flush=True)
    q, m, R, err = body(5500); s = 6690; pos = 2*(I % 24)+I//24; odd = torch.tensor(pos % 2, dtype=torch.float32)
    raw = dict(D24=X.dihedral(24), sub=(I[:, None]-I) % N); rng = np.random.default_rng(s); p = rng.permutation(N)
    T = {k: (lambda t: (lambda U: (U.__setitem__(np.ix_(p, p), p[t]), U)[1])(np.empty((N, N), int)))(v) for k, v in raw.items()}
    # A: built. symbol p[i] (raw element i) sits at wheel position pos[i]; undo on y for rows whose position is odd
    U = np.empty(N); U[p] = pos/N; E0 = q.table(torch.tensor(U, dtype=torch.float32)); rows = torch.zeros(N, 3); rows[p, 1] = odd
    gx, gy = torch.tensor(I).repeat_interleave(N), torch.tensor(I).repeat(N)
    with torch.no_grad(): say(arm='A built', rel_err=err, acc=float((Routed(m, R, told=rows)(gx, gy, E0).argmax(1).numpy() == T['D24'].ravel()).mean()))
    truth = rows[:, 1].numpy()
    for arm, tab, mk in (('D no router, undo on y', 'D24', lambda: Routed(m, R, fixed=torch.tensor([0., 1., 0.]))), ('B switch told', 'D24', lambda: Routed(m, R, told=rows)), ('C router', 'D24', lambda: Routed(m, R)), ('E router on x-y', 'sub', lambda: Routed(m, R))):
        for j in range(3):
            M = mk(); r, E = fit(M, T[tab], s, j)
            with torch.no_grad(): g = M.gate(gx, gy, E).reshape(N, N, 3).mean(1).numpy()
            agree = float(max(((g[:, 1] > .5) == truth).mean(), ((g[:, 1] > .5) != truth).mean()))
            say(arm=arm, start=j, **r, gate_mean=g.mean(0).round(3).tolist(), gate_y_rows_agree=agree, gate_y_rowspread=float(g[:, 1].std()))
