"""X3 runner and frozen scorer. python -m experiments.x3_run run|score FOLDER"""
import json
import math
from pathlib import Path
import platform
import sys
import numpy as np
import torch
from experiments import x2_groups as G, x2_run as X, x2b_run as B
N, SEEDS, TABLES = 48, tuple(range(3301, 3325)), ('Z48', 'Z4xZ12')


def readout(E):
    P = (abs(np.fft.fft(E, axis=0))**2).sum(1); P = P/P[1:].sum()
    f = np.array([P[k]+(P[N-k] if k != N//2 else 0) for k in range(1, N//2+1)])
    return dict(Q=float(sum(f[k-1] for k in range(1, N//2+1) if math.gcd(k, N) == 1)), N=float(1/(f**2).sum()), shares=[round(float(v), 4) for v in f])


def run(folder):
    torch.set_num_threads(1); preds = {}
    with (folder/'run.jsonl').open('x') as out:
        say = lambda r: print(json.dumps(r), file=out, flush=True)
        say(dict(kind='header', torch=torch.__version__, numpy=np.__version__, threads=torch.get_num_threads(), machine=platform.machine()))
        for s in SEEDS:
            torch.manual_seed(s); m = G.Net(N); T = G.cyclic(N); tr, te = G.split(N, .5, s)
            G.fit(m, T, tr, te, 3000, m.parameters(), wd=1.0, every=3000)
            say(dict(kind='body', seed=s, held=X.acc(m, T, te), digest=X.digest(m), **readout(m.emb.detach().double().numpy())))
            for p in m.parameters(): p.requires_grad_(False)
            for t in TABLES:
                T = X.tables(s)[t]; tr, te = G.split(N, .3, s+1); val, fit_ = tr[:len(tr)//3], tr[len(tr)//3:]
                torch.manual_seed(s+5); E = torch.nn.Parameter(torch.randn(N, 128)/128**.5)
                r = B.learn(m, T, fit_, val, te, [E], 2000, 0., E)
                with torch.no_grad():                      # final-step predictions on the whole table
                    preds[f'{s}_{t}'] = m(torch.arange(N*N)//N, torch.arange(N*N) % N, E).argmax(1).numpy().astype(np.uint8)
                say(dict(kind='fit', seed=s, table=t, **r))
        np.savez_compressed(folder/'final_predictions.npz', **preds)
        say(dict(kind='end'))


def rank(v):
    v = np.asarray(v, float); return np.array([(v < x).sum()+((v == x).sum()+1)/2 for x in v])


def rho(a, b):
    a, b = rank(a), rank(b)
    return float(np.corrcoef(a, b)[0, 1]) if a.std() and b.std() else 0.


def score(rows):
    body = [r for r in rows if r['kind'] == 'body' and r['held'] >= .99]; S = [r['seed'] for r in body]
    h = {t: np.array([next(r['held'] for r in rows if r['kind'] == 'fit' and r['seed'] == s and r['table'] == t) for s in S]) for t in TABLES}
    Q, n = np.array([r['Q'] for r in body]), np.array([r['N'] for r in body]); a, b = rho(Q, h['Z48']), rho(Q, h['Z4xZ12'])
    c = rho(n, h['Z48']+h['Z4xZ12']); o = np.lexsort((S, Q)); k = len(S)//2; gap = float(h['Z48'][o[-k:]].mean()-h['Z48'][o[:k]].mean())
    g, x, y = np.random.default_rng(0), rank(Q), rank(h['Z48']); null = np.array([np.corrcoef(x, g.permutation(y))[0, 1] for _ in range(100000)]) if y.std() else np.ones(1)
    return dict(valid=len(S), rho_Q_Z48=a, rho_Q_Z4xZ12=b, rho_N_mean=c, half_gap=gap, p_one_sided=float((null >= a-1e-12).mean()),
                hits=dict(R1=a >= .5, R2=a-b >= .3, R3=c >= .3, R4=gap >= .1), killed=a < .2,
                table=[dict(seed=s, Q=round(float(q), 3), N=round(float(m), 2), Z48=round(float(u), 3), Z4xZ12=round(float(v), 3)) for s, q, m, u, v in zip(S, Q, n, h['Z48'], h['Z4xZ12'])])


def selftest():
    g = np.random.default_rng(1)
    def rows(f): return [r for s in SEEDS for q in [g.random()] for r in (dict(kind='body', seed=s, held=1., Q=q, N=g.random()), dict(kind='fit', seed=s, table='Z48', held=f(q)), dict(kind='fit', seed=s, table='Z4xZ12', held=g.random()))]
    a, b, c = score(rows(lambda q: q)), score(rows(lambda q: .9)), score(rows(lambda q: 1-q))
    assert a['hits']['R1'] and a['hits']['R4'] and not a['killed'] and b['killed'] and c['killed'] and not c['hits']['R4']
    k = np.arange(48)[:, None]*2*np.pi/48
    assert readout(np.hstack([np.cos(5*k), np.sin(5*k)]))['Q'] > .999 and readout(np.hstack([np.cos(6*k), np.sin(6*k)]))['Q'] < 1e-9
    return 'x3 self-test passed'


if __name__ == '__main__':
    if sys.argv[1] == 'selftest': print(selftest())
    elif sys.argv[1] == 'run': run(Path(sys.argv[2]))
    else:
        R = [json.loads(l) for l in (Path(sys.argv[2])/'run.jsonl').read_text().splitlines()]; assert R[-1]['kind'] == 'end' and len(R) == 74
        print(json.dumps(score(R), indent=1))
