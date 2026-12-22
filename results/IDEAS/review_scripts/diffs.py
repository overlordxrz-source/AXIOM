# paired differences (per seed mean over pairs, 95% t over 6 seeds)
import json, glob, sys, numpy as np
R = [json.load(open(f)) for f in sorted(glob.glob(f'{sys.argv[1]}/probe_*.json'))]; tq = 2.571
v = lambda p, c, k: np.array([np.mean([float(e[c][k]) for e in r['rec'] if e['p'] == p]) for r in R])
ci = lambda d: f'{d.mean():+.2f} ± {tq * d.std(ddof=1) / 6 ** .5:.2f}'
for p, n in ((0, 'practised'), (1, 'changed')):
    print(n)
    for a, b in (('eig4', 'i3_r4'), ('eig8', 'i3_r8'), ('eig16', 'i3_r16'), ('select4', 'i3_r4'), ('select8', 'i3_r8'), ('oracle4', 'i3_r4'), ('oracle8', 'i3_r8'), ('best', 'best_cf'), ('i3_r4', 'flat_r4'), ('i3_r32', 'flat_r32')):
        print(f'  turn {a} - {b}: {ci(v(p, "turn", a) - v(p, "turn", b))}')
    for k in ('best', 'best_cf', 'i3_r4', 'i3_r32', 'select4', 'eig4', 'oracle4'): print(f'  rot - turn, {k}: {ci(v(p, "rot", k) - v(p, "turn", k))}')
    g32 = v(p, 'turn', 'i3_r32') - v(p, 'turn', 'net')
    for k in ('i3_r4', 'select4', 'eig4'): print(f'  share of 32-label gain, {k}: {np.mean(v(p, "turn", k) - v(p, "turn", "net")) / g32.mean():.2f}')
    for k in (8, 16): print(f'  raw regression {k} labels / raw 32 gain: {np.mean([np.mean([e[f"raw{k}"] - e["turn"]["net"] for e in r["rec"] if e["p"] == p]) for r in R]) / np.mean([np.mean([e["raw32"] - e["turn"]["net"] for e in r["rec"] if e["p"] == p]) for r in R]):.2f}')
# positive control: how much of the imposed loss does the right member restore
u = np.array([np.mean([e['untouched_net'] for e in r['rec'] if e['p'] == 2]) for r in R]); n_ = v(2, 'turn', 'net'); h = v(2, 'turn', 'lv_tg'); b = v(2, 'turn', 'best'); l32 = v(2, 'turn', 'i3_r32')
print('positive control: imposed loss', ci(u - n_), '; restored by right member', ci(h - n_), f'({np.mean(h - n_) / np.mean(u - n_):.2f} of the loss)', '; label32 minus right member', ci(l32 - h), '; best minus right member', ci(b - h))
# per-pair distribution of committed turns at k=32 on changed: how concentrated (top turn share across pairs)
from collections import Counter
for p in (0, 1):
    c = Counter(h for r in R for e in r['rec'] if e['p'] == p for h in e['turn']['i3_r32_h']); tot = sum(c.values()); print('p', p, 'label32 committed turns: distinct', len(c), 'top-5 share', round(sum(x for _, x in c.most_common(5)) / tot, 2))
