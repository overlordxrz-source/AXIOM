"""X5 pilot (exploratory, seeds not reused): frozen sum body composed with a separately learned relation. python -m experiments.x5_pilot FOLDER"""
import json, sys, time
from pathlib import Path
import numpy as np
import torch
from torch import nn
from experiments import x2_groups as G, x4_src as S, x4b_run as B
N = 48
REL = dict(back=lambda u: -u % 1, half=lambda u: (u+.5) % 1)              # undo a turn; the wrong relation adds half a turn


def relation(q, name, kind, seed):
    """Learned on the source encoder only: R(enc(u)) = enc(REL(u)). lin: smallest change from identity; mlp: residual network."""
    g = torch.Generator().manual_seed(seed); u = torch.rand(4096, generator=g); v = torch.rand(1024, generator=g)
    with torch.no_grad(): a, b, c, d = q.table(u), q.table(REL[name](u)), q.table(v), q.table(REL[name](v))
    if kind == 'lin':
        M = a.T@a; W = torch.linalg.solve(M+1e-4*M.trace()/128*torch.eye(128), a.T@(b-a)); R = lambda e: e+e@W
    else:
        torch.manual_seed(seed); f = nn.Sequential(nn.Linear(128, 256), nn.ReLU(), nn.Linear(256, 128)); nn.init.zeros_(f[2].weight); nn.init.zeros_(f[2].bias)
        opt = torch.optim.Adam(f.parameters(), lr=1e-3)
        for k in range(2000):
            i = torch.randint(4096, (256,), generator=g); loss = ((a[i]+f(a[i])-b[i])**2).mean(); opt.zero_grad(); loss.backward(); opt.step()
        for p in f.parameters(): p.requires_grad_(False)
        R = lambda e: e+f(e)
    with torch.no_grad(): err = float(((R(c)-d)**2).sum()/((d-d.mean(0))**2).sum())
    return R, err


class Composed:
    """The frozen body with R applied at some slots (0, 1 = inputs, 2 = answer). One shared symbol table."""
    def __init__(self, m, R, slots): self.m, self.R, self.s = m, R, slots
    def __call__(self, x, y, E):
        m = self.m; RE = self.R(E) if self.s else E; a, b, c = [RE if i in self.s else E for i in range(3)]
        h = torch.stack([a[x], b[y], m.eq.expand(len(x), -1)], 1)+m.pos; h = h+m.attn(h, h, h, need_weights=False)[0]; h = h+m.mlp(h); return h[:, 2]@c.T


if __name__ == '__main__':
    torch.set_num_threads(1); out = (Path(sys.argv[1])/'pilot.jsonl').open('x'); t0 = time.time()
    say = lambda **r: print(json.dumps(dict(r, t=round(time.time()-t0))), file=out, flush=True)
    SLOT = dict(add=(), sub=(1,), neg=(2,)); I = np.arange(N); gx, gy = torch.tensor(I).repeat_interleave(N), torch.tensor(I).repeat(N)
    RAW = dict(add=(I[:, None]+I) % N, neg=-(I[:, None]+I) % N, sub=(I[:, None]-I) % N)
    for seed in (9105, 9106):
        q = S.train(S.ROTOR, seed, 5000, stop=.98); m = G.Net(N)
        with torch.no_grad():
            for a, b in zip(m.body_parameters(), q.net.body_parameters(), strict=True): a.copy_(b)
        for p in m.parameters(): p.requires_grad_(False)
        E0 = q.table(torch.tensor(I/N, dtype=torch.float32)).detach(); arms = {}
        for name, kind in (('back', 'lin'), ('back', 'mlp'), ('half', 'lin')):
            R, err = relation(q, name, kind, seed); arms[f'{name}_{kind}'] = R
            say(kind='relation', body=seed, arm=f'{name}_{kind}', rel_err=err, built={t: float((Composed(m, R, SLOT[t])(gx, gy, E0).argmax(1).numpy() == RAW[t].ravel()).mean()) for t in RAW})
        for t in ('sub', 'neg', 'add'):
            T = B.table(t, 9401)
            for arm, R in (dict(arms, none=None) if t != 'add' else dict(none=None)).items():
                for j in range(3):
                    r, _ = B.align(Composed(m, R, SLOT[t] if R else ()), T, 9401, j); say(kind='fit', body=seed, arm=arm, table=t, start=j, **r)
    say(kind='end')
