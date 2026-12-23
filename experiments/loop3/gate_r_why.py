"""AFTER THE FACT, exploratory: gate R on the problems whose HUMAN proof used a faithful map, so a reduction is known to exist. gate_r_why.py RAW TREES RESULTS"""
import sys, numpy as np, collections as C
src = open('experiments/loop3/gate_r.py').read().split('def pick(')[0]; res = sys.argv[3]; exec(src)
D, Dp = R['D'], R['Dp']; J = {j: f for j, f, _, _ in faithful}; w = C.defaultdict(lambda: C.defaultdict(int))
for l in open(res): a, r, t = l.split('\t'); i, arm, k, g = a.split(':'); w[int(i)][arm, 'all'] |= r == '1'; w[int(i)][arm, 'no grind'] |= r == '1' and g != 'grind'
M = dict(cand); grp = {}
for i in w:
    hm = {J[int(d)] for d in D[Dp[i]:Dp[i + 1]] if int(d) in J}; lawful = {x[0] for m in M[i][:2] for x in m[3]}; hl = {int(d) for d in D[Dp[i]:Dp[i + 1]]} & lawful
    grp[i] = 'human used one of the two maps tried, and a law handed over' if hm & {m[1] for m in M[i][:2]} and hl else 'human used one of the two maps tried, no law handed over' if hm & {m[1] for m in M[i][:2]} else 'human used another faithful map' if hm else 'human used no faithful map'
allq = [int(i) for i in q[fam[q] == 0]]; u = sum(any(int(d) in J for d in D[Dp[i]:Dp[i + 1]]) for i in allq); print(f'human proof uses a faithful map: {u} of {len(allq)} number problems')
for g in sorted(set(grp.values())):
    I = [i for i in w if grp[i] == g]; print(f'{g}: {len(I)} problems')
    for e in ('all', 'no grind'): print(f'   {e:9s}' + '  '.join(f'{dict(A="direct", R="reduction", F="flat", W="wrong laws")[a]} {sum(w[i][a, e] for i in I)}' for a in 'ARFW'))
