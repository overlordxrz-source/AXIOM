"""X4a runner and frozen scorer. python -m experiments.x4a_run selftest | smoke FOLDER | run FOLDER | score FOLDER"""
from itertools import combinations
import json
from pathlib import Path
import sys
import time
import numpy as np
import torch
from torch.nn import functional as F
from experiments import x2_groups as G, x2_run as X, x4_src as S
N, TS = 48, (4501, 4502)
ARMS = dict(rotor=(8, 4100), line=(8, 4200), mid=(8, 4300), Z48=(8, 4400), untrained=(8, 4600), level=(4, 4700))     # valid bodies wanted, first seed
MAIN = [(t, s) for t in ('Z48', 'Z2xZ24') for s in TS]; FALSE = [('D24', 4501), ('isotope', 4501)]                   # FALSE: first 4 bodies of each arm


def body(arm, seed, cap=5000):
    """Frozen network with N token slots, and its source competence. No target information is used."""
    if arm in ('Z48', 'untrained'):
        torch.manual_seed(seed); m = G.Net(N); c, ran = 1., 0
        if arm == 'Z48':
            tr, te = G.split(N, .5, seed); ran = min(3000, cap); G.fit(m, G.cyclic(N), tr, te, ran, m.parameters(), wd=1.0, every=ran); c = X.acc(m, G.cyclic(N), te)
        ok = c >= .99
    else:
        q = S.train(arm, seed, cap, stop=.98); c, ran = S.competence(q, seed)[0], q.ran; ok = c >= .95
        m = G.Net(N)
        with torch.no_grad():
            for a, b in zip(m.body_parameters(), q.net.body_parameters(), strict=True): a.copy_(b)
        assert all(torch.equal(a, b) for a, b in zip(m.body_parameters(), q.net.body_parameters()))
    for p in m.parameters(): p.requires_grad_(False)
    return m, dict(kind='body', arm=arm, seed=seed, competence=c, ran=ran, valid=ok)


def parts(s):
    """40% given, a third of it validation. 'un': entries not given whose mirror is not given either (diagonal entries count)."""
    tr, te = G.split(N, .4, s+1); given = np.zeros(N*N, bool); given[tr] = True
    return tr[len(tr)//3:], tr[:len(tr)//3], te, te[~given[(te % N)*N+te//N]]


def align(m, T, s, cap=2000):
    f, val, te, un = parts(s); torch.manual_seed(s+5); E = torch.nn.Parameter(torch.randn(N, 128)/128**.5)
    opt = torch.optim.AdamW([E], lr=1e-3, weight_decay=0., betas=(.9, .98)); x, y, z = torch.tensor(f//N), torch.tensor(f % N), torch.tensor(T.reshape(-1)[f])
    best, curve = None, []
    for k in range(1, cap+1):
        loss = F.cross_entropy(m(x, y, E), z); opt.zero_grad(); loss.backward(); opt.step()
        if k % 250 == 0 or k == cap:
            v = X.acc(m, T, val, E); curve.append([k, round(v, 4)])
            if best is None or v > best['val']: best = dict(val=v, fit=X.acc(m, T, f, E), held=X.acc(m, T, te, E), unmirrored=X.acc(m, T, un, E), step=k); keep = E.detach().clone()
            if v >= .95: break
    with torch.no_grad(): pred = m(torch.arange(N*N)//N, torch.arange(N*N) % N, keep).argmax(1).numpy().astype(np.uint8)
    return dict(best, ran=k, curve=curve), pred


def run(folder, arms=ARMS, cap_s=5000, cap_t=2000):
    torch.set_num_threads(1); preds = {}; t0 = time.time()
    with (folder/'run.jsonl').open('x') as out:
        say = lambda r: print(json.dumps(dict(r, t=round(time.time()-t0))), file=out, flush=True)
        say(dict(kind='header', torch=torch.__version__, numpy=np.__version__, threads=torch.get_num_threads()))
        done = {a: 0 for a in arms}; seed = {a: v[1] for a, v in arms.items()}
        for i in range(8):                                                    # interleave arms: a partial run stays balanced
            for a, (want, first) in arms.items():
                while done[a] == i < want and seed[a] < first+16:             # replace invalid bodies, 16 seeds at most
                    m, r = body(a, seed[a], cap_s); seed[a] += 1; say(dict(r, digest=X.digest(m)))
                    if not r['valid'] and cap_s == 5000: continue
                    torch.save(m.state_dict(), folder/f'body_{a}_{r["seed"]}.pt')
                    for t, s in MAIN+(FALSE if i < 4 else []):
                        q, p = align(m, X.tables(s)[t], s, cap_t); preds[f'{a}_{r["seed"]}_{t}_{s}'] = p; say(dict(kind='fit', arm=a, body=r['seed'], table=t, target=s, **q))
                    done[a] += 1
        np.savez_compressed(folder/'predictions.npz', **preds); say(dict(kind='end'))


def perm(a, b):
    """Exact one-sided permutation p for mean(a) > mean(b)."""
    v, o = np.r_[a, b], np.mean(a)-np.mean(b); n = len(a); s = v.sum()
    d = [v[list(c)].sum() for c in combinations(range(len(v)), n)]
    return float(np.mean([x/n-(s-x)/len(b) >= o-1e-12 for x in d]))


def score(rows):
    fit = [r for r in rows if r['kind'] == 'fit']
    def unit(a, t): return [float(np.mean([r['unmirrored'] for r in fit if r['arm'] == a and r['body'] == b and r['table'] == t])) for b in sorted({r['body'] for r in fit if r['arm'] == a})]
    U = {t: {a: unit(a, t) for a in ARMS} for t in ('Z48', 'Z2xZ24')}; Z = U['Z48']; M = {t: {a: float(np.mean(v)) for a, v in U[t].items()} for t in U}; m = M['Z48']
    p = {a: perm(Z['rotor'], Z[a]) for a in ('mid', 'untrained', 'line', 'level')}
    hits = dict(P1=all(p[a] <= .01 and m['rotor']-m[a] >= .2 for a in ('mid', 'untrained')), P2=m['rotor'] >= .5*m['Z48'], P3=m['rotor']-M['Z2xZ24']['rotor'] >= .15,
                P4=m['rotor']-m['line'] >= .15, P5=not any(r['val'] >= .9 for r in fit if r['table'] in ('D24', 'isotope')))
    false = {t: {a: [round(r['held'], 3) for r in fit if r['arm'] == a and r['table'] == t] for a in ARMS} for t in ('D24', 'isotope')}
    return dict(void=any(len(Z[a]) < 6 for a in ('rotor', 'mid', 'line', 'Z48')), hits=hits, kill=not hits['P1'], p_rotor_over=p, means=M, bodies={t: {a: [round(x, 3) for x in v] for a, v in U[t].items()} for t in U}, false_targets=false)


def fake(level, seed=0):
    g = np.random.default_rng(seed); out = []
    for a, (n, f) in ARMS.items():
        for i in range(n):
            for t, s in MAIN+(FALSE if i < 4 else []):
                u = float(np.clip(level[a]*(1 if t == 'Z48' else .5 if t == 'Z2xZ24' else 0)+g.normal(0, .1), 0, 1)); out.append(dict(kind='fit', arm=a, body=f+i, table=t, target=s, unmirrored=u, held=u, val=u))
    return out


def selftest():
    eff = score(fake(dict(rotor=.7, line=.3, mid=.05, Z48=.9, untrained=.02, level=.02))); assert all(eff['hits'].values()) and not eff['kill'] and not eff['void']
    null = [score(fake(dict.fromkeys(ARMS, .3), k)) for k in range(20)]; assert all(r['kill'] and not r['hits']['P4'] for r in null)
    half = score(fake(dict(rotor=.5, line=.5, mid=.5, Z48=.9, untrained=.02, level=.02))); assert half['kill']       # beating only the untrained floor is not enough
    assert abs(perm([1, 2, 3], [0, 0, 0])-1/20) < 1e-12
    f, v, te, un = parts(4501); g = set(f)|set(v); assert len(g) == 921 and not g & set(te) and all((e % N)*N+e//N not in g for e in un) and set(un) < set(te)
    return f'x4a self-test passed; {len(un)} unmirrored entries of {len(te)} held'


if __name__ == '__main__':
    k = sys.argv[1]
    if k == 'selftest': print(selftest())
    elif k == 'smoke': run(Path(sys.argv[2]), {a: (1, f+50) for a, (_, f) in ARMS.items()}, 20, 20)
    elif k == 'run': run(Path(sys.argv[2]))
    else:
        R = [json.loads(l) for l in (Path(sys.argv[2])/'run.jsonl').read_text().splitlines()]; assert R[-1]['kind'] == 'end'
        print(json.dumps(score(R), indent=1))
