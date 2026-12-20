import json, numpy as np
for f, key in (('both', None), ('both2', 'rec')):
    R = [json.load(open(f'results/X16/{f}_{s}.json')) for s in range(6)]; R = [r[key] for r in R] if key else R; M = [k for k in R[0][0] if k not in ('a', 'b', 'pop', 'p', 't')]; lv = lambda m, p: np.array([np.mean([e[m] for e in r if e['p'] == p]) for r in R]); ci = lambda d: f'{d.mean():+.1f} ± {2.571 * d.std(ddof=1) / 6 ** .5:.1f}'; print(f'\n{f}: matching, unfamiliar families; level on practised / changed population, loss, and difference from the network as it is (± over seeds)')
    for m in M: a, b = lv(m, 0), lv(m, 1); print(f'  {m:11s} {a.mean():.1f} / {b.mean():.1f}  loss {ci(a - b)}   minus net: practised {ci(a - lv("net", 0))}, changed {ci(b - lv("net", 1))}')
    for p in (0, 1): T = np.array([e['t'] for r in R for e in r if e['p'] == p]); print('  share left unturned,', ('practised', 'changed')[p], (T == 0).mean(0).round(2).tolist())
