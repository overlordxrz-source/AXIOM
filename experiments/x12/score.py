"""Scores X12 by the registered rules. python score.py SEEDS...     Two conclusions, never merged: (1) does practice with correspondences help to find new ones; (2) is the result of practical value.
Redesigned before registration after the outside audit of 2026-12-19 (the draft printed SUPPORTED for a system that lost to a conventional method, and never read the symmetric check)."""
import os, sys, json, numpy as np; from scipy import stats
NETS = ('true', 'none', 'shuf', 'told', 'told_direct', 'met', 'untrained'); CV = ('pca', 'ica', 'isomap', 'isomap_ica', 'gw', 'memory', 'memory_c'); KS = (0, 1, 2, 4, 8, 16, 32); NEED = 2.
def ci(v):
    """mean and 95% t interval, one value per seed"""
    v = np.asarray(v, float); h = stats.t.ppf(.975, len(v) - 1) * v.std(ddof=1) / len(v) ** .5; return v.mean(), v.mean() - h, v.mean() + h
def leak(ex, arms):
    """ex: arm -> excess over the exact per-surface limit, one value per SURFACE (one hidden symmetry serves all its questions). Alarm: above 0 at one-sided 0.1%. The deliberate leak must raise it, no other arm may"""
    z = {a: np.mean(ex[a]) / (np.std(ex[a], ddof=1) / len(ex[a]) ** .5 + 1e-12) for a in arms}; al = {a: bool(z[a] > 3.09) for a in arms}; return al['leak_control'] and not any(v for a, v in al.items() if a != 'leak_control'), z, al
def conclude(acc, match, leak_ok):
    """acc, match: arm -> one value per seed on the blind families, no examples. 'conv' = the conventional method that is best ON the blind families (a harder rival than any that could be chosen in advance)"""
    d = lambda t, b: ci(np.asarray(t['true']) - np.asarray(t[b])); met = min(np.mean(np.asarray(acc['met']) - np.asarray(acc[b])) for b in ('none', 'untrained')); a, m = {b: d(acc, b) for b in ('none', 'shuf', 'untrained')}, {b: d(match, b) for b in ('none', 'shuf', 'untrained')}
    if not leak_ok: return 'NO CLAIM: leak check failed', 'NO CLAIM: leak check failed'
    c = d(acc, 'conv'); value = 'SUPPORTED: beats the best conventional method' if c[1] > 0 else 'REJECTED: worse than the best conventional method' if c[2] < 0 else 'NOT SHOWN'
    if met < NEED: return 'UNINFORMATIVE: meeting the kinds in training does not help enough', value
    if a['none'][0] >= NEED and min(v[1] for v in (*a.values(), *m.values())) > 0: return 'SUPPORTED', value
    if a['none'][0] >= NEED and min(t[b][1] for t in (a, m) for b in ('none', 'shuf')) > 0: return 'PAIRING EFFECT ONLY: better than training without correspondences, but not shown to be better than an untrained network', value
    return 'NO USEFUL GAIN' if a['none'][2] < NEED else 'UNDECIDED', value
def main(S):
    OUT = os.environ.get('X12_OUT', 'results/X12'); n = len(S); R = {s: json.load(open(f'{OUT}/eval_{s}.json')) for s in S}; Y = [e for s in S if os.path.exists(f'{OUT}/sym_{s}.json') for e in json.load(open(f'{OUT}/sym_{s}.json'))]; FAM = list(dict.fromkeys(e['family'] for e in R[S[0]] if e['group'] == 'blind'))
    def tab(f, grp='blind'): K = list(dict.fromkeys(e['family'] for e in R[S[0]] if e['group'] == grp)); return np.array([[np.mean([f(e) for e in R[s] if e['group'] == grp and e['family'] == k]) for k in K] for s in S])
    def line(lab, v): m, lo, hi = ci(v); print(f'  {lab:62s} {m:+7.2f}  [{lo:+.2f}, {hi:+.2f}]  >0: {(np.asarray(v) > 0).sum()}/{n}  {np.round(v, 1)}')
    acc, mat = (lambda a, k=0: (lambda e: e['acc'][f'{a}|{k}'])), (lambda a: (lambda e: e['match'][a])); best = lambda A, g: A[int(np.argmax([tab(acc(a), g).mean() for a in A]))]
    # every choice of a variant is made twice: on new instances of TRAINED kinds (what a user could do) and on the blind families themselves (favours whoever gets it). `true` only ever gets the first; its rivals get the second in the verdict
    dep = {a: best((a, a + '_c'), 'trained') for a in NETS} | {'conv': best(CV, 'trained')}; stress = {a: best((a, a + '_c'), 'blind') for a in NETS} | {'conv': best(CV, 'blind')}; ver = dict(stress, true=dep['true'])
    print('chosen on trained kinds:', dep); print('used in the verdict    :', ver); T, Mt = {a: tab(acc(v)) for a, v in ver.items()}, {a: tab(mat(v)) for a, v in ver.items()}
    if Y:
        arms = [a for a in Y[0]['match'] if a not in ('oracle_up_to_h', 'ceiling_if_h_unknown')]; ex = {a: [e['acc'][a + '|0'] - e['acc']['ceiling_if_h_unknown|0'] for e in Y] for a in arms}; ok, z, al = leak(ex, arms)
        print(f'\n## Leak check, symmetric population, {len(Y)} surfaces: accuracy minus the exact limit for the same questions (alarm above z = 3.09)'); [print(f'  {a:18s} {np.mean(ex[a]):+6.2f}  z = {z[a]:+6.2f}{"   ALARM" if al[a] else ""}') for a in arms]; print('  passed:', ok)
    else: ok = False; print('\n## Leak check: no symmetric runs found, so no claim can be made')
    for t, X, u in (('accuracy on known rules, minus 50', T, 50), ('matching percentile of the true partner, minus 50', Mt, 50)):
        print(f'\n## PRIMARY, unfamiliar kinds, no examples: {t}'); [line(f'{a} ({ver[a]})', X[a].mean(1) - u) for a in X]; [line(f'true - {b}', (X['true'] - X[b]).mean(1)) for b in X if b != 'true']; line('positive control: met - none', (X['met'] - X['none']).mean(1)); line('positive control: met - untrained', (X['met'] - X['untrained']).mean(1))
    f = T['true'] - T['none']; r = np.random.default_rng(0); bs = [f[r.integers(n, size=n)][:, r.integers(len(FAM), size=len(FAM))].mean() for _ in range(20000)]; print('  true - none by family', dict(zip(FAM, f.mean(0).round(1))), f'; families > 0: {(f.mean(0) > 0).sum()}/{len(FAM)}; interval over seeds AND families {np.percentile(bs, [2.5, 97.5]).round(2)}')
    print(f'  surface known up to symmetry {tab(acc("oracle_up_to_h")).mean() - 50:+.2f}; best conventional per family {np.stack([tab(acc(c)) for c in CV]).mean(1).max(0).mean() - 50:+.2f}')
    p, v = conclude({a: x.mean(1) for a, x in T.items()}, {a: x.mean(1) for a, x in Mt.items()}, ok); print(f'\nCONCLUSION 1, practice with correspondences helps to find new ones: {p}\nCONCLUSION 2, practical value: {v}')
    print('\n## As it could be used: every variant chosen on trained kinds only'); [line(f'true - {b} ({dep[b]})', (T['true'] - tab(acc(dep[b]))).mean(1)) for b in dep if b != 'true']
    print('\n## Trained kinds, new instances, no examples, accuracy minus 50'); [line(f'{a} ({v_})', tab(acc(v_), 'trained').mean(1) - 50) for a, v_ in dep.items()]
    A = (*NETS, 'conventional', 'ridge_only', 'oracle_up_to_h'); print('\n## A few correspondence examples, blind: accuracy'); print('  k ' + ' '.join(f'{a[:12]:>13s}' for a in A)); Z = dict(T, conventional=T['conv'], oracle_up_to_h=tab(acc('oracle_up_to_h')), ridge_only=np.full((n, 1), 50.))
    for k in KS: print(f'  {k:2d}' + ' '.join(f'{(Z[a] if k == 0 else tab(acc(a, k))).mean():13.2f}' for a in A))
    for k in KS[1:]: print(f' k = {k}'); [line(f'true - {b}', (tab(acc('true', k)) - tab(acc(b, k))).mean(1)) for b in ('none', 'shuf', 'conventional')]
    line('true: 4 examples minus none', (tab(acc('true', 4)) - T['true']).mean(1)); line('conventional: 4 examples minus none', (tab(acc('conventional', 4)) - T['conv']).mean(1))
    for key, t in (('familiar16', '16 answers, familiar rules (the X10 measure)'), ('new16', '16 answers, new rules')):
        C = ('raw', 'kernel', 'kernel_wide', 'pca_expert'); b = C[int(np.argmax([tab(lambda e: e[key][c]).mean() for c in C]))]; print(f'\n## {t}: gain of description + raw over {b}, the best conventional arm'); Q = {a: tab(lambda e: e[key][a + '+raw']) for a in NETS if a != 'told_direct'}; [line(a, (q - tab(lambda e: e[key][b])).mean(1)) for a, q in Q.items()]; line('true - none', (Q['true'] - Q['none']).mean(1)); line('true - shuf', (Q['true'] - Q['shuf']).mean(1))
    print('\nby blind family, no examples\n  ' + ' ' * 18 + ' '.join(f'{a[:11]:>11s}' for a in T)); [print(f'  {k:18s}' + ' '.join(f'{T[a].mean(0)[i]:11.1f}' for a in T)) for i, k in enumerate(FAM)]
if __name__ == '__main__': main([int(s) for s in sys.argv[1:]])
