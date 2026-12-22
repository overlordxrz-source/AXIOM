# Summary of probe_*.json: mean over pairs per seed, then mean and 95% t interval over seeds (as score_i3.py)
import json, sys, glob, numpy as np
D = sys.argv[1]; R = [json.load(open(f)) for f in sorted(glob.glob(f'{D}/probe_*.json'))]; S = len(R); tq = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776, 6: 2.571}[S]
print('seeds', [r['seed'] for r in R], 'pairs per seed', [sum(e['p'] == 1 for e in r['rec']) for r in R], 'replay ok', [f"{r['replay_ok']}/{r['replay_n']}" for r in R], 'LAM', [r['LAM'] for r in R], 'LAM2', [r['LAM2'] for r in R])
def v(p, cls, k, sub=None):
    o = []
    for r in R:
        E_ = [e for e in r['rec'] if e['p'] == p and (sub is None or sub(e))]; x = [float((e[cls] if cls else e)[k]) for e in E_]; o.append(np.mean(x) if x else np.nan)
    return np.array(o)
ci = lambda d: f'{np.nanmean(d):6.2f} ± {tq * np.nanstd(d, ddof=1) / S ** .5:4.2f}'
def line(lbl, p, cls, k, base=None, sub=None):
    a = v(p, cls, k, sub); s = f'  {lbl:34s} {ci(a)}'
    if base is not None: s += f'   minus {base[2]}: {ci(a - v(p, base[0], base[1], sub))}'
    print(s)
for p, name in ((0, 'PRACTISED population (truth: no turn)'), (1, 'CHANGED population')):
    print(f'\n=== {name} ===')
    nb = ('turn', 'net', 'net')
    for cls in ('turn', 'rot', 'scal'):
        print(f' class {cls}' + (' (i3 fitted turns)' if cls == 'turn' else ' (47 random rank rotations, same krr)' if cls == 'rot' else ' (identity shrunk toward the mean by .30-.98)'))
        ks = ['best', 'best_cf', 'commit', 'weighted'] + [f'i3_r{k}' for k in (1, 2, 4, 8, 16, 32)] + [f'flat_r{k}' for k in (1, 2, 4, 8, 16, 32)] + [f'{h}{k}' for h in ('select', 'eig') for k in (4, 8, 16)] + ['oracle4', 'oracle8']
        if cls == 'scal': ks = ['best', 'best_cf', 'commit', 'weighted', 'i3_r1', 'i3_r2', 'i3_r4', 'i3_r8', 'i3_r16', 'i3_r32', 'flat_r4', 'flat_r32']
        if cls == 'turn': line('net', p, cls, 'net'); line('fitted identity (krr, kept)', p, cls, 'fid', nb)
        for k in ks: line(k, p, cls, k, nb)
        line('share committed to "no turn", i3 k=4', p, cls, 'i3_r4_id'); line('share committed to "no turn", i3 k=32', p, cls, 'i3_r32_id'); line('share committed to "no turn", flat k=32', p, cls, 'flat_r32_id')
        line('best-of-48 is "no turn"', p, cls, 'best_is_id'); line('gap argmin is "no turn"', p, cls, 'gap_id'); line('variance of fitted members / raw', p, cls, 'var'); line('spearman(-gap, level) over 48', p, cls, 'sp')
        if cls != 'scal': line('weight ratio of best member (w0/prior)', p, cls, 'ratio_tg')
        if cls == 'turn':
            line('top-1 accuracy of net (64 candidates)', p, cls, 'top1_net'); line('two heaviest: same partner', p, cls, 'same_top2'); line('identity vs fitted identity: same partner', p, cls, 'same_id_fid')
            for h in ('select', 'eig'):
                for k in (4, 8, 16): line(f'{h}{k} steps with zero criterion', p, cls, f'{h}{k}_ties')
            for k in (1, 2, 4):
                a = np.array([np.mean([e['turn'][f'i3_r{k}_top'][-1] for e in r['rec'] if e['p'] == p]) for r in R]); print(f'  top posterior weight after {k} random labels (i3 prior): {ci(a)}')
            a = np.array([np.mean([e['turn']['i3_r32_top'][k - 1] for e in r['rec'] if e['p'] == p]) for r in R for k in (8,)]); print(f'  top posterior weight after 8 labels (k=32 run): {ci(a)}')
        if cls == 'scal': line('identity vs alpha .9: same partner', p, cls, 'same_id_a90')
    for k in (8, 16, 32): line(f'raw readings, kernel regression, {k} labels', p, None, f'raw{k}', nb); line(f'description + regression correction, {k} labels', p, None, f'corr{k}', nb)
print('\n=== POSITIVE CONTROL: practised population, a known wrong turn imposed before surface I (pools cannot see it); right member h0 = inverse turn ===')
line('net on the same pair, no turn imposed', 2, None, 'untouched_net'); line('net with the turn imposed (identity member)', 2, 'turn', 'net'); line('right member h0 (fitted inverse turn)', 2, 'turn', 'lv_tg'); line('best of 48 members', 2, 'turn', 'best'); line('best is h0', 2, 'turn', 'best_is_tg'); line('best_cf', 2, 'turn', 'best_cf')
line('gap argmin is h0', 2, 'turn', 'gap_tg'); line('weight ratio of h0 before labels', 2, 'turn', 'ratio_tg')
for pn in ('i3', 'flat'):
    for k in (1, 2, 4, 8, 16, 32): line(f'{pn} prior, {k} random labels: level', 2, 'turn', f'{pn}_r{k}'); line(f'   hit (commits to h0)', 2, 'turn', f'{pn}_r{k}_hit'); line(f'   posterior mass on h0', 2, 'turn', f'{pn}_r{k}_mass'); line(f'   commits to identity', 2, 'turn', f'{pn}_r{k}_id')
for h in ('select', 'eig'):
    for k in (4, 8, 16): line(f'{h}{k} level', 2, 'turn', f'{h}{k}'); line(f'   hit', 2, 'turn', f'{h}{k}_hit')
for k in (4, 8): line(f'oracle{k} level', 2, 'turn', f'oracle{k}'); line(f'   hit', 2, 'turn', f'oracle{k}_hit')
ok = lambda e: e['turn']['lv_tg'] >= e['untouched_net'] - 5
print(' subset where the right member restores the level (lv[h0] >= untouched - 5): share', ci(np.array([np.mean([ok(e) for e in r['rec'] if e['p'] == 2]) for r in R])))
for k in (4, 32): line(f'   i3 {k} labels hit, valid subset', 2, 'turn', f'i3_r{k}_hit', sub=ok); line(f'   flat {k} labels hit, valid subset', 2, 'turn', f'flat_r{k}_hit', sub=ok)
line('   best is h0, valid subset', 2, 'turn', 'best_is_tg', sub=ok)
