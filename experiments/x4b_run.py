"""X4b runner and frozen scorer. python -m experiments.x4b_run selftest | smoke FOLDER | run FOLDER | score FOLDER"""
import json
from pathlib import Path
import sys
import time
import numpy as np
import torch
from torch.nn import functional as F
from experiments import x2_groups as G, x2_run as X, x4_src as S, x4a_run as A
from experiments.x3_run import readout
N, K, STARTS, TS = 48, 8, 3, (5401, 5402)
LAWS = dict(sum=(5100, lambda u, v: (u+v) % 1), neg=(5200, lambda u, v: -(u+v) % 1), diff=(5300, lambda u, v: (u-v) % 1))
OWN = dict(add='sum', neg='neg', sub='diff')                              # table -> matching law
TARGETS = [(t, s) for t in OWN for s in TS]+[('isotope', TS[0])]


def table(t, s):
    I = np.arange(N); i = list(OWN).index(t) if t in OWN else 3
    raw = dict(add=(I[:, None]+I) % N, neg=-(I[:, None]+I) % N, sub=(I[:, None]-I) % N)
    T = raw[t] if t in OWN else X.isotope(raw['add'], np.random.default_rng(s+77), False)
    return G.relabel(T, np.random.default_rng(s*10+i).permutation(N))


def body(law, seed, cap=5000):
    """X4a's source training with only the composition replaced. Same sensors, sampling and stopping rule."""
    old = S.Sensors.compose; S.Sensors.compose = lambda self, u, v: LAWS[law][1](u, v)
    try: q = S.train(S.ROTOR, seed, cap, stop=.98); c = S.competence(q, seed)[0]
    finally: S.Sensors.compose = old
    m = G.Net(N)
    with torch.no_grad():
        for a, b in zip(m.body_parameters(), q.net.body_parameters(), strict=True): a.copy_(b)
    for p in m.parameters(): p.requires_grad_(False)
    return m, dict(kind='body', law=law, seed=seed, competence=c, ran=q.ran, valid=c >= .95)


def align(m, T, s, j, cap=2000):
    f, val, te, un = A.parts(s); torch.manual_seed(s+5+1000*j); E = torch.nn.Parameter(torch.randn(N, 128)/128**.5)
    opt = torch.optim.AdamW([E], lr=1e-3, weight_decay=0., betas=(.9, .98)); x, y, z = torch.tensor(f//N), torch.tensor(f % N), torch.tensor(T.reshape(-1)[f])
    best, curve = None, []
    for k in range(1, cap+1):
        loss = F.cross_entropy(m(x, y, E), z); opt.zero_grad(); loss.backward(); opt.step()
        if k % 250 == 0 or k == cap:
            v = X.acc(m, T, val, E); curve.append([k, round(v, 4)])
            if best is None or v > best['val']: best = dict(val=v, fit=X.acc(m, T, f, E), held=X.acc(m, T, te, E), unmirrored=X.acc(m, T, un, E), step=k); keep = E.detach().clone()
            if v >= .95: break
    return dict(best, ran=k, curve=curve), keep.numpy()


def run(folder, n=K, starts=STARTS, cap_s=5000, cap_t=2000, off=0):
    torch.set_num_threads(1); embs = {}; t0 = time.time(); seed = {l: LAWS[l][0]+off for l in LAWS}
    with (folder/'run.jsonl').open('x') as out:
        say = lambda r: print(json.dumps(dict(r, t=round(time.time()-t0))), file=out, flush=True)
        say(dict(kind='header', torch=torch.__version__, numpy=np.__version__, threads=torch.get_num_threads()))
        for i in range(n):
            for l in LAWS:
                while True:
                    m, r = body(l, seed[l], cap_s); seed[l] += 1; say(dict(r, digest=X.digest(m)))
                    if r['valid'] or cap_s < 5000: break
                    if seed[l] >= LAWS[l][0]+24: say(dict(kind='void', law=l)); np.savez_compressed(folder/'embeddings.npz', **embs); return
                torch.save(m.state_dict(), folder/f'body_{l}_{r["seed"]}.pt')
                for t, s in TARGETS:
                    T = table(t, s); perm = np.random.default_rng(s*10+(list(OWN).index(t) if t in OWN else 3)).permutation(N)
                    for j in range(starts):
                        q, E = align(m, T, s, j, cap_t); embs[f'{l}_{r["seed"]}_{t}_{s}_{j}'] = E.astype(np.float32)
                        Z = E[perm].astype(np.float64); sh = readout(Z-Z.mean(0))['shares']          # symbols back in residue order
                        say(dict(kind='fit', law=l, body=r['seed'], i=i, table=t, target=s, start=j, freq=int(np.argmax(sh))+1, share=float(max(sh)), **q))
        np.savez_compressed(folder/'embeddings.npz', **embs); say(dict(kind='end'))


def early(r): return max(v for k, v in r['curve'] if k <= 500)


def score(rows):
    fit = [r for r in rows if r['kind'] == 'fit']; D = {(r['law'], r['i'], r['table'], r['target'], r['start']): r for r in fit}; L = list(LAWS); st = range(STARTS)
    pick = lambda q: max(q, key=lambda r: (r['val'], -r['start']))                                                # full fits, ties to the earlier start
    B = {t: {l: [float(np.mean([pick([D[l, i, t, s, j] for j in st])['unmirrored'] for s in TS])) for i in range(K)] for l in L} for t in OWN}
    mean = {t: {l: float(np.mean(v)) for l, v in B[t].items()} for t in B}
    p = {t: {l: A.perm(B[t][OWN[t]], B[t][l]) for l in L if l != OWN[t]} for t in OWN}
    win = {t: all(p[t][l] <= .01 and mean[t][OWN[t]]-mean[t][l] >= .2 for l in p[t]) for t in OWN}
    def choose(members, t, s): return max((D[l, i, t, s, j] for l, i in members for j in st), key=early)          # ties: first listed
    mixed = {t: [choose([(L[(k+i) % 3], i) for k in range(3)], t, s) for i in range(K) for s in TS] for t in OWN}  # listing order rotates over sets
    single = {l: {t: [choose([(l, i) for i in g], t, s) for g in ((0, 1, 2), (3, 4, 5)) for s in TS] for t in OWN} for l in L}
    oracle = {t: [r['unmirrored'] for r in single[OWN[t]][t]] for t in OWN}; gap = float(np.mean([np.mean(v) for v in oracle.values()]))-float(np.mean([np.mean([r['unmirrored'] for r in mixed[t]]) for t in OWN]))
    def steps(members, t, s): c = choose(members, t, s); return sum(min(D[l, i, t, s, j]['ran'], 500) for l, i in members for j in st)+max(0, c['ran']-500)
    cost = dict(mixed=float(np.mean([steps([(l, i) for l in L], t, s) for t in OWN for i in range(K) for s in TS])), oracle=float(np.mean([steps([(OWN[t], i) for i in q], t, s) for t in OWN for q in ((0, 1, 2), (3, 4, 5)) for s in TS])), one_fit=float(np.mean([r['ran'] for r in fit if OWN.get(r['table']) == r['law']])))
    fq = [r for r in fit if OWN.get(r['table']) == r['law'] and r['law'] != 'diff']; cop = [r for r in fq if r['share'] >= .5 and np.gcd(r['freq'], N) == 1]
    right = [r['law'] == OWN[t] for t in OWN for r in mixed[t]]; avg = lambda d: float(np.mean([np.mean([r['unmirrored'] for r in d[t]]) for t in OWN])); sl = {l: avg(single[l]) for l in L}
    return dict(hits=dict(Q1=win['add'] and win['neg'], Q2=win['sub'], Q3=mean['add']['sum'] >= .6 and mean['neg']['neg'] >= .6, Q4=float(np.mean(right)) >= .9, Q5=gap <= .25,
                          Q6=not any(r['val'] >= .9 for r in fit if r['table'] == 'isotope'), Q7=len(cop) >= 8 and float(np.mean([r['unmirrored'] >= .9 for r in cop])) >= .9), kill=not win['add'], means=mean, p=p, bodies=B, chose_matching=float(np.mean(right)),
                chose_by_table={t: float(np.mean([r['law'] == OWN[t] for r in mixed[t]])) for t in OWN}, mixed_mean=avg(mixed), mixed_by_table={t: float(np.mean([r['unmirrored'] for r in mixed[t]])) for t in OWN}, single_law_mean=sl, oracle_minus_mixed=gap, target_steps=cost, dominant_coprime=[len(cop), sum(r['unmirrored'] >= .9 for r in cop), len(fq), sum(r['unmirrored'] >= .9 for r in fq)])


def fake(own, off, seed=0):
    g = np.random.default_rng(seed); out = []
    for l in LAWS:
        for i in range(K):
            for t, s in TARGETS:
                for j in range(STARTS):
                    u = float(np.clip((own if OWN.get(t) == l else 0 if t == 'isotope' else off)+g.normal(0, .08), 0, 1)); out.append(dict(kind='fit', law=l, body=i, i=i, table=t, target=s, start=j, val=u, unmirrored=u, ran=2000, freq=5, share=.9, curve=[[250, 0.], [500, u*.5], [2000, u]]))
    return out


def selftest():
    r = score(fake(.8, .05)); assert all(v for k, v in r['hits'].items() if k != 'Q7') and not r['kill'] and r['chose_matching'] == 1 and r['target_steps']['mixed'] == 6000; assert not r['hits']['Q7'] and score(fake(1.2, .05))['hits']['Q7']
    for k in range(10): r = score(fake(.4, .4, k)); assert r['kill'] and not r['hits']['Q4'] and not r['hits']['Q1']
    assert .1 < np.mean([score(fake(.4, .4, k))['chose_matching'] for k in range(10)]) < .6
    for t, s in TARGETS:
        T = table(t, s); assert all(len(set(q)) == N for q in T) and all(len(set(q)) == N for q in T.T); assert (T == T.T).all() == (t in ('add', 'neg'))
        if t in OWN:                                                       # undoing the relabelling must give back the law
            p = np.random.default_rng(s*10+list(OWN).index(t)).permutation(N); I = np.arange(N); U = np.argsort(p)[T[np.ix_(p, p)]]
            assert (U == dict(add=(I[:, None]+I) % N, neg=-(I[:, None]+I) % N, sub=(I[:, None]-I) % N)[t]).all()
    u, v = torch.tensor([.75]), torch.tensor([.5]); assert [round(float(f(u, v)), 6) for _, f in LAWS.values()] == [.25, .75, .25]
    return 'x4b self-test passed'


if __name__ == '__main__':
    k = sys.argv[1]
    if k == 'selftest': print(selftest())
    elif k == 'smoke': run(Path(sys.argv[2]), 1, 1, 20, 20, off=50)
    elif k == 'run': run(Path(sys.argv[2]))
    else:
        R = [json.loads(l) for l in (Path(sys.argv[2])/'run.jsonl').read_text().splitlines()]; assert R[-1]['kind'] == 'end'
        print(json.dumps(score(R), indent=1))
