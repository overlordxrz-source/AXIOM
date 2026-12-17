"""X2b: what does transfer cost in total, and do training-free probes recognise the class as well? See X2b.md.

python -m experiments.x2b_run sym FOLDER   |   python -m experiments.x2b_run net FOLDER
Unlike X2, every arm keeps one optimizer for its whole run.
"""
import json
from pathlib import Path
import sys
import time

import numpy as np
import torch
from torch.nn import functional as F

from experiments import x2_groups as G, x2_run as X, x2b_sym as S

N, SEEDS, ABEL = 48, (3201, 3202, 3203), ('Z48', 'Z2xZ24', 'Z4xZ12')
COUNTS, TRIALS = (40, 60, 80, 120, 160, 230, 460, 691), 100


def near(j, seed):
    """Z_48 with j of its 576 disjoint 2x2 subsquares switched: still a Latin square, 4j of 2304 entries changed."""
    T = G.cyclic(N).copy()
    for c in np.random.default_rng(seed+55).permutation(576)[:j]:
        a, b = divmod(int(c), 24)
        for x in (a, a+24):
            for y in (b, b+24):
                T[x, y] = (T[x, y]+24) % N
    assert all(len(set(r)) == N for r in T) and all(len(set(r)) == N for r in T.T)
    return T


def tables(seed):
    t = X.tables(seed)
    for i, j in enumerate((1, 48)):
        t[f'near{j}'] = G.relabel(near(j, seed), np.random.default_rng(seed*10+8+i).permutation(N))
    return t


def sym(out):
    for name in ('Z48', 'Z2xZ24', 'Z4xZ12', 'D24', 'comm_isotope', 'isotope', 'near1', 'near48'):
        for m in COUNTS:
            rec = dict(kind='sym', table=name, entries=m, trials=TRIALS, comm_reject=0, assoc_reject=0)
            res = {k: dict(refuted=0, complete=0, right=[], wrong=0) for k in ('GROUP', 'ISOTOPE')}
            t0 = time.process_time()
            for s in range(TRIALS):
                T = tables(50000+s)[name]; idx, te = G.split(N, 1., 60000+s)[0][:m], None
                held = np.setdiff1d(np.arange(N*N), idx); v = T.reshape(-1)
                rec['comm_reject'] += not S.commutes(T, idx); rec['assoc_reject'] += S.associates(T, idx)[1] > 0
                for k in res:
                    r = S.solve(T, idx, k); p = r['pred'][held]; h = p >= 0
                    res[k]['refuted'] += r['refuted']; acc = float((p == v[held]).mean())
                    res[k]['right'].append(acc); res[k]['complete'] += acc >= .95; res[k]['wrong'] += int((p[h] != v[held][h]).sum())
            for k in res: res[k]['right'] = float(np.mean(res[k]['right']))
            print(json.dumps(dict(rec, cpu=time.process_time()-t0, **res)), file=out, flush=True)


def learn(net, T, fit_, val, te, params, cap, wd, E=None, every=250):
    """One optimizer throughout. Stops at the first checkpoint with validation >= .95; else returns the best one."""
    opt = torch.optim.AdamW(params, lr=1e-3, weight_decay=wd, betas=(.9, .98))
    x, y, z = torch.tensor(fit_//N), torch.tensor(fit_ % N), torch.tensor(T.reshape(-1)[fit_])
    best, curve = None, []
    for s in range(1, cap+1):
        loss = F.cross_entropy(net(x, y, E), z); opt.zero_grad(); loss.backward(); opt.step()
        if s % every == 0:
            v = X.acc(net, T, val, E); curve.append([s, round(v, 4)])
            if best is None or v > best['val']:
                best = dict(val=v, held=X.acc(net, T, te, E), fit=X.acc(net, T, fit_, E), step=s)
            if v >= .95: break
    return dict(best, ran=s, curve=curve, example_steps=s*len(fit_))


def jobs():
    out = []
    for s in SEEDS:
        out += [(s, t, f, 'ALIGN') for t in ABEL for f in (.15, .2, .25, .3, .4)]
        out += [(s, t, .4, 'ALIGN') for t in ('D24', 'comm_isotope', 'near48')]
        out += [(s, t, f, 'SCRATCH') for t in ABEL for f in (.4, .55, .7)]
    return out


def body(seed, folder):
    torch.manual_seed(seed); m = G.Net(N); tr, te = G.split(N, .5, seed)
    r = learn(m, G.cyclic(N), tr, te, te, list(m.parameters()), 6000, 1.0)     # stops at >= .95 held; then polished
    G.fit(m, G.cyclic(N), tr, te, 1000, m.parameters(), wd=1.0, every=1000)
    r.update(kind='body', seed=seed, examples=len(tr), charged_steps=r['ran']+1000, final_held=X.acc(m, G.cyclic(N), te))
    torch.save(m.state_dict(), folder/f'A_{seed}.pt')
    return m, r


def net(out, folder):
    torch.set_num_threads(1); state = {}
    for s in SEEDS:
        m, r = body(s, folder); state[s] = {k: v.clone() for k, v in m.state_dict().items()}
        print(json.dumps(r), file=out, flush=True)
    for s, name, f, arm in jobs():
        T = tables(s)[name]; tr, te = G.split(N, f, s+1); val, fit_ = tr[:len(tr)//3], tr[len(tr)//3:]
        t0 = time.process_time(); torch.manual_seed(s+5); m = G.Net(N)
        if arm == 'ALIGN':
            m.load_state_dict(state[s])
            for p in m.body_parameters(): p.requires_grad_(False)
            E = torch.nn.Parameter(torch.randn(N, 128)/128**.5)
            r = learn(m, T, fit_, val, te, [E], 2000, 0., E)
        else:
            r = learn(m, T, fit_, val, te, list(m.parameters()), 10000, 1.)
        r.update(kind='fit', seed=s, table=name, frac=f, arm=arm, examples=len(tr), accept=r['val'] >= .9, cpu=time.process_time()-t0)
        print(json.dumps(r), file=out, flush=True)


if __name__ == '__main__':
    folder = Path(sys.argv[2])
    with (folder/f'{sys.argv[1]}.jsonl').open('x') as out:
        sym(out) if sys.argv[1] == 'sym' else net(out, folder)
        print(json.dumps(dict(kind='end')), file=out)
