"""X12 power, simulated through the registered verdict function. Assumed: surface-level SD of a difference 12 (accuracy) and 14 (matching); met +8, untrained -1, same 0, shuf -3 against none; conv +8. gain: true - none, sn: seed noise SD of each network, sf: SD of the gain between families."""
import sys, numpy as np; sys.path.insert(0, 'experiments/x12'); import score as S
from collections import Counter
r = np.random.default_rng(5); off = dict(none=0, shuf=-3, same=0, untrained=-1, met=8, conv=8)
def one(g, sn, sf):
    f = g + r.normal(0, sf, 12); t = {}
    for m, sd in (('acc', 12), ('match', 14)):
        X = {a: 55 + o + r.normal(0, sn / 2 ** .5, (6, 1)) + r.normal(0, sd / 2 ** .5 / 8 ** .5, (6, 12)) for a, o in off.items()}; X['true'] = 55 + f + r.normal(0, sn / 2 ** .5, (6, 1)) + r.normal(0, sd / 2 ** .5 / 8 ** .5, (6, 12)); X['true_best'] = X['true']; t[m] = X
    d = t['acc']['true'] - t['acc']['none']; lo = np.percentile([d[r.integers(6, size=6)][:, r.integers(12, size=12)].mean() for _ in range(300)], 2.5)
    return S.conclude(*({a: x.mean(1) for a, x in t[m].items()} for m in ('acc', 'match')), True, lo)[0].split(':')[0]
print('gain seednoise famspread | SUPPORTED / GAIN, NOT THE FULL CLAIM / UNDECIDED / NO USEFUL GAIN / UNINFORMATIVE')
for g in (0, 1, 2, 3, 4, 6):
    for sn, sf in ((1, 2), (2, 2), (2, 5)): c = Counter(one(g, sn, sf) for _ in range(400)); print(f'{g:3d} {sn:6d} {sf:8d}    | ' + ' / '.join(f'{c[k] / 400:.2f}' for k in ('SUPPORTED', 'GAIN, NOT THE FULL CLAIM', 'UNDECIDED', 'NO USEFUL GAIN', 'UNINFORMATIVE')), flush=True)
