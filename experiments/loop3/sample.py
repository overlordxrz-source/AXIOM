"""Room count for loop 3: a random sample of X18 problems, with needed facts, none, or as many frequent earlier facts."""
import sys, numpy as np
raw = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])]; sel = lambda r: r[4] == 'false' and int(r[2]) > 0 and (r[1].startswith('Init.Data.') or r[1].startswith('Std.Data.'))
P = sorted((r for r in raw if sel(r)), key=lambda r: (int(r[0]), int(r[2]), r[3])); R = np.load('results/X18/record.npz'); D, Dp, fam, cp = R['D'], R['Dp'], R['fam'], R['copy']; q = np.where((np.diff(Dp) >= 2) & ~cp & (fam < 3))[0]; r = np.random.default_rng(int(sys.argv[3])); N = int(sys.argv[2]); s = np.sort(r.choice(q, N, replace=False)); nm = [x[3] for x in P]
ok = lambda n: all(c.isalnum() or c in "._'?!" or ord(c) > 127 for c in n) and '_private' not in n
with open(sys.argv[4], 'w') as f:
    for i in s:
        d = [nm[j] for j in D[Dp[i]:Dp[i + 1]] if ok(nm[j])]; c = np.bincount(D[:Dp[i]], minlength=len(nm)); fr = [nm[j] for j in np.argsort(-c)[:len(d) + 8] if ok(nm[j])]
        for k, l in (('need', d), ('none', []), ('freq', fr)): f.write(f'{i}:{fam[i]}:{k}\t{nm[i]}\t{",".join(l)}\n')
