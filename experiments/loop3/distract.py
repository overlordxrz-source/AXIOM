"""Loop 3, second room count: does the engine still work when the needed facts are hidden among others? For problems it can solve with exactly the needed facts, add the facts that resemble the problem most (order S) up to 16, 64, 160 in all."""
import sys, numpy as np
exec(open('experiments/loop3/sample.py').read().split("r = np.random.default_rng")[0]); S, Sp = R['S'], R['Sp']; nm = [x[3] for x in P]; ok = lambda n: all(c.isalnum() or c in "._'?!" or ord(c) > 127 for c in n) and '_private' not in n
good = sorted({int(l.split(':')[0]) for l in open('results/LOOP3/room300.tsv') if ':need' in l and l.split('\t')[2] == '1'}); post = {}
for i in range(len(P)):
    for s in S[Sp[i]:Sp[i + 1]]: post.setdefault(int(s), []).append(i)
rng = np.random.default_rng(0)
with open(sys.argv[2], 'w') as f:
    for i in good:
        a = np.zeros(i)
        for s in S[Sp[i]:Sp[i + 1]]: p = np.array(post[int(s)]); p = p[p < i]; a[p] += np.log((i + 1) / (len(p) + 1)) ** 2
        ln = np.diff(Sp)[:i]; o = [int(j) for j in np.argsort(-a / np.sqrt(ln)) [:400] if ok(nm[j])]; d = [int(j) for j in D[Dp[i]:Dp[i + 1]] if ok(nm[j])]
        for m in [int(x) for x in sys.argv[3].split(",")]: l = d + [j for j in o if j not in d][:max(0, m - len(d))]; l = rng.permutation(l); f.write(f'{i}:{fam[i]}:{m}\t{nm[i]}\t{",".join(nm[j] for j in l)}\n')
