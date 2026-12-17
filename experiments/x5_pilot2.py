"""X5 pilot 2 (exploratory, same throwaway bodies): fair wrong relations, and symbols confined to states of the source world. python -m experiments.x5_pilot2 FOLDER"""
import json, sys, time
from pathlib import Path
import numpy as np
import torch
from torch.nn import functional as F
from experiments import x2_groups as G, x2_run as X, x4_src as S, x4a_run as A, x4b_run as B, x5_pilot as P
N = 48; P.REL['quarter'] = lambda u: (u+.25) % 1


def align_state(m, q, T, s, j, cap=2000, lr=1e-2, slots=1):
    """Each symbol is ONE number, a turn u; its vector is the frozen encoder's enc(u). slots=3: separate turns for row, column, answer."""
    f, val, te, un = A.parts(s); torch.manual_seed(s+5+1000*j); U = torch.nn.Parameter(torch.rand(slots, N))
    opt = torch.optim.Adam([U], lr=lr); x, y, z = torch.tensor(f//N), torch.tensor(f % N), torch.tensor(T.reshape(-1)[f]); best, curve = None, []
    for k in range(1, cap+1):
        E = q.table(U.reshape(-1)).reshape(slots, N, 128); loss = F.cross_entropy(m(x, y, E[0] if slots == 1 else E), z); opt.zero_grad(); loss.backward(); opt.step()
        if k % 250 == 0 or k == cap:
            with torch.no_grad(): E = q.table(U.reshape(-1)).reshape(slots, N, 128); E = E[0] if slots == 1 else E
            v = X.acc(m, T, val, E); curve.append([k, round(v, 4)])
            if best is None or v > best['val']: best = dict(val=v, fit=X.acc(m, T, f, E), held=X.acc(m, T, te, E), unmirrored=X.acc(m, T, un, E), step=k)
            if v >= .95: break
    return dict(best, ran=k, curve=curve)


class Three:
    def __init__(self, m): self.m = m
    def __call__(self, x, y, E):
        m = self.m; h = torch.stack([E[0][x], E[1][y], m.eq.expand(len(x), -1)], 1)+m.pos; h = h+m.attn(h, h, h, need_weights=False)[0]; h = h+m.mlp(h); return h[:, 2]@E[2].T


if __name__ == '__main__':
    torch.set_num_threads(1); out = (Path(sys.argv[1])/'pilot.jsonl').open('x'); t0 = time.time(); s = 9401
    say = lambda **r: print(json.dumps(dict(r, t=round(time.time()-t0))), file=out, flush=True)
    SLOT = dict(add=(), sub=(1,), neg=(2,)); TAB = {t: B.table(t, s) for t in ('add', 'sub', 'neg', 'isotope')}; TAB.update({t: X.tables(s)[t] for t in ('D24', 'Z2xZ24')})
    for seed in (9105, 9106):
        q = S.train(S.ROTOR, seed, 5000, stop=.98); m = G.Net(N)
        for p in q.parameters(): p.requires_grad_(False)
        with torch.no_grad():
            for a, b in zip(m.body_parameters(), q.net.body_parameters(), strict=True): a.copy_(b)
        for p in m.parameters(): p.requires_grad_(False)
        R = {n: P.relation(q, n, 'mlp', seed) for n in ('back', 'half', 'quarter')}; say(kind='relation', body=seed, err={n: r[1] for n, r in R.items()})
        def go(arm, t, M, fn):
            for j in range(3): say(kind='fit', body=seed, arm=arm, table=t, start=j, **fn(M, j))
        for t in ('sub', 'neg'):
            for n in ('half', 'quarter'): go(f'free_{n}', t, P.Composed(m, R[n][0], SLOT[t]), lambda M, j: B.align(M, TAB[t], s, j)[0])
        go('state_none', 'add', P.Composed(m, None, ()), lambda M, j: align_state(M, q, TAB['add'], s, j))
        for t in ('sub', 'neg'):
            for n in ('back', 'half', None): go(f'state_{n}', t, P.Composed(m, R[n][0] if n else None, SLOT[t] if n else ()), lambda M, j: align_state(M, q, TAB[t], s, j))
        for t in ('add', 'sub', 'isotope', 'D24', 'Z2xZ24'): go('state_three', t, Three(m), lambda M, j: align_state(M, q, TAB[t], s, j, slots=3))
    say(kind='end')
