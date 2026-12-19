"""Scores G1-G10 of repr_pilot.py. Written before the pilot ran."""
import json, sys, numpy as np
R = [json.loads(l) for l in open(sys.argv[1])]; H = [r for r in R if r['kind'] == 'held']; acq = [r for r in R if r['kind'] == 'acq']
S = sorted({r['seed'] for r in H}); C = sorted({r['c'] for r in H}); arms = list(H[0]['res']); FAM = ['johnson', 'weitzman', 'rework', 'twocost']; NC = FAM[:3]
A = {(r['seed'], r['fam'], r['c'], a): r['res'][a] for r in H for a in arms}; assert len(S) == 8, S
m = lambda f, c, a, i=0: float(np.mean([A[s, f, c, a][i] for s in S])); se = lambda f, c, a: float(np.std([A[s, f, c, a][0] for s in S], ddof=1) / len(S) ** .5)
for f in FAM:
    print(f'\n== {f}' + (' (DISGUISED COPY)' if f == 'twocost' else '') + ': mean pair accuracy over 8 seeds [share of 8-item instances ordered optimally]'); print(' ' * 14 + ''.join(f'{c:>14d}' for c in C))
    for a in arms: print(f'{a:14s}' + ''.join(f'{100*m(f,c,a):7.1f}' + (f' [{100*m(f,c,a,1):4.0f}]' if f != 'weitzman' and a != 'retrieve' else '       ') for c in C))
def need(s, f, a): return next((c for c in C if A[s, f, c, a][0] >= .95), None)
print('\nlabels needed for 95% (median over seeds, - = not within 256)')
for a in arms: print(f'{a:14s}', {f: (lambda v: '-' if v == 9999 else v)(float(np.median([need(s, f, a) or 9999 for s in S]))) for f in FAM})
nc = lambda c, a: float(np.mean([m(f, c, a) for f in NC])); ks = [nc(16, f'phi{k}') for k in (1, 2, 4, 7)]; print('\nexperience curve at 16 labels, k=1,2,4,7:', [round(100 * x, 1) for x in ks], '| random', round(100 * nc(16, 'random'), 1), 'scrambled', round(100 * nc(16, 'scrambled7'), 1), 'one family x7', round(100 * nc(16, 'one_family_x7'), 1))
sav = []
for s in S:
    for f in FAM:
        b = [need(s, f, a) for a in ('kernel', 'expert')]; b = min([x for x in b if x] or [256 * 2]); p = need(s, f, 'phi7'); sav.append(0 if p is None else (b if b <= 256 else 256) - p)
sv = float(np.mean(sav)); lab = acq[0]['cost']['phi7']['labels']; print('mean labels saved per family', round(sv, 1), '| acquisition', lab, 'labels,', round(np.mean([a['cost']['phi7']['s'] for a in acq]), 1), 's | families to pay back', 'never' if sv <= 0 else round(lab / sv))
J = 'johnson'; G = {'G1': (all(m(J, c, 'phi7') > max(m(J, c, 'kernel'), m(J, c, 'expert')) for c in (16, 64)), .35), 'G2': (all(m(J, c, 'phi7') > m(J, c, 'kernel') for c in (16, 64)), .60),
 'G3': (all(x < y for x, y in zip(ks, ks[1:])), .60), 'G4': (nc(16, 'scrambled7') <= nc(16, 'random') + .01, .75), 'G5': (nc(16, 'phi7') > nc(16, 'one_family_x7'), .75), 'G6': (m(J, 64, 'retrieve') < m(J, 64, 'phi7'), .70),
 'G7': (m(J, 64, 'phi7') > m(J, 64, 'compiled'), .35), 'G8': (m(J, 64, 'phi7', 1) >= .9, .10), 'G9': (sv * 4 < lab, .97), 'G10': (sv >= 32, .50)}
for k, (v, p) in G.items(): print(k, bool(v), f'(p={p})')
print('Brier', round(float(np.mean([(p - v) ** 2 for v, p in G.values()])), 3)); print('standard errors on Johnson at 16/64:', {a: (round(100 * se(J, 16, a), 2), round(100 * se(J, 64, a), 2)) for a in ('kernel', 'expert', 'phi7', 'compiled')})
