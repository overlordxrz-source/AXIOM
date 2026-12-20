"""Scores the I-3 check against research/ideas/I3_CHECK.md. > results/IDEAS/score_i3.txt"""
import json, numpy as np
R = [json.load(open(f'results/IDEAS/i3_{s}.json')) for s in range(6)]; ci = lambda d: f'{d.mean():+.1f} ± {2.571 * d.std(ddof=1) / 6 ** .5:.1f}'
lv = lambda m, p: np.array([np.mean([e[m] for e in r['rec'] if e['p'] == p]) for r in R])
print('fixed on trained kinds and other populations, per seed: prior on "no turn", temperature, label weight', [(r['rho'], r['beta'], r['lam']) for r in R])
M = ['net', 'commit', 'weighted', 'select4', 'random4', 'select8', 'random8', 'select16', 'random16', 'label32', 'best']
for p, n in ((0, 'practised population'), (1, 'changed population')):
    print(f'\n{n}: level; minus net (± over 6 seeds)')
    for m in M: print(f'  {m:9s} {lv(m, p).mean():5.1f}   {ci(lv(m, p) - lv("net", p))}')
    print(f'  two heaviest turns choose the same partner: {lv("same_action", p).mean():.1f}% of items; truly best turn is "no turn" in {100 * lv("best_is_id", p).mean():.0f}% of pairs; its weight / its prior weight, mean {lv("ratio", p).mean():.2f}')
d = lambda a, b, p=1: lv(a, p) - lv(b, p); g32 = d('label32', 'net').mean()
F = dict(Q1=(.25, d('weighted', 'net').mean() >= 1), Q2=(.60, d('weighted', 'commit').mean() >= 1), Q3=(.80, d('weighted', 'net', 0).mean() >= -.5), Q4=(.45, d('select8', 'random8').mean() >= 1), Q5=(.45, d('select4', 'net').mean() >= 3), Q6=(.60, d('random16', 'net').mean() >= .8 * g32), Q7=(.30, lv('ratio', 1).mean() > 2))
print('\nFORECASTS'); [print(f'  {k} p {p:.2f} {str(bool(o)).lower()}  Brier {(p - o) ** 2:.3f}') for k, (p, o) in F.items()]; print(f'  mean Brier {np.mean([(p - o) ** 2 for p, o in F.values()]):.3f} (always one half: .250)')
for k in (4, 8, 16): print(f'select{k} - random{k}, changed {ci(d(f"select{k}", f"random{k}"))}; practised {ci(d(f"select{k}", f"random{k}", 0))}')
