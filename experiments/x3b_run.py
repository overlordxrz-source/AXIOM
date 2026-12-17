"""X3b runner and frozen scorer. python -m experiments.x3b_run selftest | run FOLDER | score FOLDER"""
import json
from pathlib import Path
import sys
import numpy as np
import torch
from experiments import x2_groups as G, x2_run as X, x2b_run as B
from experiments.x3_run import readout, rho
N, BODIES, TARGETS = 48, tuple(range(3401, 3411)), tuple((t, s) for t in ('Z48', 'Z4xZ12') for s in range(3501, 3505))


def run(folder):
    torch.set_num_threads(1)
    with (folder/'run.jsonl').open('x') as out:
        say = lambda r: print(json.dumps(r), file=out, flush=True)
        say(dict(kind='header', torch=torch.__version__, numpy=np.__version__, threads=torch.get_num_threads()))
        for b in BODIES:
            torch.manual_seed(b); m = G.Net(N); T = G.cyclic(N); tr, te = G.split(N, .5, b)
            G.fit(m, T, tr, te, 3000, m.parameters(), wd=1.0, every=3000); torch.save(m.state_dict(), folder/f'body_{b}.pt')
            say(dict(kind='body', seed=b, held=X.acc(m, T, te), digest=X.digest(m), **readout(m.emb.detach().double().numpy())))
            for p in m.parameters(): p.requires_grad_(False)
            for t, s in TARGETS:
                T = X.tables(s)[t]; tr, te = G.split(N, .3, s+1); val, fit_ = tr[:len(tr)//3], tr[len(tr)//3:]
                torch.manual_seed(s+5); E = torch.nn.Parameter(torch.randn(N, 128)/128**.5)
                say(dict(kind='fit', body=b, table=t, target=s, **B.learn(m, T, fit_, val, te, [E], 2000, 0., E)))
        say(dict(kind='end'))


def score(rows):
    S = [r['seed'] for r in rows if r['kind'] == 'body' and r['held'] >= .99]; F = {(r['body'], r['table'], r['target']): r for r in rows if r['kind'] == 'fit'}
    H = np.array([[F[b, t, s]['held'] for t, s in TARGETS] for b in S])
    trial = np.array([[max(v for k, v in F[b, t, s]['curve'] if k <= 500) for t, s in TARGETS] for b in S])
    steps = np.array([[F[b, t, s]['ran'] for t, s in TARGETS] for b in S])
    pick = trial.argmax(0); c = np.arange(len(TARGETS)); sel, best, mean = H[pick, c], H.max(0), H.mean(0)
    tb = np.array([t == 'Z48' for t, _ in TARGETS]); r = {n: rho(trial[:, k].ravel(), H[:, k].ravel()) for n, k in (('Z48', tb), ('Z4xZ12', ~tb))}
    D = H.copy()
    for k in (tb, ~tb): D[:, k] -= D[:, k].mean()
    nb, nt = D.shape; row, col = D.mean(1), D.mean(0)
    msb = nt*((row-D.mean())**2).sum()/(nb-1); mst = nb*((col-D.mean())**2).sum()/(nt-2)      # two table means removed
    mse = ((D-row[:, None]-col+D.mean())**2).sum()/((nb-1)*(nt-1))
    vb, vt = max(0, (msb-mse)/nt), max(0, (mst-mse)/nb); share = float(vb/(vb+vt+mse)) if vb+vt+mse else 0.
    used = [int(np.minimum(steps[:, j], 500).sum()+max(0, steps[pick[j], j]-500)) for j in c]
    return dict(valid=len(S), void=len(S) < 6, rho_trial=r, selected_mean=float(sel.mean()), best_mean=float(best.mean()), average_body_mean=float(mean.mean()),
                selected=[round(float(v), 3) for v in sel], picked=[S[i] for i in pick], steps_used=used, body_share=share, target_share=float(vt/(vb+vt+mse)) if vb+vt+mse else 0.,
                hits=dict(V1=min(r.values()) >= .7, V2=sel.mean() >= .9, V3=bool(best.mean()-sel.mean() <= .05), V4=bool(sel.mean()-mean.mean() >= .1), V5=share < 1/3),
                held=[[round(float(v), 3) for v in h] for h in H])


def selftest():
    g = np.random.default_rng(3)
    def rows(f):
        out = [dict(kind='body', seed=b, held=1.) for b in BODIES]; q = {b: g.random() for b in BODIES}
        for b in BODIES:
            for t, s in TARGETS:
                h, v = f(q[b]); out.append(dict(kind='fit', body=b, table=t, target=s, held=h, ran=2000, curve=[[250, .0], [500, v], [2000, 1.]]))
        return score(out)
    body = rows(lambda q: (q, q)); assert body['body_share'] > .95 and not body['hits']['V5'] and body['hits']['V1'] and body['hits']['V3'] and body['steps_used'][0] == 6500
    def indep(q): h = g.random(); return h, h
    noise = rows(indep); assert noise['body_share'] < .33 and noise['hits']['V3'] and noise['hits']['V4']
    blind = rows(lambda q: (g.random(), g.random())); assert not blind['hits']['V1'] and not blind['hits']['V3']
    return 'x3b self-test passed'


if __name__ == '__main__':
    if sys.argv[1] == 'selftest': print(selftest())
    elif sys.argv[1] == 'run': run(Path(sys.argv[2]))
    else:
        R = [json.loads(l) for l in (Path(sys.argv[2])/'run.jsonl').read_text().splitlines()]; assert R[-1]['kind'] == 'end' and len(R) == 92
        print(json.dumps(score(R), indent=1, default=float))
