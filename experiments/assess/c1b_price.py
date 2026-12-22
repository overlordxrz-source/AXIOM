"""C1b. The same price as C1, for the arm trained WITHOUT the pair term ('none'), same items and same regression as C1. Reviewer's numbers with other code: 4.3 practised, 4.1 changed, against 7.0 and 4.5 for 'true'.
Forecast before running: 'none' is worth 3.5 to 6 pairs practised (.7), and on changed populations within 1 pair of 'true' (.75). python c1b_price.py"""
import json, numpy as np, sys
base = open('experiments/assess/c1_labels.py').read(); src = open('experiments/ideas/i3_check.py').read().split('RHO, BETA, LAMS')[0]; A = "networks(seed, ('true',))['true']"; assert src.count(A) == 1; src = src.replace(A, "networks(seed, ('none',))['none']")   # first run used '_true', matched nothing and loaded the 'true' network again (kept as c1b_wrong_network.txt)
KS = (1, 2, 4, 6, 8, 12, 16, 32); body = base[base.index("rq = np.random.default_rng([2212, seed])"):base.index('json.dump(rec')]; body = body.replace("for k in KS:", "for k in ():"); res = {'practised': [], 'changed': []}
for s in range(6):
    sys.argv = ['x', str(s)]; g = {'KS': KS, 'np': np, 'json': json, 'sys': sys}; exec(src, g); exec(body, g); old = json.load(open(f'results/ASSESS/c1_{s}.json')); assert abs(np.mean([e['net'] for e in g['rec']]) - np.mean([e['net'] for e in old])) > 1e-6, 'same network'
    for p in res:
        n = np.mean([e['net'] for e in g['rec'] if e['p'] == p]); C = [np.mean([e[f'k{k}'] for e in old if e['p'] == p]) for k in KS]; j = max(1, next(i for i in range(8) if C[i] >= n)); a, b = np.log2(KS[j - 1]), np.log2(KS[j]); res[p].append((n, 2 ** (a + (b - a) * (n - C[j - 1]) / (C[j] - C[j - 1]))))
out = [f"C1b {p}: trained without pairs {np.mean([x[0] for x in v]):.1f}, worth {np.mean([x[1] for x in v]):.1f} labelled pairs (seeds {min(x[1] for x in v):.1f} to {max(x[1] for x in v):.1f})" for p, v in res.items()]; 
for p in res:
    d = []
    for s in range(6):
        old = json.load(open(f'results/ASSESS/c1_{s}.json')); n = np.mean([e['net'] for e in old if e['p'] == p]); C = [np.mean([e[f'k{k}'] for e in old if e['p'] == p]) for k in KS]; j = max(1, next(i for i in range(8) if C[i] >= n)); a, b = np.log2(KS[j - 1]), np.log2(KS[j]); d.append(2 ** (a + (b - a) * (n - C[j - 1]) / (C[j] - C[j - 1])) - res[p][s][1])
    d = np.array(d); h = 2.571 * d.std(ddof=1) / 6 ** .5; out.append(f'C1b {p}: worth of the pair practice itself, paired by seed: {d.mean():.1f} labels [{d.mean() - h:.1f}, {d.mean() + h:.1f}]; seeds ' + ', '.join(f'{x:.1f}' for x in d))
open('results/ASSESS/c1b.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
