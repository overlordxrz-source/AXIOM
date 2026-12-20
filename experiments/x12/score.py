"""Scores X12 by the registered rules. python score.py SEEDS...     Two conclusions, never merged: (1) does practice with correspondences help to find new ones; (2) is the result of practical value.
Redesigned before registration after the outside audit of 2026-12-19 (the draft printed SUPPORTED for a system that lost to a conventional method, and never read the symmetric check)."""
import os, sys, json, numpy as np; from scipy import stats
NETS = ('true', 'none', 'shuf', 'same', 'told', 'told_direct', 'met', 'untrained'); CV = ('pca', 'ica', 'isomap', 'isomap_ica', 'gw', 'memory', 'memory_c'); KS = (0, 1, 2, 4, 8, 16, 32); NEED = 2.
def ci(v):
    """mean and 95% t interval, one value per seed"""
    v = np.asarray(v, float); h = stats.t.ppf(.975, len(v) - 1) * v.std(ddof=1) / len(v) ** .5; return v.mean(), v.mean() - h, v.mean() + h
def leak(ex, arms):
    """ex: arm -> accuracy minus the accuracy the same answers would have on average over the 48 symmetries, one value per SURFACE. Mean exactly 0 without a leak. Alarm: above 0 at one-sided 0.1%. The deliberate leak must raise it, no other arm may"""
    z = {a: np.mean(ex[a]) / (np.std(ex[a], ddof=1) / len(ex[a]) ** .5 + 1e-12) for a in arms}; al = {a: bool(z[a] > 3.09) for a in arms}; return al['leak_control'] and not any(v for a, v in al.items() if a != 'leak_control'), z, al
def conclude(acc, match, leak_ok, wide_lo=1.):
    """acc, match: arm -> one value per seed on the blind families, no examples. 'conv' = the conventional method best ON the blind families; 'true' = reading chosen on trained kinds; 'true_best' = its better reading on the blind families, which only the NEGATIVE verdicts must also respect.
    wide_lo: lower end of the interval of true - none over seeds AND families. The order of the tests is the registered order"""
    d = lambda t, b, w='true': ci(np.asarray(t[w]) - np.asarray(t[b]))
    if not leak_ok: return 'NO CLAIM: leak check failed', 'NO CLAIM: leak check failed'
    c, cb = d(acc, 'conv'), d(acc, 'conv', 'true_best'); value = 'SUPPORTED: beats the best conventional method' if c[1] > 0 else 'REJECTED: worse than the best conventional method' if max(c[2], cb[2]) < 0 else 'NOT SHOWN'
    met = [d(acc, b, 'met') for b in ('none', 'untrained')]
    if min(v[0] for v in met) < NEED or min(v[1] for v in met) <= 0: return 'UNINFORMATIVE: meeting the kinds in training does not help enough', value
    low = lambda *B: min(d(t, b)[1] for t in (acc, match) for b in B); a = d(acc, 'none')
    if a[0] >= NEED and low('none', 'shuf') > 0:
        miss = [w for w, bad in (('not shown to beat an untrained network', low('untrained') <= 0), ('not shown to beat matching items on one and the same surface', low('same') <= 0), ('not shown to extend beyond these 12 families', wide_lo <= 0)) if bad]
        return ('GAIN, NOT THE FULL CLAIM: ' + '; '.join(miss)) if miss else 'SUPPORTED', value
    return 'NO USEFUL GAIN' if max(a[2], d(acc, 'none', 'true_best')[2]) < NEED else 'UNDECIDED', value
SETTING, STEPS, NFAM, NINST = dict(pw=1., G=24, m=24), 16000, 12, 8
def load(S, OUT, smoke=False):
    """refuses incomplete, repeated or non-registered data"""
    if not smoke: assert list(S) == [0, 1, 2, 3, 4, 5], 'the registered seeds are 0 to 5, each once'
    out = {}
    for what in ('eval', 'sym'):
        for s in S:
            f = json.load(open(f'{OUT}/{what}_{s}.json')); r = f['rec']; assert (f['seed'], f['what']) == (s, what); cnt = {}
            for e in r: cnt[e['group'], e['family'], e['inst']] = cnt.get((e['group'], e['family'], e['inst']), 0) + 1; v = [*e['acc'].values(), *e['match'].values(), *e['centre'].values()]; assert np.isfinite(v).all(), (what, s, e['family'])
            assert set(cnt.values()) == {1}, 'repeated surface'; fam = {k for g, k, _ in cnt if g == 'blind'}; out[what, s] = r
            if not smoke: assert f['env'] == {} and f['ninst'] == NINST and len(fam) == NFAM and sum(g == 'blind' for g, _, _ in cnt) == NFAM * NINST and len(cnt) == NFAM * NINST + 32 * (what == 'eval'), (what, s, 'families or instances')
            assert fam == {e['family'] for e in out['eval', S[0]] if e['group'] == 'blind'}, 'families differ'; assert [sorted(e['acc']) for e in r] == [sorted(r[0]['acc'])] * len(r), 'arms differ'
    for s in S if not smoke else ():
        for m in ('true', 'none', 'shuf', 'same', 'told', 'met', 'symtrue'): t = json.load(open(f'{OUT}/train_{s}_{m}.json')); assert (t['seed'], t['mode'], t['steps'], t['setting'], t['env'], t['kinds']) == (s, m, STEPS, SETTING, {}, 16 + NFAM * (m == 'met')), (s, m, 'not the registered training')
    return out
def main(S, smoke=False):
    OUT = os.environ.get('X12_OUT', 'results/X12'); n = len(S); D = load(S, OUT, smoke); R = {s: D['eval', s] for s in S}; Y = [e for s in S for e in D['sym', s]]; FAM = list(dict.fromkeys(e['family'] for e in R[S[0]] if e['group'] == 'blind'))
    def tab(f, grp='blind'): K = list(dict.fromkeys(e['family'] for e in R[S[0]] if e['group'] == grp)); return np.array([[np.mean([f(e) for e in R[s] if e['group'] == grp and e['family'] == k]) for k in K] for s in S])
    def line(lab, v): m, lo, hi = ci(v); print(f'  {lab:62s} {m:+7.2f}  [{lo:+.2f}, {hi:+.2f}]  >0: {(np.asarray(v) > 0).sum()}/{n}  {np.round(v, 1)}')
    acc, mat = (lambda a, k=0: (lambda e: e['acc'][f'{a}|{k}'])), (lambda a: (lambda e: e['match'][a])); best = lambda A, g: A[int(np.argmax([tab(acc(a), g).mean() for a in A]))]
    # every choice of a variant is made twice: on new instances of TRAINED kinds (what a user could do) and on the blind families themselves (favours whoever gets it). `true` only ever gets the first; its rivals get the second in the verdict
    dep = {a: best((a, a + '_c'), 'trained') for a in NETS} | {'conv': best(CV, 'trained')}; stress = {a: best((a, a + '_c'), 'blind') for a in NETS} | {'conv': best(CV, 'blind')}; ver = dict(stress, true=dep['true'], true_best=stress['true'])
    print('chosen on trained kinds:', dep); print('used in the verdict    :', ver); T, Mt = {a: tab(acc(v)) for a, v in ver.items()}, {a: tab(mat(v)) for a, v in ver.items()}
    if True:
        arms = [a for a in Y[0]['match'] if a not in ('oracle_up_to_h', 'ceiling_if_h_unknown')]; ex = {a: [e['acc'][a + '|0'] - e['centre'][a] for e in Y] for a in arms}; ok, z, al = leak(ex, arms)
        print(f'\n## Leak check, symmetric population, {len(Y)} surfaces: accuracy minus the average of the same answers over the 48 symmetries (alarm above z = 3.09)'); [print(f'  {a:18s} {np.mean(ex[a]):+6.2f}  z = {z[a]:+6.2f}{"   ALARM" if al[a] else ""}') for a in arms]; print('  passed:', ok)
    for t, X, u in (('accuracy on known rules, minus 50', T, 50), ('matching percentile of the true partner, minus 50', Mt, 50)):
        print(f'\n## PRIMARY, unfamiliar kinds, no examples: {t}'); [line(f'{a} ({ver[a]})', X[a].mean(1) - u) for a in X]; [line(f'true - {b}', (X['true'] - X[b]).mean(1)) for b in X if b != 'true']; line('positive control: met - none', (X['met'] - X['none']).mean(1)); line('positive control: met - untrained', (X['met'] - X['untrained']).mean(1))
    f = T['true'] - T['none']; r = np.random.default_rng(0); bs = [f[r.integers(n, size=n)][:, r.integers(len(FAM), size=len(FAM))].mean() for _ in range(20000)]; print('  true - none by family', dict(zip(FAM, f.mean(0).round(1))), f'; families > 0: {(f.mean(0) > 0).sum()}/{len(FAM)}; interval over seeds AND families {np.percentile(bs, [2.5, 97.5]).round(2)}')
    print(f'  surface known up to symmetry {tab(acc("oracle_up_to_h")).mean() - 50:+.2f}; best conventional per family {np.stack([tab(acc(c)) for c in CV]).mean(1).max(0).mean() - 50:+.2f}')
    p, v = conclude({a: x.mean(1) for a, x in T.items()}, {a: x.mean(1) for a, x in Mt.items()}, ok, np.percentile(bs, 2.5)); print(f'  families with true above none: {(f.mean(0) > 0).sum()}/{len(FAM)}'); print(f'\nCONCLUSION 1, practice with correspondences helps to find new ones: {p}\nCONCLUSION 2, practical value: {v}')
    print('\n## As it could be used: every variant chosen on trained kinds only'); [line(f'true - {b} ({dep[b]})', (T['true'] - tab(acc(dep[b]))).mean(1)) for b in dep if b != 'true']
    print('\n## Trained kinds, new instances, no examples, accuracy minus 50'); [line(f'{a} ({v_})', tab(acc(v_), 'trained').mean(1) - 50) for a, v_ in dep.items()]
    A = (*NETS, 'conventional', 'ridge_only', 'oracle_up_to_h'); print('\n## A few correspondence examples, blind: accuracy'); print('  k ' + ' '.join(f'{a[:12]:>13s}' for a in A)); Z = dict(T, conventional=T['conv'], oracle_up_to_h=tab(acc('oracle_up_to_h')), ridge_only=np.full((n, 1), 50.))
    for k in KS: print(f'  {k:2d}' + ' '.join(f'{(Z[a] if k == 0 else tab(acc(a, k))).mean():13.2f}' for a in A))
    for k in KS[1:]: print(f' k = {k}'); [line(f'true - {b}', (tab(acc('true', k)) - tab(acc(b, k))).mean(1)) for b in ('none', 'shuf', 'same', 'conventional')]
    line('true: 4 examples minus none', (tab(acc('true', 4)) - T['true']).mean(1)); line('conventional: 4 examples minus none', (tab(acc('conventional', 4)) - T['conv']).mean(1))
    for key, t in (('familiar16', '16 answers, familiar rules (the X10 measure)'), ('new16', '16 answers, new rules')):
        C = ('raw', 'kernel', 'kernel_wide', 'pca_expert'); b = C[int(np.argmax([tab(lambda e: e[key][c]).mean() for c in C]))]; print(f'\n## {t}: gain of description + raw over {b}, the best conventional arm'); Q = {a: tab(lambda e: e[key][a + '+raw']) for a in NETS if a != 'told_direct'}; [line(a, (q - tab(lambda e: e[key][b])).mean(1)) for a, q in Q.items()]; line('true - none', (Q['true'] - Q['none']).mean(1)); line('true - shuf', (Q['true'] - Q['shuf']).mean(1))
    print('\nby blind family, no examples\n  ' + ' ' * 18 + ' '.join(f'{a[:11]:>11s}' for a in T)); [print(f'  {k:18s}' + ' '.join(f'{T[a].mean(0)[i]:11.1f}' for a in T)) for i, k in enumerate(FAM)]
if __name__ == '__main__': main([int(s) for s in sys.argv[1:] if s != '--smoke'], '--smoke' in sys.argv)
