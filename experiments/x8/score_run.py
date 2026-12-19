"""Scores X8_RUN.md forecasts F1-F11 from results/X8/run/order*.jsonl. Written before any outcome was read."""
import json, glob, collections
R = []; 
for f in sorted(glob.glob('results/X8/run/order*.jsonl')): R += [json.loads(l) for l in open(f)]
cur = {r['order']: r['curriculum'] for r in R if r['phase'] == 'order'}; done = {r['order'] for r in R if r['phase'] == 'done'}
D = {(r['order'], r['phase'], r['ck'], r['fam'], r['arm']): r for r in R if 'arm' in r}
O = sorted(cur); assert done == set(O) and len(O) == 5, (done, O)
S = ['plain', 'L-norel', 'L-rel', 'L-cooc', 'L-rand', 'L-random']; W = ['NN', 'L-flat', 'cache']; DSL = S + W; X = ['S-train', 'R-feat', 'S-full']
TF = ['T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7']; HF = ['H1', 'H2', 'H3', 'H4', 'H5', 'H6']
def show(r): return '-' if r is None else (f"{r['evals']}" if r['found'] else f"x{r['evals']}")
def tr(o, f, a): return D[o, 'train', cur[o].index(f), f, a]
def cost(o, ph, ck, f, a):   # whole-rule arms fall back to plain search when they fail
    r = D[o, ph, ck, f, a]; return r['evals'] + (D[o, ph, ck, f, 'plain']['evals'] if a in W and not r['found'] else 0)
print('curricula', cur)
print('\n== TRAINING: evaluations in curriculum order (x = not found within budget)')
for a in DSL + X:
    for o in O: print(f'{a:9s} order {o}', ' '.join(f'{f}:{show(tr(o, f, a))}' for f in cur[o]), '| cumulative', sum(cost(o, 'train', p, f, a) for p, f in enumerate(cur[o])))
print('\n== HELD OUT (order: ck4 / ck7)')
for f in HF:
    for a in DSL + X: print(f, f'{a:9s}', ' | '.join(f"{show(D.get((o,'held',4,f,a)))} / {show(D.get((o,'held',7,f,a)))}" for o in O))
print('\n== audits below 100%, false accepts, capped levels')
for k, r in D.items():
    a = r.get('audit')
    if a and a.split('/')[0] != a.split('/')[1]: print('AUDIT', k, a, r['prog'])
fa = collections.Counter()
for k, r in D.items(): fa[k[3], k[4]] += r.get('false') or 0
print('false accepts', {f'{a}:{b}': c for (a, b), c in fa.items() if c}); print('capped', [k for k, r in D.items() if r.get('capped')])
H = lambda o, f, a, ck=7: D[o, 'held', ck, f, a]
F = {}
F['F1 no DSL arm finds H4'] = not any(H(o, 'H4', a, c)['found'] for o in O for a in DSL for c in (4, 7))
F['F2 no DSL arm finds H2/H5/H6'] = not any(H(o, f, a, c)['found'] for o in O for f in ('H2', 'H5', 'H6') for a in DSL for c in (4, 7))
F['F3 plain finds H3 5/5'] = all(H(o, 'H3', 'plain')['found'] for o in O)
F['F4 L-norel finds H3 ck7 >=3/5'] = sum(H(o, 'H3', 'L-norel')['found'] for o in O) >= 3
F['F5 L-rel < L-norel on H3 ck7 >=4/5'] = sum(H(o, 'H3', 'L-rel')['evals'] < H(o, 'H3', 'L-norel')['evals'] for o in O) >= 4
F['F6 S-train H3 <100 evals 5/5'] = all(H(o, 'H3', 'S-train')['found'] and H(o, 'H3', 'S-train')['evals'] < 100 for o in O)
cum = {(a, o): sum(cost(o, 'train', p, f, a) for p, f in enumerate(cur[o])) for a in DSL for o in O}
F['F7 L-norel cumulative > plain >=4/5'] = sum(cum['L-norel', o] > cum['plain', o] for o in O) >= 4
F['F8 L-rel cumulative < L-norel >=4/5'] = sum(cum['L-rel', o] < cum['L-norel', o] for o in O) >= 4
q = [o for o in O if cur[o].index('T2') < cur[o].index('T7') and tr(o, 'T2', 'L-norel')['found']]
F[f'F9 T2 before T7 -> T7 not found by L-norel (orders {q})'] = all(not tr(o, 'T7', 'L-norel')['found'] for o in q)
F['F10 no memory arm solves a held-out family S-train does not'] = not any(H(o, f, a, c)['found'] and not H(o, f, 'S-train', c)['found'] for o in O for f in HF if f != 'H1' for a in DSL[1:] for c in (4, 7))
F['F11 some accepted program fails its audit'] = any(r.get('audit') and r['audit'].split('/')[0] != r['audit'].split('/')[1] for r in D.values())
P = dict(F1=.95, F2=.97, F3=.9, F4=.25, F5=.2, F6=.95, F7=.8, F8=.3, F9=.85, F10=.93, F11=.1)
print('\n== FORECASTS'); b = 0
for k, v in F.items(): p = P[k.split()[0]]; b += (p - v) ** 2; print(k, '->', v, f'(p={p})')
print('Brier', round(b / len(F), 3)); print('primary contrast (H4) orders with L-rel < L-norel:', sum(H(o, 'H4', 'L-rel')['evals'] < H(o, 'H4', 'L-norel')['evals'] and H(o, 'H4', 'L-rel')['found'] for o in O), 'of 5')
