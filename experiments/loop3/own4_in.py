"""Engine input for OWN4: every theorem of sequences and maps with a needed fact, with those facts and with none. own4_in.py RAW OUT0 OUT1"""
import sys, numpy as np
exec(open('experiments/loop3/sample.py').read().split("r = np.random.default_rng")[0].replace('sys.argv[1]', repr(sys.argv[1]))); nm = [x[3] for x in P]; ok = lambda n: all(c.isalnum() or c in "._'?!" or ord(c) > 127 for c in n) and '_private' not in n; o = [open(f, 'w') for f in sys.argv[2:4]]; n = np.zeros(3, int)
for t, i in enumerate(np.where((np.diff(Dp) >= 1) & ((fam == 1) | (fam == 2)))[0]):
    if not ok(nm[i]): continue
    l = ', '.join('_root_.' + nm[int(j)] for j in D[Dp[i]:Dp[i + 1]] if ok(nm[int(j)])); n[fam[i]] += 1
    for k, b in (('need', f' [{l}]'), ('none', '')):
        if k == 'need' and not l: continue
        for e, x in (('simp', f'simp_all only{b}'), ('elim', f'solve_by_elim{b}'), ('grind', f'grind only{b}')): o[t % 2].write(f'{i}:{k}:{e}\t{nm[i]}\t(intros; {x})\n')
print(n)
