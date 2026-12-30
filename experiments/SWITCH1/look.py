"""SWITCH1, step 2, practice only: which pairs of methods give close calls that go both ways? python look.py practice.npz"""
import sys, itertools, numpy as np
Z = np.load(sys.argv[1])
for p in dict.fromkeys(k.split('|')[0] for k in Z.files):
    c, w, x, nm, f = (Z[p + '|' + s] for s in ('cost', 'ways', 'x', 'names', 'field')); b = c.argmin(1)
    print(f'\n{p}: {len(c)} questions; cheapest:', ', '.join(f'{a} {np.mean(b == i):.2f}' for i, a in enumerate(w)), f'| exact draws at the top {np.mean((c == c.min(1, keepdims=True)).sum(1) > 1):.2f}')
    for i, j in itertools.combinations(range(len(w)), 2):
        d = np.log2(np.maximum(c[:, j], 1) / np.maximum(c[:, i], 1)); d0 = np.mean(d == 0); q = d != 0; e = np.quantile(abs(d[q]), [.1, .2, .4]); s = d > 0
        band = [max(np.mean(s[q & (abs(d) <= t)]), 1 - np.mean(s[q & (abs(d) <= t)])) for t in e]
        print(f'  {w[i]:>12} - {w[j]:<12} first wins {np.mean(s[q]):.2f}  equal {d0:.2f}  width of closest 10/20/40% ' + ' '.join(f'{2**t - 1:6.1%}' for t in e) + '  commoner side there ' + ' '.join(f'{t:.2f}' for t in band))
