"""Scores X12 by the registered rule. python score.py SEEDS..."""
import os, sys, json, numpy as np; from scipy import stats
OUT = os.environ.get('X12_OUT', 'results/X12'); S = [int(s) for s in sys.argv[1:]]; R = {s: json.load(open(f'{OUT}/eval_{s}.json')) for s in S}; n = len(S); NETS = ('true', 'none', 'shuf', 'told', 'met'); KS = (0, 1, 2, 4, 8, 16, 32)
CV = ('pca', 'ica', 'isomap', 'isomap_ica', 'gw', 'memory', 'memory_c'); FAM = list(dict.fromkeys(e['family'] for e in R[S[0]] if e['group'] == 'blind'))
def tab(f, grp='blind', fams=None):
    """seed x family means of f(task)"""
    fams = fams or list(dict.fromkeys(e['family'] for e in R[S[0]] if e['group'] == grp)); return np.array([[np.mean([f(e) for e in R[s] if e['group'] == grp and e['family'] == k]) for k in fams] for s in S])
def line(lab, v):
    """interval over seeds (Student t), one value per seed"""
    h = stats.t.ppf(.975, n - 1) * v.std(ddof=1) / n ** .5 if n > 1 else np.nan; print(f'  {lab:66s} {v.mean():+7.2f} +- {h:5.2f}  >0: {(v > 0).sum()}/{n}  {v.round(1)}'); return v.mean(), v.mean() - h, v.mean() + h
acc = lambda a, k=0: (lambda e: e['acc'][f'{a}|{k}'])
# version (as given, or put into the population's frame): fixed for `true` on new instances of TRAINED kinds; every rival gets its better one on the blind families themselves
ver = {}
for a in NETS: g = 'trained' if a == 'true' else 'blind'; m = [tab(acc(v), g).mean() for v in (a, a + '_c')]; ver[a] = (a, a + '_c')[int(np.argmax(m))]
bc = CV[int(np.argmax([tab(acc(c)).mean() for c in CV]))]; print('versions used', ver, '; best conventional translator without examples', bc)
T = {a: tab(acc(ver[a])) for a in NETS}; T['conv'] = tab(acc(bc)); T['conv_per_family'] = np.stack([tab(acc(c)) for c in CV]).mean(1).max(0)[None]
print('\n## PRIMARY: no examples, no answers; known rules on unfamiliar kinds; accuracy minus 50')
for a in (*NETS, 'conv'): line(ver.get(a, a), T[a].mean(1) - 50)
print(f'  best conventional chosen per family: {T["conv_per_family"].mean() - 50:+.2f}; oracle with the surface known up to symmetry: {tab(acc("oracle_up_to_h")).mean() - 50:+.2f}; symmetry not recoverable from data: {tab(acc("ceiling_if_h_unknown")).mean() - 50:+.2f}')
D = {b: line(f'true - {b}', (T['true'] - T[b]).mean(1)) for b in ('none', 'shuf', 'conv', 'told')}; pc = line('positive control: met - none', (T['met'] - T['none']).mean(1))
fd = (T['true'] - T['none']).mean(0); r = np.random.default_rng(0); bs = [(T['true'] - T['none'])[r.integers(n, size=n)][:, r.integers(len(FAM), size=len(FAM))].mean() for _ in range(20000)]; print('  true - none by family', dict(zip(FAM, fd.round(1))), f'families > 0: {(fd > 0).sum()}/{len(FAM)}; interval over seeds AND families {np.percentile(bs, [2.5, 97.5]).round(2)}')
sup = min(D['none'][1], D['shuf'][1]) > 0 and D['none'][0] >= 2; flat = D['none'][2] < 2; print(f'\nVERDICT (registered rule): {"SUPPORTED" if sup else "NO USEFUL GAIN (margin 2)" if flat else "UNDECIDED"}; beats the best conventional translator: {D["conv"][1] > 0}; positive control informative: {pc[0] >= 2}')
print('\n## Trained kinds, new instances, no examples')
for a in NETS: line(ver[a], tab(acc(ver[a]), 'trained').mean(1) - 50)
line(bc, tab(acc(bc), 'trained').mean(1) - 50)
print('\n## Matching percentile of the true partner, blind (50 = chance)')
for a in (*[ver[a] for a in NETS], bc): line(a, tab(lambda e: e['match'][a]).mean(1))
print('\n## A few correspondence examples, blind: accuracy'); print('  k ' + ' '.join(f'{a:>15s}' for a in (*NETS, 'conventional', 'ridge_only', 'oracle_up_to_h')))
for k in KS: print(f'  {k:2d}' + ' '.join(f'{(T[a].mean() if a in T else 50.) if k == 0 and a in NETS else T["conv"].mean() if k == 0 and a == "conventional" else np.nan if k == 0 and a == "ridge_only" else tab(acc(a, k)).mean():15.2f}' for a in (*NETS, 'conventional', 'ridge_only', 'oracle_up_to_h')))
for k in KS[1:]: print(f' k = {k}'); [line(f'true - {b}', (tab(acc('true', k)) - tab(acc(b, k))).mean(1)) for b in ('none', 'shuf', 'conventional')]
for key, t in (('familiar16', '16 answers, familiar rules (X10 measure), gain of description + raw over the best conventional arm'), ('new16', '16 answers, new rules')):
    C = ('raw', 'kernel', 'kernel_wide', 'pca_expert'); b = C[int(np.argmax([tab(lambda e: e[key][c]).mean() for c in C]))]; print(f'\n## {t}; best {b}'); Q = {a: tab(lambda e: e[key][a + '+raw']) for a in NETS}; [line(a, (Q[a] - tab(lambda e: e[key][b])).mean(1)) for a in NETS]; line('true - none', (Q['true'] - Q['none']).mean(1)); line('true - shuf', (Q['true'] - Q['shuf']).mean(1))
print('\nby blind family, no examples'); print('  ' + ' ' * 18 + ' '.join(f'{a:>8s}' for a in (*NETS, 'conv'))); [print(f'  {k:18s}' + ' '.join(f'{T[a].mean(0)[i]:8.1f}' for a in (*NETS, 'conv'))) for i, k in enumerate(FAM)]
