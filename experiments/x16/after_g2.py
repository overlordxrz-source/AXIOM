"""EXPLORATORY, written after the registered score was seen. By population: what does practice there buy, and how much can a method without practice (gw) read there?"""
import json, numpy as np
R = {s: json.load(open(f'results/X16/gate2/eval_{s}.json')) for s in range(6)}; SPEC = ('new0', 'new2', 'new3')
m = lambda s, g, p, a, q='match': np.mean([e['r'][a][q] for e in R[s] if e['grp'] == g and e['pop'] == p and a in e['r']])
for g in ('new', 'old'):
    print(dict(new='UNFAMILIAR FAMILIES', old='TRAINED KINDS')[g])
    print('  practised by home (asym), mean over seeds: home %.1f  spec %.1f  gw %.1f' % tuple(np.mean([m(s, g, 'asym', a) for s in range(6)]) for a in ('home', 'spec', 'gw')))
    for i, p in enumerate(SPEC):
        S = [i, i + 3]; print(f'  {p}, seeds {S}: ' + '  '.join(f'{a} {np.mean([m(s, g, p, a) for s in S]):.1f}' for a in ('home', 'spec', 'varied', 'home_none', 'gw')), '| the same spec networks at asym %.1f' % np.mean([m(s, g, 'asym', 'spec') for s in S]))
    d = [m(s, g, SPEC[s % 3], 'spec') - m(s, g, 'asym', 'spec') for s in range(6)]; print('  spec: own population minus asym, per seed', np.round(d, 1)); d = [m(s, g, 'asym', 'home') - m(s, g, SPEC[s % 3], 'home') for s in range(6)]; print('  home: own population minus the changed one, per seed', np.round(d, 1))
print('WHAT PRACTICE WITH PAIRS BUYS (matching, unfamiliar families; 95% interval resampling seeds and families, X16 scoring code not used)')
g = np.random.default_rng(1)
def ci(f, seeds, sel, n=4000):
    E = [(s, e['a'], e['b'], f(e['r'])) for s in seeds for e in R[s] if e['grp'] == 'new' and sel(s, e['pop'])]; s, a, b, v = map(np.array, zip(*E)); F = np.unique(np.r_[a, b]); ai, bi = np.searchsorted(F, a), np.searchsorted(F, b); o = []
    for _ in range(n): ws, wf = np.bincount(g.integers(6, size=6), minlength=6), np.bincount(g.integers(len(F), size=len(F)), minlength=len(F)); w = ws[s] * wf[ai] * wf[bi]; o.append((w * v).sum() / w.sum() if w.sum() else np.nan)
    return '%+.1f [%+.1f, %+.1f]' % (v.mean(), *np.nanquantile(o, (.025, .975)))
d = lambda a, b: (lambda r: r[a]['match'] - r[b]['match']); print('  home - home_none on the population home practised ', ci(d('home', 'home_none'), range(6), lambda s, p: p == 'asym')); print('  spec - home_none on the population spec practised ', ci(d('spec', 'home_none'), range(6), lambda s, p: p == SPEC[s % 3])); print('  home - home_none on the population spec practised ', ci(d('home', 'home_none'), range(6), lambda s, p: p == SPEC[s % 3])); print('  varied - varied_none on twelve fresh ones (seeds 0-2)', ci(d('varied', 'varied_none'), range(3), lambda s, p: p[:5] == 'fresh'))
