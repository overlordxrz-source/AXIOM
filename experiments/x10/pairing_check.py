"""POST HOC. (a) Do the per-format losses come from pairing phi with raw? many4+raw against raw itself, phi alone, and the best arm. (b) New instances of trained kinds (familiar rules, middle format)."""
import sys, numpy as np; sys.path.insert(0, 'experiments/x10'); import score_x10 as S
R = S.load(sys.argv[1:]); n = R[0]['names']; a = lambda q, k: np.array([100 * d['ok'][x][:, n.index(k)].mean() for d, x in zip(R, q)]); st = lambda v: f'{v.mean():+6.2f} +- {S.hw(v):.2f} ({(v > 0).sum()}/{len(v)})'
print('(a) unfamiliar formats, 16 answers, familiar + unfamiliar rules')
for j, f in enumerate(R[0]['meta']['formats']):
    q = [np.isin(d['S'], ['familiar', 'unfamiliar']) & (d['F'] == 'unfamiliar') & (d['j'] == j) & (d['c'] == 16) for d in R]; b = max(S.CONV, key=lambda k: a(q, k).mean()); N = a(q, 'many4+raw')
    print(f'  {f:18s} raw {a(q, "raw").mean():5.1f}  best {b:11s} {a(q, b).mean():5.1f}  phi alone {a(q, "many4").mean():5.1f}  phi+raw - raw {st(N - a(q, "raw"))}  phi+raw - best {st(N - a(q, b))}  told_x - best {(a(q, "told_x") - a(q, b)).mean():+5.1f}')
print('(b) familiar rules, 16 answers')
for F in ('familiar', 'middle', 'unfamiliar'):
    q = [(d['S'] == 'familiar') & (d['F'] == F) & (d['c'] == 16) for d in R]; b = max(S.CONV, key=lambda k: a(q, k).mean()); g, h = a(q, 'many4+raw') - a(q, b), a(q, 'told_x') - a(q, b); print(f'  {F:11s} best {b:11s} gain {st(g)}  told x gains {st(h)}  share {g.mean() / h.mean():.2f}  phi alone {a(q, "many4").mean():.1f}  told x {a(q, "told_x").mean():.1f}')
