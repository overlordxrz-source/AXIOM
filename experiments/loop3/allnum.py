"""Loop 3: ALL problems of the development field (numbers): needed facts, or none. allnum.py RAW OUT"""
import sys, numpy as np
exec(open('experiments/loop3/sample.py').read().split("r = np.random.default_rng")[0].replace('sys.argv[1]', repr(sys.argv[1]))); nm = [x[3] for x in P]; ok = lambda n: all(c.isalnum() or c in "._'?!" or ord(c) > 127 for c in n) and '_private' not in n; n = bad = 0
with open(sys.argv[2], 'w') as f:
    for i in q[fam[q] == 0]:
        d = [int(j) for j in D[Dp[i]:Dp[i + 1]]]; g = [nm[j] for j in d if ok(nm[j])]; bad += len(g) < len(d); n += 1
        for k, l in (('need', g), ('none', [])): f.write(f'{i}:0:{k}\t{nm[i]}\t{",".join(l)}\n')
print(n, 'problems;', bad, 'with a needed fact whose name cannot be handed over')
