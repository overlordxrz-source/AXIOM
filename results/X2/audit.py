"""Second count of X2 from the JSONL rows, without the frozen scorer; plus descriptive, post hoc structure counts."""
import json
import numpy as np
from experiments import x2_groups as G, x2_run as X
R = [json.loads(l) for p in (0, 1) for l in open(f'results/X2/main/part{p}.jsonl')]; R = [r for r in R if 'arm' in r]
assert len({(r['seed'], r['table'], r['frac'], r['arm']) for r in R}) == 96
ab = ('Z48', 'Z2xZ24', 'Z4xZ12'); q = lambda **k: [r for r in R if all(r[a] == b for a, b in k.items())]
A = q(arm='ALIGN')
print('a', sum(r['held'] >= .95 for r in A if r['table'] in ab and r['frac'] == .3), 'of 9')
print('b max random', max(r['held'] for r in q(arm='RANDOM')))
print('c', max(r['held'] for r in A if r['table'] in ('D24', 'isotope')))
print('d', sum(r['held'] >= .9 for r in A if r['table'] in ab[:2] and r['frac'] == .1), 'of 6')
print('e', max(r['held'] for r in q(arm='SCRATCH', frac=.1)))
F = {(r['seed'], r['table']): r['held'] for r in q(arm='FT', frac=.1)}
print('f', sum(r['held'] >= F[r['seed'], r['table']] for r in A if r['frac'] == .1 and r['table'] in ab[:2]), 'of 6')
for f in (.1, .3):
    print('g f', f, 'abelian accepted', sum(r['accept'] for r in A if r['table'] in ab and r['frac'] == f), 'of 9; others accepted', sum(r['accept'] for r in A if r['table'] not in ab and r['frac'] == f), 'of 9')
print('accepted fits: min held', min(r['held'] for r in A if r['accept']))
for f in (.1, .3):
    print('mean held f', f, {a: {t: round(np.mean([r['held'] for r in q(arm=a, frac=f, table=t)]), 3) for t in ab+('D24', 'comm_isotope', 'isotope') if q(arm=a, frac=f, table=t)} for a in ('ALIGN', 'RANDOM', 'FT', 'SCRATCH')})
    m, both, agree = [], [], {}
    for s in X.SEEDS:
        tr, te = G.split(48, f, s+1); fit = tr[len(tr)//3:]; S = set(fit.tolist()); Sall = set(tr.tolist())
        mir = lambda i: (i % 48)*48+i//48
        m.append(np.mean([mir(i) in S for i in te])); pairs = [i for i in tr if i//48 < i % 48 and mir(i) in Sall]; both.append(len(pairs))
        for n, T in X.tables(s).items():
            v = T.reshape(-1); agree.setdefault(n, []).append(sum(v[i] != v[mir(i)] for i in pairs))
    print('share of held entries whose mirror was in the fit set', np.round(m, 3), 'mirrored observed pairs', both, 'of which disagree', agree)
