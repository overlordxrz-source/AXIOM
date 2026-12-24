"""Reads results of both.cpp and compares plain and effect with the registered raw files, field by field."""
import sys, glob, re, numpy as np
reg = {}
for f in glob.glob('results/EXTEND/run1/2_*.txt'):
    for l in open(f):
        s = l.split()
        if len(s) > 5 and s[4] == 'ok': reg[int(s[1]), int(s[2]), s[3]] = int(s[5])
for f in sys.argv[1:]:
    D = {}; used = {}; noise = 0; bad = 0
    for l in open(f):
        s = l.split()
        if 'NOISE' in l: noise += 1; continue
        D.setdefault(s[2], []).append(int(s[4])); used.setdefault(s[2], []).append(int(s[6]))
        if s[2] in ('plain', 'effect'): bad += reg[int(s[0]), int(s[1]), s[2]] != int(s[4])
    D = {k: np.array(v) for k, v in D.items()}; n = len(D['plain']); d = lambda a, b: (lambda x: f'{x.mean():+.2f} [{x.mean()-1.96*x.std(ddof=1)/n**.5:+.2f}, {x.mean()+1.96*x.std(ddof=1)/n**.5:+.2f}]')(D[a] - D[b])
    print(f.split('/')[-1], 'fields', n, '| differs from the registered files in', bad, '| fields with noise solved', noise)
    print('  ', ' '.join(f'{k} {v.mean():.2f} (calc mean {np.mean(used[k])/1e6:.2f}M max {max(used[k])/1e6:.2f}M)' for k, v in D.items()))
    print('   effect - both', d('effect', 'both'), '| effect+both - both', d('effect+both', 'both'), '| unsolved', f"{20-D['both'].mean():.2f} -> {20-D['effect+both'].mean():.2f}")
