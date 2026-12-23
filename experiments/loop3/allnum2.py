"""Loop 3: number theorems with at least one needed fact that are NOT scored problems (copies, one-fact theorems): engine with the needed facts. allnum2.py RAW OUT"""
import sys, numpy as np
exec(open('experiments/loop3/sample.py').read().split("r = np.random.default_rng")[0].replace('sys.argv[1]', repr(sys.argv[1]))); nm = [x[3] for x in P]; ok = lambda n: all(c.isalnum() or c in "._'?!" or ord(c) > 127 for c in n) and '_private' not in n; Q = set(q.tolist()); n = 0
with open(sys.argv[2], 'w') as f:
    for i in np.where((fam == 0) & (np.diff(Dp) >= 1))[0]:
        if int(i) in Q or i > q[fam[q] == 0][-1]: continue
        d = [nm[j] for j in D[Dp[i]:Dp[i + 1]]]
        if ok(nm[i]) and all(map(ok, d)): f.write(f'{i}:0:need\t{nm[i]}\t{",".join(d)}\n'); n += 1
print(n, 'further number theorems')
