"""X5 runner and frozen scorer. python -m experiments.x5_run selftest | replay | smoke FOLDER | run FOLDER SHARD | score FOLDER"""
import json, sys, time
from pathlib import Path
import numpy as np
import torch
from torch.nn import functional as F
from experiments import x2_groups as G, x2_run as X, x4_src as S, x4a_run as A, x4b_run as B, x5_pilot as P
N, K, STARTS, TS, GRID, BAR = 48, 8, 3, (5601, 5602), 960, .95
SLOT = dict(none=(), y=(1,), z=(2,)); RIGHT = dict(add='none', sub='y', neg='z')      # where the relation must act
FALSE, HIDDEN = ('D24', 'Z2xZ24'), 'isotope'                                        # FALSE: no renaming makes them Z48. HIDDEN: is Z48, but one shared symbol table cannot say so
CTL = dict(untrained=(5520, 5521), mid=(5530, 5531))                                 # bodies that did not learn turns, given the same relation recipe
JOBS = [(t, 'back', c) for t in (*RIGHT, *FALSE, HIDDEN) for c in SLOT]+[(t, 'half', RIGHT[t]) for t in ('sub', 'neg')]


def table(t, s): return X.tables(s)[t] if t in ('D24', 'Z2xZ24') else B.table(t, s)


def make(seed, cap=5000, kind='rotor'):
    if kind == 'untrained': q = S.Source(S.ROTOR, seed); q.ran = 0
    else: q = S.train(S.MID if kind == 'mid' else S.ROTOR, seed, cap, stop=.98)
    c = S.competence(q, seed)[0]; m = G.Net(N)
    for p in q.parameters(): p.requires_grad_(False)
    with torch.no_grad():
        for a, b in zip(m.body_parameters(), q.net.body_parameters(), strict=True): a.copy_(b)
    for p in m.parameters(): p.requires_grad_(False)
    R = {n: P.relation(q, n, 'mlp', seed) for n in ('back', 'half')}
    return q, m, {n: r[0] for n, r in R.items()}, dict(kind='body', body=seed, source=kind, competence=c, ran=q.ran, relation_steps=2000, valid=c >= .95, rel_err={n: r[1] for n, r in R.items()}, digest=X.digest(m))


def snap(M, q, T, s, E, steps=500):
    """Each symbol becomes its nearest wheel state (one number), then 500 steps on those 48 numbers. Training entries only; checkpoint by validation."""
    f, val, te, un = A.parts(s); g = torch.arange(GRID)/GRID; E = torch.as_tensor(E)
    with torch.no_grad(): C = q.table(g); a, b = E-E.mean(0), C-C.mean(0); U = g[(F.normalize(a, dim=1)@F.normalize(b, dim=1).T).argmax(1)].clone()
    see = lambda U: (lambda e: dict(val=X.acc(M, T, val, e), unmirrored=X.acc(M, T, un, e)))(q.table(U).detach()); raw = see(U); keep = U.clone(); V = torch.nn.Parameter(U.clone()); opt = torch.optim.Adam([V], lr=2e-3); best = dict(raw, step=0)
    x, y, z = torch.tensor(f//N), torch.tensor(f % N), torch.tensor(T.reshape(-1)[f])
    for k in range(1, steps+1):
        loss = F.cross_entropy(M(x, y, q.table(V)), z); opt.zero_grad(); loss.backward(); opt.step()
        if k % 100 == 0:
            r = see(V)
            if r['val'] > best['val']: best = dict(r, step=k); keep = V.detach().clone()
    return dict(snapped=raw, polished=best), keep.numpy()


def run(folder, shard, seeds, starts=STARTS, cap_s=5000, cap_t=2000, steps=500):
    torch.set_num_threads(1); t0 = time.time(); save = {}
    with (folder/f'run{shard}.jsonl').open('x') as out:
        say = lambda r: print(json.dumps(dict(r, t=round(time.time()-t0))), file=out, flush=True); say(dict(kind='header', torch=torch.__version__, numpy=np.__version__))
        for seed, src in seeds:
            q, m, R, r = make(seed, cap_s, src); say(r)
            if not r['valid'] and cap_s == 5000 and src == 'rotor': continue
            torch.save(q.state_dict(), folder/f'source_{seed}.pt')
            for s in TS:
                for t, rel, c in (JOBS if src == 'rotor' else [(t, 'back', RIGHT[t]) for t in ('sub', 'neg')]):
                    T = table(t, s); M = P.Composed(m, R[rel], SLOT[c])
                    for j in range(starts):
                        a, E = B.align(M, T, s, j+10*(seed-5500), cap_t); b, U = snap(M, q, T, s, E, steps); save[f'{seed}_{t}_{s}_{rel}_{c}_{j}_E'] = E.astype(np.float32); save[f'{seed}_{t}_{s}_{rel}_{c}_{j}_U'] = U
                        say(dict(kind='fit' if src == 'rotor' else 'control', body=seed, source=src, table=t, target=s, rel=rel, comp=c, start=j, **a, **b))
        np.savez_compressed(folder/f'symbols{shard}.npz', **save); say(dict(kind='end'))


def score(rows):
    fit = [r for r in rows if r['kind'] == 'fit']; ctl = [r for r in rows if r['kind'] == 'control']; bodies = sorted({r['body'] for r in fit}); cell = {}
    for r in fit: cell.setdefault((r['rel'], r['table'], r['target'], r['body']), []).append(r)
    pol = lambda r: (r['polished']['val'], r['val'], -r['start'])
    pick = {k: max(sorted(v, key=lambda r: list(SLOT).index(r['comp'])), key=pol) for k, v in cell.items()}       # nine tries (back) or three (half)
    free = {k: max(sorted(v, key=lambda r: list(SLOT).index(r['comp'])), key=lambda r: (r['val'], -r['start'])) for k, v in cell.items()}
    acc = lambda k: pick[k]['polished']['val'] >= BAR
    true = [k for k in pick if k[0] == 'back' and k[1] in RIGHT]; false = [k for k in pick if k[1] in FALSE]; hidden = [k for k in pick if k[1] == HIDDEN]; wrong = [k for k in pick if k[0] == 'half']
    solved = {t: float(np.mean([acc(k) and pick[k]['polished']['unmirrored'] >= BAR for k in true if k[1] == t])) for t in RIGHT}; took = [k for k in true if acc(k)]
    one = lambda rel, t, b: float(np.mean([max((r for r in cell[rel, t, s, b] if r['comp'] == RIGHT[t]), key=lambda r: (r['val'], -r['start']))['unmirrored'] for s in TS]))   # free fit, same slot, three tries each
    F_ = {t: {rel: [one(rel, t, b) for b in bodies] for rel in ('back', 'half')} for t in ('sub', 'neg')}; p = {t: A.perm(v['back'], v['half']) for t, v in F_.items()}; gap = {t: float(np.mean(v['back'])-np.mean(v['half'])) for t, v in F_.items()}
    worst = [b for b in bodies if any(acc(k) for k in false if k[3] == b)]; W = [r for r in fit if r['rel'] == 'half']
    return dict(n=dict(bodies=len(bodies), true=len(true), false=len(false), hidden=len(hidden), wrong=len(wrong), control=len(ctl)),
                hits=dict(H1=(solved['sub']+solved['neg'])/2 >= .6, H1add=solved['add'] >= .6, H2=not any(map(acc, false)), H3=not any(map(acc, wrong)) and float(np.mean([r['val'] >= .5 for r in W])) >= .2, H4=len(took) >= 12 and all(pick[k]['comp'] == RIGHT[k[1]] and pick[k]['polished']['unmirrored'] >= BAR for k in took), H5=p['sub'] <= .01 and gap['sub'] >= .2, H6=any(free[k]['val'] >= BAR for k in wrong), H7=not any(r['polished']['val'] >= BAR for r in ctl)),
                kill_composition=solved['sub'] < .25 or not (p['sub'] <= .01 and gap['sub'] > 0), kill_rejection=sum(map(acc, false)) > 1, solved=solved, accepted=dict(true=len(took), false=sum(map(acc, false)), hidden=sum(map(acc, hidden)), wrong=sum(map(acc, wrong)), control=sum(r['polished']['val'] >= BAR for r in ctl)), bodies_with_false_accept=worst,
                free_gate_accepts=dict(true=sum(free[k]['val'] >= BAR for k in true), false=sum(free[k]['val'] >= BAR for k in false), wrong=sum(free[k]['val'] >= BAR for k in wrong)), best_false={t: max(r['polished']['val'] for r in fit if r['table'] == t) for t in (*FALSE, HIDDEN)}, best_control=max(r['polished']['val'] for r in ctl), best_wrong=max(r['polished']['val'] for r in W), wrong_free_val_half=float(np.mean([r['val'] >= .5 for r in W])),
                free_means={t: {r: float(np.mean(v)) for r, v in d.items()} for t, d in F_.items()}, p=p, steps_per_choice=float(np.mean([sum(r['ran']+500 for r in cell[k]) for k in true])))


def fake(good, cheat, leak=0.):
    out = []
    for b in range(8):
        for s in TS:
            for t, rel, c in JOBS:
                for j in range(3):
                    ok = rel == 'back' and RIGHT.get(t) == c and good; u = .96 if ok else cheat if rel == 'half' else .1; v = 1. if ok else leak if t in FALSE else .02
                    out.append(dict(kind='fit', body=b, table=t, target=s, rel=rel, comp=c, start=j, val=u, unmirrored=u, ran=2000, polished=dict(val=v, unmirrored=v)))
    return out+[dict(kind='control', polished=dict(val=.02))]*48


def selftest():
    r = score(fake(True, .6)); assert all(r['hits'][h] for h in ('H1', 'H1add', 'H2', 'H3', 'H4', 'H5', 'H7')) and not r['hits']['H6'] and not r['kill_composition'] and not r['kill_rejection'] and r['n'] == dict(bodies=8, true=48, false=32, hidden=16, wrong=32, control=48)
    r = score(fake(True, .97)); assert r['hits']['H6'] and r['kill_composition']                                # wrong relation as good when free: composition not shown
    r = score(fake(False, .6)); assert not r['hits']['H1'] and not r['hits']['H4'] and r['kill_composition']
    r = score(fake(True, .6, .97)); assert r['kill_rejection'] and not r['hits']['H2'] and r['accepted']['false'] == 32
    for s in TS:
        for t in (*FALSE, HIDDEN): assert all(len(set(q)) == N for q in table(t, s)) and all(len(set(q)) == N for q in table(t, s).T)
    return 'x5 self-test passed'


def replay():
    """Must reproduce pilot 3 exactly: body 9105, target 9401, start 1."""
    torch.set_num_threads(1); q, m, R, _ = make(9105); L = [json.loads(l) for l in open('results/X5/pilot3/pilot.jsonl')]; n = 0
    for t, rel in (('sub', 'back'), ('neg', 'back'), ('sub', 'half')):
        T = B.table(t, 9401); M = P.Composed(m, R[rel], SLOT[RIGHT[t]]); a, E = B.align(M, T, 9401, 1); b, _ = snap(M, q, T, 9401, E); o = [r for r in L if r['kind'] == 'fit' and (r['body'], r['table'], r['arm'], r['start']) == (9105, t, rel, 1)][0]
        assert a['val'] == o['val'] and a['curve'] == o['curve'] and b['polished'] == o['polished'] and b['snapped'] == o['snapped']; n += 1
    return f'replayed {n} pilot fits exactly'


if __name__ == '__main__':
    k = sys.argv[1]
    if k == 'selftest': print(selftest())
    elif k == 'replay': print(replay())
    elif k == 'smoke': run(Path(sys.argv[2]), 0, ((5590, 'rotor'), (5591, 'untrained'), (5592, 'mid')), 1, 20, 20, 100)
    elif k == 'run': i = int(sys.argv[3]); run(Path(sys.argv[2]), i, [(b, 'rotor') for b in range(5500+i, 5500+K, 2)]+[(CTL[c][i], c) for c in CTL])
    else:
        rows = [[json.loads(l) for l in (Path(sys.argv[2])/f'run{i}.jsonl').read_text().splitlines()] for i in (0, 1)]; assert all(r[-1]['kind'] == 'end' for r in rows); print(json.dumps(score(rows[0]+rows[1]), indent=1))
