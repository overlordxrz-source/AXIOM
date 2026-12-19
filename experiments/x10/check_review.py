"""Own check of REVIEW_X10.md from the raw files (post hoc). Faults 1-4 and 8."""
import sys, numpy as np; sys.path.insert(0, 'experiments/x10'); import score_x10 as S
R = S.load(sys.argv[1:]); n = R[0]['names']; st = lambda v: f'{np.mean(v):+5.2f} +- {S.hw(v):.2f} ({int((np.array(v) > 0).sum())}/{len(v)})'; A = lambda d, q, k: 100 * d['ok'][q][:, n.index(k)].mean(); sets = (('primary', R[:6]), ('replication', R[6:]), ('pooled', R))
Q = lambda d, s, f, c=16: (d['S'] == s) & (d['F'] == f) & (d['c'] == c)
print('fault 1: familiar rules, 16 answers, over raw; trained instance | new instance of the same kind (one value per seed and kind)')
for t, K in (('decay, bump', ('decay', 'bump')), ('other six', ('linmix', 'warp', 'therm', 'prod', 'tanhnet', 'quad')), ('quad, tanhnet', ('quad', 'tanhnet')), ('quad', ('quad',))):
    for k in ('many4+raw', 'many4'): print(f'  {t:14s}{k:10s}', ' | '.join(st([A(d, Q(d, 'familiar', f) & (d['j'] // 4 == h), k) - A(d, Q(d, 'familiar', f) & (d['j'] // 4 == h), 'raw') for d in R for h, x in enumerate(d['meta']['few']) if x in K]) for f in ('familiar', 'middle')))
print('fault 2: kinds in the known-surface cells per seed', [d['meta']['few'] for d in R])
print('fault 3: many - few, network ALONE, mean of the two new-surface cells')
for t, a, b in (('compute 16,000', 'many4', 'few4'), ('compute 4,000', 'many1', 'few1'), ('exposure', 'many4', 'few1')): print(f'  {t:15s}', ' | '.join(f'{m}: ' + st([np.mean([A(d, Q(d, s, 'unfamiliar'), a) - A(d, Q(d, s, 'unfamiliar'), b) for s in ('familiar', 'unfamiliar')]) for d in r]) for m, r in sets[:2]))
print('fault 4: 64 answers: untrained+raw - raw | many4+raw - untrained+raw, 12 seeds')
for s in ('familiar', 'unfamiliar'):
    for f in ('familiar', 'unfamiliar'): print(f'  {s}/{f}', ' | '.join(st([A(d, Q(d, s, f, 64), a) - A(d, Q(d, s, f, 64), b) for d in R]) for a, b in (('untrained+raw', 'raw'), ('many4+raw', 'untrained+raw'))))
q = Q(R[6], 'unfamiliar', 'familiar'); print('fault 8: seed 6, unfamiliar/familiar:', {k: round(A(R[6], q, k), 1) for k in S.CONV + ('many4+raw',)})
print('middle format cells, gain over best arm of the cell')
for s in ('familiar', 'unfamiliar'):
    for m, r in sets: b = max(S.CONV, key=lambda k: np.mean([A(d, Q(d, s, 'middle'), k) for d in r])); print(f'  {s} rules, {m}: {st([A(d, Q(d, s, "middle"), "many4+raw") - A(d, Q(d, s, "middle"), b) for d in r])} (best {b})')
