"""Replay of X8's committed records: what if every memory arm had run its search side by side with the memoryless one (one step each in turn)? Cost = 2 x the cheaper of the two, found if that is within the 200,000 budget.
Approximate: libraries are those X8 actually built. Exploratory, no new search. python results/X17/replay_x8.py"""
import json, collections, numpy as np
B = 200_000; R = [json.loads(l) for o in range(5) for l in open(f'results/X8/run/order{o}.jsonl')]; R = [r for r in R if r['phase'] != 'order' and 'arm' in r]; T = collections.defaultdict(dict); good = lambda r: r['found'] and r['audit'] in ('300/300', None) or (r['found'] and isinstance(r['audit'], str) and r['audit'].split('/')[0] == r['audit'].split('/')[1])
for r in R: T[r['phase'], r['order'], r['ck'], r['fam']][r['arm']] = r
arms = [a for a in ('L-norel', 'L-rel', 'L-cooc', 'L-rand', 'random') if any(a in v for v in T.values())] + [a for a in {r['arm'] for r in R} if a.lower().startswith('rand')]
print('arms', sorted({r['arm'] for r in R})); arms = sorted(set(arms))
pl0 = {(p, o, f): v['plain'] for (p, o, c, f), v in T.items() if 'plain' in v}
for ph in sorted({k[0] for k in T}):
    print('\n', ph, '| total evaluations over orders (families found), failed searches counted at the budget')
    for a in arms:
        own = dove = pl = 0; n = [0, 0, 0]
        for k, v in T.items():
            if k[0] != ph or a not in v: continue
            p = v.get('plain') or pl0.get((ph, k[1], k[3])) or next((x for (q, o, f), x in pl0.items() if f == k[3]), None)
            if p is None: continue
            c = lambda r: min(r['evals'], B) if r['found'] else B
            cp, ca = c(p), c(v[a]); m = min(cp if p['found'] else B, ca if v[a]['found'] else B); d = min(2 * m, B); pl += cp; own += ca; dove += d; n[0] += p['found']; n[1] += v[a]['found']; n[2] += 2 * m <= B and (p['found'] or v[a]['found'])
        if own: print(f'  {a:8s} no memory {pl:>9,} ({n[0]})   memory alone {own:>9,} ({n[1]})   side by side {dove:>9,} ({n[2]})')
