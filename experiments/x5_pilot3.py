"""X5 pilot 3 (exploratory, same throwaway bodies): fit free symbols, then SNAP each to its nearest wheel state. python -m experiments.x5_pilot3 FOLDER"""
import json, sys, time
from pathlib import Path
import numpy as np
import torch
from torch.nn import functional as F
from experiments import x2_groups as G, x2_run as X, x4_src as S, x4a_run as A, x4b_run as B, x5_pilot as P, x5_pilot2 as P2
N, GRID = 48, 960


def snap(M, q, T, s, E, steps=500):
    """Nearest state by centred cosine, no training; then a short polish of the 48 turns on the same training entries. Selection by validation."""
    f, val, te, un = A.parts(s); g = torch.arange(GRID)/GRID; E = torch.as_tensor(E)
    with torch.no_grad(): C = q.table(g); a, b = E-E.mean(0), C-C.mean(0); sim = F.normalize(a, dim=1)@F.normalize(b, dim=1).T; U = g[sim.argmax(1)].clone()
    see = lambda U: (lambda e: dict(val=X.acc(M, T, val, e), unmirrored=X.acc(M, T, un, e)))(q.table(U).detach()); raw = see(U); V = torch.nn.Parameter(U.clone()); opt = torch.optim.Adam([V], lr=2e-3); best = dict(raw, step=0)
    x, y, z = torch.tensor(f//N), torch.tensor(f % N), torch.tensor(T.reshape(-1)[f])
    for k in range(1, steps+1):
        loss = F.cross_entropy(M(x, y, q.table(V)), z); opt.zero_grad(); loss.backward(); opt.step()
        if k % 100 == 0:
            r = see(V)
            if r['val'] > best['val']: best = dict(r, step=k)
    return dict(similarity=float(sim.max(1).values.mean()), snapped=raw, polished=best)


if __name__ == '__main__':
    torch.set_num_threads(1); d = Path(sys.argv[1]); out = (d/'pilot.jsonl').open('x'); t0 = time.time(); s = 9401; keep = {}
    say = lambda **r: print(json.dumps(dict(r, t=round(time.time()-t0))), file=out, flush=True)
    SLOT = dict(add=(), sub=(1,), neg=(2,)); TAB = {t: B.table(t, s) for t in SLOT}; TAB.update({t: X.tables(s)[t] for t in ('D24', 'Z2xZ24')})
    for seed in (9105, 9106):
        q = S.train(S.ROTOR, seed, 5000, stop=.98); m = G.Net(N)
        for p in q.parameters(): p.requires_grad_(False)
        with torch.no_grad():
            for a, b in zip(m.body_parameters(), q.net.body_parameters(), strict=True): a.copy_(b)
        for p in m.parameters(): p.requires_grad_(False)
        R = {n: P.relation(q, n, 'mlp', seed)[0] for n in ('back', 'half', 'quarter')}
        jobs = [(t, n, P.Composed(m, R[n], SLOT[t])) for t in ('sub', 'neg') for n in R]+[(t, 'none', P.Composed(m, None, ())) for t in ('add', 'D24', 'Z2xZ24')]+[('D24', 'back', P.Composed(m, R['back'], (1,)))]
        for t, n, M in jobs:
            for j in range(3):
                r, E = B.align(M, TAB[t], s, j); keep[f'{seed}_{t}_{n}_{j}'] = E; say(kind='fit', body=seed, table=t, arm=n, start=j, **r, **snap(M, q, TAB[t], s, E))
    np.savez_compressed(d/'embeddings.npz', **keep); say(kind='end')
