"""Frozen scorer for X6 reuse (Q1-Q8). python results/X6/reuse/score.py results/X6/reuse/main/run0.jsonl results/X6/reuse/main/run1.jsonl"""
import json, sys, numpy as np
R = [json.loads(l) for f in sys.argv[1:] for l in open(f)]; seeds = sorted({r['seed'] for r in R if r['kind'] == 'source'}); assert seeds == list(range(6700, 6720)), seeds
def arm(kind, table, source=None): return {r['seed']-1000: r for r in R if r['kind'] == kind and r['table'] == table and (source is None or r.get('source') == source)}
rnd = lambda t: arm('random memory', t); none = lambda t: arm('none', t)
def paired(tab, m):
    S = sorted(m); c = rnd(tab); w = sum(m[s]['tries'] < c[s]['tries'] for s in S); ratio = float(np.median([m[s]['tries']/c[s]['tries'] for s in S])) if S else None
    return dict(n=len(S), wins=w, share=w/len(S) if S else None, median_ratio=ratio, ties=sum(m[s]['tries'] == c[s]['tries'] for s in S))
P = {f'{a}->{b}': paired(b, arm('memory', b, a)) for a, b in (('Z2xZ24', 'Z2xZ24'), ('Dic12', 'Dic12'), ('D24', 'D24'), ('D24', 'switch'), ('D24', 'Dic12'), ('Z2xZ24', 'Dic12'), ('Dic12', 'D24'), ('D24', 'clean'), ('Z2xZ24', 'clean'))}
P['composed->Dic12'] = paired('Dic12', arm('composed', 'Dic12'))
med = lambda d: float(np.median([r['tries'] for r in d.values()]))
src = {t: {r['seed']: r for r in R if r['kind'] == 'source' and r['table'] == t} for t in ('D24', 'Z2xZ24', 'Dic12')}
out = dict(pairs=P, sources_solved={t: sum(r['solved'] for r in v.values()) for t, v in src.items()}, medians={f'{k} {t}': med(arm(k, t)) for k in ('none', 'random memory') for t in ('D24', 'switch', 'Z2xZ24', 'Dic12', 'clean')})
h = lambda k, cond: bool(P[k]['n'] and cond(P[k]))
Q = {}
Q['Q1'] = h('Z2xZ24->Z2xZ24', lambda p: p['share'] >= .85 and p['median_ratio'] <= .2)
Q['Q2'] = h('Dic12->Dic12', lambda p: p['share'] >= .85 and p['median_ratio'] <= .2)
Q['Q3'] = h('D24->switch', lambda p: p['share'] >= .70)
Q['Q4'] = h('D24->Dic12', lambda p: p['share'] <= .40)
Q['Q5'] = h('Z2xZ24->Dic12', lambda p: p['share'] >= .70 and p['median_ratio'] <= .6)
Q['Q6'] = h('composed->Dic12', lambda p: p['share'] <= .50)
nc = med(none('clean')); Q['Q7'] = all(med(arm('memory', 'clean', a)) <= 3*nc for a in ('D24', 'Z2xZ24'))
def breakeven(t):
    Ts, Tm, Tn = float(np.median([r['tries'] for r in src[t].values()])), med(arm('memory', t, t)), med(none(t)); return dict(source=Ts, memory=Tm, none=Tn, k_le_2=bool(Ts+2*Tm < 2*Tn or Ts+Tm < Tn))
out['breakeven'] = {t: breakeven(t) for t in ('Z2xZ24', 'Dic12')}; Q['Q8'] = all(v['k_le_2'] for v in out['breakeven'].values())
prob = dict(Q1=.85, Q2=.85, Q3=.45, Q4=.70, Q5=.45, Q6=.75, Q7=.60, Q8=.70); out['forecasts'] = Q; out['brier'] = float(np.mean([(prob[k]-Q[k])**2 for k in prob])); out['cpu_s'] = sum(r['sec'] for r in R)
print(json.dumps(out, indent=1))
