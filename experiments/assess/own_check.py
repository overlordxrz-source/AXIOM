"""Own check of the two assessments of 22 December, after an outside reading of my outputs and while the reviewers work. Written before running.
C7. My table in section 6 compared learners with different knowledge. Same knowledge as the 'binder' (it is a parity of 6 of 30), different operation: list all 593,775 sets and test them on random examples. Forecast: 25 random examples single out the set in most of 200 trials (.9), 45 always (.95).
C8. Room in 'Names and steps', gate 2: naming u hidden places of a KNOWN formula among 30 by yes/no questions. Floor log2 C(30,u). General rule: ask the parity of a random half of the still possible... here: random subsets of readings, exact elimination. Forecast: the general rule is within 2 questions of the floor on average for u = 1, 2, 3 (.8), so a learned questioner cannot be 25% better once the floor is 6 bits or more (.8).
C9. The owner's idea counted on AX24's cells: share of random re-descriptions that LOWER a cell's leap, and whether one that makes one hard cell step 1 also helps the next: P(leap 1 for B | leap 1 for A) against P(leap 1 for B). Forecast: at least one hard pair with a ratio of 2 or more (.7)."""
import numpy as np, itertools, math, re
r = np.random.default_rng(8); out = []; say = lambda s: (out.append(s), print(s, flush=True))
C6 = np.array(list(itertools.combinations(range(30), 6)), dtype=np.int8)
def uniq(m, reps):
    c = []
    for _ in range(reps):
        col = r.integers(0, 2 ** m, 30, dtype=np.int64); x = np.zeros(len(C6), np.int64)
        for j in range(6): x ^= col[C6[:, j]]
        c.append((x == x[r.integers(len(C6))]).sum())
    return np.mean(np.array(c) == 1)
say('C7: share of trials in which listing all 593,775 sets leaves exactly one: ' + ', '.join(f'{m} examples {uniq(m, 200):.0%}' for m in (18, 20, 22, 25, 30, 45)))
for u in (1, 2, 3):
    S = np.array(list(itertools.combinations(range(30), u))); M = np.zeros((len(S), 30), np.int64); np.put_along_axis(M, S, 1, 1); T, one = [], []
    for _ in range(2000):
        t = r.integers(len(S)); alive = np.arange(len(S)); k = 0
        while len(alive) > 1:
            Q = r.integers(0, 2, (12, 30)); a = (M[alive] @ Q.T) & 1; b = np.argmin(abs(a.mean(0) - .5)); a = a[:, b]; alive = alive[a == (M[t] @ Q[b] & 1)]; k += 1
        T.append(k)
    fl = math.log2(len(S)); say(f'C8: {u} hidden places: floor {fl:.1f} questions, general halving rule {np.mean(T):.2f}, room {1 - fl / np.mean(T):.0%}; flipping one reading at a time up to 29')
src = open('experiments/assess/c2_leap.py').read(); exec(src[src.index('import json'):src.index('own = {k')]); K = list(C); one_, less = [], []
for b in itertools.combinations(range(1, 32), 5):
    inv = [0] * 32; sp = [0]
    for v in b: sp += [x ^ v for x in sp]
    if len(set(sp)) < 32: continue
    for c, x in enumerate(sp): inv[x] = c
    l = [leap([inv[m] for m in spec[k]]) for k in K]; one_.append([z == 1 for z in l]); less.append(l)
O, L_ = np.array(one_), np.array(less); own = np.array([leap(spec[k]) for k in K]); say('C9: presented leap, share of re-descriptions with a lower / a higher leap: ' + '; '.join(f'{k} {own[i]}: {np.mean(L_[:, i] < own[i]):.1%} / {np.mean(L_[:, i] > own[i]):.1%}' for i, k in enumerate(K)))
hard = [K.index(k) for k in 'DGEF']; say('    P(B step 1 | A step 1) / P(B step 1) for the hard cells: ' + '; '.join(f'{K[a]}->{K[b]} {O[O[:, a], b].mean() / O[:, b].mean():.2f}' for a in hard for b in hard if a != b))
say('    blind tries until step 1: ' + ', '.join(f'{K[i]} {1 / O[:, i].mean():.0f}' for i in hard) + f'; until all four at once {1 / O[:, hard].all(1).mean():.0f}')
open('results/ASSESS/own_check.txt', 'w').write('\n'.join(out) + '\n')
